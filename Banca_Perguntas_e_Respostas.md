# Perguntas da banca: Memória Viva

**Prêmio Inova Estágio PVH 2026** · caderno de respostas para a Feira de Apresentações

São 66 perguntas que a Comissão pode fazer, de pessoas com olhares diferentes: alguém da SMTI, uma arquivista, o controle interno e o jurídico, a gestão e o orçamento, um colega do DGEO, um avaliador de inovação e o avaliador da Feira. Cada resposta foi conferida com o projeto entregue e com fontes primárias (lista em `Pesquisa_e_Fontes.md`).

Cada pergunta traz quatro partes: **Responda**, para falar em até 30 segundos; **Se pedirem detalhe**, para a segunda rodada; **Não diga**, a armadilha; e **Base**, de onde vem cada dado. Onde aparece “estimativa minha” ou “proposta minha”, deixe claro que não está escrito no projeto.

## Como responder

1. **Pause e parafraseie:** "Se entendi, a pergunta é se…". Ganha tempo e confirma o foco.
2. **Responda em três tempos:** uma frase com a resposta, um dado do projeto e o valor para a Prefeitura. Depois, pare.
3. **Não sabe? Diga.** "Isso é medido no piloto" ou "não medi ainda" é resposta melhor que um número inventado. Anote a pergunta e ofereça retorno pela pessoa supervisora.
4. **Pergunta incômoda, resposta honesta:** "A IA responde em segundos?" → "No protótipo, sim, porque as respostas foram escritas antes. No servidor sem placa de vídeo leva mais, e o tempo real é uma das medidas do piloto."
5. **Silêncio na mesa?** Puxe você: "Uma pergunta que sempre me fazem é: e se a IA inventar?" (veja a P05).
6. **Para improvisar:** o fato, por que importa, o próximo passo do piloto.

## As 12 para saber de olhos fechados

1. **Isso que eu vi é inteligência artificial de verdade? Está respondendo agora?** Ainda não é. O protótipo mostra a experiência com dados fictícios e respostas escritas antes, para algumas perguntas de exemplo. O motor de verdade, com OCR, transcrição e o modelo de linguagem ligados ao acervo real, é montado nas Etapas 3 e 4, depois do piloto. O que ele prova é o desenho da solução. *(P01)*
2. **O projeto diz seis meses e até R$ 3,4 mil. Você falou outro número (doze meses, 9 a 15 mil). Qual vale?** Vale o projeto entregue, e peço desculpas pelo deslize: seis meses, em cinco etapas. Em equipamentos, zero se a Prefeitura já tiver scanner e leitor de DVD; se faltar, de R$ 2,2 mil a R$ 3,4 mil, comprados só depois que o piloto bater as metas. Sem placa de vídeo e sem discos. *(P07)*
3. **Você já testou com o acervo real do DGEO?** Ainda não. Isso é o piloto da Etapa 1, de custo zero: uma caixa de documentos e os dez DVDs mais antigos. Ele só é aprovado se o texto ficar legível em 95% das páginas, se a integridade dos DVDs for confirmada e se a busca acertar, com fonte, 90% das perguntas de referência do setor. *(P03)*
4. **Quanto tempo leva hoje uma busca no setor? Você mediu?** Não medi com cronômetro, e por isso não cito número. A primeira entrega da Etapa 1 é justamente a linha de base: buscas de teste cronometradas antes e depois da plataforma. As 32 horas por mês do slide são um cenário ilustrativo, de dez buscas de uma hora por semana, e a nota de rodapé diz isso. *(P04)*
5. **Esses números na tela, −80%, 32 h e 100%, são resultados?** Não, são metas e um cenário. O −80% e o 100% são metas do Quadro 4 do projeto, medidas a partir da linha de base da Etapa 1. As 32 horas por mês são um cenário ilustrativo, de dez buscas de uma hora por semana, e a nota de rodapé do slide diz isso. *(P48)*
6. **Na apresentação você diz “rodando nos nossos próprios servidores”. Esse servidor existe e a SMTI já autorizou?** Ainda não autorizou: o pedido formal à SMTI é a primeira entrega da Etapa 1, e os seis meses contam a partir dele. O projeto usa o servidor interno justamente para não comprar máquina, e o piloto mede o consumo real antes de qualquer ampliação. Sem essa autorização, o projeto não começa. *(P09)*
7. **Se a IA errar e alguém decidir com base nisso, quem responde?** Quem decide continua sendo o servidor. A IA não decide: ela aponta onde está a informação, com a página ou o minuto, para a pessoa conferir. Se não acha, diz que não encontrou. E a meta é 90% de acerto com fonte, não 100%, porque nenhuma IA acerta sempre. É a fonte que protege. *(P05)*
8. **Os DVDs ficam numa sala com ar-condicionado. O risco é real mesmo?** É real, mas o tamanho eu só vou saber no piloto. O instituto canadense de conservação recomenda guardar até 23 graus e nunca passar de 32. Os 35,8 graus são do ar externo, mas até a normal do inverno aqui, 33,2, passa de 32. Se o ar desliga à noite e no fim de semana, a sala acompanha. *(P06)*
9. **Sem placa de vídeo, o servidor aguenta? Quanto tempo leva para transcrever as reuniões?** Aguenta, só que mais devagar. Por isso a transcrição roda em lote, à noite e no fim de semana. Com o faster-whisper, uma versão otimizada do Whisper, o modelo pequeno transcreveu 13 minutos de áudio em 1min42s num processador de mesa. Os modelos maiores são mais lentos. O tempo real no nosso servidor é medido no piloto. *(P11)*
10. **Qual é o custo real? Hora de servidor também custa.** Em dinheiro, zero em licenças e de zero a R$ 3,4 mil em equipamentos. O custo real é tempo de gente: o DGEO digitaliza e revisa, a SMTI cuida da infraestrutura, e eu desenvolvo. Não há contratação de pessoal. O piloto mede esse tempo antes de qualquer decisão de seguir. *(P26)*
11. **O que é novo aqui? OCR, transcrição e chatbot já existem.** As peças existem, e isso é bom: são maduras e abertas. O novo é juntar tudo num processo interno simples para o acervo que ficou de fora, papel e reuniões em DVD, respondendo com a página ou o minuto exato, dentro da rede da Prefeitura e com os níveis de acesso do SEI. Não digo que é inédito. *(P36)*
12. **Me explica o projeto em 30 segundos.** O Memória Viva faz o acervo antigo do setor, papel e reuniões gravadas em DVD, responder a perguntas com a fonte exata: a página do documento ou o minuto da gravação. Tudo dentro da rede da Prefeitura, com programas abertos. Começa com um piloto de custo zero e leva seis meses. Posso mostrar? *(P44)*

## O protótipo e a demonstração

### P01 · Isso que eu vi é inteligência artificial de verdade? Está respondendo agora?

*Quem pergunta:* Avaliador de inovação · *Critério:* III Demonstração prática; VI Coerência · *Prioridade:* alta

**Responda:** Ainda não é. O protótipo mostra a experiência com dados fictícios e respostas escritas antes, para algumas perguntas de exemplo. O motor de verdade, com OCR, transcrição e o modelo de linguagem ligados ao acervo real, é montado nas Etapas 3 e 4, depois do piloto. O que ele prova é o desenho da solução.

**Se pedirem detalhe:** Ele reconhece variações dessas perguntas e, fora delas, diz que não encontrou. Mostra o que o projeto promete: fonte com página ou minuto, aviso de não encontrado, níveis de acesso, resumos marcados como automáticos, auditoria e conferência SHA-256. Aqui a resposta sai na hora; no servidor sem placa de vídeo leva mais, e o piloto mede quanto.

**Não diga:** Não diga que a IA já funciona, que “aprendeu” com o acervo, que usa dados reais ou que “responde em segundos”.

**Base:** Projeto 2.3.4: “ainda com dados fictícios; a ligação com o acervo real ocorre nas Etapas 3 e 4”. Protótipo, janela “Sobre”: “As respostas foram escritas antes, para um pequeno conjunto de perguntas de exemplo”.

### P02 · Posso fazer uma pergunta minha no protótipo?

*Quem pergunta:* Avaliador da Feira · *Critério:* V Interatividade; III Demonstração prática · *Prioridade:* alta

**Responda:** Pode, e eu prefiro que você use. Só aviso antes: as respostas foram escritas para algumas perguntas de exemplo, e ele reconhece variações delas. Se a sua estiver fora, ele vai dizer que não encontrou. Isso também é demonstração: a plataforma não inventa quando não acha. Quer começar pela base cartográfica?

**Se pedirem detalhe:** As perguntas prontas tratam da base da Zona Leste, de quem participou da reunião, do sistema de referência dos levantamentos, das ortofotos de 2017, da camada de escolas, do Plano Diretor de Geoprocessamento, da camada de lotes e de um laudo sigiloso. Também dá para buscar por palavra: “DVD 112” ou “14/03/2019”.

**Não diga:** Não deixe o avaliador digitar sem o aviso, e não justifique o “não encontrei” com “falta treinar a IA”.

**Base:** Protótipo: listas SUGESTOES e INTENTS (8 perguntas pré-escritas), janela “Sobre”.

### P03 · Você já testou com o acervo real do DGEO?

*Quem pergunta:* Controle interno / Colega do DGEO · *Critério:* III Demonstração prática; IV Comunicação e domínio · *Prioridade:* alta

**Responda:** Ainda não. Isso é o piloto da Etapa 1, de custo zero: uma caixa de documentos e os dez DVDs mais antigos. Ele só é aprovado se o texto ficar legível em 95% das páginas, se a integridade dos DVDs for confirmada e se a busca acertar, com fonte, 90% das perguntas de referência do setor.

**Se pedirem detalhe:** Começo pelos DVDs mais antigos porque são os de maior risco. O piloto também mede o que hoje é estimativa: tempo de transcrição no servidor, consumo de disco e ritmo de digitalização. O projeto diz com todas as letras que o piloto “trará as primeiras medições com o acervo real”.

**Não diga:** Não insinue testes que não fez. Se testou alguma ferramenta (Whisper, Tesseract) em material de teste, diga exatamente o quê, com que material e com que resultado. Se não testou, não sugira que testou.

**Base:** Projeto 2.5 (critérios do piloto) e 3.1.

### P51 · A tela do passo 7 é o sistema funcionando? Esse diretor e essa ata existem?

*Quem pergunta:* Avaliador da Feira / Colega do DGEO · *Critério:* II Qualidade visual; VI Coerência · *Prioridade:* media

