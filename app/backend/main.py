"""
API principal do Memória Viva — Módulo de Atas e Gravações de Reuniões.
Serve tanto a API REST quanto a interface web em http://127.0.0.1:8000.
"""
from __future__ import annotations

import json
import logging
import re
import uuid
from datetime import date
from pathlib import Path
from typing import Any

from fastapi import FastAPI, File, Form, HTTPException, Query, UploadFile
from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.trustedhost import TrustedHostMiddleware
from starlette.concurrency import run_in_threadpool
from fastapi.responses import FileResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles

from .config import (
    APP_DIR,
    AUDIOS_DIR,
    CHUNKS_DIR,
    DOCS_DIR,
    EXPORTS_DIR,
    RECOMMENDED_LLM_MODELS,
    WHISPER_MODELS,
    detect_hardware,
)
from .database import get_conn, init_db, log_audit, now_iso, row_to_dict
from .schemas import (
    ApproveAtaRequest,
    AtaReferenciaCreate,
    GenerateAtaRequest,
    GenerateSummaryRequest,
    PullModelRequest,
    ReuniaoCreate,
    ReuniaoUpdate,
    SearchRequest,
    SegmentoUpdate,
    SpeakerRenameRequest,
    TranscribeRequest,
)
from .services.audio import (
    convert_to_wav_16k,
    ffmpeg_available,
    get_audio_duration,
    sha256_bytes,
    sha256_file,
)
from .services.documents import export_ata_to_docx, extract_text_from_upload
from .services.llm import OllamaUnavailableError, llm_service
from .services.rag import can_access, search_archive, select_reference_atas
from .services.transcriber import whisper_service

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("memoria_viva.api")

app = FastAPI(
    title="Memória Viva — Atas e Reuniões",
    description="Plataforma local (on-premise) de gravação, transcrição, resumo e geração de atas.",
    version="1.0.0",
)

app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1", "[::1]", "testserver"])


@app.middleware("http")
async def local_only(request: Request, call_next):
    # A interface é servida pela própria API. Sites externos não precisam acessá-la.
    origin = request.headers.get("origin")
    if origin and origin != str(request.base_url).rstrip("/"):
        return JSONResponse({"detail": "Origem não permitida."}, status_code=403)
    return await call_next(request)


@app.on_event("startup")
def on_startup() -> None:
    init_db()
    hw = detect_hardware()
    logger.info(
        "Memória Viva iniciado | GPU=%s (%.1f GB VRAM) | Perfil sugerido=%s",
        hw.get("gpu_nome") or "CPU",
        hw.get("vram_total_gb", 0.0),
        hw.get("perfil_sugerido"),
    )


def _get_reuniao_or_404(reuniao_id: int) -> dict[str, Any]:
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM reunioes WHERE id = ?", (reuniao_id,)).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Reunião não encontrada.")
    return row_to_dict(row)  # type: ignore[return-value]


def _get_segmentos(reuniao_id: int) -> list[dict[str, Any]]:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM segmentos WHERE reuniao_id = ? ORDER BY inicio ASC, id ASC",
            (reuniao_id,),
        ).fetchall()
    return [dict(r) for r in rows]


def _safe_filename(name: str) -> str:
    clean = re.sub(r"[^a-zA-Z0-9._-]+", "_", name or "arquivo")
    return clean[:120]


# =========================
# SISTEMA & HARDWARE
# =========================


@app.get("/api/system/status")
def system_status() -> dict[str, Any]:
    return {
        "hardware": detect_hardware(),
        "ffmpeg_disponivel": ffmpeg_available(),
        "whisper": whisper_service.status(),
        "ollama": llm_service.check_status(),
        "catalogo_llm": RECOMMENDED_LLM_MODELS,
        "catalogo_whisper": WHISPER_MODELS,
    }


@app.post("/api/system/whisper/unload")
def unload_whisper() -> dict[str, Any]:
    whisper_service.unload()
    return {"ok": True, "message": "Modelo Whisper descarregado da memória/VRAM."}


@app.post("/api/system/ollama/pull")
def pull_ollama_model(payload: PullModelRequest) -> dict[str, Any]:
    try:
        res = llm_service.pull_model(payload.model)
        log_audit("baixar_modelo", f"Modelo LLM baixado no Ollama: {payload.model}")
        return {"ok": True, "model": payload.model, "result": res}
    except OllamaUnavailableError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc


