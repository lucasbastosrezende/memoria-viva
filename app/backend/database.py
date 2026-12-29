"""
Camada de persistência SQLite do Memória Viva.
Armazena reuniões, segmentos de transcrição, atas de referência (modelos anteriores) e auditoria.
"""
from __future__ import annotations

import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from typing import Any, Iterator

from .config import DB_PATH


def now_iso() -> str:
    return datetime.now().isoformat(timespec="seconds")


@contextmanager
def get_conn() -> Iterator[sqlite3.Connection]:
    conn = sqlite3.connect(str(DB_PATH), timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    with get_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS reunioes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                setor TEXT NOT NULL DEFAULT 'DGEO / SEMEC',
                data_reuniao TEXT NOT NULL,
                local TEXT DEFAULT 'Sala de Reuniões',
                participantes TEXT DEFAULT '',
                pauta TEXT DEFAULT '',
                numero_ata TEXT DEFAULT '',
                nivel_acesso TEXT NOT NULL DEFAULT 'restrito',
                status TEXT NOT NULL DEFAULT 'rascunho',
                audio_path TEXT,
                audio_original_name TEXT,
                audio_sha256 TEXT,
                duracao_segundos REAL DEFAULT 0,
                whisper_model TEXT,
                llm_model TEXT,
                resumo_json TEXT,
                ata_texto TEXT DEFAULT '',
                revisada_por TEXT,
                revisada_em TEXT,
                criado_em TEXT NOT NULL,
                atualizado_em TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS segmentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                reuniao_id INTEGER NOT NULL,
                ordem INTEGER NOT NULL DEFAULT 0,
                inicio REAL NOT NULL DEFAULT 0,
                fim REAL NOT NULL DEFAULT 0,
                locutor TEXT NOT NULL DEFAULT 'Participante',
                texto TEXT NOT NULL,
                confianca REAL,
                editado INTEGER NOT NULL DEFAULT 0,
                FOREIGN KEY (reuniao_id) REFERENCES reunioes(id) ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_segmentos_reuniao ON segmentos(reuniao_id, inicio);

            -- Tanto a edição individual quanto a troca em lote de locutor alteram a fonte.
            CREATE TRIGGER IF NOT EXISTS revisar_apos_edicao
            AFTER UPDATE OF texto, locutor ON segmentos
            WHEN OLD.texto IS NOT NEW.texto OR OLD.locutor IS NOT NEW.locutor
            BEGIN
                UPDATE reunioes SET resumo_json = NULL, revisada_por = NULL,
                    revisada_em = NULL, status = 'transcrita', atualizado_em = datetime('now','localtime')
                WHERE id = NEW.reuniao_id;
            END;

            CREATE TABLE IF NOT EXISTS atas_referencia (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                setor TEXT NOT NULL DEFAULT 'DGEO / SEMEC',
                data_reuniao TEXT DEFAULT '',
                numero_ata TEXT DEFAULT '',
                nivel_acesso TEXT NOT NULL DEFAULT 'restrito',
                conteudo TEXT NOT NULL,
                arquivo_original TEXT,
                hash_sha256 TEXT,
                eh_exemplo INTEGER NOT NULL DEFAULT 0,
                criado_em TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS auditoria (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                acao TEXT NOT NULL,
                detalhes TEXT NOT NULL,
                usuario TEXT NOT NULL DEFAULT 'Servidor Local',
                perfil TEXT NOT NULL DEFAULT 'restrito',
                reuniao_id INTEGER,
                criado_em TEXT NOT NULL
            );
            """
        )
        _seed_example_reference_atas(conn)


def _seed_example_reference_atas(conn: sqlite3.Connection) -> None:
    """Insere 2 atas de exemplo institucionais caso a base esteja vazia, para facilitar testes imediatos."""
    count = conn.execute("SELECT COUNT(*) FROM atas_referencia").fetchone()[0]
    if count > 0:
        return

    exemplos = [
        (
            "Ata de Reunião Técnica nº 001/2025 — Alinhamento Base Cartográfica (Exemplo)",
            "DGEO / SEMEC",
            "2025-03-14",
            "001/2025",
            "restrito",
            """PREFEITURA DO MUNICÍPIO DE PORTO VELHO
SECRETARIA MUNICIPAL DE ECONOMIA — SEMEC
DEPARTAMENTO DE GEOPROCESSAMENTO — DGEO

ATA DE REUNIÃO TÉCNICA Nº 001/2025

1. IDENTIFICAÇÃO
Data: 14 de março de 2025
Horário: 09h00 às 10h30
Local: Sala de Reuniões do DGEO / SEMEC
Participantes: Diretor do DGEO; Coordenação de Cartografia; Analista de Geoprocessamento; Equipe Técnica de Cadastro.

2. PAUTA
a) Revisão da atualização da base cartográfica da Zona Leste;
b) Definição do cronograma de validação das camadas de lotes;
c) Encaminhamentos junto à SMTI para integração de dados.

