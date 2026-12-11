# As fontes da 10ª mensagem ao Muse (11/12/2026 ~00h45)

    python3 -I ferramentas-painel/conferir_fatos.py MATERIAIS-ANALISE-COPY-MUSE/MENSAGEM-AO-MUSE-10-11-12.md --fontes MATERIAIS-ANALISE-COPY-MUSE/MENSAGEM-AO-MUSE-10-11-12-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## abertura
doc: Conferi a sua auditoria. Quase tudo bate. Abaixo vão as correções e as respostas que eu tenho.
fonte: CLAUDE.md
trecho: a auditoria do Muse nos arquivos dele, conferida
trecho: **Erros que ele pôs nos arquivos dele:** (1)
trecho: (2) o "teto dos aquecimentos: 622 e 577"

## 1. a ferramenta
doc: 1. A ferramenta da aula de 07/12 (GS Focus Hub): eu postei o story, sim. Em 08/12 eu disse: "Eu já postei o Stories, mas ainda não recebi o acesso." Falta só o acesso chegar. Corrija os 3 lugares do arquivo da aula e o R25.
fonte: FATOS-DO-ALUNO.md
trecho: **A ferramenta do Gustavo, o GS Focus Hub (08/12/2026 ~16h10, o aluno):** "Eu já postei o Stories, mas ainda não recebi o acesso."
trecho: O story é o pedido da aula de 07/12
fonte: CLAUDE.md
trecho: o GS Focus Hub "NÃO postou o story" (3 lugares e o R25)

## 2. o teto dos aquecimentos
doc: 2. O teto dos aquecimentos não é mais 622 e 577. O aq09 fez 1.221 views no Instagram em 08/12, com a Índia em 39,3% e os EUA em 9,3%. Um aquecimento já passou de mil; o que pesou foi o público de fora. Corrija o B15 nos 2 arquivos.
csv: noraaq01-ig views = 622
csv: noraaq02-ig views = 577
csv: noraaq09-ig views = 1221
csv: noraaq09-ig postado ~ 08/12 18h08
csv: noraaq09-ig pais1 = India 39.3%
csv: noraaq09-ig pais2 = United States 9.3%
fonte: CLAUDE.md
trecho: (2) o "teto dos aquecimentos: 622 e 577" (A24, B15)
nota: "nos 2 arquivos" e o "B15" são os da auditoria dele (o intake e o modelo de métricas, A24).

## R5
doc: - R5: a planilha de métricas fica com o outro assistente; os números chegam a você pelas minhas mensagens. Você não precisa do arquivo.
fonte: CLAUDE.md
trecho: R5, o CSV é o nosso `METRICAS-NORA.csv` (os números vão por mim)

## R21
doc: - R21: o aq03 e o aq07 ainda não foram ao ar.
csv: contagem todas 01/12..11/12 id~noraaq03 = 0
csv: contagem todas 01/12..11/12 id~noraaq07 = 0
fonte: CLAUDE.md
trecho: R21, o aq03 e o aq07 não foram ao ar

## R22
doc: - R22: o story do nora92 foi às ~18h de 08/12. No Facebook, o 1º teste A/B do nora92 começou às 01h55 e foi encerrado às 05h54; o 2º foi criado por volta das 11h30 e encerrou às 18h15 de 09/12.
csv: nora92-ig obs ~ O story do nora92 foi postado em 08/12 ~18h
fonte: FATOS-DO-ALUNO.md
trecho: o 1º, "nora92 hook A B C", de 01h55, foi encerrado às 05:54
trecho: foi criado ~11h30 ("há 4 horas")
trecho: o fim passou de 16:15 para 18:15
trecho: **O aluno (~17h30): "Esperar até 18h15".**
csv: nora92-fb postado ~ 09/12 01h55