# =========================
# REUNIÕES
# =========================


@app.get("/api/reunioes")
def list_reunioes(perfil: str = Query(default="sigiloso")) -> list[dict[str, Any]]:
    with get_conn() as conn:
        rows = conn.execute(
            """
            SELECT r.*,
                   (SELECT COUNT(*) FROM segmentos s WHERE s.reuniao_id = r.id) AS total_segmentos
            FROM reunioes r
            ORDER BY r.criado_em DESC
            """
        ).fetchall()
    items = []
    for row in rows:
        d = row_to_dict(row)
        if d and can_access(d.get("nivel_acesso", "restrito"), perfil):
            items.append(d)
    return items


@app.post("/api/reunioes")
def create_reuniao(payload: ReuniaoCreate) -> dict[str, Any]:
    now = now_iso()
    data_r = payload.data_reuniao.strip() or date.today().isoformat()
    with get_conn() as conn:
        cur = conn.execute(
            """
            INSERT INTO reunioes
            (titulo, setor, data_reuniao, local, participantes, pauta, numero_ata, nivel_acesso, status, criado_em, atualizado_em)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'rascunho', ?, ?)
            """,
            (
                payload.titulo.strip(),
                payload.setor.strip(),
                data_r,
                payload.local.strip(),
                payload.participantes.strip(),
                payload.pauta.strip(),
                payload.numero_ata.strip(),
                payload.nivel_acesso,
                now,
                now,
            ),
        )
        reuniao_id = int(cur.lastrowid)
    log_audit("criar_reuniao", f"Reunião criada: {payload.titulo}", perfil=payload.nivel_acesso, reuniao_id=reuniao_id)
    reuniao = _get_reuniao_or_404(reuniao_id)
    reuniao["segmentos"] = []
    return reuniao


@app.get("/api/reunioes/{reuniao_id}")
def get_reuniao(reuniao_id: int) -> dict[str, Any]:
    reuniao = _get_reuniao_or_404(reuniao_id)
    reuniao["segmentos"] = _get_segmentos(reuniao_id)
    return reuniao


@app.patch("/api/reunioes/{reuniao_id}")
def update_reuniao(reuniao_id: int, payload: ReuniaoUpdate) -> dict[str, Any]:
    atual = _get_reuniao_or_404(reuniao_id)
    updates = payload.model_dump(exclude_unset=True, exclude_none=True)
    updates = {key: val for key, val in updates.items() if val != atual.get(key)}
    if "nivel_acesso" in updates and not can_access(atual["nivel_acesso"], updates["nivel_acesso"]):
        raise HTTPException(409, "Crie outra reunião para publicar uma versão menos restrita.")
    if not updates:
        return get_reuniao(reuniao_id)

    # A aprovação vale somente para o texto e os metadados revisados.
    if updates.keys() - {"ata_texto"}:
        updates["resumo_json"] = None
    if atual.get("revisada_em") or "ata_texto" in updates:
        updates.update(status="rascunho", revisada_por=None, revisada_em=None)
    updates["atualizado_em"] = now_iso()
    cols = ", ".join(f"{k} = ?" for k in updates.keys())
    vals = list(updates.values()) + [reuniao_id]
    with get_conn() as conn:
        conn.execute(f"UPDATE reunioes SET {cols} WHERE id = ?", vals)

    if "ata_texto" in updates:
        log_audit("editar_ata", f"Minuta de ata editada manualmente na reunião #{reuniao_id}", reuniao_id=reuniao_id)
    return get_reuniao(reuniao_id)


@app.delete("/api/reunioes/{reuniao_id}")
def delete_reuniao(reuniao_id: int) -> dict[str, Any]:
    reuniao = _get_reuniao_or_404(reuniao_id)
    if reuniao.get("audio_path"):
        p = Path(reuniao["audio_path"])
        if p.exists():
            try:
                p.unlink()
            except Exception:
                pass
    with get_conn() as conn:
        conn.execute("DELETE FROM reunioes WHERE id = ?", (reuniao_id,))
    log_audit("excluir_reuniao", f"Reunião removida: {reuniao['titulo']}", reuniao_id=reuniao_id)
    return {"ok": True}


