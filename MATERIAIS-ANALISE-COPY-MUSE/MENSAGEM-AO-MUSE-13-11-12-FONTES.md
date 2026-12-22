# As fontes da 13ª mensagem ao Muse (11/12/2026 ~11h35)

    python3 -I ferramentas-painel/conferir_fatos.py MATERIAIS-ANALISE-COPY-MUSE/MENSAGEM-AO-MUSE-13-11-12.md --fontes MATERIAIS-ANALISE-COPY-MUSE/MENSAGEM-AO-MUSE-13-11-12-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## abertura
doc: Os números que fecharam e que faltavam para você, o que vi da Página e uma regra nova no Facebook.
sem-fato: a abertura

## 1. aq04
doc: 1. aq04 (09/12, 23h47), final com ~35h45:
csv: noraaq04-ig postado ~ 09/12 23h47
csv: noraaq04-ig obs ~ FINAL 11/12 ~11h30 (~35h45)
doc: - Instagram: 790 views, 5 seguidores, 50 curtidas, 9 comentários, 7 salvos e 4 compartilhamentos. Retenção: 41% aos 3 s, 22% aos 8 s e 15% aos 15 s. Países: Índia 41,6% e EUA 18,6%.
csv: noraaq04-ig views = 790
csv: noraaq04-ig follows = 5
csv: noraaq04-ig likes = 50
csv: noraaq04-ig comentarios = 9
csv: noraaq04-ig salvos = 7
csv: noraaq04-ig compart = 4
csv: noraaq04-ig ret3s = 41
csv: noraaq04-ig obs ~ 3 s 41%, 8 s 22%, 15 s 15% (o aluno)
csv: noraaq04-ig pais1 = India 41.6%
csv: noraaq04-ig pais2 = United States 18.6%
doc: - Facebook: 71 views, 1 seguidor, 31% aos 3 s, média de 9 s, 80,3% com 45 anos ou mais. O gráfico parou em ~70 umas 5 h depois do post.
csv: noraaq04-fb views = 71
csv: noraaq04-fb follows = 1
csv: noraaq04-fb ret3s = 31
csv: noraaq04-fb tempo = 9
csv: noraaq04-fb nota_face ~ (45+ 80,3%)
csv: noraaq04-fb nota_face ~ a linha deste post parada em ~70 desde ~5 h

## 2. Facebook hoje
doc: 2. Facebook hoje (~11h20, parciais): o nora93 com 39 views e o nora98 com 26.
csv: nora93-fb obs ~ 11/12 ~11h20 (~11h30; Biblioteca, parcial): 39 views
csv: nora98-fb obs ~ 11/12 ~11h20 (~9 h; Biblioteca, parcial): 26 views

## 2b. os aquecimentos antigos
doc: Os aquecimentos antigos seguiram subindo: o aq02 está em 531 (tinha 248 com 24 h) e o aq09 em 773.
csv: noraaq02-fb obs ~ 531 views
csv: noraaq02-fb obs ~ (cresceu depois das 24 h: era 248)
csv: noraaq09-fb obs ~ 773 views

## 3. a Página
doc: 3. A Página não tem punição. Vi hoje: a Recomendação da Página está "Recomendável", e o Status da Página diz "Não há problemas na Página", sem violação e com a conta "Sem restrições".
fonte: FATOS-DO-ALUNO.md
trecho: **Recomendação da Página de novo (11/12/2026 ~11h25, print do aluno; `MATERIAIS-PRINTS-METRICAS-11-12/face-recomendacao-da-pagina.png`): "Recomendável"**
trecho: **Status da Página de novo (11/12/2026 ~11h30, print do aluno; `MATERIAIS-PRINTS-METRICAS-11-12/face-status-da-pagina.png`):** igual ao de 05/12: "Não há problemas na Página"; "Boa notícia: nenhuma violação para mostrar"; Status da conta "Sem restrições"