**Responda:** Não. É uma animação que reproduz a tela do protótipo, a mesma da Figura 2 do projeto, com dados fictícios: documentos, cargos e datas inventados, e o rodapé do slide avisa. O protótipo navegável está aqui no notebook, e você pode usar. Nenhum dado real do setor aparece em nenhum dos dois.

**Se pedirem detalhe:** No slide, a resposta aparece no tempo da minha fala. No protótipo, você escolhe a pergunta, troca o perfil, abre a fonte e vê a auditoria. Nos dois, as respostas foram escritas antes.

**Não diga:** Não chame a animação do deck de “o sistema”: é “a tela do protótipo”, como diz a fala.

**Base:** Deck, passo 7 (aviso “Protótipo navegável do Memória Viva · dados fictícios, apenas para demonstração”); projeto, Figura 2.

### P35 · Esse Plano Diretor de Geoprocessamento e essa ata de 2019 do protótipo são os nossos?

*Quem pergunta:* Colega do DGEO / usuário final · *Critério:* VI Coerência · *Prioridade:* media

**Responda:** Não. Tudo no protótipo é fictício: documentos, gravações, cargos, datas e números. Usei temas do nosso setor para a demonstração ser realista, mas nenhum desses documentos é real, e a tela avisa isso no rodapé e na janela “Sobre”. A ligação com o acervo de verdade só vem nas Etapas 3 e 4.

**Se pedirem detalhe:** Escolhi a base cartográfica porque atualizar e manter a base cartográfica municipal é competência do DGEO no Regimento da SEMEC, art. 53, III. A pergunta é realista; a resposta, 14 de março de 2019, é inventada para a demonstração.

**Não diga:** Não deixe ninguém sair achando que 14/03/2019 é uma data real ou que o “Plano Diretor” do protótipo é o oficial.

**Base:** Protótipo, rodapé e “Sobre” (“Documentos, gravações, cargos, números e datas são fictícios”); projeto, Figura 2; Regimento da SEMEC (Decreto 22.332/2026), art. 53, III e IX.

### P34 · Por que ele não responde o valor do IPTU?

*Quem pergunta:* Avaliador da Feira · *Critério:* V Interatividade; III Demonstração prática · *Prioridade:* media

**Responda:** Porque isso não está no acervo do DGEO, e a plataforma só responde com o que está no acervo. A pergunta está ali de propósito, para mostrar o aviso de “não encontrei” em vez de uma resposta inventada. Numa IA do serviço público, saber dizer “não sei” é tão importante quanto acertar.

**Se pedirem detalhe:** Na plataforma, a ideia é que isso não dependa da boa vontade do modelo: se nenhum trecho do acervo for relevante o bastante, a IA nem é chamada e a tela mostra “não encontrado”. É regra do programa, e o teste com perguntas de referência sem resposta no acervo vai conferir isso.

**Não diga:** Não diga que o modelo “sabe que não sabe”. Deixe claro que a regra de corte é como você pretende fazer.

**Base:** Protótipo, sugestão “Qual o valor do IPTU da minha casa?”; projeto 2.3.4 e Quadro 3 (aviso de “não encontrado”).

### P52 · Me mostra como funciona o nível de acesso.

*Quem pergunta:* SMTI / Avaliador da Feira · *Critério:* III Demonstração prática; V Interatividade · *Prioridade:* media

**Responda:** Claro. Esta pergunta, da base da Zona Leste, usa uma ata e uma gravação restritas. No perfil restrito, aparece a resposta com as fontes. Agora troco para o perfil público e repito: ele diz que não encontrou no acervo que esse perfil pode consultar. As duas consultas aparecem aqui, na aba Auditoria.

**Se pedirem detalhe:** Ele nem revela que existe documento restrito sobre o assunto. Há também um laudo sigiloso, fictício, que só aparece para o perfil credenciado. Na demonstração a troca de perfil é livre, para mostrar; na plataforma, o perfil vem do usuário. A auditoria cobre cada digitalização, consulta e alteração.

**Não diga:** Não diga que o protótipo está ligado ao SEI ou ao login real.

**Base:** Protótipo: perfis Público, Restrito e Sigiloso, aba Auditoria, item “Laudo Técnico nº 09/2022” (sigiloso), função de busca (o aviso de “não encontrei” não revela itens de outro nível); projeto 2.4 b) e c).

### P53 · E o DVD que não abre? E por que guardar a imagem ISO se já vai ter o MP4?

*Quem pergunta:* SMTI / Arquivista · *Critério:* III Demonstração prática; IV Comunicação e domínio · *Prioridade:* media

**Responda:** O que não abre fica registrado como perda, sem fingir. No protótipo, o DVD 031, fictício, mostra isso: falhou em duas leitoras, a recuperação leu 38% dos setores, sem vídeo reproduzível, e a perda foi registrada, com o disco original guardado. Por isso a meta é 100% dos DVDs legíveis, e não de todos.

**Se pedirem detalhe:** Disco com erro passa pelo GNU ddrescue, que salva primeiro o que dá para ler e pode completar a imagem com outra leitora. A ISO é a cópia exata do disco, a matriz de preservação; o MP4 é a cópia de acesso, para assistir no navegador. Se o MP4 precisar ser refeito, ele sai de novo da ISO.

**Não diga:** Não prometa recuperar todo disco nem diga “nenhuma gravação perdida”.

**Base:** Projeto 2.3.2, Quadro 3 (“registro das perdas no inventário”) e Quadro 4 (“DVDs legíveis inventariados”); protótipo, item DVD 031.

### P33 · E se eu não souber perguntar direito? Preciso usar as palavras exatas?

*Quem pergunta:* Colega do DGEO / usuário final · *Critério:* V Interatividade · *Prioridade:* baixa

**Responda:** Não precisa de palavra exata. A busca funciona de dois jeitos: por palavras, para nomes, números de processo e datas, e por significado, para quando você pergunta com outras palavras. Dá também para procurar só “DVD 112” ou uma data. E a resposta sempre vem com a fonte, para você conferir.

**Se pedirem detalhe:** A capacitação da Etapa 5 é prática, com as perguntas reais do setor, e o Quadro 3 prevê apoio nas primeiras semanas. No protótipo, só as perguntas de exemplo e suas variações têm resposta escrita; numa pergunta nova, ele diz que não encontrou.

**Não diga:** Não diga que o protótipo entende qualquer pergunta.

**Base:** Projeto 2.3.4 e Quadro 3 (“Interface simples; capacitação prática; apoio nas primeiras semanas”); protótipo, janela “Sobre”.

## Números, prazo e custo

### P07 · O projeto diz seis meses e até R$ 3,4 mil. Você falou outro número (doze meses, 9 a 15 mil). Qual vale?

*Quem pergunta:* Gestor da SEMAD / Controle interno · *Critério:* VI Coerência · *Prioridade:* alta

**Responda:** Vale o projeto entregue, e peço desculpas pelo deslize: seis meses, em cinco etapas. Em equipamentos, zero se a Prefeitura já tiver scanner e leitor de DVD; se faltar, de R$ 2,2 mil a R$ 3,4 mil, comprados só depois que o piloto bater as metas. Sem placa de vídeo e sem discos.

**Se pedirem detalhe:** Num rascunho anterior eu previa doze meses e uma placa de vídeo. Na versão final enxuguei: o projeto usa o servidor interno da Prefeitura, com autorização da SMTI, e a transcrição roda no processador, em lotes fora do expediente. Por isso o custo e o prazo caíram.

**Não diga:** Não repita números de versões antigas: “doze meses”, “entre 9 e 15 mil reais”, “M1–M12”, “placa de vídeo de 16 GB”, “2 HDs de 4 TB”, “cada servidor só vê o que já pode ver no SEI”, “nenhuma gravação perdida”, “em segundos”.

**Base:** Projeto: Síntese, 2.5, 2.6 e Tabela 1; versões de 24 e 25/11, com 12 meses; roteiro antigo, passo 8 e “Se a banca perguntar”.

### P48 · Esses números na tela, −80%, 32 h e 100%, são resultados?

*Quem pergunta:* Avaliador da Feira · *Critério:* II Qualidade visual; VI Coerência · *Prioridade:* alta

**Responda:** Não, são metas e um cenário. O −80% e o 100% são metas do Quadro 4 do projeto, medidas a partir da linha de base da Etapa 1. As 32 horas por mês são um cenário ilustrativo, de dez buscas de uma hora por semana, e a nota de rodapé do slide diz isso.

**Se pedirem detalhe:** O 100% é dos DVDs legíveis: disco que já não abre pode estar perdido, e a perda fica registrada no inventário. No protótipo há um exemplo fictício, o DVD 031. O “meta mínima” do slide quer dizer: pelo menos 80%.

**Não diga:** Não diga “nenhuma gravação perdida” nem “100% das gravações preservadas” (versões antigas).

**Base:** Deck, passo 9 (nota ¹ e “100% dos DVDs legíveis”); projeto, Quadros 3 e 4.

### P04 · Quanto tempo leva hoje uma busca no setor? Você mediu?

*Quem pergunta:* Gestor da SEMAD / orçamento · *Critério:* IV Comunicação e domínio; VI Coerência · *Prioridade:* alta

**Responda:** Não medi com cronômetro, e por isso não cito número. A primeira entrega da Etapa 1 é justamente a linha de base: buscas de teste cronometradas antes e depois da plataforma. As 32 horas por mês do slide são um cenário ilustrativo, de dez buscas de uma hora por semana, e a nota de rodapé diz isso.

**Se pedirem detalhe:** Com dez buscas de uma hora por semana, são cerca de 40 horas por mês; reduzir 80% devolve cerca de 32. Se o tempo real for menor, a meta continua sendo percentual. Se você tiver um caso real do setor, de algo que demorou a aparecer, conte aqui: vale mais que qualquer conta.

**Não diga:** Não diga “leva horas” como fato medido nem trate as 32 h como economia comprovada.

**Base:** Projeto 3.2 e Quadro 4 (“Buscas de teste cronometradas antes e depois da plataforma”); deck, passo 9, nota ¹.

### P13 · Por que 80%? E por que 90% e 95%? De onde saíram esses números?

*Quem pergunta:* Gestor da SEMAD / Avaliador de inovação · *Critério:* IV Comunicação e domínio · *Prioridade:* alta

**Responda:** São metas, não promessas. 80% traduz “de horas para minutos”: uma busca de uma hora que passe a uns doze minutos, já com a conferência da fonte. 90% porque nenhuma IA acerta sempre, e a fonte cobre o erro. 95% de páginas legíveis porque o OCR vai bem em impresso; manuscrito é tratado à parte.