# =========================
# ÁUDIO & GRAVAÇÃO AO VIVO
# =========================


@app.post("/api/reunioes/{reuniao_id}/audio")
async def upload_audio(reuniao_id: int, file: UploadFile = File(...)) -> dict[str, Any]:
    if _get_reuniao_or_404(reuniao_id).get("audio_path"):
        raise HTTPException(409, "Já existe áudio nesta reunião. Crie outra para a nova gravação.")
    orig_name = file.filename or "gravacao.webm"
    ext = Path(orig_name).suffix.lower() or ".webm"
    if ext not in {".wav", ".webm", ".mp3", ".mp4", ".m4a", ".ogg", ".oga", ".opus", ".mkv",
                   ".flac", ".mov", ".avi", ".mpeg", ".aac", ".wma", ".vob", ".mpga", ".m4v"}:
        raise HTTPException(400, "Formato inválido. Envie um arquivo de áudio ou vídeo.")
    raw_path = AUDIOS_DIR / f"reuniao_{reuniao_id}_{uuid.uuid4().hex}{ext}"

    try:
        # Gravações longas não devem ocupar uma segunda cópia inteira na RAM.
        with raw_path.open("xb") as dest:
            while block := await file.read(1024 * 1024):
                dest.write(block)
        if not raw_path.stat().st_size:
            raise HTTPException(400, "Arquivo de áudio vazio.")
        try:
            import av
            with av.open(str(raw_path), options={"protocol_whitelist": "file,pipe"}) as media:
                if not media.streams.audio:
                    raise ValueError
        except (ValueError, OSError) as exc:
            raise HTTPException(400, "Arquivo sem áudio reconhecível.") from exc
        sha = await run_in_threadpool(sha256_file, raw_path)
        duracao = await run_in_threadpool(get_audio_duration, raw_path)
        with get_conn() as conn:
            result = conn.execute(
                """
                UPDATE reunioes
                SET audio_path = ?, audio_original_name = ?, audio_sha256 = ?, duracao_segundos = ?,
                    status = CASE WHEN status = 'transcrita' THEN status ELSE 'audio_salvo' END,
                    revisada_por = NULL, revisada_em = NULL, atualizado_em = ?
                WHERE id = ? AND audio_path IS NULL
                """,
                (str(raw_path), orig_name, sha, duracao, now_iso(), reuniao_id),
            )
            if not result.rowcount:
                raise HTTPException(409, "Reunião removida ou áudio já salvo.")
    except Exception:
        raw_path.unlink(missing_ok=True)
        raise

    log_audit(
        "anexar_audio",
        f"Áudio '{orig_name}' salvo ({duracao:.1f}s) | SHA-256: {sha[:16]}...",
        reuniao_id=reuniao_id,
    )
    return get_reuniao(reuniao_id)


@app.get("/api/reunioes/{reuniao_id}/audio")
def stream_audio(reuniao_id: int) -> FileResponse:
    reuniao = _get_reuniao_or_404(reuniao_id)
    audio_path = reuniao.get("audio_path")
    if not audio_path or not Path(audio_path).exists():
        raise HTTPException(status_code=404, detail="Esta reunião não possui arquivo de áudio salvo.")
    return FileResponse(path=audio_path, filename=reuniao.get("audio_original_name") or Path(audio_path).name)


def _transcribe(path: Path, **opts: Any) -> dict[str, Any]:
    try:
        return whisper_service.transcribe_file(path, **opts)
    except Exception as exc:
        logger.exception("Falha na transcrição")
        raise HTTPException(503, "Falha no Whisper. Confira o áudio, o download do modelo e a memória disponível.") from exc