3. REGISTRO DAS DELIBERAÇÕES
Aos quatorze dias do mês de março de dois mil e vinte e cinco, às nove horas, reuniram-se na Sala de Reuniões do Departamento de Geoprocessamento os servidores acima nominados.
Iniciados os trabalhos, a Coordenação de Cartografia apresentou o levantamento atualizado dos setores censitários e das quadras da Zona Leste, destacando inconsistências pontuais em loteamentos recentes. Após discussão técnica, ficou deliberado que a camada de lotes será atualizada em ciclos trimestrais, utilizando o sistema de referência SIRGAS 2000 (UTM 20S).
Ficou ainda acordado o envio de ofício à SMTI solicitando espaço em servidor interno para backup das ortofotos e documentos técnicos.

4. ENCAMINHAMENTOS
- [Coordenação de Cartografia] Consolidar camada de lotes da Zona Leste — Prazo: 30/03/2025;
- [Direção do DGEO] Encaminhar ofício à SMTI sobre armazenamento em rede — Prazo: 20/03/2025.

5. ENCERRAMENTO
Nada mais havendo a tratar, foi encerrada a reunião às dez horas e trinta minutos, lavrando-se a presente ata que, após lida e aprovada, segue assinada pelos participantes.

Porto Velho/RO, 14 de março de 2025.

_________________________________________          _________________________________________
Direção do Departamento (DGEO)                      Relator(a) da Reunião""",
            "exemplo_ata_001_2025.txt",
            "exemplo-seed-001",
            1,
            now_iso(),
        ),
        (
            "Ata de Reunião Ordinária nº 002/2025 — Planejamento de Digitalização e Acervo (Exemplo)",
            "DGEO / SEMEC",
            "2025-05-08",
            "002/2025",
            "publico",
            """PREFEITURA DO MUNICÍPIO DE PORTO VELHO
SECRETARIA MUNICIPAL DE ECONOMIA — SEMEC
DEPARTAMENTO DE GEOPROCESSAMENTO — DGEO

ATA DE REUNIÃO ORDINÁRIA Nº 002/2025

1. IDENTIFICAÇÃO
Data: 08 de maio de 2025
Horário: 14h00 às 15h15
Local: Sala Técnica do DGEO
Participantes: Chefia de Divisão; Equipe de Arquivo Setorial; Estagiários de TI e Geoprocessamento.

2. PAUTA
a) Levantamento quantitativo das caixas-arquivo e mídias em DVD;
b) Padrão de nomenclatura e integridade de arquivos digitais;
c) Definição do fluxo de revisão de atas das reuniões internas.

3. REGISTRO DAS DELIBERAÇÕES
A reunião teve início às quatorze horas com a apresentação do inventário preliminar do acervo físico do setor. Constatou-se a prioridade de migração das gravações armazenadas em mídias ópticas (DVD) para armazenamento em rede, com geração de código de integridade SHA-256 para cada arquivo copiado.
Deliberou-se também que todas as reuniões futuras passarão a ser gravadas diretamente em meio digital, com transcrição assistida e geração de minuta de ata sujeita à revisão humana obrigatória antes da assinatura final e inclusão no SEI.

4. ENCAMINHAMENTOS
- [Equipe de Arquivo] Finalizar contagem das caixas por ano e assunto — Prazo: 22/05/2025;
- [Equipe Técnica] Testar ferramenta local de transcrição e geração de atas em estação com GPU — Prazo: 29/05/2025.

5. ENCERRAMENTO
Não havendo mais assuntos em pauta, a reunião foi encerrada às quinze horas e quinze minutos. Eu, relator(a), lavrei a presente ata, que vai assinada após conferência.

Porto Velho/RO, 08 de maio de 2025.

_________________________________________          _________________________________________
Chefia do Setor                                     Relator(a) da Reunião""",
            "exemplo_ata_002_2025.txt",
            "exemplo-seed-002",
            1,
            now_iso(),
        ),
    ]

    conn.executemany(
        """
        INSERT INTO atas_referencia
        (titulo, setor, data_reuniao, numero_ata, nivel_acesso, conteudo, arquivo_original, hash_sha256, eh_exemplo, criado_em)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        exemplos,
    )


def log_audit(
    acao: str,
    detalhes: str,
    usuario: str = "Servidor Local",
    perfil: str = "restrito",
    reuniao_id: int | None = None,
) -> None:
    with get_conn() as conn:
        conn.execute(
            """
            INSERT INTO auditoria (acao, detalhes, usuario, perfil, reuniao_id, criado_em)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (acao, detalhes, usuario, perfil, reuniao_id, now_iso()),
        )


def row_to_dict(row: sqlite3.Row | None) -> dict[str, Any] | None:
    if row is None:
        return None
    d = dict(row)
    if "resumo_json" in d and d["resumo_json"]:
        try:
            d["resumo"] = json.loads(d["resumo_json"])
        except Exception:
            d["resumo"] = None
    elif "resumo_json" in d:
        d["resumo"] = None
    return d
