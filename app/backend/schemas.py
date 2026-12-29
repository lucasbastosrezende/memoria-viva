"""Schemas Pydantic da API do Memória Viva."""
from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

NivelAcesso = Literal["publico", "restrito", "sigiloso"]


class ReuniaoCreate(BaseModel):
    titulo: str = Field(..., min_length=2, max_length=240)
    setor: str = Field(default="DGEO / SEMEC", max_length=140)
    data_reuniao: str = Field(default="")
    local: str = Field(default="Sala de Reuniões", max_length=160)
    participantes: str = Field(default="")
    pauta: str = Field(default="")
    numero_ata: str = Field(default="")
    nivel_acesso: NivelAcesso = Field(default="restrito")


class ReuniaoUpdate(BaseModel):
    titulo: str | None = None
    setor: str | None = None
    data_reuniao: str | None = None
    local: str | None = None
    participantes: str | None = None
    pauta: str | None = None
    numero_ata: str | None = None
    nivel_acesso: NivelAcesso | None = None
    ata_texto: str | None = None
    model_config = {"extra": "forbid"}


class SegmentoUpdate(BaseModel):
    locutor: str | None = None
    texto: str | None = None


class TranscribeRequest(BaseModel):
    whisper_model: str = Field(default="auto")
    language: str = Field(default="pt")
    unload_after: bool = Field(default=False)


class GenerateSummaryRequest(BaseModel):
    llm_model: str | None = None


class GenerateAtaRequest(BaseModel):
    llm_model: str | None = None
    referencia_ids: list[int] | None = Field(default=None, max_length=3)
    instrucoes_extras: str = Field(default="")


class ApproveAtaRequest(BaseModel):
    revisada_por: str = Field(..., min_length=2, max_length=120)
    ata_texto: str | None = None


class AtaReferenciaCreate(BaseModel):
    titulo: str = Field(..., min_length=2, max_length=240)
    setor: str = Field(default="DGEO / SEMEC", max_length=140)
    data_reuniao: str = Field(default="")
    numero_ata: str = Field(default="")
    nivel_acesso: NivelAcesso = Field(default="restrito")
    conteudo: str = Field(..., min_length=20)


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=2, max_length=500)
    perfil: NivelAcesso = Field(default="restrito")
    usar_ia: bool = Field(default=True)
    llm_model: str | None = None


class SpeakerRenameRequest(BaseModel):
    nome_antigo: str
    nome_novo: str


class PullModelRequest(BaseModel):
    model: str = Field(..., min_length=2, max_length=120)


class GenericResponse(BaseModel):
    ok: bool = True
    message: str = ""
    data: Any = None