@app.post("/api/reunioes/{reuniao_id}/chunk")
async def transcribe_live_chunk(
    reuniao_id: int,
    file: UploadFile = File(...),
    offset_seconds: float = Form(default=0.0),
    whisper_model: str = Form(default="auto"),
) -> dict[str, Any]:
    """
    Recebe um trecho (chunk) gravado ao vivo no navegador, transcreve rapidamente
    e anexa os novos segmentos com timestamp à reunião.
    """
    _get_reuniao_or_404(reuniao_id)
    content = await file.read()
    if not content or len(content) < 500:
        return {"ok": True, "segmentos_novos": []}

    chunk_id = uuid.uuid4().hex[:10]
    raw_chunk = CHUNKS_DIR / f"chunk_{reuniao_id}_{chunk_id}.webm"
    wav_chunk = CHUNKS_DIR / f"chunk_{reuniao_id}_{chunk_id}.wav"
    raw_chunk.write_bytes(content)

    try:
        target_audio = raw_chunk
        if ffmpeg_available():
            try:
                target_audio = convert_to_wav_16k(raw_chunk, wav_chunk)
            except Exception as exc:
                logger.warning("Conversão de chunk falhou (%s), tentando áudio bruto.", exc)

        result = await run_in_threadpool(
            _transcribe, target_audio,
            whisper_model=whisper_model,
            language="pt",
            offset_seconds=offset_seconds,
            unload_after=False,
            beam_size=2,  # Mais rápido para tempo real
        )

        new_segments = result["segmentos"]
        if new_segments:
            with get_conn() as conn:
                conn.execute("BEGIN IMMEDIATE")
                if conn.execute("SELECT audio_path FROM reunioes WHERE id=?", (reuniao_id,)).fetchone()[0]:
                    raise HTTPException(409, "Gravação encerrada. Use a transcrição completa.")
                max_ordem = conn.execute(
                    "SELECT COALESCE(MAX(ordem), -1) FROM segmentos WHERE reuniao_id = ?",
                    (reuniao_id,),
                ).fetchone()[0]
                for i, seg in enumerate(new_segments, start=1):
                    conn.execute(
                        """
                        INSERT INTO segmentos (reuniao_id, ordem, inicio, fim, locutor, texto, confianca)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            reuniao_id,
                            max_ordem + i,
                            seg["inicio"],
                            seg["fim"],
                            seg["locutor"],
                            seg["texto"],
                            seg["confianca"],
                        ),
                    )
                conn.execute(
                    "UPDATE reunioes SET whisper_model = ?, status = 'transcrita', resumo_json = NULL, revisada_por = NULL, revisada_em = NULL, atualizado_em = ? WHERE id = ?",
                    (result["modelo"], now_iso(), reuniao_id),
                )

        return {
            "ok": True,
            "modelo": result["modelo"],
            "device": result["device"],
            "tempo_processamento_s": result["tempo_processamento_s"],
            "segmentos_novos": new_segments,
        }
    finally:
        for p in (raw_chunk, wav_chunk):
            if p.exists():
                try:
                    p.unlink()
                except Exception:
                    pass


# =========================
# TRANSCRIÇÃO COMPLETA
# =========================


@app.post("/api/reunioes/{reuniao_id}/transcribe")
def transcribe_reuniao(reuniao_id: int, payload: TranscribeRequest) -> dict[str, Any]:
    reuniao = _get_reuniao_or_404(reuniao_id)
    audio_path_str = reuniao.get("audio_path")
    if not audio_path_str or not Path(audio_path_str).exists():
        raise HTTPException(status_code=400, detail="Anexe ou grave um áudio antes de transcrever.")

    raw_path = Path(audio_path_str)
    if reuniao["audio_sha256"] and sha256_file(raw_path) != reuniao["audio_sha256"]:
        raise HTTPException(409, "O áudio mudou desde a gravação. Verifique o original.")
    wav_temp = CHUNKS_DIR / f"full_{reuniao_id}_{uuid.uuid4().hex[:8]}.wav"

    try:
        target = raw_path
        if ffmpeg_available():
            try:
                target = convert_to_wav_16k(raw_path, wav_temp)
            except Exception as exc:
                logger.warning("Conversão FFmpeg falhou (%s); transcrevendo arquivo original.", exc)

        result = _transcribe(
            target,
            whisper_model=payload.whisper_model,
            language=payload.language,
            unload_after=payload.unload_after,
            beam_size=5,
        )

        if not result["segmentos"]:
            raise HTTPException(422, "Nenhuma fala detectada. A transcrição anterior foi preservada.")
        with get_conn() as conn:
            conn.execute("DELETE FROM segmentos WHERE reuniao_id = ?", (reuniao_id,))
            for seg in result["segmentos"]:
                conn.execute(
                    """
                    INSERT INTO segmentos (reuniao_id, ordem, inicio, fim, locutor, texto, confianca)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        reuniao_id,
                        seg["ordem"],
                        seg["inicio"],
                        seg["fim"],
                        seg["locutor"],
                        seg["texto"],
                        seg["confianca"],
                    ),
                )
            dur = result["duracao_audio"] or reuniao.get("duracao_segundos") or 0.0
            conn.execute(
                """
                UPDATE reunioes
                SET whisper_model = ?, duracao_segundos = ?, status = 'transcrita', resumo_json = NULL, revisada_por = NULL, revisada_em = NULL, atualizado_em = ?
                WHERE id = ?
                """,
                (f"{result['modelo']} ({result['device']})", dur, now_iso(), reuniao_id),
            )

        log_audit(
            "transcrever_reuniao",
            f"Transcrição concluída ({len(result['segmentos'])} falas) em {result['tempo_processamento_s']}s "
            f"usando {result['modelo']} ({result['device']})",
            reuniao_id=reuniao_id,
        )
        updated = get_reuniao(reuniao_id)
        updated["transcricao_meta"] = {
            "modelo": result["modelo"],
            "device": result["device"],
            "compute_type": result["compute_type"],
            "tempo_processamento_s": result["tempo_processamento_s"],
            "total_segmentos": len(result["segmentos"]),
        }
        return updated
    finally:
        if wav_temp.exists():
            try:
                wav_temp.unlink()
            except Exception:
                pass


