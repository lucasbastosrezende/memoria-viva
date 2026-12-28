"""Leitura de atas anteriores (.docx, .pdf, .txt, .md) e exportação de atas para .docx."""
from __future__ import annotations

import io
from pathlib import Path
from typing import Any


def extract_text_from_upload(filename: str, content: bytes) -> str:
    """Extrai texto limpo de arquivos .txt, .md, .docx ou .pdf."""
    ext = Path(filename).suffix.lower()

    if ext in {".txt", ".md", ".csv"}:
        for enc in ("utf-8", "utf-8-sig", "latin-1", "cp1252"):
            try:
                return content.decode(enc).strip()
            except UnicodeDecodeError:
                continue
        return content.decode("utf-8", errors="replace").strip()

    if ext == ".docx":
        from docx import Document

        doc = Document(io.BytesIO(content))
        parts: list[str] = []
        for p in doc.paragraphs:
            t = p.text.strip()
            if t:
                parts.append(t)
        for table in doc.tables:
            for row in table.rows:
                cells = [c.text.strip() for c in row.cells if c.text.strip()]
                if cells:
                    parts.append(" | ".join(cells))
        return "\n".join(parts).strip()

    if ext == ".pdf":
        from pypdf import PdfReader

        reader = PdfReader(io.BytesIO(content))
        pages: list[str] = []
        for page in reader.pages:
            txt = (page.extract_text() or "").strip()
            if txt:
                pages.append(txt)
        return "\n\n".join(pages).strip()

    raise ValueError(f"Formato não suportado: {ext}. Use .docx, .pdf, .txt ou .md.")


def export_ata_to_docx(reuniao: dict[str, Any], output_path: Path) -> Path:
    """Gera um arquivo .docx institucional pronto para revisão/assinatura ou inclusão no SEI."""
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Cm, Pt, RGBColor

    doc = Document()

    # Margens padrão A4 institucional
    for section in doc.sections:
        section.top_margin = Cm(2.5)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.0)

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    # Cabeçalho institucional
    header_p = doc.add_paragraph()
    header_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = header_p.add_run("PREFEITURA DO MUNICÍPIO DE PORTO VELHO\n")
    r1.bold = True
    r1.font.size = Pt(12)
    r1.font.color.rgb = RGBColor(0x1F, 0x44, 0x94)
    r2 = header_p.add_run(f"{reuniao.get('setor') or 'DGEO / SEMEC'}\n")
    r2.bold = True
    r2.font.size = Pt(10.5)
    r3 = header_p.add_run("MEMÓRIA VIVA — REGISTRO DE ATA E GRAVAÇÃO DE REUNIÃO")
    r3.font.size = Pt(9)
    r3.font.color.rgb = RGBColor(0x56, 0x63, 0x7D)

    # Status de revisão
    status_p = doc.add_paragraph()
    status_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if reuniao.get("revisada_por"):
        sr = status_p.add_run(
            f"DOCUMENTO REVISADO POR {reuniao['revisada_por'].upper()} EM {reuniao.get('revisada_em', '')}"
        )
        sr.bold = True
        sr.font.size = Pt(9)
        sr.font.color.rgb = RGBColor(0x2F, 0x7D, 0x32)
    else:
        sr = status_p.add_run(
            "MINUTA AUTOMÁTICA — GERADA POR IA LOCAL — SUJEITA À REVISÃO HUMANA OBRIGATÓRIA"
        )
        sr.bold = True
        sr.font.size = Pt(9)
        sr.font.color.rgb = RGBColor(0xA3, 0x26, 0x3A)

    doc.add_paragraph()

    ata_texto = (reuniao.get("ata_texto") or "").strip()
    if not ata_texto:
        ata_texto = "Ata ainda não redigida."

    for line in ata_texto.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("### "):
            h = doc.add_heading(stripped[4:], level=3)
            h.runs[0].font.color.rgb = RGBColor(0x1F, 0x44, 0x94)
        elif stripped.startswith("## "):
            h = doc.add_heading(stripped[3:], level=2)
            h.runs[0].font.color.rgb = RGBColor(0x1F, 0x44, 0x94)
        elif stripped.startswith("# "):
            h = doc.add_heading(stripped[2:], level=1)
            h.runs[0].font.color.rgb = RGBColor(0x1F, 0x44, 0x94)
        elif stripped.startswith("- ") or stripped.startswith("* "):
            doc.add_paragraph(stripped[2:], style="List Bullet")
        else:
            p = doc.add_paragraph(stripped.replace("**", ""))
            p.paragraph_format.space_after = Pt(4)

    # Rodapé de rastreabilidade
    doc.add_paragraph()
    meta_p = doc.add_paragraph()
    meta_p.paragraph_format.space_before = Pt(12)
    mr = meta_p.add_run(
        f"Rastreabilidade Memória Viva | Reunião ID #{reuniao.get('id')} | "
        f"Nível de acesso: {str(reuniao.get('nivel_acesso', 'restrito')).upper()} | "
        f"Modelo STT: {reuniao.get('whisper_model') or '-'} | "
        f"Modelo LLM: {reuniao.get('llm_model') or '-'}\n"
        f"Hash SHA-256 do áudio: {reuniao.get('audio_sha256') or 'sem áudio anexado'}"
    )
    mr.font.size = Pt(8)
    mr.font.color.rgb = RGBColor(0x56, 0x63, 0x7D)

    doc.save(str(output_path))
    return output_path
