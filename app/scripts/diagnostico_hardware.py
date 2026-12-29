"""
Diagnóstico rápido de hardware e dependências do Memória Viva.
Execute na máquina de destino (ex.: estação com GPU de 24 GB) antes de rodar os testes.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP_DIR))

from backend.config import detect_hardware  # noqa: E402
from backend.services.llm import llm_service  # noqa: E402


def main() -> None:
    print("=" * 68)
    print("  MEMÓRIA VIVA — DIAGNÓSTICO DE HARDWARE E AMBIENTE")
    print("=" * 68)

    hw = detect_hardware()
    print(f"GPU NVIDIA detectada : {'SIM' if hw['gpu_disponivel'] else 'NÃO'}")
    if hw["gpu_disponivel"]:
        print(f"  Modelo da GPU      : {hw['gpu_nome']}")
        print(f"  VRAM Total / Livre : {hw['vram_total_gb']} GB / {hw['vram_livre_gb']} GB")
    print(f"CPU (Físico/Lógico)  : {hw['cpu_cores_fisicos']} / {hw['cpu_cores_logicos']} threads")
    print(f"RAM Total / Livre    : {hw['ram_total_gb']} GB / {hw['ram_disponivel_gb']} GB")
    print(f"FFmpeg no PATH       : {'OK' if shutil.which('ffmpeg') else 'NÃO ENCONTRADO'}")

    try:
        import ctranslate2

        cuda_count = ctranslate2.get_cuda_device_count()
        print(f"CUDA (detecção apenas, valide com fala) : {'OK (' + str(cuda_count) + ' GPU)' if cuda_count > 0 else 'Indisponível (usará CPU int8)'}")
    except Exception as exc:
        print(f"CTranslate2          : Erro ao importar ({exc})")

    ol = llm_service.check_status()
    print(f"Ollama ({ol['base_url']}): {'ONLINE' if ol['online'] else 'OFFLINE'}")
    if ol["online"]:
        mods = ol["modelos_instalados"]
        print(f"  Modelos instalados ({len(mods)}):")
        for m in mods:
            print(f"    - {m['name']} ({m['size_gb']} GB, {m.get('parameter_size') or '?'}, {m.get('quantization') or '?'})")
    else:
        print("  Dica: instale o Ollama em https://ollama.com e rode 'baixar_modelos_24gb.bat'")

    print("-" * 68)
    print(f"Perfil sugerido      : {hw['perfil_sugerido'].upper()}")
    print(f"Whisper sugerido     : {hw['whisper_sugerido']}")
    print(f"LLM sugerido         : {hw['llm_sugerido']}")
    print("=" * 68)


if __name__ == "__main__":
    main()
