"""
Benchmark automático de modelos LLM locais (Ollama) para o Memória Viva.
Testa todos os modelos instalados no Ollama (ou uma lista via --models) em uma tarefa real de:
  1) Resumo estruturado de reunião em PT-BR
  2) Redação de Ata formal baseada em uma Ata de Referência

Gera um relatório comparativo em app/data/benchmark_relatorio.md.
"""
from __future__ import annotations

import argparse
import re
import json
import sys
from datetime import datetime
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP_DIR))

from backend.config import DATA_DIR, detect_hardware  # noqa: E402
from backend.services.llm import llm_service  # noqa: E402

SAMPLE_REUNIAO = {
    "titulo": "Reunião Técnica — Atualização da Base Cartográfica e Piloto Memória Viva",
    "setor": "DGEO / SEMEC",
    "data_reuniao": "2026-12-29",
    "local": "Sala de Reuniões do DGEO",
    "participantes": "Carlos Mendes (Diretor DGEO); Ana Paula Silva (Cartografia); Lucas Bastos (Estagiário TI)",
    "pauta": "1) Validação das quadras da Zona Leste; 2) Testes do módulo de atas do Memória Viva.",
    "numero_ata": "015/2026",
}

SAMPLE_SEGMENTOS = [
    {"inicio": 5.0, "fim": 20.0, "locutor": "Carlos Mendes", "texto": "Bom dia a todos. Vamos abrir a reunião técnica do DGEO às nove horas e dez minutos. O primeiro ponto é a validação da camada de lotes da Zona Leste."},
    {"inicio": 22.0, "fim": 45.0, "locutor": "Ana Paula Silva", "texto": "Bom dia. Nós conferimos 14 quadras novas do bairro Socialista. Encontramos sobreposição em três lotes, então precisamos de mais dez dias úteis para fechar o arquivo no padrão SIRGAS 2000."},
    {"inicio": 47.0, "fim": 65.0, "locutor": "Carlos Mendes", "texto": "Perfeito, Ana. Fica deliberado o prazo até quinze de janeiro de 2027 para a Coordenação de Cartografia entregar a camada corrigida."},
    {"inicio": 68.0, "fim": 95.0, "locutor": "Lucas Bastos", "texto": "Sobre o segundo ponto, colocamos o módulo de gravação e atas do Memória Viva para rodar localmente nesta máquina com GPU de 24 gigas. A transcrição e a minuta de ata funcionam sem enviar nenhum dado para fora da rede."},
    {"inicio": 98.0, "fim": 120.0, "locutor": "Carlos Mendes", "texto": "Excelente. Vamos testar o sistema nas próximas duas reuniões internas do setor. Lucas, prepare um comparativo dos modelos de IA até sexta-feira. Lembrando que toda ata gerada precisa passar por revisão humana antes de ir para o SEI."},
]

SAMPLE_REFERENCIA = [
    {
        "id": 1,
        "titulo": "Ata de Reunião Técnica nº 001/2025 (Modelo DGEO)",
        "data_reuniao": "2025-03-14",
        "conteudo": """PREFEITURA DO MUNICÍPIO DE PORTO VELHO
SECRETARIA MUNICIPAL DE ECONOMIA — SEMEC
DEPARTAMENTO DE GEOPROCESSAMENTO — DGEO

ATA DE REUNIÃO TÉCNICA Nº 001/2025

1. IDENTIFICAÇÃO
Data: 14 de março de 2025
Horário: 09h00 às 10h30
Local: Sala de Reuniões do DGEO / SEMEC
Participantes: ...

2. PAUTA
a) ...

3. REGISTRO DAS DELIBERAÇÕES
...

4. ENCAMINHAMENTOS
- [Responsável] Ação — Prazo: ...

5. ENCERRAMENTO
Nada mais havendo a tratar, foi encerrada a reunião às ..., lavrando-se a presente ata que, após lida e aprovada, segue assinada pelos participantes.

Porto Velho/RO, ...""",
    }
]


