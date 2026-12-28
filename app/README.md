# Memória Viva — Módulo de Atas e Gravações de Reuniões

Sistema 100% local (sem envio de dados para a nuvem) para gravar reuniões ao vivo ou importar gravações existentes, transcrever com timestamps clicáveis, gerar resumos estruturados e redigir atas formais seguindo o padrão das atas anteriores do setor.

## Requisitos da máquina de destino (GPU até 24 GB VRAM + CPU mediano-alto)

1. **Python 3.11 ou 3.12** (marcar "Add Python to PATH" no instalador)
2. **FFmpeg** no PATH (`winget install Gyan.FFmpeg` no PowerShell)
3. **Ollama** para rodar os modelos de linguagem localmente ([ollama.com](https://ollama.com/download/windows))
4. Drivers NVIDIA atualizados (para aceleração CUDA na GPU de 24 GB)

## Como testar amanhã no computador do trabalho (passo a passo)

1. Copie a pasta `app/` inteira para o computador.
2. Dê duplo clique em **`instalar.bat`** — ele cria o ambiente `.venv`, instala as bibliotecas Python e mostra o diagnóstico da GPU/VRAM/CPU.
3. Instale/abra o **Ollama** e dê duplo clique em **`baixar_modelos_24gb.bat`** para baixar os modelos recomendados para 24 GB de VRAM:
   - `qwen2.5:14b` (~9,5 GB VRAM) — **melhor equilíbrio** para rodar junto com o Whisper `large-v3-turbo` (~1,8 GB VRAM) sem estourar memória.
   - `qwen2.5:32b` (~19,8 GB VRAM) — **máxima qualidade de redação formal** em português (marque *"Liberar VRAM após transcrever"* na tela ao usar este modelo).
   - `gemma2:27b` (~17,5 GB VRAM) — excelente fluidez em português institucional.
   - `qwen2.5:7b` (~4,9 GB VRAM) — ultra-rápido para comparação.
4. **(Opcional) Rode o benchmark automático** para comparar qualidade e velocidade de cada modelo na máquina real:
   ```powershell
   cd app
   .\.venv\Scripts\python.exe scripts\benchmark_modelos.py
   ```
   O relatório comparativo completo é salvo em `app\data\benchmark_relatorio.md`.
5. Dê duplo clique em **`iniciar.bat`** — o navegador abrirá em `http://127.0.0.1:8000`.

## Fluxo de uso

1. **Atas Anteriores (Modelos):** importe 1 ou mais atas reais do setor (`.docx`, `.pdf`, `.txt` ou `.md`). O sistema já vem com 2 atas de exemplo para teste imediato.
2. **Reuniões & Gravação:** clique em **+ Nova Reunião**, grave direto pelo microfone (ou áudio de reunião online) com opção de transcrição ao vivo a cada 20s, ou envie um áudio/vídeo existente.
3. **Transcrição:** clique em **Transcrever Áudio Completo** (Whisper `large-v3-turbo` na GPU de 24 GB transcreve 1 hora de reunião em ~1–2 minutos). Clique em qualquer timestamp para ouvir o ponto exato e edite nomes de locutores.
4. **Resumo (IA Local):** gera resumo executivo, tópicos com timestamps, decisões, encaminhamentos e pendências.
5. **Ata Oficial:** escolha quais atas anteriores usar como modelo (ou deixe no modo automático), clique em **Gerar Ata com Base nas Atas Anteriores**, faça a **revisão humana**, aprove e exporte em **Word (.docx)** pronto para o SEI.
6. **Busca no Acervo & Auditoria:** pesquise em todas as gravações e atas respeitando os níveis de acesso (`Público`, `Restrito`, `Sigiloso`), com trilha de auditoria persistida.
