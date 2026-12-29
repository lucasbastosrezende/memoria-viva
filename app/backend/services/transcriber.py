"""
Serviço de transcrição local via faster-whisper (CTranslate2).
Suporta GPU NVIDIA (CUDA float16/int8_float16) com fallback automático para CPU (int8).
"""
from __future__ import annotations

import gc
import logging
import os
import threading
import time
from pathlib import Path
from typing import Any

from ..config import (
    DEFAULT_WHISPER_COMPUTE,
    DEFAULT_WHISPER_DEVICE,
    DEFAULT_WHISPER_MODEL,
    detect_hardware,
)

logger = logging.getLogger("memoria_viva.transcriber")


class WhisperService:
    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._cpu_only = False
        self._model = None
        self._loaded_model_name: str | None = None
        self._loaded_device: str | None = None
        self._loaded_compute: str | None = None

    def _resolve_model_name(self, requested: str | None) -> str:
        name = (requested or DEFAULT_WHISPER_MODEL or "auto").strip()
        if name == "auto":
            hw = detect_hardware()
            return str(hw.get("whisper_sugerido", "small"))
        return name

    def _resolve_device_and_compute(self) -> tuple[str, str]:
        if self._cpu_only:
            return "cpu", "int8"
        device = DEFAULT_WHISPER_DEVICE
        compute = DEFAULT_WHISPER_COMPUTE

        if device == "auto":
            hw = detect_hardware()
            if hw.get("gpu_disponivel"):
                try:
                    import ctranslate2

                    if ctranslate2.get_cuda_device_count() > 0:
                        device = "cuda"
                    else:
                        device = "cpu"
                except Exception:
                    device = "cpu"
            else:
                device = "cpu"

        if compute == "auto":
            if device == "cuda":
                hw = detect_hardware()
                # Em GPU >= 8 GB usa float16 (máxima precisão/velocidade); em 4 GB usa int8_float16
                compute = "float16" if hw.get("vram_total_gb", 0) >= 7.5 else "int8_float16"
            else:
                compute = "int8"

        return device, compute

    def _ensure_loaded(self, model_name: str) -> tuple[Any, str, str]:
        # As bibliotecas CUDA opcionais ficam dentro da venv, sem alterar o PATH do Windows.
        import sys
        if os.name == "nt" and not getattr(self, "_dll_dirs", None):
            folders = (Path(sys.prefix) / "Lib/site-packages/nvidia").glob("*/bin")
            self._dll_dirs = [os.add_dll_directory(str(d)) for d in folders if d.is_dir()]
        from faster_whisper import WhisperModel

        device, compute = self._resolve_device_and_compute()

        if (
            self._model is not None
            and self._loaded_model_name == model_name
            and self._loaded_device == device
        ):
            return self._model, device, compute

        self.unload()
        cpu_threads = max(4, min(12, os.cpu_count() or 4))

        try:
            logger.info("Carregando faster-whisper=%s device=%s compute=%s", model_name, device, compute)
            self._model = WhisperModel(
                model_name,
                device=device,
                compute_type=compute,
                cpu_threads=cpu_threads,
            )
            self._loaded_model_name = model_name
            self._loaded_device = device
            self._loaded_compute = compute
            return self._model, device, compute
        except Exception as exc:
            if device == "cuda" and isinstance(exc, (RuntimeError, OSError)):
                self._cpu_only = True
                logger.warning(
                    "Falha ao inicializar CUDA no faster-whisper (%s). Usando fallback CPU int8.",
                    exc,
                )
                self._model = WhisperModel(
                    model_name,
                    device="cpu",
                    compute_type="int8",
                    cpu_threads=cpu_threads,
                )
                self._loaded_model_name = model_name
                self._loaded_device = "cpu"
                self._loaded_compute = "int8"
                return self._model, "cpu", "int8"
            raise

    def unload(self) -> None:
        with self._lock:
            self._release()

    def _release(self) -> None:
        """Libera memória RAM/VRAM ocupada pelo Whisper (útil antes de rodar LLMs 24B-32B)."""
        if self._model is not None:
            del self._model
            self._model = None
            self._loaded_model_name = None
            self._loaded_device = None
            self._loaded_compute = None
            gc.collect()
            try:
                import torch

                if torch.cuda.is_available():
                    torch.cuda.empty_cache()
            except Exception:
                pass

    def status(self) -> dict[str, Any]:
        return {
            "carregado": self._model is not None,
            "modelo": self._loaded_model_name,
            "device": self._loaded_device,
            "compute_type": self._loaded_compute,
        }

    def transcribe_file(
        self,
        audio_path: Path,
        whisper_model: str = "auto",
        language: str = "pt",
        offset_seconds: float = 0.0,
        unload_after: bool = False,
        beam_size: int = 5,
    ) -> dict[str, Any]:
        """Transcreve um arquivo de áudio/vídeo e retorna segmentos com timestamp."""
        model_name = self._resolve_model_name(whisper_model)
        t0 = time.perf_counter()

        with self._lock:
            model, device, compute = self._ensure_loaded(model_name)
            try:
                segments, info = self._decode(model, audio_path, language, beam_size, offset_seconds)
            except RuntimeError as exc:
                if device != "cuda" or not any(k in str(exc).lower() for k in ("cuda", "cublas", "cudnn", "gpu")):
                    raise
                logger.warning("CUDA falhou durante a transcrição (%s). Repetindo na CPU.", exc)
                self._cpu_only = True
                del model
                self.unload()
                model, device, compute = self._ensure_loaded(model_name)
                segments, info = self._decode(model, audio_path, language, beam_size, offset_seconds)
            finally:
                if unload_after:
                    self.unload()

        elapsed = round(time.perf_counter() - t0, 2)
        return {
            "modelo": model_name,
            "device": device,
            "compute_type": compute,
            "idioma": getattr(info, "language", language),
            "duracao_audio": round(float(getattr(info, "duration", 0.0)), 2),
            "tempo_processamento_s": elapsed,
            "segmentos": segments,
        }

    @staticmethod
    def _decode(model, audio_path, language, beam_size, offset_seconds):
        segments_iter, info = model.transcribe(
            str(audio_path),
            language=language or "pt",
            beam_size=beam_size,
            vad_filter=True,
            vad_parameters={"min_silence_duration_ms": 500},
            condition_on_previous_text=False,
        )

        segments: list[dict[str, Any]] = []
        for idx, seg in enumerate(segments_iter):
            text = (seg.text or "").strip()
            if not text:
                continue
            segments.append(
                {
                    "ordem": idx,
                    "inicio": round(float(seg.start) + offset_seconds, 2),
                    "fim": round(float(seg.end) + offset_seconds, 2),
                    "locutor": "Participante",
                    "texto": text,
                    "confianca": round(float(getattr(seg, "avg_logprob", -0.3)), 3),
                }
            )

        return segments, info


whisper_service = WhisperService()