**Se pedirem detalhe:** Tudo é medido do mesmo jeito antes e depois. Para os 90%, a ideia é usar de 50 a 100 perguntas reais do DGEO, com gabarito feito pelos servidores, incluindo algumas sem resposta no acervo, para testar o “não encontrado”. Com 50 perguntas, a margem fica em uns 8 pontos; com 100, em uns 6.

**Não diga:** Não diga que os percentuais vieram de um estudo ou de outro órgão.

**Base:** Projeto 2.5 (critérios do piloto) e Quadro 4. O desenho do teste e as margens são proposta desta revisão, não texto do projeto.

### P26 · Qual é o custo real? Hora de servidor também custa.

*Quem pergunta:* Gestor da SEMAD / orçamento · *Critério:* IV Comunicação e domínio · *Prioridade:* alta

**Responda:** Em dinheiro, zero em licenças e de zero a R$ 3,4 mil em equipamentos. O custo real é tempo de gente: o DGEO digitaliza e revisa, a SMTI cuida da infraestrutura, e eu desenvolvo. Não há contratação de pessoal. O piloto mede esse tempo antes de qualquer decisão de seguir.

**Se pedirem detalhe:** Estimativa minha, que o piloto vai corrigir: preparar, digitalizar e conferir leva de 20 a 30 segundos por página. Para 50 mil páginas, umas 280 a 420 horas de trabalho, o que caberia nos meses 2 a 4 com duas pessoas em meio período. O scanner sozinho passaria tudo em umas 24 horas de máquina.

**Não diga:** Não diga “não custa nada” nem “o sistema faz tudo sozinho”.

**Base:** Projeto 2.5 (papéis) e 2.6 (“não há contratação de pessoal”). As horas são estimativa própria (cálculo desta revisão), sem fonte no projeto.

### P25 · Como seria a compra do scanner? E se a cotação vier acima de R$ 3,4 mil?

*Quem pergunta:* Gestor da SEMAD / Controle interno · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** Só depois que o piloto bater as metas, e só se faltar equipamento. É uma compra pequena, estimada entre R$ 2,2 mil e R$ 3,4 mil, feita pelo processo normal da SEMEC, com cotação; a Tabela 1 diz “valor a confirmar em cotação”. Antes, vale perguntar se outro setor tem scanner parado para ceder.

**Se pedirem detalhe:** Como referência, hoje um scanner de 40 páginas por minuto, frente e verso, sai por cerca de R$ 2,3 mil no varejo, e leitores de DVD USB costumam custar menos de R$ 200 cada. Se a cotação vier acima, a decisão é da SEMEC; o projeto continua viável com equipamento cedido.

**Não diga:** Não diga “no máximo R$ 3,4 mil” como teto garantido nem cite modalidade de licitação ou valor de dispensa sem conferir.

**Base:** Projeto 2.6 e Tabela 1; KaBuM, Brother ADS-3100 a R$ 2.333,15 (consultado em 04/12/2026).

### P28 · E se o piloto não bater as metas?

*Quem pergunta:* Gestor da SEMAD / orçamento · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** Aí a compra não acontece e o projeto não segue do jeito previsto: esse é o papel do piloto, testar barato antes de gastar. E algo fica: os dez DVDs mais antigos copiados e conferidos e uma caixa digitalizada. Com os números do piloto, a gente ajusta o que falhou ou decide parar.

**Se pedirem detalhe:** As metas são independentes: texto legível em 95% das páginas, integridade dos DVDs confirmada e 90% de acerto com fonte. Se só a busca falhar, por exemplo, a preservação dos DVDs continua valendo sozinha, e ela é a parte mais urgente.

**Não diga:** Não diga “não tem como dar errado”.

**Base:** Projeto 2.5 e 2.6 (“só são adquiridos após a aprovação do piloto”).

### P29 · Seis meses não é otimista para tudo isso?

*Quem pergunta:* Gestor da SEMAD / orçamento · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** É apertado, e por isso as Etapas 2 a 4 correm em paralelo e tudo começa pelos DVDs, o maior risco. O prazo depende de três coisas que o primeiro mês mede: a autorização da SMTI, o tempo real de transcrição no servidor e o tamanho do acervo no inventário. Se o acervo for maior, prioriza-se o escopo.

**Se pedirem detalhe:** Mês 1: inventário, linha de base, servidor autorizado e piloto. Meses 2 a 4: digitalização e migração. Meses 3 a 5: transcrição e indexação. Meses 4 e 5: busca em uso e teste com os servidores. Mês 6: capacitação, produção, indicadores e guia de replicação.

**Não diga:** Não garanta “em seis meses está implantado” sem as condições.

**Base:** Projeto 2.5 e Quadro 2.

### P27 · Quem vai digitalizar 50 mil páginas? O DGEO tem gente para isso?

*Quem pergunta:* Colega do DGEO / Gestor · *Critério:* IV Comunicação e domínio · *Prioridade:* alta

**Responda:** Pelo projeto, a digitalização e a revisão ficam com o DGEO, e os 50 mil são número de dimensionamento, não o inventário real. O escopo verdadeiro sai do inventário da Etapa 1, e a meta de 100% vale para esse escopo. O piloto com uma caixa mostra o ritmo real e quantas pessoas são necessárias.

**Se pedirem detalhe:** Se o ritmo não couber, há três saídas, a decidir com a SEMEC: priorizar o que é mais consultado, estender o prazo da digitalização ou terceirizar só essa parte. Os DVDs vêm primeiro, porque são o maior risco; o papel, mais estável, pode seguir num ritmo menor.

**Não diga:** Não prometa “todo o acervo em seis meses” antes do inventário nem diga que você vai digitalizar tudo sozinho.

**Base:** Projeto 2.5, 2.6 e Quadro 4 (“páginas no escopo definido na Etapa 1”).

### P30 · Quantos DVDs e caixas existem de verdade? De que anos?

*Quem pergunta:* Colega do DGEO / usuário final · *Critério:* IV Comunicação e domínio · *Prioridade:* alta

**Responda:** O número exato sai do inventário, que é a primeira entrega da Etapa 1. Os 50 mil páginas e 300 DVDs do projeto servem para dimensionar o armazenamento, cerca de 2 TB por cópia, e não são contagem real. Hoje eu sei que [diga só o que você realmente sabe: quantidade aproximada, anos, onde ficam].

**Se pedirem detalhe:** A conta: 300 DVDs de camada única dão cerca de 1,4 TB em imagens ISO, mais umas centenas de GB em MP4 de acesso e algumas dezenas de GB em PDF/A. Se forem de camada dupla, pode chegar a uns 3 TB por cópia. Com as três cópias de segurança, cerca de 6 TB.

**Não diga:** Não invente números nem apresente 50 mil páginas e 300 DVDs como inventário.

**Base:** Projeto 2.6 (“Um acervo de 50 mil páginas e 300 DVDs ocuparia cerca de 2 TB”); conta desta revisão.

### P65 · De onde saem os 2 TB? E as cópias de segurança, quem fornece o espaço?

*Quem pergunta:* SMTI · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** Cerca de 2 TB por cópia, se os DVDs forem de camada única, quase tudo imagem de disco. Com a regra 3-2-1, três cópias, em dois tipos de mídia, uma fora do prédio, são uns 6 TB, organizados com a SMTI. O projeto não compra discos, por isso o pedido de uso é a primeira entrega.

**Se pedirem detalhe:** A conta: 300 DVDs de 4,7 GB dão 1,4 TB em ISO; o MP4 de acesso, uns 0,4 TB; 50 mil páginas em PDF/A, de 5 a 50 GB. Se a SMTI não tiver espaço para as três cópias, isso vira custo fora da Tabela 1 e precisa ser decidido com ela. Discos e cópias são cifrados.

**Não diga:** Não diga que os 2 TB já incluem as cópias de segurança.

**Base:** Projeto 2.4 d) e f) e 2.6; conta desta revisão.

### P60 · No cronograma há “piloto” na Etapa 1 e “Busca com IA e piloto” na Etapa 4. Qual é o piloto?

*Quem pergunta:* Gestor da SEMAD / orçamento · *Critério:* VI Coerência · *Prioridade:* baixa

**Responda:** São duas coisas. O piloto de custo zero da Etapa 1 testa a técnica, com uma caixa e dez DVDs, e decide se o projeto segue e se há compra. Na Etapa 4, “piloto” é o teste de uso: os servidores do DGEO usando a busca no dia a dia, antes da capacitação e da expansão.

**Se pedirem detalhe:** Na Etapa 4, a entrega é “busca e resumos em uso; teste com servidores do DGEO”. É nessa fase que se medem adoção e satisfação: a pesquisa de satisfação é feita ao final da Etapa 4.

**Não diga:** Não confunda os dois nem diga que o piloto “dura quatro meses”.

**Base:** Projeto 2.5, Quadro 2 e Quadro 4 (satisfação ao final da Etapa 4).

### P47 · Se a gente aprovar amanhã, qual é o primeiro passo na prática?

*Quem pergunta:* Gestor da SEMAD / Avaliador da Feira · *Critério:* I Clareza e organização · *Prioridade:* media

**Responda:** Validar a arquitetura com a SMTI e fazer o pedido formal de uso do servidor. Em paralelo, o inventário do acervo e a linha de base, cronometrando buscas reais de hoje. Depois, o piloto com uma caixa de papel e os dez DVDs mais antigos. Tudo no primeiro mês, sem comprar nada.

**Se pedirem detalhe:** Está nas conclusões do projeto: “validar a arquitetura com a SMTI e iniciar a Etapa 1”. Quem faz o quê: eu, o desenvolvimento; o DGEO, a digitalização e a revisão; a SMTI, a infraestrutura e a segurança.

**Não diga:** Não comece pela compra de equipamento.

**Base:** Projeto 2.5 e 4 (Conclusões).

## O risco do DVD e as fontes

### P06 · Os DVDs ficam numa sala com ar-condicionado. O risco é real mesmo?

*Quem pergunta:* SMTI / Arquivista · *Critério:* VIII Relevância e impacto · *Prioridade:* alta

**Responda:** É real, mas o tamanho eu só vou saber no piloto. O instituto canadense de conservação recomenda guardar até 23 graus e nunca passar de 32. Os 35,8 graus são do ar externo, mas até a normal do inverno aqui, 33,2, passa de 32. Se o ar desliga à noite e no fim de semana, a sala acompanha.

**Se pedirem detalhe:** E não é só calor. A nota do CCI explica que o leitor corrige erros até certo ponto, então o disco parece bom enquanto se desgasta, e manda testar amostras a cada 5 a 10 anos. Mesmo bem guardado, um DVD-R comum dura em média de 10 a 20 anos. Por isso o piloto começa pelos dez mais antigos.

