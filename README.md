# Memória Viva

**Plataforma open source e 100% local (on-premise) para gravação de reuniões, transcrição inteligente, resumo automático, redação de atas baseada em atas anteriores e busca no acervo com citação de fontes.**

> Nenhum áudio, transcrição ou documento sai da sua rede local. Projetado para rodar em máquinas com GPU NVIDIA (de 4 GB até 24 GB de VRAM) ou em CPU, respeitando níveis de acesso (`Público`, `Restrito` e `Sigiloso`), integridade via SHA-256 e revisão humana obrigatória.

---

## Principais Funcionalidades (`app/`)

- **Gravação Ao Vivo + Upload de Gravações:** grave reuniões pelo microfone ou áudio da aba/reunião online direto no navegador, com visualizador de onda, cronômetro, transcrição ao vivo em blocos (a cada 20s) e cálculo automático de **hash SHA-256**. Também aceita upload de arquivos existentes (MP3, WAV, M4A, MP4, WebM, OGG, MKV, etc.).
- **Transcrição Local (`faster-whisper`):** transcrição em português brasileiro com timestamps clicáveis sincronizados ao player de áudio, filtro VAD anti-alucinação em silêncio e edição inline de locutores e falas.
- **Resumo Estruturado (LLM Local via Ollama):** resumo executivo, principais tópicos com timestamps `[MM:SS]`, decisões tomadas, encaminhamentos (ação, responsável e prazo) e pendências.
- **Criação de Ata Baseada nas Atas Anteriores:** importe atas anteriores do setor (`.docx`, `.pdf`, `.txt`, `.md`). A IA aprende o cabeçalho, o tom formal, as seções e o fecho institucional para redigir a nova minuta, sinalizando `[A CONFIRMAR]` quando faltar algum dado.
- **Revisão Humana & Exportação Oficial:** editor integrado com registro de aprovação humana e exportação em **Word (`.docx`)** e **Markdown (`.md`)**.
- **Busca Inteligente (RAG) & Auditoria:** pesquisa sobre transcrições e atas respeitando rigorosamente o nível de acesso do perfil, com trilha de auditoria persistida em SQLite.
- **Diagnóstico de Hardware & Benchmark de Modelos:** scripts prontos para detectar GPU/VRAM/CPU e comparar modelos locais (`qwen2.5:14b`, `qwen2.5:32b`, `gemma2:27b`, `qwen2.5:7b`, etc.).

---

## Como rodar localmente (Windows)

### Pré-requisitos
1. **Python 3.11 ou 3.12** (marcar *Add Python to PATH*)
2. **FFmpeg** no PATH (`winget install Gyan.FFmpeg`)
3. **Ollama** ([ollama.com](https://ollama.com/download/windows)) para resumo, geração de atas e busca com IA

### Instalação e execução rápida
```powershell
git clone https://github.com/lucasbastosrezende/memoria-viva.git
cd memoria-viva\app
```

1. Execute **`instalar.bat`** — cria o ambiente virtual `.venv`, instala as dependências e executa o diagnóstico da GPU/VRAM/CPU.
2. *(Opcional — GPU até 24 GB VRAM)* Execute **`baixar_modelos_24gb.bat`** para baixar os modelos recomendados (`qwen2.5:14b`, `qwen2.5:32b`, `gemma2:27b` e `qwen2.5:7b`).
3. *(Opcional)* Execute **`rodar_benchmark.bat`** para comparar automaticamente velocidade e fidelidade dos modelos na sua máquina.
4. Execute **`iniciar.bat`** — o navegador abrirá em `http://127.0.0.1:8000`.

Veja mais detalhes técnicos em [`app/README.md`](app/README.md).

---

## Modelos recomendados para GPU de até 24 GB de VRAM

| Função | Modelo | VRAM aprox. | Recomendação |
|---|---|---|---|
| Transcrição (STT) | `faster-whisper` `large-v3-turbo` | ~1,8 GB | Melhor combinação de precisão e velocidade em PT-BR |
| LLM (Padrão Ouro) | `qwen2.5:14b` | ~9,5 GB | Melhor equilíbrio; roda junto com o Whisper na mesma GPU |
| LLM (Máxima Qualidade) | `qwen2.5:32b` | ~19,8 GB | Melhor redação formal; use com *"Liberar VRAM após transcrever"* |
| LLM (Alternativa) | `gemma2:27b` | ~17,5 GB | Excelente fluidez em português institucional |
| LLM (Leve / 4–8 GB) | `qwen2.5:7b` / `qwen2.5:3b` | 2,2–4,9 GB | Notebooks modestos ou testes rápidos |

---

## Estrutura do Repositório

```text
memoria-viva/
├── app/                                  # Aplicação funcional (FastAPI + faster-whisper + Ollama + UI)
│   ├── backend/                          # API REST, SQLite, serviços de áudio, transcrição, LLM e RAG
│   ├── frontend/                         # Interface web (gravação ao vivo, player, editor de ata, busca)
│   ├── scripts/                          # Diagnóstico de hardware, benchmark de modelos e testes E2E
│   ├── instalar.bat                      # Instalador 1-clique Windows
│   ├── baixar_modelos_24gb.bat           # Download dos modelos recomendados para 24 GB VRAM
│   ├── rodar_benchmark.bat               # Comparativo automático de LLMs locais
│   └── iniciar.bat                       # Inicia o servidor local e abre o navegador
├── Apresentacao_Memoria_Viva.html        # Apresentação interativa do projeto
├── Prototipo_Memoria_Viva.html           # Protótipo navegável com dados fictícios
├── Roteiro_Apresentacao_Memoria_Viva.md  # Roteiro da apresentação
├── Pesquisa_e_Fontes.md                  # Referências técnicas, jurídicas e normativas
├── Banca_Perguntas_e_Respostas.md        # Perguntas e respostas técnicas
└── LICENSE                               # Licença MIT
```

---

## Licença

Distribuído sob a licença **MIT**. Consulte [LICENSE](LICENSE) para mais informações.