@app.patch("/api/segmentos/{seg_id}")
def update_segmento(seg_id: int, payload: SegmentoUpdate) -> dict[str, Any]:
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM segmentos WHERE id = ?", (seg_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Segmento não encontrado.")
        locutor = payload.locutor.strip() if payload.locutor is not None else row["locutor"]
        texto = payload.texto.strip() if payload.texto is not None else row["texto"]
        conn.execute(
            "UPDATE segmentos SET locutor = ?, texto = ?, editado = 1 WHERE id = ?",
            (locutor, texto, seg_id),
        )
        updated = conn.execute("SELECT * FROM segmentos WHERE id = ?", (seg_id,)).fetchone()
    return dict(updated)


@app.post("/api/reunioes/{reuniao_id}/segmentos/renomear-locutor")
def rename_speaker(reuniao_id: int, payload: SpeakerRenameRequest) -> dict[str, Any]:
    _get_reuniao_or_404(reuniao_id)
    with get_conn() as conn:
        cur = conn.execute(
            "UPDATE segmentos SET locutor = ?, editado = 1 WHERE reuniao_id = ? AND locutor = ?",
            (payload.nome_novo.strip(), reuniao_id, payload.nome_antigo.strip()),
        )
    return {"ok": True, "alterados": cur.rowcount}


# =========================
# RESUMO & GERAÇÃO DE ATA (IA LOCAL)
# =========================


@app.post("/api/reunioes/{reuniao_id}/resumo")
def generate_resumo(reuniao_id: int, payload: GenerateSummaryRequest) -> dict[str, Any]:
    reuniao = _get_reuniao_or_404(reuniao_id)
    segmentos = _get_segmentos(reuniao_id)
    if not segmentos:
        raise HTTPException(status_code=400, detail="Transcreva a reunião antes de gerar o resumo.")

    try:
        res = llm_service.generate_summary(reuniao, segmentos, model=payload.llm_model)
    except OllamaUnavailableError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    with get_conn() as conn:
        conn.execute(
            """
            UPDATE reunioes
            SET resumo_json = ?, llm_model = ?, atualizado_em = ?
            WHERE id = ?
            """,
            (json.dumps(res["resumo"], ensure_ascii=False), res["meta"]["model"], now_iso(), reuniao_id),
        )

    log_audit(
        "gerar_resumo",
        f"Resumo automático gerado em {res['meta']['elapsed_s']}s ({res['meta']['model']}, {res['meta']['tokens_por_segundo']} t/s)",
        reuniao_id=reuniao_id,
    )
    out = get_reuniao(reuniao_id)
    out["llm_meta"] = res["meta"]
    return out


