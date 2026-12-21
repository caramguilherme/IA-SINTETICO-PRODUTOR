# As fontes do prompt da DM com o joao (Sargento), joao00527 (21/12/2026)

O arquivo de conferência da regra 1.9b para o texto entre os marcadores COLAR de `PROMPT-DM-JOAO-SARGENTO-21-12.md`.

    python3 -I ferramentas-painel/conferir_fatos.py MATERIAIS-DMS-COLADAS/prompts/PROMPT-DM-JOAO-SARGENTO-21-12.md --fontes MATERIAIS-DMS-COLADAS/prompts/PROMPT-DM-JOAO-SARGENTO-21-12-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## regioes
pedido: Me entregue: || FIM

## abrir
doc: Abra o Discord no navegador e entre na conversa privada (mensagem direta) com o joao (usuário joao00527; no servidor MVM Legacy ele aparece como "joao").
fonte: FATOS-DO-ALUNO.md
trecho: **joao (Sargento) (joao00527)**
fonte: MATERIAIS-DMS-COLADAS/2026-12-21-joao-sargento.txt
trecho: 5. joao — 16/12/2026 15:46
pedido: o aluno, 21/12: "preciso de um prompt pra ler a conversa do joao (joao00527)".

## ler
doc: Leia a conversa a partir da mensagem logo depois desta, até a última de agora, sem pular mensagem:
pedido: "do dia 16/12 as 19h31 em diante, pq tem bastante msg, audio, imagem, links etc".

## a última
doc: - a última que eu já tenho: joao, 16/12/2026 às 19h31, "sempre uso copy que ja viralizou, só melhoro elas com oque eu acho melhor mano" (ela fica de fora).
fonte: MATERIAIS-DMS-COLADAS/2026-12-21-joao-sargento.txt
trecho: 12. joao — 16/12/2026 19:31
trecho: sempre uso copy que ja viralizou, só melhoro elas com oque eu acho melhor mano
nota: a última mensagem salva dele; o aluno pediu "de 16/12 as 19h31 em diante".

## conferir
doc: Como conferir: veja cada mensagem colada na anterior na tela do Discord, sem buraco, do ponto de partida até a última.
fonte: HISTORICO-DISCORD/PROMPT-LEITURA-46-21-12.md
trecho: Como conferir: veja cada mensagem colada na anterior na tela do Discord, sem buraco, do ponto de partida até a última.

## o md
doc: 1. Um arquivo .md com a conversa inteira do período, na ordem: um título por dia ("## dd/mm/aaaa") e, em cada mensagem, "**HHhMM · Nome**" e o texto igual, sem resumir. Horário de Brasília. "Guilherme" sou eu. Links escritos por extenso, exatamente como aparecem. Mensagem encaminhada: escreva "(encaminhada)" e de quem é, se o Discord mostrar.
fonte: MATERIAIS-PRINTS-DMS-17-12/conversa-th_16-12_15h30_a_17-12.md
trecho: Horário de Brasília. "Guilherme" é você.
nota: o "1." é a ordem; o formato é o da conversa do th de 17/12, que a ficha e o achar_audios.py leem.

## os áudios
doc: 2. Os áudios: baixe o arquivo de cada mensagem de voz (dos dois lados). No .md, no lugar da mensagem, escreva "Áudio: <nome do arquivo> (<duração>)". Dê a cada arquivo um nome com a data, a hora e o autor da mensagem.
pedido: "tem bastante msg, audio, imagem, links etc"; o 2p do CONTATOS (os áudios baixados e transcritos aqui).
nota: o "2." é a ordem.

## as imagens
doc: 3. As imagens e os outros anexos: baixe cada um e, no .md, descreva o que mostra e transcreva todo texto e número que aparecer.
pedido: o jeito das leituras do Discord.
nota: o "3." é a ordem.

## o zip
doc: 4. Um arquivo .zip com todos os áudios, imagens e anexos baixados.
pedido: o jeito das leituras.
nota: o "4." é a ordem.

## o resumo
doc: 5. Um resumo curto: o período lido, quantas mensagens, quantos áudios (com a duração de cada) e quantas imagens, e o que não deu para baixar e por quê.
pedido: o jeito das leituras.
nota: o "5." é a ordem.

## só copiar
doc: Só copiar: não responder, não mandar nenhuma mensagem, não reagir, não clicar em link nem entrar em site.
pedido: a regra das leituras (só copiar).

## como baixar
doc: Como baixar, sem depender de mim: não use o botão de baixar do Discord nem a janela "Salvar como" do computador (eu não vou estar aqui para clicar em salvar). Pegue o endereço de cada arquivo na própria página do Discord (o link do anexo, inteiro, com o "?ex=...&is=...&hm=..."), baixe pelo seu ambiente (Python na sua sandbox) ou, se não der, leia o arquivo na própria página com fetch e passe o conteúdo em base64 para a sandbox; junte tudo no .zip lá e me entregue o .zip pronto. Se a janela de salvar do computador abrir, feche e use esse caminho.
pedido: o aluno, 21/12 ~17h30: "o claude fica abrindo minha pasta de downloads e eu tenho que clicar pra salvar… o claude que tem que baixar e salvar no zip, e nao depender de mim"; o jeito é o da skill leitura-discord-mvm (ferramentas-painel/skills/leitura-discord-mvm/SKILL.md, o passo das imagens: a URL assinada, o Python da sandbox ou o fetch em base64).
