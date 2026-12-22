# As fontes da 2ª resposta sugerida ao Muse (07/12/2026 ~15h45)

O arquivo de conferência da regra 1.9b para o texto entre os marcadores COLAR de `RESPOSTA-AO-MUSE-2-07-12.md`. O que o Muse disse vem da conversa e do plano dele, guardados como vieram (`RESPOSTA-MUSE-07-12-CONVERSA-4.md` e `RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md`), e do documento das copies (`09-…`); são textos dele, não meus.

A conferência:

    python3 -I ferramentas-painel/conferir_fatos.py MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-AO-MUSE-2-07-12.md --fontes MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-AO-MUSE-2-07-12-FONTES.md --entre "<os 2 marcadores COLAR do texto>" --mutar

## regioes
pedido: O que eu preciso agora: || FIM

## abertura
doc: Recebi o plano revisado. Pode aplicar agora as correções no documento das copies e me mandar o documento inteiro, já corrigido: o Dia 2 é amanhã.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md
trecho: Dia 2 — ter 08/12: nora93 às 22h + nora97 à 01h de 09/12.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-CONVERSA-4.md
trecho: Quer que eu já aplique essas três correções pequenas no documento das copies, ou deixa pra quando for gravar cada um?
nota: hoje é 07/12 (seg); o Dia 2 é ter, 08/12.

## o título
doc: Antes, cinco ajustes:
sem-fato: o título da lista.

## 1. a chama
doc: 1. A chama da vela: você diz que tirou, mas no documento que eu tenho ela ainda está na "Ação na tela" do nora93, do nora94 e do nora97. Confere na versão que você mandar.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-CONVERSA-4.md
trecho: tirei também o "a chama da vela fica mais firme" das copies
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/09-copies-de-venda-reescritas-nora92-a-nora97.md
trecho: Ação na tela: ela vira a primeira carta devagar; a chama da vela fica mais firme.
trecho: Ação na tela: ela vira a carta; a chama da vela fica mais firme.
ocorrencias: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/09-copies-de-venda-reescritas-nora92-a-nora97.md || chama da vela fica mais firme = 3
contar: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/09-copies-de-venda-reescritas-nora92-a-nora97.md || ^nora9\d — || chama da vela fica mais firme = 3 de 6
nota: no documento 09, as 3 estão nas linhas 96 (o bloco do nora93, das linhas 88 a 111), 120 (o nora94, 112 a 135) e 193 (o nora97, de 185 ao fim).

## 2. o T03 igual
doc: 2. O T03 do nora92 e o do nora97 são iguais, palavra por palavra: "Stay with me for a few seconds, and I will show you the first card tonight." Se o nora93, o nora95 e o nora96 copiarem esse começo, os seis abrem o T03 do mesmo jeito. O do nora92 fica; varia o começo no nora93, no nora95, no nora96 e no nora97, sempre com mais de 3 palavras antes da vírgula.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/09-copies-de-venda-reescritas-nora92-a-nora97.md
trecho: T03 (16 palavras) — Interesse, venda de visualização: "Stay with me for a few seconds, and I will show you the first card tonight."
ocorrencias: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/09-copies-de-venda-reescritas-nora92-a-nora97.md || Stay with me for a few seconds, and I will show you the first card tonight = 2
trecho: T03 (17 palavras) — Interesse, venda de visualização: "Stay with me for a few seconds, and I will show you why this card appeared tonight."
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md
trecho: T03 do nora93, do nora95 e do nora96: "Stay with me," no começo
trecho: Trocar pelo formato do nora92: "Stay with me for a few seconds, and…".
fonte: REGRAS-DA-NORA.md
trecho: nenhuma abertura de até 3 palavras sozinha antes da vírgula
nota: as 2 iguais estão nas linhas 71 (o nora92) e 192 (o nora97) do documento 09; o T03 do nora94 (linha 119) já começa com "Stay with me for a few seconds, and", então, com a troca do plano, os 6 abririam o T03 igual.

