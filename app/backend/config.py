"""
Configurações centrais do Memória Viva — Módulo de Reuniões e Atas.
Detecta automaticamente GPU/VRAM/CPU e seleciona os melhores parâmetros locais.
"""
from __future__ import annotations

import os
import subprocess
from urllib.parse import urlsplit
from pathlib import Path
from typing import Any

# Diretórios base
APP_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.getenv("MEMORIA_VIVA_DATA_DIR", APP_DIR / "data"))
AUDIOS_DIR = DATA_DIR / "audios"
CHUNKS_DIR = DATA_DIR / "chunks"
DOCS_DIR = DATA_DIR / "atas_referencia"
EXPORTS_DIR = DATA_DIR / "exports"
DB_PATH = DATA_DIR / "memoria_viva.db"

for _d in (DATA_DIR, AUDIOS_DIR, CHUNKS_DIR, DOCS_DIR, EXPORTS_DIR):
    _d.mkdir(parents=True, exist_ok=True)

# Configurações de servidor e LLM
HOST = os.getenv("MEMORIA_VIVA_HOST", "127.0.0.1")
PORT = int(os.getenv("MEMORIA_VIVA_PORT", "8000"))

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434").rstrip("/")
if urlsplit(OLLAMA_BASE_URL).hostname not in {"localhost", "127.0.0.1", "::1"}:
    raise ValueError("O Ollama deve estar nesta máquina.")
DEFAULT_LLM_MODEL = os.getenv("MEMORIA_VIVA_LLM_MODEL", "")
DEFAULT_WHISPER_MODEL = os.getenv("MEMORIA_VIVA_WHISPER_MODEL", "auto")
DEFAULT_WHISPER_DEVICE = os.getenv("MEMORIA_VIVA_WHISPER_DEVICE", "auto")  # auto | cuda | cpu
DEFAULT_WHISPER_COMPUTE = os.getenv("MEMORIA_VIVA_WHISPER_COMPUTE", "auto")  # auto | float16 | int8_float16 | int8
UNLOAD_WHISPER_AFTER_JOB = os.getenv("MEMORIA_VIVA_UNLOAD_WHISPER", "false").lower() == "true"

# Catálogo de modelos recomendados por faixa de VRAM (foco em GPU de até 24 GB + CPU mediano-alto)
RECOMMENDED_LLM_MODELS: list[dict[str, Any]] = [
    {
        "id": "qwen2.5:14b",
        "nome": "Qwen 2.5 14B (Q4)",
        "vram_gb": 9.5,
        "tier": "Primeiro teste (24 GB VRAM)",
        "recomendado_para": "Teste inicial de resumo e ata. Confira o uso real de VRAM.",
        "velocidade_esperada": "Medir no benchmark local",
    },
    {
        "id": "qwen2.5:32b",
        "nome": "Qwen 2.5 32B (Q4)",
        "vram_gb": 19.8,
        "tier": "Comparativo (24 GB VRAM)",
        "recomendado_para": "Compare com o 14B após descarregar o Whisper. Pode usar RAM além da VRAM.",
        "velocidade_esperada": "Medir no benchmark local",
    },
    {
        "id": "gemma2:27b",
        "nome": "Gemma 2 27B (Q4)",
        "vram_gb": 17.5,
        "tier": "Alta Qualidade Textual (24 GB VRAM)",
        "recomendado_para": "Português muito natural e excelente capacidade de seguir modelos de atas anteriores.",
        "velocidade_esperada": "Medir no benchmark local",
    },
    {
        "id": "mistral-small:24b",
        "nome": "Mistral Small 24B (Q4)",
        "vram_gb": 15.0,
        "tier": "Alta Qualidade + Contexto (24 GB VRAM)",
        "recomendado_para": "Ótimo para reuniões longas e extração estruturada de decisões e encaminhamentos.",
        "velocidade_esperada": "Medir no benchmark local",
    },
    {
        "id": "qwen2.5:7b",
        "nome": "Qwen 2.5 7B (Q4)",
        "vram_gb": 4.9,
        "tier": "Rápido / Notebook 6-8 GB ou CPU",
        "recomendado_para": "Ideal para testes rápidos, máquinas com menos VRAM ou uso simultâneo pesado.",
        "velocidade_esperada": "Medir no benchmark local",
    },
    {
        "id": "llama3.1:8b",
        "nome": "Llama 3.1 8B (Q4)",
        "vram_gb": 5.0,
        "tier": "Leve / Alternativa",
        "recomendado_para": "Bom resumo geral, mas tende a ser menos formal em PT-BR que Qwen 2.5 e Gemma 2.",
        "velocidade_esperada": "Medir no benchmark local",
    },
    {
        "id": "qwen2.5:3b",
        "nome": "Qwen 2.5 3B (Q4)",
        "vram_gb": 2.2,
        "tier": "Ultra-leve (Notebook 4 GB VRAM)",
        "recomendado_para": "Para testes em notebooks modestos (como RTX 3050 4GB) ou apenas CPU.",
        "velocidade_esperada": "Medir no benchmark local",
    },
]

