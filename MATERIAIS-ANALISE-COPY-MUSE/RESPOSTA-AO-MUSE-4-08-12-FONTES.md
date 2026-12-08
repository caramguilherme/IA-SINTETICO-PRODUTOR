# As fontes da 4ª resposta sugerida ao Muse (08/12/2026 ~00h55)

O arquivo de conferência da regra 1.9b para o texto entre os marcadores COLAR de `RESPOSTA-AO-MUSE-4-08-12.md`. O que o Muse disse vem dos documentos dele, guardados como vieram (`RESPOSTA-MUSE-07-12-DOCUMENTOS/09` e `RESPOSTA-MUSE-08-12-DOCUMENTOS/19` a `22`); são textos dele, não meus. A mentoria de 13/10 vem da transcrição em `TRANSCRICOES/`.

A conferência:

    python3 -I ferramentas-painel/conferir_fatos.py MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-AO-MUSE-4-08-12.md --fontes MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-AO-MUSE-4-08-12-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## regioes
pedido: Não precisa me mandar os documentos de novo || FIM

## abertura
doc: Recebi os quatro: a copy do nora92 corrigida, o documento das copies v2, o plano com as datas andando e o consolidado. Conferi os quatro contra o documento das copies v1 e contra as regras.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/19-copy-nora92-corrigida-08-12.md
trecho: nora92 — copy corrigida — 08/12/2026 (Dia 1)
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/20-copies-de-venda-v2-08-12.md
trecho: Copies de venda reescritas — nora92 a nora97 — v2 corrigida 08/12/2026
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/21-plano-datas-andando-08-12.md
trecho: Plano revisado — Avatar GC — 08/12/2026 (datas andando)
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/22-aulas-13-consolidado-final-08-12.md
trecho: As 13 aulas — consolidado final — 07/12/2026
nota: a conferência inteira está no CONFERENCIA-RESPOSTA-MUSE-08-12.md (o diff do 20 contra o 09 e o checador das regras do Muse nos 48 takes).

## a pergunta dele
doc: A sua pergunta: o nora92 ainda não foi ao ar. O Dia 1 é o dia em que ele for, e eu te aviso o dia.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-CONVERSA.md
trecho: Uma dúvida só, que muda as datas: o nora92 foi ao ar ontem às 22h?
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/21-plano-datas-andando-08-12.md
trecho: Dia 1 é o dia em que o nora92 for ao ar.
fonte: CLAUDE.md
trecho: nenhum dos 13 saiu, e os 13 painéis dizem "horário a combinar (você me avisa antes de postar)"
nota: o aluno escolheu a copy do nora92 em 08/12 ~00h05 ("2- A DO DOCUMENTO 9 DO MUSE"), e o painel com ela ainda não existe; a decisão de 04/12 ~20h45 ("quando der eu faço e te mando, e ai a gente mexe nos horarios").

## aprovadas
doc: A copy do nora92 e as copies v2 estão aprovadas como estão. Os 48 takes e as frases do Facebook e do Story passam nas regras, e só mudou o que você listou.
contar: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/20-copies-de-venda-v2-08-12.md || ^T0\d \(\d+ palavras\) || ^T0[1-8] \(\d+ palavras\) = 48 de 48
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-CONVERSA.md
trecho: Os 48 takes conferidos por script
nota: o checador das regras do Muse (10.13 e 3.3: até 22 palavras, sem dois-pontos, sem palavra de conteúdo repetida entre 2 frases do take, sem abertura curta antes da vírgula; a contagem de cada take) rodou nos 48 takes, nas 12 frases do Facebook e nos 6 Stories do documento 20 e no documento 19: nenhum erro, e a contagem declarada bate em todos. O diff do 20 contra o 09 mostra só o T03, o T06 e o T07 do nora92 com a 1ª carta, o T01, o T03, o T06 e o topo do nora93, o T03 e o T06 do nora94 ao nora97, a chama do T03 do nora93, do nora94 e do nora97, o topo do nora95 e os totais (a seção 2 da conferência). A copy é a decisão do aluno de 08/12 ~00h05; as v2 do nora93 ao nora97 esperam a decisão dele (a seção 5 da conferência).