**Não diga:** Não diga que a sala chega a 35,8 °C nem que os discos “vão falhar” com certeza. Não afirme como é a climatização sem saber.

**Base:** CCI Notes 19/1 (Iraci): faixa de −10 °C a 23 °C, nunca acima de 32 °C; Tabela 2. INMET, notícia de 04/10/2024 (35,8 °C; normal de 33,2 °C). Projeto 2.1.

### P50 · Esse termômetro de 35,8 °C é a temperatura da sala dos DVDs?

*Quem pergunta:* Avaliador da Feira · *Critério:* II Qualidade visual · *Prioridade:* media

**Responda:** Não, é o ar externo: a média das máximas do inverno de 2024 em Porto Velho, segundo o INMET. A linha de 32 graus é o teto que o instituto canadense de conservação diz para nunca passar. A temperatura da sala eu não medi; ela depende de a climatização ficar ligada dia e noite.

**Se pedirem detalhe:** O recomendado para guarda longa é até 23 graus, com umidade de 20% a 50%. Mesmo a normal do inverno, 33,2 graus, passa dos 32. Se a sala for climatizada 24 horas, o risco cai, mas a nota do CCI ainda manda testar amostras de discos a cada 5 a 10 anos.

**Não diga:** Não diga que a sala dos DVDs chega a 35,8 °C.

**Base:** INMET, 04/10/2024; CCI Notes 19/1; deck, passo 4 (termômetro “média das máximas · inverno de 2024 · Porto Velho”).

### P58 · No projeto você escreve que DVD dura de 5 a 20 anos; na tela, 2 a 10. Qual é?

*Quem pergunta:* Arquivista / SMTI · *Critério:* VI Coerência · *Prioridade:* media

**Responda:** Os dois vêm do instituto canadense. Os 2 a 10 anos são o pior caso, quando guarda e manuseio são ignorados. Em boas condições, depende do tipo: DVD-R comum, de prata, de 10 a 20 anos; regraváveis e de camada dupla, de 5 a 10. O “5 a 20” do projeto foi um resumo meu dessas faixas.

**Se pedirem detalhe:** A mesma tabela do CCI dá de 20 a 50 anos para o DVD+R e de 50 a 100 para o DVD-R com camada de ouro, menos comuns. Por isso o inventário anota o tipo de cada disco: ajuda a priorizar a cópia.

**Não diga:** Não defenda o “5 a 20” como frase do CCI.

**Base:** CCI Notes 19/1, resumo e Tabela 2; projeto 2.1; deck, passo 4.

### P61 · Você cita “Iraci, 2020” e a “regra 3-2-1”. A nota é de 2020? Ela fala em 3-2-1?

*Quem pergunta:* Arquivista · *Critério:* VI Coerência · *Prioridade:* baixa

**Responda:** A nota é de Joe Iraci: publicada em 2010 e revisada em 2019; a página atual é de 2020, por isso citei 2020. Ela não usa o nome “3-2-1”, mas recomenda exatamente isso: três cópias, em pelo menos dois tipos de mídia, uma delas fora do local.

**Se pedirem detalhe:** A mesma nota manda testar amostras de discos a cada 5 a 10 anos, ou com mais frequência se a guarda for ruim. Nas cópias digitais, o equivalente é a conferência periódica do código SHA-256 que o projeto prevê.

**Não diga:** Não diga que o CCI “criou a regra 3-2-1”.

**Base:** CCI Notes 19/1 (Iraci); projeto 2.4 f) e Referências.

### P62 · Você diz que, com o SEI, os processos novos já nascem digitais. E o e-PMPV, que veio antes? E as reuniões, que ainda vão para DVD?

*Quem pergunta:* SMTI · *Critério:* VI Coerência · *Prioridade:* media

**Responda:** Tem razão, preciso ser preciso. O SEI/Porto Velho funciona desde 1º de setembro de 2025 e cuida dos processos daí em diante. Antes houve o e-PMPV, que segue disponível para consulta. O que ficou fora da busca eletrônica é o acervo em papel e em DVD, e as reuniões só deixam o DVD a partir da Etapa 4.

**Se pedirem detalhe:** A fonte primária da data é o Decreto 21.393/2025, art. 44; no projeto citei a nota técnica da SMTI de 15/12/2025, que confirma a implantação. O art. 20 do decreto manda digitalizar os documentos físicos que chegam, e o fluxo contínuo do projeto faz o mesmo no DGEO.

**Não diga:** Não diga que “tudo o que é novo já nasce digital” nem que antes do SEI não havia sistema eletrônico.

**Base:** Decreto municipal 21.393/2025, arts. 20, 44 e 45; projeto 1 e 2.3.5; deck, passo 3 (fala e tela).

## Tecnologia e infraestrutura

### P09 · Na apresentação você diz “rodando nos nossos próprios servidores”. Esse servidor existe e a SMTI já autorizou?

*Quem pergunta:* SMTI · *Critério:* VI Coerência; IV Comunicação e domínio · *Prioridade:* alta

**Responda:** Ainda não autorizou: o pedido formal à SMTI é a primeira entrega da Etapa 1, e os seis meses contam a partir dele. O projeto usa o servidor interno justamente para não comprar máquina, e o piloto mede o consumo real antes de qualquer ampliação. Sem essa autorização, o projeto não começa.

**Se pedirem detalhe:** Levo uma especificação mínima, que é estimativa minha: máquina virtual Linux com 8 processadores e instruções AVX2 visíveis, 16 GB de memória e uns 200 GB de disco para o piloto. Para o acervo inteiro, cerca de 2 TB por cópia. Sem AVX2, o modelo de linguagem fica várias vezes mais lento.

**Não diga:** Não diga que a SMTI “já aprovou” ou que “já está instalado”. Se houve conversa informal, diga só o que foi dito, com quem e quando.

**Base:** Projeto: Síntese (“mediante autorização de uso”), 2.5, 2.6, Quadro 2 (“servidor autorizado pela SMTI”), Quadro 3 e Conclusões. Especificação: estimativa desta revisão.

### P11 · Sem placa de vídeo, o servidor aguenta? Quanto tempo leva para transcrever as reuniões?

*Quem pergunta:* SMTI · *Critério:* IV Comunicação e domínio · *Prioridade:* alta

**Responda:** Aguenta, só que mais devagar. Por isso a transcrição roda em lote, à noite e no fim de semana. Com o faster-whisper, uma versão otimizada do Whisper, o modelo pequeno transcreveu 13 minutos de áudio em 1min42s num processador de mesa. Os modelos maiores são mais lentos. O tempo real no nosso servidor é medido no piloto.

**Se pedirem detalhe:** Minha estimativa conservadora: de meia a uma hora de máquina por hora de áudio, com os modelos que erram menos. Para algumas centenas de horas de gravação, cabe em algumas semanas de noites, dentro dos meses 3 a 5. A resposta da busca também demora mais sem placa de vídeo: de meio minuto a um ou dois minutos.

**Não diga:** Não prometa “resposta em segundos” nem um tempo exato de transcrição.

**Base:** Projeto 2.6 (“sem placa de vídeo, a transcrição roda no processador, em lotes fora do expediente”) e Quadro 3; README do faster-whisper (modelo small, 13 min, i7-12700K com 8 threads, int8 em 1min42s). Estimativas desta revisão.

### P64 · Qual modelo de IA vocês vão usar? É mesmo tudo código aberto?

*Quem pergunta:* SMTI · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** O projeto não fixa o modelo: a escolha é feita no piloto, entre modelos de pesos abertos que rodam no processador e entendem português. Um exemplo é o Qwen2.5 de 7 bilhões de parâmetros, com licença Apache 2.0. Os programas são de código aberto e os modelos, de uso livre: zero reais em licenças.

**Se pedirem detalhe:** Modelo “de pesos abertos” não é exatamente o mesmo que código aberto, por isso escolho licença Apache ou MIT e evito licenças com restrições. Quantizado, esse modelo ocupa uns 5 GB. Depois de instalado, nada precisa de internet; o modelo de separação de vozes só exige aceitar termos e fazer um cadastro para ser baixado.

**Não diga:** Não diga que o modelo foi “treinado com os dados da Prefeitura” nem chame tudo de “código aberto” sem ressalva.

**Base:** Projeto 2.2.2 e 2.6; huggingface.co/Qwen/Qwen2.5-7B-Instruct (Apache-2.0, suporte a português); pyannote community-1 (CC-BY-4.0, token para baixar).

### P14 · Se alguém perguntar algo sigiloso, a IA não acaba contando? E se um documento tiver uma instrução escondida?

*Quem pergunta:* SMTI · *Critério:* IV Comunicação e domínio · *Prioridade:* alta

**Responda:** Não, porque o filtro vem antes da IA. A busca só recupera trechos que o perfil daquela pessoa pode ver, e o modelo nem recebe o resto. Se não sobrar nada, ela diz que não encontrou. E toda consulta fica no registro de auditoria. No protótipo dá para ver: troco o perfil e repito a pergunta.

**Se pedirem detalhe:** A IA só lê e redige: não envia nada nem altera documentos. Se alguém plantar uma instrução escondida num documento, no máximo estraga uma resposta, que vem sempre com a fonte. É defesa em camadas, como recomenda a OWASP para aplicações com modelos de linguagem. Discos e conexões também são cifrados.

**Não diga:** Não diga que é “impossível vazar” nem que o sistema já está ligado às permissões do SEI.

**Base:** Projeto 2.3.4 (“entre os que o usuário pode ver”), 2.4 b), c) e d); deck, passo 6 (“filtro por nível de acesso”); OWASP LLM01 e LLM08:2025.

### P05 · Se a IA errar e alguém decidir com base nisso, quem responde?

*Quem pergunta:* Jurídico / controle interno · *Critério:* IV Comunicação e domínio; VIII Relevância e impacto · *Prioridade:* alta

**Responda:** Quem decide continua sendo o servidor. A IA não decide: ela aponta onde está a informação, com a página ou o minuto, para a pessoa conferir. Se não acha, diz que não encontrou. E a meta é 90% de acerto com fonte, não 100%, porque nenhuma IA acerta sempre. É a fonte que protege.

**Se pedirem detalhe:** Um estudo de Stanford de 2024 achou de 17% a 33% de respostas com informação inventada em ferramentas jurídicas comerciais que também citam fontes. Por isso o Quadro 3 prevê: respostas só com o acervo, sempre com fonte, aviso de não encontrado e testes com perguntas de referência antes de implantar.