@app.post("/api/reunioes/{reuniao_id}/gerar-ata")
def generate_ata(reuniao_id: int, payload: GenerateAtaRequest) -> dict[str, Any]:
    reuniao = _get_reuniao_or_404(reuniao_id)
    segmentos = _get_segmentos(reuniao_id)
    if not segmentos:
        raise HTTPException(status_code=400, detail="Transcreva a reunião antes de gerar a ata.")

    with get_conn() as conn:
        ref_rows = conn.execute("SELECT * FROM atas_referencia ORDER BY eh_exemplo ASC, criado_em DESC").fetchall()
        other_reunioes = conn.execute(
            "SELECT * FROM reunioes WHERE id != ? AND status = 'revisada' ORDER BY atualizado_em DESC",
            (reuniao_id,),
        ).fetchall()

    # O nível do documento de destino limita inclusive as referências automáticas.
    nivel = reuniao["nivel_acesso"]
    atas_ref = [dict(r) for r in ref_rows if can_access(r["nivel_acesso"], nivel)]
    if payload.referencia_ids and set(payload.referencia_ids) - {r["id"] for r in atas_ref}:
        raise HTTPException(403, "Referência indisponível para o nível desta reunião.")
    approved_others = [dict(r) for r in other_reunioes
                       if r["revisada_em"] and r["revisada_por"] and can_access(r["nivel_acesso"], nivel)]

    query_for_refs = f"{reuniao['titulo']} {reuniao.get('setor', '')} {reuniao.get('pauta', '')}"
    referencias = select_reference_atas(
        query_text=query_for_refs,
        atas_referencia=atas_ref,
        approved_reunioes=approved_others,  # type: ignore[arg-type]
        selected_ids=payload.referencia_ids,
        max_refs=3,
    )

    try:
        res = llm_service.generate_ata(
            reuniao=reuniao,
            segmentos=segmentos,
            referencias=referencias,
            resumo=reuniao.get("resumo"),
            instrucoes_extras=payload.instrucoes_extras,
            model=payload.llm_model,
        )
    except OllamaUnavailableError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    with get_conn() as conn:
        conn.execute(
            """
            UPDATE reunioes
            SET ata_texto = ?, llm_model = ?, status = 'ata_gerada', revisada_por = NULL, revisada_em = NULL, atualizado_em = ?
            WHERE id = ?
            """,
            (res["ata_texto"], res["meta"]["model"], now_iso(), reuniao_id),
        )

    log_audit(
        "gerar_ata",
        f"Minuta de ata gerada com {len(res['referencias_usadas'])} ata(s) de referência em "
        f"{res['meta']['elapsed_s']}s ({res['meta']['model']}, {res['meta']['tokens_por_segundo']} t/s)",
        reuniao_id=reuniao_id,
    )
    out = get_reuniao(reuniao_id)
    out["llm_meta"] = res["meta"]
    out["referencias_usadas"] = res["referencias_usadas"]
    return out


@app.post("/api/reunioes/{reuniao_id}/aprovar")
def approve_ata(reuniao_id: int, payload: ApproveAtaRequest) -> dict[str, Any]:
    reuniao = _get_reuniao_or_404(reuniao_id)
    if len(payload.revisada_por.strip()) < 2:
        raise HTTPException(422, "Informe o nome do revisor.")
    ata_texto = payload.ata_texto if payload.ata_texto is not None else reuniao.get("ata_texto", "")
    if not (ata_texto or "").strip():
        raise HTTPException(status_code=400, detail="Não é possível aprovar uma ata vazia.")

    now = now_iso()
    with get_conn() as conn:
        conn.execute(
            """
            UPDATE reunioes
            SET ata_texto = ?, status = 'revisada', revisada_por = ?, revisada_em = ?, atualizado_em = ?
            WHERE id = ?
            """,
            (ata_texto, payload.revisada_por.strip(), now, now, reuniao_id),
        )

    log_audit(
        "aprovar_ata",
        f"Ata revisada e aprovada por {payload.revisada_por.strip()}",
        usuario=payload.revisada_por.strip(),
        perfil=reuniao.get("nivel_acesso", "restrito"),
        reuniao_id=reuniao_id,
    )
    return get_reuniao(reuniao_id)


