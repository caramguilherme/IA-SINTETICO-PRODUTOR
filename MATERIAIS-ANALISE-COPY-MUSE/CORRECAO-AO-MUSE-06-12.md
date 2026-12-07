# A correção ao Muse (06/12/2026 ~22h40)

> **O que o aluno perguntou (06/12, à noite, depois de mandar o documento):** "o hook visual do tsunami tinha fala durante ele?" e depois "o que mais tem de diferente do documento, que vc informou errado? e pq vc informou errado algo tão importante no documento? eu ja mandei o documento, o muse ja respondeu, e agora? voce nao pode ficar errando, eu ja cansei de falar. o que a gente faz agora?"

**Erro meu.** O `BRIEFING-PARA-O-MUSE-06-12.md` foi mandado com erros de fato. Eu conferi linha por linha, contra a planilha, a biblioteca de takes e as transcrições, as seções 0 a 8, 10 a 12 e 16 e 17. A seção 9 sai direto dos painéis. As citações das aulas (13 a 15) eu não reconferi palavra por palavra: elas vêm dos resumos já usados.

## Por que errei
- **O tsunami:** a frase veio do texto da outra IA de 05/12 (`PROMPT-ANALISE-COPY-05-12.md`, linhas 33 e 126: "hook de evento visual + fala"). Eu escrevi esse texto de memória, sem abrir a biblioteca de takes. No documento do Muse, eu copiei a frase e ainda piorei: virou "um evento visual com a fala por cima".
- **O resto:** ao montar o documento, eu conferi só os números que o aluno disse no chat (a seção 0b) e as copies, que saem dos geradores dos painéis. O histórico (as seções 1, 5, 6 e 16) eu trouxe do texto de 05/12 e dos meus resumos, sem abrir a planilha de novo.
  - Parte estava vencida: foi escrita antes de 28/11, antes do 2º empurrão do aq02 ou com uma leitura antiga.
  - Parte estava errada desde o começo: o tsunami, a loteria "nas 2 minerações inteiras" e o "nenhum hook desse estilo foi ao ar".
- **A regra quebrada:** a regra 0 do `CLAUDE.md` (buscar antes de afirmar qualquer fato). A trava do gerador conferia só as palavras proibidas, não os fatos.