**Não diga:** Não diga que a IA “não erra” nem que a técnica “elimina” respostas inventadas: ela reduz.

**Base:** Projeto 2.2.2, Quadro 3 e Conclusões (“a IA serve à verificação, sem substituir o julgamento do servidor”); Magesh et al., 2024 (arXiv 2405.20362).

### P20 · A transcrição automática vira documento oficial? E os resumos?

*Quem pergunta:* Arquivista / Jurídico · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** Não. A transcrição é instrumento de pesquisa, sempre conferível no vídeo original, e não substitui a ata oficial. Os resumos saem identificados como automáticos. O documento de valor continua sendo a ata e a própria gravação; a transcrição serve para chegar ao minuto certo.

**Se pedirem detalhe:** O Whisper pode escrever trechos que não foram ditos: um estudo de 2024 achou frases inventadas em cerca de 1% das transcrições analisadas. Por isso o projeto sinaliza os trechos de baixa confiança e prevê revisão humana dos trechos importantes, como está no Quadro 3.

**Não diga:** Não diga que a transcrição é “fiel” ou “oficial”.

**Base:** Projeto 2.3.3 (“A transcrição não substitui a ata oficial”), 2.3.4 e Quadro 3; Koenecke et al., 2024 (arXiv 2402.08021); model card do Whisper.

### P59 · O projeto promete “falantes identificados” na Etapa 3. Vai identificar quem falou ou não?

*Quem pergunta:* Jurídico / Colega do DGEO · *Critério:* VI Coerência · *Prioridade:* media

**Responda:** Quando o áudio permite. O sistema separa as vozes de cada gravação, e um servidor dá nome a cada voz. Em testes públicos com microfone de sala, cerca de um quinto do tempo de fala sai atribuído à pessoa errada. Por isso não prometo identificação automática, e a referência é sempre o vídeo.

**Se pedirem detalhe:** No Quadro 2, “falantes identificados” tem esse sentido: vozes separadas e nomeadas por um servidor, quando a qualidade deixa, como diz a seção 2.3.3. É também cautela com a LGPD: não montamos cadastro de vozes. O guia do MGI de novembro de 2026 alerta que a IA pode atribuir uma fala à pessoa errada.

**Não diga:** Não prometa identificação automática de quem falou: a fala do deck já diz “quando o áudio permite”.

**Base:** Projeto 1.2 c) (“se possível”), 2.3.3 e Quadro 2; ficha do pyannote speaker-diarization (AMI, microfone de sala); Guia do MGI, 25/11/2026.

### P63 · Funciona em português, com o sotaque daqui e o áudio ruim de sala de reunião?

*Quem pergunta:* SMTI / Colega do DGEO · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** Funciona, mas não é perfeito. O Whisper é multilíngue: foi treinado com cerca de 680 mil horas de áudio, 117 mil delas em 96 línguas além do inglês. Áudio de sala, com eco e gente falando junto, erra mais. Por isso os trechos de baixa confiança são sinalizados, os importantes são revisados e a conferência é no vídeo.

**Se pedirem detalhe:** A transcrição serve para achar o trecho, não para ter texto perfeito. O Quadro 3 prevê filtros de redução de ruído. A qualidade real no áudio dos nossos DVDs só o piloto com os dez discos mais antigos vai mostrar.

**Não diga:** Não cite taxa de acerto como se fosse medida no DGEO.

**Base:** Radford et al., 2023 (arXiv 2212.04356); projeto 2.2.2 e Quadro 3.

## Lei, arquivo e LGPD

### P10 · E a LGPD? Gravação de voz é dado pessoal, e separar quem fala pode ser dado biométrico.

*Quem pergunta:* Jurídico / controle interno · *Critério:* IV Comunicação e domínio · *Prioridade:* alta

**Responda:** É dado pessoal, sim, e por isso nada sai da rede da Prefeitura. A busca usa os níveis de acesso do SEI, cada consulta fica registrada, e o relatório de impacto é feito com o encarregado de dados antes da produção. A separação de vozes fica dentro de cada gravação: não criamos cadastro de vozes.

**Se pedirem detalhe:** A LGPD trata como sensível o dado biométrico vinculado a uma pessoa, e usar a voz para identificar alguém automaticamente pode entrar aí. Por isso quem dá nome à voz é um servidor. A ANPD abriu em 2025 uma tomada de subsídios sobre dados biométricos, e o relatório de impacto cobre esse ponto.

**Não diga:** Não diga que “não há dado pessoal” nem que a LGPD “não se aplica” a órgão público.

**Base:** Projeto 2.4 a), b), c) e e); LGPD, arts. 5º, II, 23, 38 e 41; ANPD, Nota Técnica nº 17/2025/CON1/CGN/ANPD.

### P24 · As reuniões foram gravadas sem pensar em transcrição e IA. Isso não muda a finalidade? Precisa do consentimento de quem falou?

*Quem pergunta:* Jurídico / controle interno · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** A finalidade continua a mesma: registrar e consultar as decisões do setor. A LGPD, no art. 23, permite ao órgão público tratar dados para atender sua finalidade pública e cumprir suas competências. Mesmo assim, o relatório de impacto, feito com o encarregado de dados antes da produção, confirma a base legal. Transcrever não amplia quem pode ver.

**Se pedirem detalhe:** A transcrição herda o nível de acesso da gravação. Nas reuniões novas, o guia do MGI de novembro de 2026 recomenda avisar os participantes de que a reunião é gravada e transcrita. E o projeto não usa a voz para identificar pessoas automaticamente: um servidor dá nome às vozes.

**Não diga:** Não dê parecer jurídico definitivo (“não precisa de nada”) nem diga que o encarregado já aprovou.

**Base:** LGPD, arts. 7º, III, 23, 38 e 41; projeto 2.4 e); Guia Prático de Cenários de Aplicabilidade da IA (MGI, 25/11/2026).

### P15 · O sistema vai se integrar ao login e às permissões do SEI?

*Quem pergunta:* SMTI · *Critério:* VI Coerência; IV Comunicação e domínio · *Prioridade:* media

**Responda:** Não é isso que o projeto promete. Ele usa os mesmos três níveis do SEI, público, restrito e sigiloso, aplicados também à busca. Cada documento antigo recebe o seu nível na digitalização, e cada usuário recebe um perfil. Ligar ao login da Prefeitura seria ótimo, mas é decisão técnica da SMTI.

**Se pedirem detalhe:** No piloto, os perfis dos servidores do DGEO podem ser cadastrados à mão. O cuidado é o “restrito”: no SEI, ele vale para as unidades por onde o processo tramitou, e o acervo antigo não tem esse histórico. Por isso o nível é confirmado por um servidor na fila de revisão.

**Não diga:** Não repita “cada servidor só vê o que já pode ver no SEI”.

**Base:** Projeto 2.4 b); Manual “Níveis de acesso SEI/Porto Velho”, v. 2.0, SMTI, 25/07/2025; Decreto 21.393/2025, art. 7º; roteiro antigo, passo 8 (fala antiga).

### P16 · Quem define o nível de acesso do acervo antigo, que nunca passou pelo SEI?

*Quem pergunta:* Arquivista / SMTI · *Critério:* IV Comunicação e domínio; VI Coerência · *Prioridade:* media

**Responda:** Um servidor do DGEO, na fila de revisão da digitalização. A plataforma sugere tipo, data, assunto, partes e nível de acesso; a pessoa confirma ou corrige, seguindo o manual de níveis de acesso da SMTI. Só depois de confirmado o documento entra na busca. No protótipo, a aba Acervo mostra essa fila.

**Se pedirem detalhe:** O cuidado tem motivo local: segundo a nota técnica da SMTI de 15/12/2025, a pesquisa pública anônima do SEI ficou suspensa de 10/11 a 09/12/2025 por classificação documental e níveis de acesso incorretos. Proposta minha: na dúvida, o documento entra como restrito até a revisão.

**Não diga:** Não diga que a IA define sozinha o nível de acesso. Deixe claro que o nível de acesso na fila é detalhamento seu da fila prevista no projeto.

**Base:** Projeto 2.3.1 (“a plataforma sugere metadados ... e um servidor os confirma em uma fila de revisão”); protótipo, Acervo › Fila de revisão de metadados (campo “Nível de acesso”); Nota Técnica SMTI, 15/12/2025.

### P17 · O PDF digitalizado vai ter valor legal? Vão poder descartar o papel?

*Quem pergunta:* Arquivista · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** Não vamos descartar nada. O projeto faz digitalização para acesso e preservação e mantém os originais. Para o digitalizado substituir o papel, seriam necessárias assinatura ICP-Brasil e autorização da instituição arquivística competente, e isso fica fora do escopo inicial. Os DVDs originais também ficam guardados até a avaliação documental.

**Se pedirem detalhe:** O Decreto 10.278/2020, art. 5º, exige assinatura no padrão ICP-Brasil para o digitalizado valer como o original perante a administração, e o art. 9º ressalva os documentos de valor histórico no descarte. A Lei 8.159/1991, art. 9º, condiciona a eliminação de documentos públicos à autorização da instituição arquivística pública.

**Não diga:** Não diga que o PDF “vale como original” nem que o projeto “libera espaço” descartando papel ou discos.

**Base:** Projeto 2.2.1 e 2.3.2; Decreto 10.278/2020, arts. 5º e 9º; Lei 8.159/1991, art. 9º.

### P18 · Num departamento de geoprocessamento tem muita planta e mapa. Como fica isso? 300 dpi resolve?

*Quem pergunta:* Arquivista / Colega do DGEO · *Critério:* VI Coerência; IV Comunicação e domínio · *Prioridade:* alta

**Responda:** Para mapa, não. O Decreto 10.278 pede 300 dpi e PDF/A para textos, mas 600 dpi, em PNG, para plantas e mapas. O scanner de mesa da Tabela 1 é para folhas até tamanho ofício. Por isso os mapas grandes ficam fora do piloto, e o jeito de digitalizá-los entra no escopo definido na Etapa 1.

**Se pedirem detalhe:** Quando o projeto diz “300 dpi, conforme o Decreto”, fala dos documentos de texto, como atas e ofícios. Mapas grandes exigem scanner de grande formato, que não está no orçamento. Jundiaí digitalizou cerca de 15 mil plantas assim, em 2016, e o prazo de seis meses não bastou: mapa precisa de plano próprio.

**Não diga:** Não diga “300 dpi para tudo” nem que o decreto exige OCR.