def _approved(reuniao_id: int) -> dict[str, Any]:
    r = _get_reuniao_or_404(reuniao_id)
    if not (r["status"] == "revisada" and r["revisada_em"] and (r["revisada_por"] or "").strip()):
        raise HTTPException(409, "Aprove esta versão antes de exportar.")
    return r


@app.get("/api/reunioes/{reuniao_id}/export/docx")
def export_docx(reuniao_id: int) -> FileResponse:
    reuniao = _approved(reuniao_id)
    fname = _safe_filename(f"Ata_{reuniao_id}_{reuniao['titulo'][:90]}.docx")
    out_path = EXPORTS_DIR / fname
    export_ata_to_docx(reuniao, out_path)
    log_audit("exportar_docx", f"Ata exportada para Word (.docx): {fname}", reuniao_id=reuniao_id)
    return FileResponse(
        path=str(out_path),
        filename=fname,
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )


@app.get("/api/reunioes/{reuniao_id}/export/md")
def export_md(reuniao_id: int) -> PlainTextResponse:
    reuniao = _approved(reuniao_id)
    texto = reuniao.get("ata_texto") or ""
    fname = _safe_filename(f"Ata_{reuniao_id}_{reuniao['titulo'][:90]}.md")
    log_audit("exportar_md", fname, reuniao_id=reuniao_id)
    return PlainTextResponse(
        content=texto,
        headers={"Content-Disposition": f'attachment; filename="{fname}"'},
    )


# =========================
# ATAS DE REFERÊNCIA (MODELOS ANTERIORES)
# =========================


@app.get("/api/atas-referencia")
def list_atas_referencia() -> list[dict[str, Any]]:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM atas_referencia ORDER BY eh_exemplo ASC, criado_em DESC"
        ).fetchall()
    return [dict(r) for r in rows]


@app.post("/api/atas-referencia")
def create_ata_referencia(payload: AtaReferenciaCreate) -> dict[str, Any]:
    sha = sha256_bytes(payload.conteudo.strip().encode("utf-8"))
    with get_conn() as conn:
        cur = conn.execute(
            """
            INSERT INTO atas_referencia
            (titulo, setor, data_reuniao, numero_ata, nivel_acesso, conteudo, arquivo_original, hash_sha256, eh_exemplo, criado_em)
            VALUES (?, ?, ?, ?, ?, ?, NULL, ?, 0, ?)
            """,
            (
                payload.titulo.strip(),
                payload.setor.strip(),
                payload.data_reuniao.strip(),
                payload.numero_ata.strip(),
                payload.nivel_acesso,
                payload.conteudo.strip(),
                sha,
                now_iso(),
            ),
        )
        new_id = int(cur.lastrowid)
        row = conn.execute("SELECT * FROM atas_referencia WHERE id = ?", (new_id,)).fetchone()
    log_audit("cadastrar_ata_ref", f"Ata de referência cadastrada: {payload.titulo}", perfil=payload.nivel_acesso)
    return dict(row)


@app.post("/api/atas-referencia/upload")
async def upload_ata_referencia(
    file: UploadFile = File(...),
    titulo: str = Form(default=""),
    setor: str = Form(default="DGEO / SEMEC"),
    data_reuniao: str = Form(default=""),
    numero_ata: str = Form(default=""),
    nivel_acesso: str = Form(default="restrito"),
) -> dict[str, Any]:
    orig_name = file.filename or "ata.txt"
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Arquivo vazio.")

    try:
        texto = extract_text_from_upload(orig_name, content)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Não foi possível ler o arquivo: {exc}") from exc

    if len(texto.strip()) < 20:
        raise HTTPException(
            status_code=400,
            detail="Texto extraído muito curto. Se for um PDF escaneado sem OCR, envie em .docx ou .txt.",
        )

    saved_file = DOCS_DIR / f"{uuid.uuid4().hex[:8]}_{_safe_filename(orig_name)}"
    saved_file.write_bytes(content)
    sha = sha256_bytes(content)
    final_title = titulo.strip() or Path(orig_name).stem.replace("_", " ").strip()

    with get_conn() as conn:
        cur = conn.execute(
            """
            INSERT INTO atas_referencia
            (titulo, setor, data_reuniao, numero_ata, nivel_acesso, conteudo, arquivo_original, hash_sha256, eh_exemplo, criado_em)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, ?)
            """,
            (
                final_title,
                setor.strip(),
                data_reuniao.strip(),
                numero_ata.strip(),
                nivel_acesso if nivel_acesso in {"publico", "restrito", "sigiloso"} else "restrito",
                texto,
                orig_name,
                sha,
                now_iso(),
            ),
        )
        new_id = int(cur.lastrowid)
        row = conn.execute("SELECT * FROM atas_referencia WHERE id = ?", (new_id,)).fetchone()

    log_audit("importar_ata_ref", f"Ata importada ({orig_name}): {final_title}", perfil=nivel_acesso)
    return dict(row)


