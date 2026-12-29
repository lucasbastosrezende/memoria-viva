"""
Teste automatizado de ponta a ponta (E2E) da API do Memória Viva.
Valida:
  - /api/system/status
  - CRUD de reuniões
  - Upload de áudio WAV sintético + cálculo SHA-256 + duração
  - Silêncio, geração simulada e revisão
  - Cadastro e leitura de Atas de Referência (.txt)
  - Busca no acervo respeitando níveis de acesso (público vs restrito)
  - Aprovação de revisão humana e exportação .docx
  - Registro de auditoria
"""
from __future__ import annotations

import os
import json
from unittest.mock import patch
import subprocess
import sys
import tempfile
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP_DIR))

# Nunca misturar dados de teste com a instalação local.
sandbox = tempfile.TemporaryDirectory()
os.environ["MEMORIA_VIVA_DATA_DIR"] = sandbox.name
from backend.services.llm import llm_service
from backend.services.transcriber import whisper_service
from backend.database import get_conn
from fastapi.testclient import TestClient  # noqa: E402
from backend.main import app  # noqa: E402


def create_sample_wav(path: Path) -> None:
    """Gera um WAV curto (2s de tom suave) com FFmpeg para testar upload e pipeline de áudio."""
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=440:duration=2",
            "-ar",
            "16000",
            "-ac",
            "1",
            str(path),
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=True,
    )