**Base:** Decreto 10.278/2020, Anexo I; projeto 2.3.1, Tabela 1 e Quadro 4 (“páginas no escopo definido na Etapa 1”); Prefeitura de Jundiaí, notícia de 09/11/2016; Brother ADS-3100 (documento até 215,9 × 355,6 mm).

### P19 · E as atas antigas escritas à mão? O OCR lê letra de mão?

*Quem pergunta:* Arquivista · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** Não lê bem, e eu não prometo isso. O próprio OCRmyPDF avisa que não reconhece manuscrito. A página manuscrita é digitalizada do mesmo jeito, em PDF/A, e fica encontrável pelos metadados confirmados na fila de revisão: data, tipo, assunto e partes. O OCR vai bem em impresso e datilografado legível.

**Se pedirem detalhe:** Por isso a meta do piloto, texto legível em 95% das páginas, é medida por amostra na caixa de teste, e eu separaria as páginas manuscritas na conta. Há ferramentas abertas para manuscrito, como o Kraken, mas elas exigem treinar um modelo com exemplos, e isso fica fora do escopo inicial.

**Não diga:** Não diga que a IA “lê qualquer documento”. Deixe claro que separar os manuscritos na meta é proposta sua, não texto do projeto.

**Base:** Documentação do OCRmyPDF (Limitations: não reconhece manuscrito); Decreto 10.278, Anexo I (manuscrito: 300 dpi, PDF/A); projeto 2.3.1 e 2.5.

### P21 · Vai seguir plano de classificação e tabela de temporalidade? Isso é um sistema de gestão arquivística (SIGAD)?

*Quem pergunta:* Arquivista · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** Não é um SIGAD completo, e eu não digo que é. É uma plataforma de acesso e preservação do acervo legado, que segue as orientações do e-ARQ Brasil para controle de acesso, trilhas de auditoria e cópias de segurança. Classificação, prazos de guarda e destinação seguem o que a área de arquivo da Prefeitura definir.

**Se pedirem detalhe:** Os metadados mínimos do Anexo II do Decreto 10.278, como assunto, tipo documental, datas, responsável e código de integridade, entram na fila de revisão. Classe e prazo de guarda dependem do plano de classificação e da tabela de temporalidade em vigor na Prefeitura, que ainda preciso confirmar com a área responsável pelos arquivos.

**Não diga:** Não diga “certificado pelo e-ARQ” nem cite número de decreto municipal de temporalidade que você não conferiu (não confirmei nenhum).

**Base:** Projeto 2.2.1; e-ARQ Brasil, 2ª versão (Resolução CONARQ 50/2022); Decreto 10.278/2020, Anexo II.

### P22 · O projeto diz que está “em conformidade com o Decreto 10.278”. Está mesmo, inteiro?

*Quem pergunta:* Arquivista / Controle interno · *Critério:* VI Coerência · *Prioridade:* media

**Responda:** Nos padrões técnicos para acesso e preservação, sim: 300 dpi e PDF/A para textos, metadados mínimos e código de integridade. Mapas seguem a regra deles, de 600 dpi em PNG. A parte de valor legal, com assinatura ICP-Brasil, só seria exigida para substituir o papel, e isso está fora do escopo.

**Se pedirem detalhe:** O decreto também exige compressão sem perda, e o OCRmyPDF é configurado para isso. Ele exclui os documentos audiovisuais; para as gravações seguimos a Resolução CONARQ 41/2014, que pede incluí-los na gestão documental. Ela não fala em migrar DVD: a migração é escolha técnica do projeto.

**Não diga:** Não diga “certificado”, “homologado” ou que o decreto exige OCR.

**Base:** Decreto 10.278/2020 (art. 2º, parágrafo único, IV; art. 5º; Anexos I e II); Resolução CONARQ 41/2014; projeto, Síntese e 2.2.1.

### P49 · Esses selos, LGPD, Decreto 10.278, CONARQ e e-ARQ: o sistema é certificado?

*Quem pergunta:* Avaliador da Feira / Arquivista · *Critério:* II Qualidade visual · *Prioridade:* media

**Responda:** Não. Os selos mostram a base normativa que o projeto segue, não uma certificação. O projeto fala em aderência ao Decreto 10.278, à LGPD e às orientações do CONARQ. Nenhum órgão certificou o Memória Viva, e eu não digo que certificou.

**Se pedirem detalhe:** O e-ARQ Brasil é um modelo de requisitos para sistemas de gestão arquivística; uso as orientações dele para controle de acesso, trilhas de auditoria e cópias de segurança. O Decreto 10.278 exclui os audiovisuais, que seguem a Resolução CONARQ 41/2014.

**Não diga:** Não diga “certificado”, “homologado” nem “em conformidade total”.

**Base:** Deck, passo 8 (selos “LGPD · LAI · DECRETO 10.278/2020 · CONARQ · E-ARQ BRASIL”); projeto 2.2.1 e 4.

## Inovação e alternativas

### P36 · O que é novo aqui? OCR, transcrição e chatbot já existem.

*Quem pergunta:* Avaliador de inovação · *Critério:* VIII Relevância e impacto · *Prioridade:* alta

**Responda:** As peças existem, e isso é bom: são maduras e abertas. O novo é juntar tudo num processo interno simples para o acervo que ficou de fora, papel e reuniões em DVD, respondendo com a página ou o minuto exato, dentro da rede da Prefeitura e com os níveis de acesso do SEI. Não digo que é inédito.

**Se pedirem detalhe:** Há precedentes de partes: a Justiça do Trabalho transcreve audiências com marcação de tempo e locutor; Porto Alegre roda IA generativa em servidor próprio, integrada ao SEI; o TCU cede o ChatTCU. Os que verifiquei tratam gravações novas ou processos. Aqui o foco é resgatar o acervo legado antes que a mídia falhe.

**Não diga:** Não diga “primeiro do Brasil”, “inédito” ou “ninguém faz isso”.

**Base:** Projeto 2.8; CSJT, 09/09/2025 (Mídias JT); Procempa, 08/05/2025 (SmartGen); TCU, 02/09/2025.

### P08 · O ChatGPT já faz isso. Por que não usar?

*Quem pergunta:* Avaliador de inovação · *Critério:* VIII Relevância e impacto; IV Comunicação e domínio · *Prioridade:* alta

**Responda:** Porque o acervo tem dados pessoais e de processos, e no ChatGPT o conteúdo sai da rede da Prefeitura. Ele também não conhece o nosso acervo nem lê os DVDs. O Memória Viva roda dentro da rede, responde só com o que está no acervo, mostra a página ou o minuto e respeita os níveis de acesso.

**Se pedirem detalhe:** Segundo a central de ajuda da OpenAI, mesmo no ChatGPT Business a residência de dados não cobre o processamento. O guia federal de IA generativa para servidores lembra que um assistente na internet não garante que a informação fique no órgão. E o pronto cobra por usuário: o Microsoft 365 Copilot custa 30 dólares por usuário por mês nos EUA.

**Não diga:** Não diga que a LGPD “proíbe” nuvem nem que o ChatGPT é ilegal. O argumento é controle do dado, custo e o acervo físico.

**Base:** Projeto 2.4 a) e 2.8; help.openai.com (residência de dados do ChatGPT Business); gov.br/governodigital, Guia de IA generativa; microsoft.com (preço do Copilot Enterprise, EUA).

### P37 · Por que não usar o ChatTCU, que o TCU cede de graça?

*Quem pergunta:* Avaliador de inovação · *Critério:* VIII Relevância e impacto · *Prioridade:* media

**Responda:** O código do ChatTCU é cedido de graça, e isso mostra que IA no setor público já é realidade. Mas o órgão que recebe precisa contratar o modelo em nuvem e ter equipe própria para implantar. O Memória Viva usa modelo local, dentro da rede, e resolve o que ele não resolve: o papel e os DVDs antigos.

**Se pedirem detalhe:** A notícia do TCU de 22/02/2024 diz que o ChatTCU opera na nuvem da Microsoft. A página de cessão diz que o modelo (Azure, Google ou AWS) é contratado pelo próprio órgão e que o TCU não faz a implantação. O número do projeto, mais de 136 compartilhamentos, é de setembro de 2025.

**Não diga:** Não diga que o ChatTCU roda localmente nem que é “código aberto”; é cessão por contrato de adesão. Não atualize o “136” sem dizer a data.

**Base:** Projeto 2.2.2; TCU, notícias de 22/02/2024 e 02/09/2025; ia.tcu.gov.br/compartilhamento.html.

### P38 · O SEI já tem um módulo de IA, o SEI IA da Anatel, que agora até transcreve áudio e vídeo. Por que não usar?

*Quem pergunta:* SMTI / Avaliador de inovação · *Critério:* VIII Relevância e impacto · *Prioridade:* alta

**Responda:** Para o que está dentro do SEI, ele é ótimo, e os dois se complementam. O nosso problema é o que nunca entrou no SEI: papel e DVDs antigos. Se a SMTI um dia instalar o SEI IA, ele atende os processos; o Memória Viva cuida do acervo legado, com busca que cita página e minuto.

**Se pedirem detalhe:** O SEI IA é da Anatel, de código aberto (GPL-3.0). A versão 1.5, de outubro de 2026, converte em texto áudio e vídeo enviados ao assistente, mas exige SEI 5.0.5 e um servidor próprio; o repositório cita como referência 16 núcleos e 128 GB de memória, e APIs de IA como serviço. Não sei que versão a Prefeitura usa.

**Não diga:** Não diga que o SEI “não tem IA” nem desmereça a ferramenta. Não afirme a versão do SEI/Porto Velho sem confirmar.

**Base:** Anatel, notícia de 29/10/2026 (SEI IA 1.5); github.com/anatelgovbr/mod-sei-ia (requisitos e licença); projeto 1 e 4 (complementar ao SEI).

### P39 · Por que não comprar uma solução pronta ou contratar uma empresa?

*Quem pergunta:* Avaliador de inovação / Gestor · *Critério:* VIII Relevância e impacto · *Prioridade:* media

**Responda:** Porque o pronto costuma cobrar licença por usuário, todo mês, e rodar em nuvem, com o dado saindo da rede. O Memória Viva usa programas abertos, sem licença, no servidor que a Prefeitura já tem, e começa com um piloto de custo zero. Se o piloto mostrar que digitalizar é lento, terceirizar só essa parte pode ser avaliado.

**Se pedirem detalhe:** Exemplo: o Microsoft 365 Copilot custa 30 dólares por usuário por mês nos EUA, no plano Enterprise anual. E não reinvento o que existe: para o papel, o projeto avalia o Paperless-ngx, aberto, que faz OCR, PDF/A e busca, mas não trata áudio nem vídeo.

