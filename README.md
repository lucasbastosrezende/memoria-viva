# Memória Viva

Aplicação local para Windows que grava reuniões no navegador, transcreve com faster-whisper e usa modelos locais do Ollama para produzir um resumo e uma minuta baseada em atas anteriores.

**[Instalação, ensaio e plano de comparação](app/README.md)**

O piloto é para uma estação individual. Não há login nem autorização por usuário. Use dados fictícios na avaliação. A instalação e o primeiro carregamento dos modelos precisam de internet.

## Primeiro teste em uma GPU NVIDIA de 24 GB

1. Instale Python 3.11 ou 3.12, FFmpeg e Ollama. Dentro de `app`, execute `instalar.bat` e, para CUDA 12, `ativar_gpu.bat`.
2. Abra o Ollama e rode `ollama pull qwen2.5:14b`. Esse é o primeiro candidato para comparação. Memória e velocidade dependem da máquina e do contexto.
3. Rode `testar_fluxo.bat` com a voz brasileira do Windows. Confira a transcrição, o dispositivo usado, o resumo e a minuta.
4. Abra `iniciar.bat`. Importe atas de referência, grave ou envie áudio e revise a transcrição. Aprove a minuta para exportar Word ou Markdown.

## Estrutura

- `app/backend` contém a API FastAPI, SQLite e os serviços de áudio, documentos, IA e busca textual.
- `app/frontend` contém o gravador, o editor e a consulta ao acervo.
- `app/scripts` contém diagnóstico, testes e comparativo de modelos.
- `app/data` é gerada localmente e fica fora do Git.
- As apresentações e o protótipo HTML na raiz são materiais conceituais. Consulte o roteiro do piloto para verificar os recursos disponíveis.

Licença [MIT](LICENSE).
