"""
Recuperação de contexto (RAG leve e offline) para:
1. Selecionar atas anteriores de referência mais relevantes para a nova ata.
2. Buscar trechos em reuniões e atas respeitando o nível de acesso (público/restrito/sigiloso).
"""
from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter
from typing import Any

from .audio import format_timestamp

STOPWORDS_PT = {
    "a", "o", "as", "os", "de", "da", "do", "das", "dos", "e", "em", "no", "na",
    "nos", "nas", "para", "por", "com", "sem", "um", "uma", "uns", "umas", "que",
    "se", "ao", "aos", "a", "à", "às", "foi", "ser", "sao", "são", "como", "mais",
    "mas", "ou", "ja", "já", "sobre", "entre", "ate", "até", "pelo", "pela",
    "pelos", "pelas", "este", "esta", "isso", "isto", "esse", "essa", "qual",
    "quais", "quando", "onde", "quem", "muito", "muita", "tambem", "também",
    "reuniao", "reunião", "ata", "dia", "mes", "mês", "ano",
}

ACCESS_RANK = {"publico": 0, "restrito": 1, "sigiloso": 2}


def can_access(item_level: str, user_level: str) -> bool:
    return ACCESS_RANK.get(item_level, 1) <= ACCESS_RANK.get(user_level, 0)


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return text.lower()


def tokenize(text: str) -> list[str]:
    norm = normalize_text(text)
    tokens = re.findall(r"[a-z0-9]{2,}", norm)
    return [t for t in tokens if t not in STOPWORDS_PT]


def similarity_score(query_tokens: list[str], doc_tokens: list[str], idf: dict[str, float]) -> float:
    if not query_tokens or not doc_tokens:
        return 0.0
    doc_counts = Counter(doc_tokens)
    doc_len = max(len(doc_tokens), 1)
    score = 0.0
    matched = 0
    for qt in set(query_tokens):
        tf = doc_counts.get(qt, 0)
        if tf > 0:
            matched += 1
            score += (1.0 + math.log(1.0 + tf)) * idf.get(qt, 1.0)
    # Bônus por cobertura de termos da busca
    coverage = matched / max(len(set(query_tokens)), 1)
    return score * (0.6 + 0.4 * coverage) / math.log(10.0 + doc_len)


def select_reference_atas(
    query_text: str,
    atas_referencia: list[dict[str, Any]],
    approved_reunioes: list[dict[str, Any]],
    selected_ids: list[int] | None = None,
    max_refs: int = 3,
) -> list[dict[str, Any]]:
    """
    Seleciona atas anteriores (cadastradas ou já aprovadas no sistema) para servir
    de modelo estrutural e contexto na criação da nova ata.
    """
    if selected_ids:
        id_set = set(selected_ids)
        chosen = [a for a in atas_referencia if a["id"] in id_set]
        if chosen:
            return chosen[:max_refs]

    candidates: list[dict[str, Any]] = []
    for a in atas_referencia:
        candidates.append(
            {
                "id": a["id"],
                "origem": "ata_referencia",
                "titulo": a["titulo"],
                "setor": a.get("setor", ""),
                "data_reuniao": a.get("data_reuniao", ""),
                "conteudo": a.get("conteudo", ""),
            }
        )
    for r in approved_reunioes:
        if (r.get("ata_texto") or "").strip():
            candidates.append(
                {
                    "id": r["id"],
                    "origem": "reuniao_anterior",
                    "titulo": f"Ata anterior: {r['titulo']}",
                    "setor": r.get("setor", ""),
                    "data_reuniao": r.get("data_reuniao", ""),
                    "conteudo": r["ata_texto"],
                }
            )

    if not candidates:
        return []

    q_tokens = tokenize(query_text)
    if not q_tokens:
        return candidates[:max_refs]

    doc_tokens_list = [tokenize(c["titulo"] + " " + c["conteudo"][:3000]) for c in candidates]
    n_docs = len(candidates)
    df: Counter[str] = Counter()
    for dtoks in doc_tokens_list:
        for t in set(dtoks):
            df[t] += 1
    idf = {t: math.log((n_docs + 1) / (c + 1)) + 1.0 for t, c in df.items()}

    scored = []
    for cand, dtoks in zip(candidates, doc_tokens_list):
        sc = similarity_score(q_tokens, dtoks, idf)
        scored.append((sc, cand))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [c for _, c in scored[:max_refs]]