**Não diga:** Não diga que solução paga “não funciona” nem dê preço do Copilot em reais (não verificado).

**Base:** Projeto 2.3.1 e 2.6; microsoft.com (preço do Copilot Enterprise, EUA); documentação do Paperless-ngx.

### P40 · Isso não é só uma ideia? O edital pede projeto com viabilidade.

*Quem pergunta:* Avaliador de inovação · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** É uma proposta com viabilidade demonstrável, o que o edital aceita: tem diagnóstico, base legal, arquitetura, custos, cronograma, metas e um protótipo que mostra a experiência. O que falta é exatamente o que o piloto de custo zero faz: testar com o acervo real. Não digo que já está funcionando.

**Se pedirem detalhe:** O art. 9º, IV, do edital admite “proposta com resultados, evidências ou viabilidade técnica demonstrável”. As ferramentas escolhidas, Tesseract, OCRmyPDF e Whisper, são abertas, maduras e muito usadas. O risco está em juntar as peças e no tempo de processamento, e o piloto mede os dois no primeiro mês.

**Não diga:** Não diga “já está implantado” nem, no outro extremo, “é só uma ideia”.

**Base:** Edital nº 3/2026/SEMAD, art. 9º, IV; projeto 3.1.

## Impacto, pessoas e continuidade

### P12 · E quando o seu estágio acabar? Quem mantém isso?

*Quem pergunta:* Gestor da SEMAD / orçamento · *Critério:* IV Comunicação e domínio; VIII Relevância e impacto · *Prioridade:* alta

**Responda:** O sistema fica com a Prefeitura, não comigo. A SMTI participa desde a Etapa 1, há documentação técnica e manuais, o software é aberto e roda no servidor da Prefeitura, e a Etapa 5 treina os servidores e entrega um guia de replicação. A dependência de uma só pessoa está no quadro de riscos, com essas medidas.

**Se pedirem detalhe:** A Lei do Estágio limita o estágio a dois anos na mesma parte concedente (Lei 11.788, art. 11). Diga aqui a data real do fim do seu estágio e se os seis meses cabem nela. Servidor, cópias e atualizações ficam com a SMTI, que já cuida da infraestrutura.

**Não diga:** Não prometa continuar mantendo “de fora” nem diga que a SMTI “já assumiu” sem ter combinado.

**Base:** Projeto 2.5 (papéis), Quadro 2 (Etapa 5) e Quadro 3 (“Dependência de uma só pessoa”); Lei 11.788/2008, art. 11.

### P41 · Qual é o impacto real? Quem ganha com isso?

*Quem pergunta:* Avaliador da Feira · *Critério:* VIII Relevância e impacto · *Prioridade:* media

**Responda:** Três ganhos. Preservar: cada DVD que ainda abre é copiado antes que falhe. Encontrar: a meta é reduzir em pelo menos 80% o tempo de busca. E não depender da memória de poucas pessoas. Indiretamente, o cidadão ganha respostas mais ágeis a pedidos de informação. E o método serve a outros setores que guardem papel antigo; o DVD é um risco nosso.

**Se pedirem detalhe:** Metas do Quadro 4: 100% dos DVDs legíveis copiados com integridade conferida, 100% das páginas do escopo em PDF/A, 90% de acerto com fonte, 80% dos servidores usando ao menos uma vez por semana e satisfação média de 4 ou mais. A linha de base é medida na Etapa 1.

**Não diga:** Não diga “nenhuma gravação perdida” nem trate as 32 h como comprovadas.

**Base:** Projeto 3.2 e Quadro 4.

### P42 · Por que priorizar isso? A Prefeitura tem problemas mais urgentes.

*Quem pergunta:* Gestor da SEMAD / orçamento · *Critério:* VIII Relevância e impacto · *Prioridade:* baixa

**Responda:** Porque é barato, e o risco é de perda definitiva: disco que falha não volta. Gerir e proteger os documentos é dever do poder público, pela Lei 8.159. E começar custa quase nada: um piloto no servidor que já existe, com uma caixa e dez DVDs. Se não der resultado, para ali.

**Se pedirem detalhe:** Um estudo da McKinsey de 2012 estimou em quase 20% da semana o tempo que profissionais do conhecimento gastam procurando informação interna. Não é medição no serviço público, mas dá a ordem de grandeza. E o projeto lembra que cada ano sem migração aumenta o risco de perda definitiva.

**Não diga:** Não desmereça outras prioridades nem dramatize (“vamos perder tudo”).

**Base:** Lei 8.159/1991, art. 1º; projeto 1 e 4; Chui et al., 2012 (McKinsey Global Institute).

### P43 · Isso replica para quem? Outro setor não tem DVD.

*Quem pergunta:* Avaliador de inovação · *Critério:* VIII Relevância e impacto · *Prioridade:* media

**Responda:** Provavelmente a maioria não tem, e eu não afirmo que tenha: o DVD é um problema do nosso setor. O que se replica é o método, para o que cada setor tiver. Se só tiver papel, a etapa das gravações não entra. Se tiver gravações em CD ou pen drive, entra o mesmo fluxo. Começa no DGEO, depois a SEMEC, e a Etapa 5 entrega um guia de replicação. O software é aberto: replicar não custa licença.

**Se pedirem detalhe:** Fitas exigiriam um equipamento de captura à parte, fora do orçamento. O que se replica é o método: inventário, piloto pequeno com metas, digitalização com revisão humana e busca com fonte, dentro da rede da Prefeitura.

**Não diga:** Não prometa “toda a Prefeitura em seis meses” nem diga que as outras secretarias também guardam reuniões em DVD.

**Base:** Projeto 2.8 e Quadro 2 (Etapa 5: guia de replicação).

### P31 · E as reuniões novas? Hoje se grava em DVD com quê? Quem vai gravar em arquivo?

*Quem pergunta:* Colega do DGEO / usuário final · *Critério:* IV Comunicação e domínio · *Prioridade:* media

**Responda:** A partir da Etapa 4, a ideia é gravar direto em arquivo e salvar numa pasta monitorada do servidor, que faz sozinha a cópia de preservação, a transcrição e a indexação. Com que equipamento depende de como o setor grava hoje; isso entra no inventário, e a ideia é usar o que já existe.

**Se pedirem detalhe:** Se hoje se grava num gravador de DVD de mesa, o mais simples é gravar no computador ou numa câmera que o setor já tenha e copiar o arquivo para a pasta. Equipamento de gravação não está na Tabela 1; se faltar, é decisão à parte. A meta é a reunião ficar pesquisável no dia útil seguinte.

**Não diga:** Não diga que as reuniões “já nascem digitais” hoje: isso começa na Etapa 4.

**Base:** Projeto 2.3.5; deck, passo 8 (“e as novas reuniões já nascem digitais, sem DVD”).

### P32 · Vou ter que revisar tudo o que a máquina fizer? Isso vai me dar mais trabalho?

*Quem pergunta:* Colega do DGEO / usuário final · *Critério:* V Interatividade · *Prioridade:* media

**Responda:** No começo, um pouco, sim. Confirmar os metadados que a plataforma sugere, numa fila de revisão, é rápido, mas é trabalho. A transcrição não precisa ser revisada inteira, só os trechos importantes e os marcados como de baixa confiança. Depois, quem ganha tempo é você, na hora de procurar.

**Se pedirem detalhe:** Posso mostrar no protótipo: na aba Acervo, a fila traz tipo, data, assunto, partes e nível de acesso sugeridos, com os botões de confirmar e corrigir. Na gravação, os trechos de baixa confiança aparecem sinalizados para conferir no vídeo.

**Não diga:** Não diga que não dá trabalho nenhum.

**Base:** Projeto 2.3.1, 2.5 (o DGEO cuida da digitalização e da revisão) e Quadro 3; protótipo, aba Acervo.

### P23 · No slide 9 aparece “cidadão, via Lei de Acesso”, e o protótipo tem um perfil “Público”. O cidadão vai acessar o acervo?

*Quem pergunta:* Jurídico / controle interno · *Critério:* VI Coerência; VIII Relevância e impacto · *Prioridade:* media

**Responda:** Não. A plataforma é interna, na rede da Prefeitura. O perfil “Servidor de outro setor · Público” do protótipo representa o nível público, que no SEI/Porto Velho quer dizer visível a todos os usuários internos. O cidadão ganha de forma indireta: o servidor acha a informação mais rápido e responde melhor aos pedidos pela Lei de Acesso à Informação.

**Se pedirem detalhe:** A LAI dá até 20 dias, prorrogáveis por mais 10, para responder quando o acesso não é imediato. O projeto fala em “resposta mais ágil a pedidos de informação”. O que for público continua saindo pelos canais oficiais.

**Não diga:** Não prometa portal público nem consulta aberta ao acervo.

**Base:** Projeto 2.3 e 3.2; Manual de níveis de acesso SMTI (público: todos os usuários internos); LAI, art. 11, §§ 1º e 2º; protótipo, seletor de perfil; deck, passo 9.

## Clareza e a própria apresentação

### P44 · Me explica o projeto em 30 segundos.

*Quem pergunta:* Avaliador da Feira · *Critério:* I Clareza e organização · *Prioridade:* alta

**Responda:** O Memória Viva faz o acervo antigo do setor, papel e reuniões gravadas em DVD, responder a perguntas com a fonte exata: a página do documento ou o minuto da gravação. Tudo dentro da rede da Prefeitura, com programas abertos. Começa com um piloto de custo zero e leva seis meses. Posso mostrar?

**Se pedirem detalhe:** Se houver mais um minuto: o risco do DVD, guardado num clima acima do teto de temperatura recomendado, e a demonstração com a pergunta da base cartográfica, mostrando a página da ata e o minuto da gravação.

**Não diga:** Não comece por siglas (OCR, RAG, SHA-256) nem pela tecnologia.

**Base:** Projeto, Síntese.

### P45 · Qual é o problema principal: a busca demorada ou o DVD estragando?

*Quem pergunta:* Avaliador da Feira · *Critério:* I Clareza e organização · *Prioridade:* media

**Responda:** Os dois, e um puxa o outro. O mais urgente é o DVD, porque disco que falha não tem volta; por isso o projeto começa pelos mais antigos. O mais frequente é a busca: hoje só acha quem sabe onde procurar. Copiar e digitalizar resolve a preservação; a busca com fonte resolve o dia a dia.

**Se pedirem detalhe:** O Quadro 1 do projeto lista cinco problemas: papel sem busca, DVD com vida útil limitada, falas sem transcrição completa, busca dependente da memória das pessoas e exemplar único de cada registro, exposto a alagamento, incêndio ou pragas.