## O que estava errado, com a fonte
| # | Onde (linha do documento) | O que dizia | O certo | A fonte |
|---|---|---|---|---|
| 1 | 43, 75, 226, 414, 1220 | o tsunami era "um evento visual com a fala por cima" | **mudo:** ~8 s em 2 clipes (a praia, a onda, o bunker), só com o som (a onda ou um riser) e o texto na tela desde o 1º quadro; a fala vinha depois do corte, em outra cena | `BIBLIOTECA-DE-TAKES.md`, 12/11 ("o riser termina no corte para a fala"); `arquivo/ferramentas-antigas/r0411/patch_nora48_49.py` ("No hook fica só o som da onda"); o texto da tela nos painéis do nora47, do nora50, do nora55 e do nora59 |
| 2 | 40 | "Nenhum hook desse estilo foi ao ar ainda." | hooks mudos antes da fala já foram ao ar: os rituais de 13 a 16/11 (3,7 a 4,8 s, riser e impacto, o sal e o café em 3 cortes, a moeda em 3), a canela no carro (6 cortes, 6,8 s) e o alçapão com São Miguel (2 tomadas, 6,6 s), os 2 com flash; Insta 122 a 159, Face 22 a 339. Nunca foi ao ar o estilo de 4 ou 5 cenas até um resultado escondido | o CSV (o `obs` do nora62 ao nora72) |
| 3 | 14, 77 | a última exceção da faixa foi o nora81; "28/11 a 03/12: tudo travou" | o pacote rodou em 6: o nora81 1.410, o nora82 146 (17h50, 12% de EUA), o nora83 615, o nora84 497, o nora85 114 e o nora86 186; a última exceção foi o nora84 (28/11), e o travamento começou em 29/11 | o CSV |
| 4 | 407, 412, 426, 427 | o F1, o A1 e o A2 "rodaram" até o nora81 | também do nora82 ao nora86 (o pacote) | o diário, 26 a 29/11 |
| 5 | 240, 1215 | o que tira da faixa são os compartilhamentos e os salvos (4 de 4) | não vale mais: o aq02 saiu (577) com 0 compartilhamento e 1 salvo; o nora90 ficou (168) com 2 e 2 | o CSV |
| 6 | 1206–1207 | "as 2 minerações inteiras usam a ameaça, a loteria e os 7 minutos; o nora81 tinha tudo isso" | 03/12: a loteria em 1 roteiro (2 contas), a ameaça em 4 de 5; 05/12: a loteria em 0 de 26, os 7 minutos em 14, a ameaça em 16 (e o "não ignore este sinal" em mais 3); o nora81 tinha a ameaça e os 7 minutos, sem a loteria | `TRANSCRICOES/2026-12-03-mineracao-8-videos.md`, `TRANSCRICOES/2026-12-05-mineracao-hooks-26-videos.md`, `arquivo/paineis/PAINEL-NORA81.html` |
| 7 | 1209 | "O hook mostra dinheiro em 4 dos 6." | 5 dos 6 (só o nora96 não) | `build_mineracao_0312.py` (os `dinheiro=True` dos planos) |
| 8 | 449 | "Os hooks visuais de 3 clipes" | 4 ou 5 clipes (o nora96, 2) | `build_mineracao_0312.py` (a regra 4c de 05/12) |
| 9 | 14, 248, 1229 | o Face "~50 a 340 desde 27/11" | desde 28/11, de 52 a 292; em 27/11, a variação do nora76-FACE fez 655 | o CSV |
| 10 | 217 | o nora76-VAR2711-FACE era "a mesma edição do nora76-FACE, repostada" | sem a ameaça e sem a data vencida, espelhada, matiz +5,6°, aproximada, 1,1x | `BIBLIOTECA-DE-TAKES.md`, "## nora76-VAR2711-FACE" |
| 11 | 920 (9c) | o mesmo corpo "entre 185 e 340 no Face" | de 52 (o nora90-FACE) a 339, fora a variação de 27/11 (655) | o CSV |
| 12 | 447 ("Outros testes fechados") | as variações só de edição travaram 4 de 6 | isso foi até 21/11; as 5 de 25 a 29/11 fizeram de 206 a 655 | o CSV |
| 13 | 233–234 | o aq01 e o aq02 com ~28 s; o pedido "aos 24 s, 10%" e "aos 25 s, 7%" | 24 e 25 s; o pedido aos 18 s (19%) e aos 19 s (15%); o 10% e o 7% são o fim | `METRICAS-NORA-LEIA.md`, 05/12 ~10h55 e 06/12 ~01h27 |
| 14 | 246, 1239 | o pedido ouvido por "12% a 19%" | 15% a 19% | o mesmo |
| 15 | 38, 244, 1226 | os aquecimentos distribuíram "3 a 4 vezes mais" que o nora91 | ~4 vezes (622 e 577 contra 139) | o CSV |
| 16 | 35, 76, 214 | o nora76-FACE é "a venda" | o mais provável; o painel de cliques não diz o post | o `CLAUDE.md`, seção 1 |
| 17 | 177–184 | a tabela de cliques sem 27/11 | 27/11: 2 cliques (1 do Face, 1 do Insta) | `METRICAS-NORA-LEIA.md`, linha 1126 |
| 18 | 935, 956 | o nora90 com 3 reels de teste | foi ao ar só a V1, como reel normal | o CSV (o `postado` do nora90-ig) |
| 19 | 34 | "Desde 11/11, só o nora81 passou de mil" | só ele entre os falados; os curtos sem fala, o nora64 (2.204) e o ini1811 (1.705), também passaram | o CSV |
| 20 | 1225 | os anteriores com "1:25 a 2:25"; os novos com "~45 a 55 s de fala" | do nora80 ao nora91, 1:25 a 1:36 no Insta e 0:46 a 1:00 no Face, menos as cópias da astróloga (2:07 e 2:58 no Insta); os novos, ~42 a 48 s de fala no Insta (+ ~6 s de hook) e ~47 a 53 s no Face | `BIBLIOTECA-DE-TAKES.md`; as montagens da seção 9 |
| 21 | 407, 413, 414, 415 | o nora81 com 1.409 e 17 compartilhamentos; o carro com Insta 123 a 142 e Face 319 a 332; os hooks de ritual com Face 124 a 334; o desafio de pausar com 148 | 1.410 e 18; 123 a 157 e 326 a 332; 22 a 339; 156 | o CSV |