## o título dos acertos
doc: Quatro acertos no plano e na copy do nora92:
sem-fato: o título da lista.

## 1. os dias da semana
doc: 1. Os dias da semana da tabela estão um dia errados: 08/12 é terça, não segunda. Tira o dia da semana e deixa só do Dia 1 ao Dia 7: a data do Dia 1 é a que eu te avisar.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/21-plano-datas-andando-08-12.md
trecho: Exemplo, se o Dia 1 for hoje, seg 08/12:
trecho: Dia 7: vencedores dos Dias 1–2, às 22h e à 01h
fonte: CLAUDE.md
trecho: 08/12 (terça): lua nova em Sagitário, 21h51
nota: o `date -d 2026-12-08` dá "Tue" (terça); o 14/12 é segunda.

## 2. o Facebook do nora92
doc: 2. O Facebook do nora92: no documento da copy, está "Hook só na versão A, com a capela". No Dia 1 vale o plano: A com o hook silencioso, B com o hook em J-cut e C sem hook.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/19-copy-nora92-corrigida-08-12.md
trecho: Hook só na versão A, com a capela.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/21-plano-datas-andando-08-12.md
trecho: Dia 1 — nora92 (voz, no Facebook; Instagram uma vez só)
trecho: Facebook: teste A/B do nora92. A = hook silencioso, B = hook em J-cut, C = sem hook.
nota: o A, o B e o C são a minha proposta de 07/12 (o silencioso × o J-cut no teste A/B do Face, com o C sem hook), aceita por ele.

## 3. o nora97 do Dia 6
doc: 3. O nora97 do Dia 6 está como "2ª rodada", mas a 1ª rodada dele é o controle. No Dia 6, o nora97 vai com a copy nova do documento v2, pela primeira vez. O controle fica só no Dia 2, como você escreveu.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/21-plano-datas-andando-08-12.md
trecho: Dia 6: nora95 às 22h + nora97 à 01h (2ª rodada).
trecho: Dia 2, 01h do dia seguinte — nora97, controle do corpo da maioria.
trecho: Por 1 dia só, para medir — não para adotar.
nota: a minha recomendação (a seção 3 da conferência): repetir o controle no Dia 6 poria a ameaça no ar uma 2ª vez, o que o aluno não decidiu; o custo é que a comparação copy nova × corpo da maioria fica com 1 dia só.

## 4. o Dia 7
doc: 4. O Dia 7: os "vencedores dos Dias 1–2" podem pôr o controle, com a ameaça, no ar de novo. Deixa o Dia 7 em aberto no plano: eu decido o que vai nele com a leitura da semana.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/21-plano-datas-andando-08-12.md
trecho: Dia 7: vencedores dos Dias 1–2, às 22h e à 01h, + dois aquecimentos (evitar o cenário dos vencedores).
trecho: Corpo: o corpo da maioria como foi ao ar no nora81 — ameaça + 7 minutos, sem loteria.
fonte: REGRAS-DA-NORA.md
trecho: **Um vencedor só vira a base depois de ganhar 2 vezes.**
nota: o "Dias 1–2" é o do Muse; o Dia 1 tem 1 vídeo só no Instagram, e o vencedor do Dia 2 pode ser o controle.

## a aula 2
doc: O consolidado: na aula 2, o primeiro mentorado é o Gabriel, e o segundo, o Daniel, não eu: tira essa pendência.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/22-aulas-13-consolidado-final-08-12.md
trecho: "Guilherme" da aula 2 é ele? Não confirmado.
fonte: TRANSCRICOES/2026-10-13-mentoria-individual-gustavo.md
trecho: [0:02:38] Vamos ver. Gabriel está entre nós, está.
trecho: [0:29:18] aí depois eu chamo o próximo, que é o Daniel
ocorrencias: TRANSCRICOES/2026-10-13-mentoria-individual-gustavo.md || (?i)guilherme = 1
nota: a única ocorrência de "Guilherme" na transcrição é a do cabeçalho que eu escrevi ("e não um "Guilherme""); a fala não tem nenhuma.

## o fim
doc: Não precisa me mandar os documentos de novo: acerta esses pontos nos seus arquivos.
pedido: o pedido.