**Não diga:** Não se perca em detalhe técnico: responda em duas frases e pare.

**Base:** Projeto 2.1, Quadro 1 e 2.5.

### P46 · O que é esse “OCR” e esse “RAG” que aparecem na tela? Fala sem sigla.

*Quem pergunta:* Avaliador da Feira · *Critério:* I Clareza e organização · *Prioridade:* media

**Responda:** OCR é a leitura do texto na imagem: o papel escaneado vira texto que dá para pesquisar. RAG é o jeito de a IA responder: primeiro ela busca os trechos no acervo, depois escreve só com eles e cita cada um. Por isso ela mostra a fonte e diz quando não encontra.

**Se pedirem detalhe:** SHA-256 é o código de integridade, uma espécie de impressão digital do arquivo: se um único bit mudar, o código muda, e a conferência periódica avisa. PDF/A é o PDF feito para durar, padronizado para preservação de longo prazo.

**Não diga:** Não explique sigla com outra sigla.

**Base:** Projeto 2.2.2 e 2.3.2; deck, passos 6 e 8.

### P57 · Se a gente for lembrar de uma coisa só do seu projeto, qual é?

*Quem pergunta:* Avaliador da Feira · *Critério:* VII Criatividade; I Clareza e organização · *Prioridade:* baixa

**Responda:** Que, em vez de saber onde procurar, o servidor só precisa saber o que perguntar. E que a resposta vem com a prova: a página da ata ou o minuto da reunião. Hoje a memória do setor depende de disco que falha e de gente que se aposenta. Com o Memória Viva, ela fica. E responde.

**Se pedirem detalhe:** Entregue o folheto, se tiver: problema, como funciona, piloto de custo zero, seis meses, R$ 0 em licenças e metas, com o aviso de que o protótipo usa dados fictícios.

**Não diga:** Não termine com números soltos ou siglas.

**Base:** Deck, passos 9 e 10; projeto 2.8.

### P56 · Por que você contou como uma história, começando por uma pergunta? E de onde veio o nome?

*Quem pergunta:* Avaliador da Feira · *Critério:* VII Criatividade · *Prioridade:* baixa

**Responda:** Porque é assim que o problema aparece no dia a dia: alguém precisa de uma resposta e ninguém sabe onde ela está. Comecei pela pergunta para a banca sentir a busca antes de ver a solução. O nome diz o que o sistema faz: memória, porque guarda o que foi decidido; viva, porque responde.

**Se pedirem detalhe:** A pergunta de exemplo, sobre a base cartográfica, não é aleatória: atualizar e manter a base cartográfica municipal é competência do DGEO no Regimento da SEMEC, art. 53, III.

**Não diga:** Não diga que a pergunta veio de um caso real se não veio.

**Base:** Deck, passos 2 e 5; Regimento da SEMEC, art. 53, III.

### P66 · SEMEC não é a Secretaria de Educação? O que Geoprocessamento tem a ver com reuniões gravadas?

*Quem pergunta:* Avaliador da Feira (de outra secretaria) · *Critério:* I Clareza e organização · *Prioridade:* baixa

**Responda:** Em Porto Velho, SEMEC é a Secretaria Municipal de Economia; a de Educação é a SEMED. O DGEO fica na Secretaria Executiva de Planejamento da SEMEC e, pelo Regimento, cuida da base cartográfica municipal. As reuniões técnicas do setor e os documentos que embasam essas decisões são o acervo que o projeto quer preservar.

**Se pedirem detalhe:** O Regimento Interno da SEMEC, Decreto 22.332, de 12/08/2026, art. 53, III, atribui ao DGEO a atualização e a manutenção da base cartográfica municipal informatizada. Por isso a pergunta de exemplo é sobre a base da Zona Leste.

**Não diga:** Não use só a sigla: diga “Secretaria Municipal de Economia” ao menos uma vez.

**Base:** Regimento da SEMEC, art. 53; projeto 1.

### P55 · Você fez tudo isso sozinho? Usou IA para escrever o projeto, a apresentação ou o protótipo?

*Quem pergunta:* Controle interno / Avaliador de inovação · *Critério:* VII Criatividade; VI Coerência · *Prioridade:* media

**Responda:** Responda a verdade. Se usou: “Usei, como apoio para programar o protótipo e revisar textos. A ideia, o diagnóstico do setor, as escolhas e a revisão final são minhas, e eu respondo por cada número; as fontes estão citadas.” Se não usou, diga que não, sem rodeio.

**Se pedirem detalhe:** Se fizer sentido: “É o mesmo princípio do Memória Viva: a IA ajuda, a pessoa confere e decide.” Diga também quem ajudou de verdade: o supervisor, colegas do DGEO, quem testou o protótipo.

**Não diga:** Não negue se usou nem diga que a IA “fez o projeto”. Não atribua a outros o que é seu, nem a você o que é de outros.

**Base:** Edital, art. 67, I e II; formulário de inscrição, declaração V (“caráter autoral e inédito”).

### P54 · E se o computador travar agora?

*Quem pergunta:* Avaliador da Feira · *Critério:* III Demonstração prática; VII Criatividade · *Prioridade:* baixa

**Responda:** Continuo sem ele. Tenho a versão curta da fala e as telas principais impressas: a pergunta, o risco do DVD, a resposta com a página e o minuto e o aviso de não encontrado. O deck e o protótipo também estão num pen drive e funcionam sem internet, no Chrome ou no Edge.

**Se pedirem detalhe:** Os dois arquivos são HTML únicos e não carregam nada de fora, então rodam a partir do pen drive. Se o problema for o projetor, mostro a tela do notebook de perto a cada avaliador, o que é até mais interativo.

**Não diga:** Só diga que tem impresso e pen drive se realmente levar.

**Base:** Plano B do roteiro; roteiro, “Como usar a animação”.

## O que você precisa descobrir antes da Feira

Algumas respostas dependem de fatos que só você pode levantar. Com eles, as perguntas indicadas deixam de ser risco.

- Inventário mínimo dos DVDs, mesmo aproximado: quantos são, de que anos, de que tipo (DVD-R, DVD+R, DVD-RW, camada simples ou dupla), em que formato foram gravados (DVD-Video ou DVD-VR de gravador de mesa), se estão finalizados e se algum já deixou de abrir. Isso responde P30, P53 e P58.
- Onde os DVDs e as caixas ficam guardados, se a sala é climatizada 24 horas (o ar desliga à noite e no fim de semana?) e se há controle de umidade. Responde P06 e P50 sem chute.
- Quantas caixas ou pastas de papel há, de que anos, e que proporção é impressa, datilografada ou manuscrita. Quantas plantas e mapas existem e em que tamanhos (A0, A1). Responde P18, P19 e P27.
- Como as reuniões são gravadas hoje: com que equipamento, quem grava, quem guarda, quanto dura uma reunião típica e quantas horas de gravação o setor tem no total. Responde P11 e P31.
- Se a SEMEC ou outro setor já tem scanner com alimentador automático e leitor de DVD (modelo e se pode ceder). É a condição do custo zero (“como é provável”, diz o projeto).
- Se a SMTI já foi consultada, mesmo de forma informal: com quem, quando e o que foi dito. Se há máquina virtual disponível, com AVX2 visível, memória e espaço em disco, e qual é a política de backup. Responde P09, P64 e P65.
- Que versão do SEI a Prefeitura usa e se a SMTI pretende instalar o módulo SEI IA (exige SEI 5.0.5). Não confirmei isso. Responde P38.
- Quem é o encarregado de dados (DPO) da Prefeitura. O manual de níveis de acesso cita uma equipe “DPO/SMTI”; confirme o nome do setor e o contato.
- Se Porto Velho tem Arquivo Público Municipal ou outra instituição arquivística, comissão de avaliação de documentos, plano de classificação e tabela de temporalidade em vigor. Não confirmei nenhum decreto municipal sobre isso: a busca só achou um edital de 2016 com lotação no “Arquivo Público Municipal” e uma portaria da SEMAD de 2022 (e-TCDF) que menciona “Tabela de Temporalidade”. Responde P17 e P21.
- A data exata do fim do seu estágio (a Lei 11.788, art. 11, limita a dois anos na mesma parte concedente) e se os seis meses do cronograma cabem nela. Responde P12.
- Nome e cargo do supervisor do projeto e o que ele fará na Feira (art. 13, III: apoiar a apresentação). Combine quem opera a tela e quem responde a perguntas sobre o setor.
- Quem do DGEO faria a digitalização e a revisão, com quantas horas por semana. O projeto atribui essa tarefa ao DGEO sem dizer quantas pessoas. Responde P26 e P27.
- Um caso real e anônimo de busca demorada no setor (o que se procurava, mais ou menos quanto tempo levou, se foi achado), sem expor pessoas. Vale mais que o cenário de 32 h. Responde P04.
- Se você já rodou alguma ferramenta (Whisper, Tesseract, OCRmyPDF) em algum material de teste: o quê, onde e com que resultado. Só cite se for verdade. Responde P03.
- O que exatamente existia do protótipo em 25/11/2026, quando o projeto foi entregue, e o que foi feito depois. O projeto diz “Um protótipo navegável já demonstra a experiência de busca”; se perguntarem, responda com a verdade sobre o que é a Figura 2 e o que é o arquivo clicável.
- Se você usou ferramentas de IA para escrever o projeto, o deck ou o protótipo, para responder com honestidade a P55 (declaração de caráter autoral; art. 67, II).
- Data, horário, local e formato da Feira (o Edital diz 10/12 e a Instrução SEMAD diz 09/12), se há tempo fixo de fala ou avaliação por estande, se haverá projetor ou TV e de que tipo, tomada e mesa, e a autorização prévia dos recursos que vai levar (art. 29, § 1º).
- Se as reuniões gravadas contêm dados sensíveis ou sigilosos (por exemplo, processos judiciais ou dados de cidadãos), para dizer que níveis de acesso o acervo terá.
- Treinar no protótipo a troca de perfis (Servidor de outro setor · Público, Restrito e Sigiloso), a pergunta do IPTU, a aba Auditoria e o DVD 031 (perda registrada). Responde P23, P34, P52 e P53.
- Saber dizer em uma frase de onde vem cada número do deck: 32 °C e 2 a 10 anos (CCI, Iraci); 35,8 °C (INMET, inverno de 2024, ar externo); −80% e 100% (metas do Quadro 4); 32 h (cenário ilustrativo); até R$ 3,4 mil (Tabela 1, estimativa a cotar); 6 meses (Quadro 2); 1 caixa e 10 DVDs (piloto da Etapa 1).