## O texto para colar no Muse (mandado ao aluno às ~22h40)
A trava das palavras proibidas do gerador (a lista `PROIBIDO` e as palavras com maiúscula) passou neste texto.

<!-- COLAR: início -->
Correções ao documento que te mandei. Conferi o documento linha por linha com a planilha e achei erros; os mais importantes estão no começo. Antes de seguir, me diga quais das suas recomendações mudam com isso e refaça só essas partes, dizendo o que mudou e por quê.

1. O hook do tsunami NÃO tinha fala por cima. Era mudo.
- Eram ~8 s em 2 clipes: ela corre na praia com a onda gigante atrás e se tranca num bunker; a onda bate na porta. Sem voz: só o som (a onda ou um riser) e um texto na tela desde o 1º quadro (nos melhores, os 3 signos, "11:11, the most powerful portal" e uma promessa, como "the worst is finally over"). Depois, um corte seco para outra cena, onde ela começava a falar.
- O melhor período do Insta foi com ele, de 06 a 10/11: o nora48 (1.638), o nora49 (2.043 e 19 seguidores) e o nora50 (1.678). Os 3 falavam de 3 signos, antes do portal 11:11. O 1º com ele, o nora47 (04/11), fez 579.
- Com o tsunami curto (só o 1º clipe, 3,9 s), os 4 vídeos de 11/11 ficaram entre 120 e 192 no Insta; no Face, um deles (o nora55) fez 4.243.

2. Outros hooks mudos antes da fala já foram ao ar. O documento disse que nenhum hook desse estilo tinha ido.
- De 13 a 16/11: rituais com objeto comum (o bicarbonato, a canela, o sal, o café), de 3,7 a 4,8 s, com riser e impacto (o sal e o café em 3 cortes); em 3 deles aparece uma moeda.
- De 17 a 20/11: a canela no carro (6 cortes, 6,8 s) e o alçapão com a estátua de São Miguel (2 tomadas, 6,6 s), os 2 com um flash branco antes da fala.
- No Insta, ficaram entre 122 e 159 views; no Face, entre 22 e 339.
- O que nunca foi ao ar é o estilo dos 6 novos: 4 ou 5 cenas que levam a um resultado escondido (o cofre, o dinheiro).

3. O pacote do nora81 saiu da faixa 3 vezes, e o Insta travou só a partir de 29/11.
- Ele rodou em 6 vídeos no Insta, de 27 a 29/11, nesta ordem: o nora81 (1.410), o nora82 (146; postado às 17h50, com só 12% de EUA), o nora83 (615), o nora84 (497), o nora85 (114, com o teste da 2ª frase) e o nora86 (186).
- A última exceção da faixa foi o nora84 (28/11), não o nora81. A frase "28/11 a 03/12: tudo travou de novo" está errada.
- Na seção 6, o F1, o A1 e o A2 também rodaram do nora82 ao nora86.

4. A frase "o que tira da faixa são os compartilhamentos e os salvos (4 de 4)" não vale mais. O aq02 saiu da faixa (577) com 0 compartilhamento e 1 salvo; o nora90 ficou nela (168) com 2 compartilhamentos e 2 salvos.