## 3. o topo do Dia 3
doc: 3. O topo com dinheiro do Dia 3 já existe: é o dos painéis. O do nora95 é "THREE SIGNS. BIG MONEY. SAY NOTHING."; o do nora94 é "YOUR BEST DECEMBER. KEEP IT SECRET.", igual no seu documento, sem dinheiro. No Dia 3, o nora94 vai com o topo sem dinheiro e o nora95 com o topo do painel: não precisa escrever topo novo. Os hooks dos dois ficam como nos painéis, que mostram dinheiro: um hook sem dinheiro pede clipes novos.
fonte: arquivo/paineis/scripts/dia-0312/build_mineracao_0312.py
trecho: texto='THREE SIGNS. BIG MONEY. SAY NOTHING.',
trecho: texto='YOUR BEST DECEMBER. KEEP IT SECRET.',
trecho: 'o close dos galhos: cada galho é feito de maços de notas de 100; a mão dela entre eles', 'a mão dela passa nos maços', dinheiro=True),
trecho: 'She pulls a thick banded bundle of hundred-dollar bills out of the hole.', 'the rustle of paper bills',
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/09-copies-de-venda-reescritas-nora92-a-nora97.md
trecho: Texto do topo, só no Insta e só durante o hook: "YOUR BEST DECEMBER. KEEP IT SECRET."
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md
trecho: Dia 3 — qua 09/12: nora94 às 22h + nora95 à 01h de 10/12.
trecho: Antes do Dia 3, escrever um topo com dinheiro (ou o teste cai).
nota: o 100 da fonte é o das notas no gerador (não está no texto). O hook do nora94 (a árvore de maços) e o do nora95 (o rodapé com os maços) mostram dinheiro nos painéis; o hook sem dinheiro seria outro, com clipes novos.

## 4. os aquecimentos
doc: 4. Os aquecimentos: o aq08 não entra em dia nenhum, e o aq06 entra em três (os Dias 3, 5 e 6). Troca: no Dia 5, aq05 + aq07; no Dia 6, aq06 + aq08. Os cenários continuam fora do dia da venda, cada aquecimento vai no máximo duas vezes, e o painel do aq08 já está pronto: é um a menos para gerar de novo.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md
trecho: Dia 3 — qua 09/12: nora94 às 22h + nora95 à 01h de 10/12. Aquecimentos: aq05 + aq06.
trecho: Dia 5 — sex 11/12: nora94 às 22h + nora96 à 01h de 12/12 (2ª rodada). Aquecimentos: aq06 + aq07.
trecho: Dia 6 — sáb 12/12: nora95 às 22h + nora97 à 01h de 13/12 (2ª rodada). Aquecimentos: aq06 + aq04.
trecho: aq03 = nora96; aq04 e aq08 = nora94; aq05 = nora93 e nora97; aq06 = nora92; aq07 e aq09 = nora95.
ocorrencias: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md || Aquecimentos[^:\n]*: (aq08|aq0\d \+ aq08) = 0
ocorrencias: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md || Aquecimentos[^:\n]*: (aq06|aq0\d \+ aq06) = 3
fonte: CLAUDE.md
trecho: aq08 https://claude.ai/artifact/16ipgqEgj72gmSTeNWuUzn
trecho: **Os 13 painéis estão prontos nos mesmos links (06/12 ~17h10):**
nota: a semana com a troca: D1 aq03 + aq09; D2 aq04 + aq07; D3 aq05 + aq06; D4 aq09 + aq03; D5 aq05 + aq07; D6 aq06 + aq08. Os cenários: no D5 (nora94 e nora96), o aq05 é do nora93 e do nora97 e o aq07 é do nora95; no D6 (nora95 e nora97), o aq06 é do nora92 e o aq08 é do nora94. As vezes: aq03 2, aq04 1, aq05 2, aq06 2, aq07 2, aq08 1, aq09 2 (12 posts, 5 gerados de novo); no plano do Muse, aq06 3 e aq08 0 (12 posts, 6 gerados de novo).
conta: 2 + 1 + 2 + 2 + 2 + 1 + 2 = 12
conta: 12 - 7 = 5

## 5. o nora96
doc: 5. No Dia 5, a 2ª rodada é só do nora94: o nora96 vai pela primeira vez.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md
trecho: Dia 5 — sex 11/12: nora94 às 22h + nora96 à 01h de 12/12 (2ª rodada).
trecho: Dia 3 — qua 09/12: nora94 às 22h
ocorrencias: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md || \* Dia [^\n]*nora96 = 1
nota: o nora96 só aparece num dia da semana (o Dia 5); o nora94 vai no Dia 3 e de novo no Dia 5.

## o controle do Dia 2
doc: O controle com ameaça do Dia 2 ainda é decisão minha: te aviso antes de amanhã.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md
trecho: O controle com ameaça só pode ir no Instagram
trecho: Dia 2 — ter 08/12
fonte: CLAUDE.md
trecho: (5) o controle com ameaça do Dia 2, só no Insta
nota: a decisão (5) espera o aluno.

## o pedido: o documento
doc: - O documento das copies inteiro, com as suas três correções e as dos itens 1 e 2.
pedido: itens 1 e 2

## o pedido: o plano
doc: - O plano com as trocas dos itens 3, 4 e 5.
pedido: itens 3, 4 e 5