def search_archive(
    query: str,
    perfil: str,
    reunioes: list[dict[str, Any]],
    segmentos_by_reuniao: dict[int, list[dict[str, Any]]],
    atas_referencia: list[dict[str, Any]],
    top_k: int = 8,
) -> list[dict[str, Any]]:
    """
    Busca trechos relevantes em transcrições, atas geradas e atas de referência,
    filtrando rigorosamente pelo nível de acesso do perfil antes de qualquer uso pela IA.
    """
    q_tokens = tokenize(query)
    q_norm = normalize_text(query)
    if not q_tokens and not q_norm.strip():
        return []

    chunks: list[dict[str, Any]] = []

    for r in reunioes:
        if not can_access(r.get("nivel_acesso", "restrito"), perfil):
            continue

        # Trechos da ata da reunião
        ata_txt = (r.get("ata_texto") or "").strip()
        if ata_txt:
            paragraphs = [p.strip() for p in re.split(r"\n{2,}", ata_txt) if len(p.strip()) > 20]
            for idx, para in enumerate(paragraphs):
                chunks.append(
                    {
                        "tipo": "ata",
                        "reuniao_id": r["id"],
                        "titulo": r["titulo"],
                        "data_reuniao": r.get("data_reuniao", ""),
                        "nivel_acesso": r.get("nivel_acesso", "restrito"),
                        "referencia": f"Ata da reunião · trecho {idx + 1}",
                        "inicio": None,
                        "texto": para[:1200],
                    }
                )

        # Blocos de transcrição (janelas de 3 segmentos para manter contexto)
        segs = segmentos_by_reuniao.get(r["id"], [])
        for i in range(0, len(segs), 2):
            window = segs[i : i + 3]
            if not window:
                continue
            combined = " ".join(f"[{format_timestamp(s['inicio'])} {s['locutor']}]: {s['texto']}" for s in window)
            chunks.append(
                {
                    "tipo": "gravacao",
                    "reuniao_id": r["id"],
                    "titulo": r["titulo"],
                    "data_reuniao": r.get("data_reuniao", ""),
                    "nivel_acesso": r.get("nivel_acesso", "restrito"),
                    "referencia": f"Gravação em {format_timestamp(window[0]['inicio'])}",
                    "inicio": window[0]["inicio"],
                    "texto": combined[:1200],
                }
            )

    for a in atas_referencia:
        if not can_access(a.get("nivel_acesso", "restrito"), perfil):
            continue
        paragraphs = [p.strip() for p in re.split(r"\n{2,}", a.get("conteudo", "")) if len(p.strip()) > 20]
        for idx, para in enumerate(paragraphs):
            chunks.append(
                {
                    "tipo": "ata_referencia",
                    "reuniao_id": None,
                    "ata_ref_id": a["id"],
                    "titulo": a["titulo"],
                    "data_reuniao": a.get("data_reuniao", ""),
                    "nivel_acesso": a.get("nivel_acesso", "restrito"),
                    "referencia": f"Ata de referência · trecho {idx + 1}",
                    "inicio": None,
                    "texto": para[:1200],
                }
            )

    if not chunks:
        return []

    doc_tokens_list = [tokenize(c["titulo"] + " " + c["texto"]) for c in chunks]
    n_docs = len(chunks)
    df: Counter[str] = Counter()
    for dtoks in doc_tokens_list:
        for t in set(dtoks):
            df[t] += 1
    idf = {t: math.log((n_docs + 1) / (c + 1)) + 1.0 for t, c in df.items()}

    scored = []
    for chunk, dtoks in zip(chunks, doc_tokens_list):
        sc = similarity_score(q_tokens, dtoks, idf)
        # Bônus para correspondência exata de frase
        if q_norm.strip() and q_norm.strip() in normalize_text(chunk["titulo"] + " " + chunk["texto"]):
            sc += 3.0
        if sc > 0.05:
            item = dict(chunk)
            item["score"] = round(sc, 3)
            scored.append(item)

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]