5. As minerações não usam todas a ameaça, a loteria e os 7 minutos.
- Na de 03/12 (8 vídeos, 5 roteiros), a loteria está em 1 roteiro (em 2 contas); a ameaça, em 4 dos 5.
- Na de 05/12 (26 vídeos), a loteria não aparece em nenhum; os 7 minutos, em 14; a ameaça ("se ignorar…", "se der as costas…"), em 16, e o "não ignore este sinal" em mais 3.
- O nora81 tinha a ameaça e os 7 minutos, mas não a loteria.

6. Os hooks dos 6 novos: o hook mostra dinheiro em 5 dos 6 (só o do sal, o nora96, não mostra), e cada um tem 4 ou 5 clipes (o nora96, 2), não 3. No Face, o nora92 e o nora97 terminam numa capela escondida, sem dinheiro.

7. O Face.
- Desde 28/11, todos os posts ficaram entre 52 e 292 views. O "~50 a 340 desde 27/11" está errado: em 27/11, uma variação do nora76-FACE fez 655.
- Essa variação não era a mesma edição: saiu sem a ameaça e sem a data vencida, espelhada, com outra cor, um pouco mais perto e a 1,1x.
- Na 9c: depois do nora77-FACE, o mesmo corpo ficou entre 52 (o nora90-FACE) e 339, fora essa variação.
- As variações só de edição: das 6 feitas até 21/11, 4 travaram; as 5 de 25 a 29/11 fizeram de 206 a 655.

8. Os aquecimentos.
- Têm 24 e 25 s no Insta, não ~28 s.
- O pedido de seguir e comentar começa aos 18 s no aq01 (com 19% ainda assistindo) e aos 19 s no aq02 (15%). Os 10% e 7% da tabela são o fim do vídeo. Onde o documento diz "12% a 19%", são 15% a 19%.
- Eles distribuíram ~4 vezes mais que o nora91 (622 e 577 contra 139), não "3 a 4 vezes".

9. Os números menores.
- A venda veio provavelmente do nora76-FACE; não dá para ter certeza, porque o painel de cliques não diz o post.
- Em 27/11 houve 2 cliques (1 do Face, 1 do Insta); a tabela pulou esse dia.
- O nora90 foi ao ar como 1 reel normal (a versão sem texto no topo), não como 3 reels de teste.
- Desde 11/11, o nora81 é o único vídeo falado acima de mil no Insta. Os 2 curtos sem fala (o nora64, 2.204, e o ini1811, 1.705) também passaram, com muita Índia.
- As durações: do nora80 ao nora91, os de venda tinham 1:25 a 1:36 no Insta e 0:46 a 1:00 no Face, menos as cópias da astróloga (2:07 e 2:58 no Insta). Os 6 novos têm ~42 a 48 s de fala no Insta (mais ~6 s de hook) e ~47 a 53 s no Face.
- Na seção 6: no carro, o Insta foi de 123 a 157 e o Face, de 326 a 332; nos hooks de ritual, o Face foi de 22 a 339; o nora81 teve 1.410 views e 18 compartilhamentos; o desafio de pausar, 156.
<!-- COLAR: fim -->

## Depois
- O aluno manda o texto acima ao Muse e cola aqui a resposta inteira dele (a 1ª, que já veio, e a que vier depois da correção). Eu guardo em `RESPOSTA-MUSE-06-12.md`, confiro como as da outra IA e marco o que ele recomendou em cima de fato errado.
- Eu corrijo o gerador (`ferramentas-painel/dia-0312/briefing_muse_modelo.md` e `build_briefing_muse.py`) e refaço o documento, para nenhum documento futuro sair com estes erros.
- O texto da outra IA de 05/12 tinha o mesmo "evento visual + fala" (ali ambíguo). O item 1 acima serve para ela também, se o aluno quiser mandar.
