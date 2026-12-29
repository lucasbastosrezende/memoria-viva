"""Ensaio com fala sintética do Windows e banco temporário, sem reuniões reais."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

FALA = ("Bom dia a todos. A reunião de hoje foi aprovada. "
        "A equipe vai entregar o relatório na próxima sexta-feira.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--whisper", nargs="+", default=["tiny"])
    parser.add_argument("--llm", help="Modelo local instalado para testar o fluxo completo")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MEMORIA_VIVA_DATA_DIR"] = tmp
        from fastapi.testclient import TestClient
        from backend.main import app

        # A voz é produzida localmente. Não há acesso ao microfone ou à área de trabalho.
        path = Path(tmp) / "fala.wav"
        subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", """
        $ErrorActionPreference = 'Stop'
        $v = New-Object -ComObject SAPI.SpVoice
        $voices = $v.GetVoices('Language=416')
        if (!$voices.Count) { throw 'Instale a voz em portugues do Brasil no Windows.' }
        $v.Voice = $voices.Item(0)
        $s = New-Object -ComObject SAPI.SpFileStream
        $s.Open($env:MV_WAV, 3, $false)
        try { $v.AudioOutputStream = $s; [void]$v.Speak($env:MV_FALA) }
        finally { $s.Close() }
        """], env=dict(os.environ, MV_WAV=str(path), MV_FALA=FALA), check=True)
        print("Original:", FALA)
        with TestClient(app) as client:
            def post(endpoint, **kwargs):
                response = client.post(endpoint, **kwargs)
                if not response.is_success:
                    raise RuntimeError(response.text)
                return response.json()

            r = post("/api/reunioes", json={"titulo":"Ensaio local de gravação"})
            base = f"/api/reunioes/{r['id']}"
            post(base + "/audio", files={"file": ("fala.wav", path.read_bytes())})
            for model in args.whisper:
                trans = post(base + "/transcribe", json={"whisper_model":model, "unload_after":True})
                print("Transcrição:", trans["transcricao_meta"])
                print(" ".join(s["texto"] for s in trans["segmentos"]))
            if args.llm:
                opts = {"llm_model": args.llm}
                res = post(base + "/resumo", json=opts)
                print(json.dumps(res["resumo"], ensure_ascii=False, indent=2))
                ref = post("/api/atas-referencia", json={
                    "titulo":"Exemplo fictício", "conteudo":"ATA DO SETOR\nPauta\nDecisões\nAções e prazos\nEncerramento"
                })
                ata = post(base + "/gerar-ata", json=dict(opts, referencia_ids=[ref["id"]]))
                print("Minuta para conferir:", ata["ata_texto"])
                print("Confira a entrega do relatório pela equipe na sexta-feira e a ausência de nomes inventados.")
            else:
                print("Somente voz. Para resumo e ata, adicione --llm e o nome do modelo instalado.")


if __name__ == "__main__":
    main()
