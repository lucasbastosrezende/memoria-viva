# Memória Viva • roteiro do piloto

Use um computador individual e dados fictícios no primeiro ensaio. A interface e a API ficam em 127.0.0.1. Qualquer pessoa com acesso à sessão local consegue abrir o acervo. Os níveis filtram a busca e as fontes usadas pela IA. Não há contas, autorização por usuário, assinatura digital nem integração com o SEI.

## Preparação no Windows

1. Extraia o ZIP em uma pasta com permissão de escrita. Entre em **app**. Não transfira pastas de dados ou ambientes virtuais entre computadores.
2. Instale Python 3.11 ou 3.12 de 64 bits no PATH, FFmpeg com ffprobe e [Ollama para Windows](https://ollama.com/download/windows). Para FFmpeg, use `winget install Gyan.FFmpeg`. Abra um terminal novo.
3. Execute **instalar.bat**. Verifique GPU, RAM e VRAM livres. Detecção de CUDA sozinha não confirma aceleração. Se a máquina tiver NVIDIA com driver compatível com CUDA 12, **ativar_gpu.bat** instala as bibliotecas opcionais na pasta .venv. A transcrição pode usar CPU se a inferência em CUDA falhar.
4. Abra o Ollama. Para uma GPU de 24 GB comece com `ollama pull qwen2.5:14b`. Na primeira execução, o Whisper também baixa os pesos. Reserve internet, espaço em disco e tempo antes da reunião. Use apenas modelos locais.
5. Execute **testar_fluxo.bat**. Ele usa base temporária, testa regras com IA simulada, depois gera fala com a voz brasileira do Windows, transcreve com Tiny e com o modelo automático e chama o Ollama real com o 14B. O resultado deve indicar **cuda** se a aceleração funcionou. Confira se a equipe ficou de entregar o relatório na próxima sexta-feira. Se aparecer **cpu**, o processamento ocorreu no processador. Se faltar a voz brasileira, instale-a nas configurações de fala do Windows ou faça o ensaio manual.
6. Execute **iniciar.bat** e mantenha a janela aberta. O endereço padrão é http://127.0.0.1:8000. Use Chrome ou Edge com permissão para o microfone.

Para outra capacidade, escolha um modelo que caiba na máquina. Exemplo de ensaio mais leve no PowerShell, dentro de app.

```powershell
ollama pull qwen2.5:7b
.\.venv\Scripts\python.exe scripts\testar_voz.py --whisper base --llm qwen2.5:7b
```

## Ensaio manual de aceitação

1. **Referências.** Importe duas atas fictícias em DOCX, TXT, Markdown ou PDF com texto. Inclua uma decisão antiga fácil de identificar. Crie uma reunião do mesmo nível ou mais restrita. Verifique se as atas aparecem na seleção. PDFs escaneados precisam de OCR externo.
2. **Gravação.** Fale por dois minutos. Diga um número no começo, pause, fale algo que deve ficar de fora e retome. Deixe uma decisão nova para os últimos segundos. Escreva na aba de ata e clique em Salvar Rascunho. Encerre e espere a confirmação. Reabra a reunião e confira áudio, pausa, texto e hash. Para reunião online, selecione uma aba com áudio compartilhado e use fones. Teste essa opção separadamente.
3. **Transcrição.** Use Transcrever Áudio Completo antes de corrigir as falas. Confira o início, os horários e a decisão final. A prévia pode atrasar ou perder trechos. O sistema não identifica pessoas automaticamente. Corrija nomes e números antes do resumo. A retranscrição substitui edições anteriores.
4. **Resumo e minuta.** Gere o resumo e selecione até três atas. Sem seleção, a ferramenta procura referências compatíveis, inclusive reuniões aprovadas. Verifique a estrutura, os responsáveis, o prazo e a ausência da decisão antiga. O modelo recebe até 3.500 caracteres de cada referência. Transcrições longas são condensadas por partes e exigem conferência com o áudio.
5. **Revisão.** Antes de aprovar, a exportação deve estar bloqueada. Informe o revisor, aprove e abra Word e Markdown. Edite a ata e salve. A exportação deve exigir nova aprovação. O nome do revisor é autodeclarado.
6. **Persistência.** Reinicie o servidor, reabra a reunião e confira o áudio, as falas, a minuta e a auditoria. Para uma nova gravação, crie outra reunião.

## Como comparar sem baixar tudo

Comece com 7B e 14B. Execute o comando abaixo com os dois modelos já instalados. Adicione 32B ou Gemma 27B individualmente se houver memória e espaço. O script baixar_modelos_24gb.bat baixa os quatro e é opcional. Descarregue o Whisper antes de testar os maiores.

```powershell
.\rodar_benchmark.bat --models qwen2.5:7b qwen2.5:14b
```

Abra **data/benchmark_relatorio.md**. O script compara resumo e ata a partir da mesma transcrição fictícia. Não mede o microfone ou o Whisper. A nota é uma contagem de termos. Descarte versões que inventem fatos, omitam a decisão final ou troquem responsáveis. Entre as restantes, prefira a que exigir menos correções em três reuniões de teste. Use o tempo total como desempate e anote a memória ocupada com `ollama ps`.

## Limites antes de usar dados institucionais

O áudio integral fica no navegador até encerrar. Fechar a aba ou perder energia antes de salvar pode perder a gravação. Um rascunho digitado só persiste ao salvar. O banco SQLite, os originais importados, as gravações e as exportações ficam em **app/data**. Remover registros não garante apagar cópias ou exportações. Para backup, pare o servidor e copie a pasta inteira. Os caminhos de áudio são absolutos. Restaure no mesmo local.

Antes do uso compartilhado, implemente autenticação e autorização em todos os recursos, armazenamento incremental do áudio, histórico de versões e política de retenção. Valide a restauração e o desempenho em uma reunião longa na máquina de destino.