@app.delete("/api/atas-referencia/{ref_id}")
def delete_ata_referencia(ref_id: int) -> dict[str, Any]:
    with get_conn() as conn:
        row = conn.execute("SELECT titulo FROM atas_referencia WHERE id = ?", (ref_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Ata de referência não encontrada.")
        conn.execute("DELETE FROM atas_referencia WHERE id = ?", (ref_id,))
    log_audit("excluir_ata_ref", f"Ata de referência removida: {row['titulo']}")
    return {"ok": True}


# =========================
# BUSCA INTELIGENTE (RAG) & AUDITORIA
# =========================


@app.post("/api/busca")
def buscar_acervo(payload: SearchRequest) -> dict[str, Any]:
    with get_conn() as conn:
        reuniao_rows = conn.execute("SELECT * FROM reunioes ORDER BY criado_em DESC").fetchall()
        seg_rows = conn.execute("SELECT * FROM segmentos ORDER BY reuniao_id, inicio ASC").fetchall()
        ref_rows = conn.execute("SELECT * FROM atas_referencia ORDER BY criado_em DESC").fetchall()

    reunioes = [row_to_dict(r) for r in reuniao_rows if r]
    segs_by_r: dict[int, list[dict[str, Any]]] = {}
    for s in seg_rows:
        sd = dict(s)
        segs_by_r.setdefault(sd["reuniao_id"], []).append(sd)
    atas_ref = [dict(r) for r in ref_rows]

    fontes = search_archive(
        query=payload.query,
        perfil=payload.perfil,
        reunioes=reunioes,  # type: ignore[arg-type]
        segmentos_by_reuniao=segs_by_r,
        atas_referencia=atas_ref,
        top_k=6,
    )

    resposta_ia = None
    if payload.usar_ia and fontes:
        try:
            resposta_ia = llm_service.answer_rag(payload.query, fontes, model=payload.llm_model)
        except OllamaUnavailableError as exc:
            resposta_ia = {
                "encontrado": True,
                "resposta": f"Busca léxica concluída ({len(fontes)} trecho(s)). IA local indisponível: {exc}",
                "meta": {"model": None, "elapsed_s": 0.0, "tokens_por_segundo": 0.0},
            }
    elif not fontes:
        resposta_ia = {
            "encontrado": False,
            "resposta": "Não encontrei essa informação nos documentos e gravações disponíveis para o seu nível de acesso.",
            "meta": {"model": None, "elapsed_s": 0.0, "tokens_por_segundo": 0.0},
        }

    log_audit(
        "buscar_acervo",
        f"Consulta: '{payload.query}' | Perfil: {payload.perfil} | Fontes: {len(fontes)}",
        perfil=payload.perfil,
    )
    return {
        "query": payload.query,
        "perfil": payload.perfil,
        "fontes": fontes,
        "resposta_ia": resposta_ia,
    }


@app.get("/api/auditoria")
def list_auditoria(limit: int = Query(default=100, ge=1, le=500)) -> list[dict[str, Any]]:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM auditoria ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [dict(r) for r in rows]


# =========================
# FRONTEND ESTÁTICO
# =========================

FRONTEND_DIR = APP_DIR / "frontend"
if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")


@app.get("/")
def serve_index() -> FileResponse:
    return FileResponse(str(FRONTEND_DIR / "index.html"))