def main() -> None:
    with TestClient(app) as client:
        # 1. Status do sistema
        r = client.get("/api/system/status")
        assert r.status_code == 200, r.text
        st = r.json()
        print("[OK] /api/system/status -> perfil:", st["hardware"]["perfil_sugerido"])

        # 2. Frontend index
        r = client.get("/")
        assert r.status_code == 200 and "Memória Viva" in r.text
        print("[OK] GET / -> interface HTML servida corretamente")

        # 3. Atas de referência iniciais (seed)
        r = client.get("/api/atas-referencia")
        assert r.status_code == 200 and len(r.json()) >= 2
        print(f"[OK] /api/atas-referencia -> {len(r.json())} atas carregadas")

        # 4. Criar reunião restrita
        r = client.post(
            "/api/reunioes",
            json={
                "titulo": "Reunião Teste Automatizado DGEO",
                "setor": "DGEO / SEMEC",
                "data_reuniao": "2026-12-28",
                "local": "Sala 01",
                "participantes": "Lucas; Diretor",
                "pauta": "Teste do pipeline Memória Viva",
                "numero_ata": "999/2026",
                "nivel_acesso": "restrito",
            },
        )
        assert r.status_code == 200, r.text
        reuniao = r.json()
        rid = reuniao["id"]
        print(f"[OK] POST /api/reunioes -> criada reunião #{rid}")

        # 5. Upload de áudio + SHA-256
        with tempfile.TemporaryDirectory() as tmp:
            wav = Path(tmp) / "teste.wav"
            create_sample_wav(wav)
            with wav.open("rb") as f:
                r = client.post(
                    f"/api/reunioes/{rid}/audio",
                    files={"file": ("teste.wav", f, "audio/wav")},
                )
            assert r.status_code == 200, r.text
            upd = r.json()
            assert upd["audio_sha256"] and len(upd["audio_sha256"]) == 64
            print(f"[OK] POST /api/reunioes/{rid}/audio -> SHA-256={upd['audio_sha256'][:16]}... dur={upd['duracao_segundos']}s")

        # 6. Stream do áudio
        r = client.get(f"/api/reunioes/{rid}/audio")
        assert r.status_code == 200 and len(r.content) > 1000
        print(f"[OK] GET /api/reunioes/{rid}/audio -> stream OK ({len(r.content)} bytes)")

        base = f"/api/reunioes/{rid}"
        assert client.post(base + "/audio", files={"file": ("novo.wav", b"abc")}).status_code == 409
        assert client.patch(base, json={"status": "revisada"}).status_code == 422
        assert client.get(base + "/export/docx").status_code == 409
        assert client.get(base + "/export/md").status_code == 409
        assert client.post(base + "/aprovar", json={"revisada_por":"  ", "ata_texto":"Ata"}).status_code == 422
        assert client.post(base + "/aprovar", headers={"origin":"https://example.org"}, json={}).status_code == 403
        ref = client.post("/api/atas-referencia/upload", files={"file": ("ata.txt", b"Modelo de teste com encerramento formal.")})
        assert ref.status_code == 200, ref.text
        secret = client.post("/api/atas-referencia", json={
            "titulo":"Modelo reservado", "nivel_acesso":"sigiloso", "conteudo":"DADO_SIGILOSO nao deve aparecer."
        }).json()
        with get_conn() as conn:
            conn.execute("INSERT INTO segmentos (reuniao_id,ordem,inicio,fim,locutor,texto) VALUES (?,0,0,1,'Ana','Aprovado')", (rid,))
        with patch.object(whisper_service, "transcribe_file", return_value={"segmentos":[]}):
            assert client.post(base + "/transcribe", json={}).status_code == 422
        assert client.post(base + "/gerar-ata", json={"referencia_ids":[secret["id"]]}).status_code == 403

        summary = dict(resumo_executivo="Aprovado", topicos_principais=[], decisoes=["Aprovado"],
                       encaminhamentos=[], pendencias=[])
        meta = dict(model="simulado", elapsed_s=1, tokens_por_segundo=2, tokens_gerados=2)
        with patch.object(llm_service, "chat", return_value=dict(meta, content=json.dumps(summary))) as chat:
            assert client.post(base + "/resumo", json={}).json()["resumo"] == summary
            chat.return_value = dict(meta, content="Ata de teste")
            for payload in ({}, {"referencia_ids":[ref.json()["id"]]}):
                result = client.post(base + "/gerar-ata", json=payload)
                assert result.status_code == 200, result.text
                prompt = chat.call_args.kwargs["messages"][1]["content"]
                assert "DADO_SIGILOSO" not in prompt
            assert "encerramento formal" in prompt
            chat.reset_mock()
            llm_service.format_transcript([{"inicio":0,"texto":"a"*45000},{"inicio":10,"texto":"ULTIMA_DECISAO"}])
            assert "ULTIMA_DECISAO" in chat.call_args.kwargs["messages"][1]["content"]
        print("[OK] Referências, resumo e ata com IA simulada, transcrição longa e silêncio")

        # 7. Salvar minuta de ata e aprovar revisão humana
        ata_exemplo = (
            "ATA DE REUNIÃO DE TESTE Nº 999/2026\n\n"
            "Deliberou-se a aprovação da nova base cartográfica da Zona Leste com prazo de 15 dias."
        )
        r = client.post(
            f"/api/reunioes/{rid}/aprovar",
            json={"revisada_por": "Lucas Bastos", "ata_texto": ata_exemplo},
        )
        assert r.status_code == 200 and r.json()["status"] == "revisada"
        print(f"[OK] POST /api/reunioes/{rid}/aprovar -> revisão humana registrada")

        # 8. Exportação .docx
        r = client.get(f"/api/reunioes/{rid}/export/docx")
        assert r.status_code == 200 and len(r.content) > 5000
        print(f"[OK] GET /api/reunioes/{rid}/export/docx -> Word gerado ({len(r.content)} bytes)")

        # 9. Busca respeitando nível de acesso (público NÃO deve ver reunião restrita)
        r_pub = client.post(
            "/api/busca",
            json={"query": "999/2026 base cartográfica", "perfil": "publico", "usar_ia": False},
        )
        assert r_pub.status_code == 200
        ids_pub = [f.get("reuniao_id") for f in r_pub.json()["fontes"]]
        assert rid not in ids_pub, "Falha de segurança: perfil público acessou reunião restrita!"

        r_res = client.post(
            "/api/busca",
            json={"query": "999/2026 base cartográfica", "perfil": "restrito", "usar_ia": False},
        )
        assert r_res.status_code == 200
        ids_res = [f.get("reuniao_id") for f in r_res.json()["fontes"]]
        assert rid in ids_res, "Perfil restrito deveria encontrar a reunião restrita!"
        print("[OK] POST /api/busca -> filtro de nível de acesso (público vs restrito) validado!")

        # 10. Auditoria
        r = client.get("/api/auditoria")
        assert r.status_code == 200 and len(r.json()) >= 4
        print(f"[OK] GET /api/auditoria -> {len(r.json())} eventos registrados")

        assert client.get(base + "/export/md").text == ata_exemplo
        assert client.patch(base, json={"ata_texto":"Alterada"}).json()["revisada_por"] is None
        assert client.get(base + "/export/docx").status_code == 409
        approved = client.post(base + "/aprovar", json={"revisada_por":"Ana"}).json()
        seg_id = approved["segmentos"][0]["id"]
        assert client.patch(f"/api/segmentos/{seg_id}", json={"texto":"Retificado"}).status_code == 200
        changed = client.get(base).json()
        assert not changed["revisada_em"] and not changed["resumo"]
        assert client.get(base + "/export/md").status_code == 409
        print("[OK] Editar a ata ou a fala exige nova revisão")

        # Limpeza da reunião de teste
        r = client.delete(f"/api/reunioes/{rid}")
        assert r.status_code == 200
        print(f"[OK] DELETE /api/reunioes/{rid} -> limpeza concluída")

    print("\n=== TODOS OS TESTES E2E PASSARAM COM SUCESSO! ===")


if __name__ == "__main__":
    main()