def score_ata(ata_text: str) -> dict[str, object]:
    low = ata_text.lower()
    checks = {
        "cabecalho_pvh": "porto velho" in low and "dgeo" in low,
        "menciona_14_quadras": bool(re.search(r"\b(14|quatorze|catorze)\s+quadras\b", low)),
        "menciona_sirgas": "sirgas" in low,
        "menciona_prazo_jan": bool(re.search(r"\b(?:(?:15|quinze)\s+(?:de\s+)?janeiro\s+(?:de\s+)?2027|15[/-]01[/-]2027)\b", low)),
        "menciona_revisao_humana": "revisão humana" in low or "revisao humana" in low,
        "tem_encaminhamentos": "encaminhamento" in low,
        "sinaliza_dado_ausente": "[a confirmar]" in low,  # horário de encerramento não foi dito!
    }
    pontos = sum(1 for v in checks.values() if v)
    return {"pontos": pontos, "max_pontos": len(checks), "detalhes": checks}


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark de modelos Ollama para o Memória Viva")
    parser.add_argument(
        "--models",
        nargs="*",
        help="Lista específica de modelos Ollama para testar (padrão: todos os instalados).",
    )
    args = parser.parse_args()

    ol = llm_service.check_status()
    if not ol["online"]:
        print("[ERRO] Ollama não está online em http://127.0.0.1:11434.")
        print("Inicie o Ollama e tente novamente.")
        sys.exit(1)

    installed = [m["name"] for m in ol["modelos_instalados"] if m.get("name")]
    models_to_test = args.models if args.models else installed
    if not models_to_test:
        print("[ERRO] Nenhum modelo instalado no Ollama. Rode 'baixar_modelos_24gb.bat' primeiro.")
        sys.exit(1)

    hw = detect_hardware()
    print(f"Hardware: {hw.get('gpu_nome') or 'CPU'} ({hw.get('vram_total_gb')} GB VRAM)")
    print(f"Testando {len(models_to_test)} modelo(s): {', '.join(models_to_test)}\n")

    results = []
    for model in models_to_test:
        print(f">>> Testando {model} ...")
        try:
            r_sum = llm_service.generate_summary(SAMPLE_REUNIAO, SAMPLE_SEGMENTOS, model=model)
            r_ata = llm_service.generate_ata(
                reuniao=SAMPLE_REUNIAO,
                segmentos=SAMPLE_SEGMENTOS,
                referencias=SAMPLE_REFERENCIA,
                resumo=r_sum["resumo"],
                model=model,
            )
            sc = score_ata(r_ata["ata_texto"])
            entry = {
                "model": model,
                "ok": True,
                "sum_s": r_sum["meta"]["elapsed_s"],
                "sum_tps": r_sum["meta"]["tokens_por_segundo"],
                "ata_s": r_ata["meta"]["elapsed_s"],
                "ata_tps": r_ata["meta"]["tokens_por_segundo"],
                "score": f"{sc['pontos']}/{sc['max_pontos']}",
                "pontos": sc["pontos"],
                "resumo": r_sum["resumo"],
                "ata_texto": r_ata["ata_texto"],
                "detalhes": sc["detalhes"],
            }
            print(
                f"    OK | Resumo: {entry['sum_s']}s ({entry['sum_tps']} t/s) | "
                f"Ata: {entry['ata_s']}s ({entry['ata_tps']} t/s) | Nota checklist: {entry['score']}"
            )
        except Exception as exc:
            entry = {"model": model, "ok": False, "erro": str(exc), "pontos": -1}
            print(f"    FALHOU: {exc}")
        results.append(entry)

    # Ordena por nota (maior) e depois velocidade da ata (maior)
    results.sort(key=lambda x: (x.get("pontos", -1), x.get("ata_tps", 0)), reverse=True)

    report_path = DATA_DIR / "benchmark_relatorio.md"
    lines = [
        "# Relatório de Benchmark — Memória Viva (Modelos Locais)",
        f"- **Data:** {datetime.now().strftime('%d/%m/%Y %H:%M')}",
        f"- **GPU:** {hw.get('gpu_nome') or 'Sem GPU'} ({hw.get('vram_total_gb')} GB VRAM)",
        f"- **CPU / RAM:** {hw.get('cpu_cores_fisicos')}C/{hw.get('cpu_cores_logicos')}T · {hw.get('ram_total_gb')} GB RAM",
        "",
        "## Comparação em uma reunião fictícia",
        "A pontuação mede termos na ata. Confira manualmente os fatos, prazos, responsáveis e o resumo. "
        "O tempo inclui a carga do modelo. A velocidade mede só a geração.",
        "",
        "| Pos. | Modelo | Termos encontrados | Tempo Resumo | Vel. Resumo | Tempo Ata | Vel. Ata |",
        "|---|---|---|---|---|---|---|",
    ]
    for idx, r in enumerate(results, start=1):
        if r["ok"]:
            lines.append(
                f"| {idx} | `{r['model']}` | **{r['score']}** | {r['sum_s']}s | {r['sum_tps']} t/s | {r['ata_s']}s | {r['ata_tps']} t/s |"
            )
        else:
            lines.append(f"| {idx} | `{r['model']}` | ERRO | - | - | - | {r['erro']} |")

    lines.append("\n## Amostras de Atas Geradas\n")
    for r in results:
        if r["ok"]:
            lines.append(f"### Modelo: `{r['model']}` (Checklist: {r['score']})\n")
            lines.append("Itens ausentes — " + (", ".join(k for k,v in r["detalhes"].items() if not v) or "nenhum"))
            lines.append("\nResumo gerado\n\n" + json.dumps(r["resumo"], ensure_ascii=False, indent=2) + "\n")
            lines.append("```text\n" + r["ata_texto"] + "\n```\n")

    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nRelatório salvo em: {report_path}")
    if not any(r["ok"] for r in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