WHISPER_MODELS: list[dict[str, Any]] = [
    {
        "id": "large-v3-turbo",
        "nome": "Whisper Large V3 Turbo",
        "vram_gb": 1.8,
        "recomendado_para": "Padrão ouro para GPU 8–24 GB: precisão de Large V3 com até 6x mais velocidade.",
    },
    {
        "id": "large-v3",
        "nome": "Whisper Large V3",
        "vram_gb": 3.5,
        "recomendado_para": "Máxima precisão para áudios difíceis / microfone de sala distante (GPU 8–24 GB).",
    },
    {
        "id": "medium",
        "nome": "Whisper Medium",
        "vram_gb": 1.6,
        "recomendado_para": "Excelente equilíbrio para GPUs de 4–6 GB ou CPUs boas (int8).",
    },
    {
        "id": "small",
        "nome": "Whisper Small",
        "vram_gb": 0.9,
        "recomendado_para": "Ótimo para transcrição ao vivo rápida em notebook 4 GB ou CPU.",
    },
    {
        "id": "base",
        "nome": "Whisper Base",
        "vram_gb": 0.5,
        "recomendado_para": "Ensaio rápido em CPU.",
    },
    {
        "id": "tiny",
        "nome": "Whisper Tiny",
        "vram_gb": 0.4,
        "recomendado_para": "Apenas para testes rápidos de fluxo (menor precisão em nomes próprios).",
    },
]


def detect_hardware() -> dict[str, Any]:
    """Detecta GPU NVIDIA, VRAM, CPU e RAM disponíveis na máquina atual."""
    info: dict[str, Any] = {
        "gpu_disponivel": False,
        "gpu_nome": None,
        "vram_total_gb": 0.0,
        "vram_livre_gb": 0.0,
        "cpu_cores_fisicos": os.cpu_count() or 4,
        "cpu_cores_logicos": os.cpu_count() or 4,
        "ram_total_gb": 0.0,
        "ram_disponivel_gb": 0.0,
        "perfil_sugerido": "cpu",
        "whisper_sugerido": "small",
        "llm_sugerido": "qwen2.5:3b",
    }

    try:
        import psutil

        info["cpu_cores_fisicos"] = psutil.cpu_count(logical=False) or info["cpu_cores_fisicos"]
        info["cpu_cores_logicos"] = psutil.cpu_count(logical=True) or info["cpu_cores_logicos"]
        vm = psutil.virtual_memory()
        info["ram_total_gb"] = round(vm.total / (1024**3), 1)
        info["ram_disponivel_gb"] = round(vm.available / (1024**3), 1)
    except Exception:
        pass

    # Tenta nvidia-smi para detectar GPU NVIDIA de forma confiável sem carregar torch
    try:
        out = subprocess.check_output(
            [
                "nvidia-smi",
                "--query-gpu=name,memory.total,memory.free",
                "--format=csv,noheader,nounits",
            ],
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=5,
        ).strip()
        if out:
            first_line = out.splitlines()[0]
            parts = [p.strip() for p in first_line.split(",")]
            if len(parts) >= 3:
                info["gpu_disponivel"] = True
                info["gpu_nome"] = parts[0]
                info["vram_total_gb"] = round(float(parts[1]) / 1024.0, 1)
                info["vram_livre_gb"] = round(float(parts[2]) / 1024.0, 1)
    except Exception:
        pass

    vram = info["vram_total_gb"]
    if vram >= 20.0:
        info["perfil_sugerido"] = "gpu_24gb"
        info["whisper_sugerido"] = "large-v3-turbo"
        info["llm_sugerido"] = "qwen2.5:14b"
    elif vram >= 12.0:
        info["perfil_sugerido"] = "gpu_16gb"
        info["whisper_sugerido"] = "large-v3-turbo"
        info["llm_sugerido"] = "qwen2.5:14b"
    elif vram >= 7.5:
        info["perfil_sugerido"] = "gpu_8gb"
        info["whisper_sugerido"] = "medium"
        info["llm_sugerido"] = "qwen2.5:7b"
    elif vram >= 3.5:
        info["perfil_sugerido"] = "gpu_4gb"
        info["whisper_sugerido"] = "small"
        info["llm_sugerido"] = "qwen2.5:3b"
    else:
        info["perfil_sugerido"] = "cpu"
        info["whisper_sugerido"] = "small"
        info["llm_sugerido"] = "qwen2.5:7b" if info["ram_total_gb"] >= 16 else "qwen2.5:3b"

    return info
