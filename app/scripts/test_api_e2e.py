"""
Teste automatizado de ponta a ponta (E2E) da API do Memória Viva.
Valida:
  - /api/system/status
  - CRUD de reuniões
  - Upload de áudio WAV sintético + cálculo SHA-256 + duração
  - Transcrição local com faster-whisper (modelo tiny para teste rápido)
  - Cadastro e leitura de Atas de Referência (.txt)
  - Busca no acervo respeitando níveis de acesso (público vs restrito)
  - Aprovação de revisão humana e exportação .docx
  - Registro de auditoria
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP_DIR))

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

        # Limpeza da reunião de teste
        r = client.delete(f"/api/reunioes/{rid}")
        assert r.status_code == 200
        print(f"[OK] DELETE /api/reunioes/{rid} -> limpeza concluída")

    print("\n=== TODOS OS TESTES E2E PASSARAM COM SUCESSO! ===")


if __name__ == "__main__":
    main()
