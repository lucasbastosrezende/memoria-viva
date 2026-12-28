"""Serviços de áudio: SHA-256, conversão via FFmpeg e extração de metadados."""
from __future__ import annotations

import hashlib
import shutil
import subprocess
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def ffmpeg_available() -> bool:
    return shutil.which("ffmpeg") is not None


def get_audio_duration(path: Path) -> float:
    """Retorna duração do áudio/vídeo em segundos usando ffprobe."""
    if not shutil.which("ffprobe"):
        return 0.0
    try:
        out = subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                str(path),
            ],
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=15,
        ).strip()
        return round(float(out), 2) if out else 0.0
    except Exception:
        return 0.0


def convert_to_wav_16k(input_path: Path, output_path: Path) -> Path:
    """
    Converte qualquer áudio/vídeo (WebM, MP3, MP4, M4A, OGG, VOB, etc.)
    para WAV 16kHz mono PCM, formato ideal para transcrição com Whisper.
    """
    if not ffmpeg_available():
        return input_path

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(input_path),
        "-vn",
        "-ac",
        "1",
        "-ar",
        "16000",
        "-c:a",
        "pcm_s16le",
        str(output_path),
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, check=True, timeout=600)
    return output_path


def format_timestamp(seconds: float) -> str:
    """Formata segundos como MM:SS ou HH:MM:SS."""
    total = max(0, int(round(seconds)))
    h = total // 3600
    m = (total % 3600) // 60
    s = total % 60
    if h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"