## 4. o ajuste da leitura
doc: 4. Um ajuste na leitura "aquecimento distribui, venda não": no Instagram vale (o aq04 fez 790 postado à noite). No Facebook, não: o aq04 da noite também parou em 71, e os 2 aquecimentos que passaram de 500 foram postados de dia (o aq02 às 14h44 e o aq09 às 18h06). E o ritmo caiu: de 23/11 a 01/12 foram 22 posts no Facebook; de 02/12 a 11/12, 9. Por isso os aquecimentos de hoje vão à tarde (o aq05 às 14h e o aq06 às 17h, nas 2 redes), com 1 story só no Dia 3, como combinamos.
csv: noraaq04-ig views = 790
csv: noraaq04-fb views = 71
fonte: METRICAS-NORA-LEIA.md
trecho: Os 2 aquecimentos de dia (aq02 14h44, aq09 18h06) foram os que passaram de 500 depois
csv: contagem fb 23/11..01/12 = 22
csv: contagem fb 02/12..11/12 = 9
fonte: CLAUDE.md
trecho: **Depois, ao Muse (colado pelo aluno às ~11h30): o aq05 às 14h e o aq06 às 17h**
trecho: e 1 story só no Dia 3 ("eu vou postar um story só, não dois")

## 5. a regra nova no Facebook
doc: 5. Regra nova no Facebook (11/12): nada de pedir para comentar uma palavra ("Comment eight eight eight", "Comment amen"). Outros alunos tiveram Páginas suspensas por "engajamento não autêntico" por causa disso. No lugar, uma pergunta de escolha com os desejos do quiz. Atualize nas copies v2 o take do pedido no Facebook e a legenda do Facebook:
fonte: REGRAS-DA-NORA.md
trecho: **[11/12 ~10h30, decisão do aluno: no Face, nada de pedir para comentar uma palavra ("Comment 888…", "Comment amen…"); no lugar, uma pergunta de escolha com os desejos do quiz.**
trecho: O porquê: a 42ª leitura (Páginas suspensas por "engajamento não autêntico" pelo pedido de palavra
doc: - nora94: "Tell me below what your new chapter needs most, love, money, peace or purpose."
doc: - nora95: "Tell me in the comments what your heart wants first, love, money, peace or purpose."
doc: - nora96: "What would you make room for first, love, money, peace or purpose? Tell me below."
doc: - nora97: "Which one is your heart quietly asking for, love, money, peace or purpose? Tell me below."
fonte: arquivo/paineis/scripts/dia-0812/build_muse_0812.py
trecho: 'nora94': 'Tell me below what your new chapter needs most, love, money, peace or purpose.',
trecho: 'nora95': 'Tell me in the comments what your heart wants first, love, money, peace or purpose.',
trecho: 'nora96': 'What would you make room for first, love, money, peace or purpose? Tell me below.',
trecho: 'nora97': 'Which one is your heart quietly asking for, love, money, peace or purpose? Tell me below.',
doc: Nos aquecimentos, muda a fala do último take, que vale nas 2 redes, sem "money" (aquecimento sem dinheiro):
fonte: REGRAS-DA-NORA.md
trecho: Nos aquecimentos (um vídeo só nas 2 redes), também a pergunta, sem "money" (aquecimento sem dinheiro)
doc: - aq05: "Follow me for more signs, and tell me what you want this new chapter to bring, love, peace or purpose."
doc: - aq06: "Follow me for your next message, and tell me what your heart needs most, love, peace or purpose."
doc: - aq07: "Follow me for more messages, and tell me which one you would welcome first, love, peace or purpose."
fonte: arquivo/paineis/scripts/dia-0812/build_muse_0812.py
trecho: 'Follow me for more signs, and tell me what you want this new chapter to bring, love, peace or purpose.'),
trecho: 'Follow me for your next message, and tell me what your heart needs most, love, peace or purpose.'),
trecho: 'Follow me for more messages, and tell me which one you would welcome first, love, peace or purpose.'),
