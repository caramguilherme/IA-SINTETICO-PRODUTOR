# As fontes do prompt da DM inteira com a Larissa vilaca (21/12/2026)

O arquivo de conferência da regra 1.9b para o texto entre os marcadores COLAR de `PROMPT-DM-LARISSA-21-12.md`.

    python3 -I ferramentas-painel/conferir_fatos.py MATERIAIS-DMS-COLADAS/prompts/PROMPT-DM-LARISSA-21-12.md --fontes MATERIAIS-DMS-COLADAS/prompts/PROMPT-DM-LARISSA-21-12-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## regioes
pedido: Me entregue: || FIM

## abrir
doc: Abra o Discord no navegador e entre na conversa privada (mensagem direta) com a Larissa vilaca (usuária larissavilaca).
fonte: MATERIAIS-DMS-COLADAS/2026-12-21-larissa-vilaca-perfil.png
nota: o print do perfil mandado pelo aluno: "Larissa vilaca" e, embaixo, "larissavilaca".
pedido: o aluno, 21/12: "prompt pra ler a conversa toda com ela".

## ler
doc: Leia a conversa inteira, da primeira mensagem até a última de agora, sem pular mensagem.
pedido: "a conversa toda com ela".

## conferir
doc: Como conferir: veja cada mensagem colada na anterior na tela do Discord, sem buraco, da primeira até a última.
fonte: HISTORICO-DISCORD/PROMPT-LEITURA-46-21-12.md
trecho: Como conferir: veja cada mensagem colada na anterior na tela do Discord, sem buraco, do ponto de partida até a última.

## o md
doc: 1. Um arquivo .md com a conversa inteira do período, na ordem: um título por dia ("## dd/mm/aaaa") e, em cada mensagem, "**HHhMM · Nome**" e o texto igual, sem resumir. Horário de Brasília. "Guilherme" sou eu. Links escritos por extenso, exatamente como aparecem. Mensagem encaminhada: escreva "(encaminhada)" e de quem é, se o Discord mostrar.
fonte: MATERIAIS-PRINTS-DMS-17-12/conversa-th_16-12_15h30_a_17-12.md
trecho: Horário de Brasília. "Guilherme" é você.
nota: o "1." é a ordem; o formato é o da conversa do th de 17/12, que a ficha e o achar_audios.py leem.

## os áudios
doc: 2. Os áudios: baixe o arquivo de cada mensagem de voz (dos dois lados). No .md, no lugar da mensagem, escreva "Áudio: <nome do arquivo> (<duração>)". Dê a cada arquivo um nome com a data, a hora e o autor da mensagem.
pedido: "a conversa toda com ela" (com os áudios, como nas outras DMs); o 2p do CONTATOS (os áudios baixados e transcritos aqui).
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
pedido: o aluno, 21/12 ~11h11: "o claude fica abrindo minha pasta de downloads e eu tenho que clicar pra salvar… o claude que tem que baixar e salvar no zip, e nao depender de mim"; o jeito é o da skill leitura-discord-mvm (ferramentas-painel/skills/leitura-discord-mvm/SKILL.md, o passo das imagens: a URL assinada, o Python da sandbox ou o fetch em base64).
