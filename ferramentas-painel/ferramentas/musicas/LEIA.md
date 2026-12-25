# As músicas da edição
As 17 que o aluno mandou em 24/12/2026 (a pasta do Drive dele). São as mesmas que o th mandou a ele na DM de 16/12 às 16h22 (`MATERIAIS-PRINTS-DMS-17-12/conversa-th_16-12_15h30_a_17-12.md`).
- **Os arquivos ficam fora do git** (são músicas de artistas; 82 MB). No começo de cada sessão que for editar: `python3 -I ferramentas-painel/ferramentas/musicas/baixar.py` (o Drive do aluno; confere cada uma pelo sha256; a lista é a `musicas.tsv`).
- **Qual entra (o aluno, 24/12/2026: "nao vai ter musica padrao. se a musica do video que formos copiar tiver com a gente, usamos a mesma / se for uma musica diferente, que a gente nao tem, ai vai ser algo parecido"):** (1) a mesma do viral, se for uma destas; (2) senão, a mais parecida das nossas. Quem diz as duas coisas é o `../que_musica.py --parecida <vídeo>`; o `minerar.py` já roda e grava o `som/MUSICAS.md` da mineração. Se sair "nenhuma bem parecida", falar com o aluno. No pedido da edição: `"musica": "<caminho>"` e, na que demora a entrar, `"musica_ini": <segundo>`.
- **O volume: -15 dB na própria música, como ele fazia no CapCut** (o aluno, 24/12/2026: "eu usava -15db no volume da musica, e dava pra ouvir ela de fundo, por baixo da fala, sem atrapalhar a fala"; aprovado por ele em 24/12/2026 ~12h21, ouvindo a amostra com a MUSICA 02 a -15, ao lado de outra a -11). O editor confere quanto isso dá abaixo da voz **no alto-falante do celular** (acima de 250 Hz) e só mexe se a música sair de 14 a 19 dB abaixo da voz (a "In this shirt", bem mais alta que as outras, baixa para -17,7). Outro volume num vídeo só: `"musica_db": -12`. Nos virais, medidos do mesmo jeito, de 18 a 29 dB abaixo.
  - **Erro meu, corrigido:** a 1ª amostra (24/12, ~12h00) ficou 26 dB abaixo da voz no celular, e o aluno não ouviu nada. Eu media a voz sem o grave e a música com o grave, e contava os 18 dB a partir da voz, não no volume da música.
- **A de antes:** "Ambient Mystical Drone", da biblioteca do CapCut; não veio entre as 17.
- **O que os professores dizem:** aula 14, 0:45:39 (música emocional; a "Last Hope" pelo nome) e aula 53, 1:19:36 a 1:20:14 (o Gustavo: não precisa ser "no copyright", porque ninguém monetiza na plataforma). A licença de cada uma eu não conferi.

## O que cada uma é (medido, não ouvido: o volume no tempo, a voz separada, o tipo pelos 2 modelos de som)
| Nº | Música | Dura | O que é | Serve por baixo da fala? |
|---|---|---|---|---|
| 10 | MUSICA 02 | 4:28 | ambiente triste, sem voz, volume parado do começo ao fim | **sim**; toca em 5 dos 30 virais de 14 e 16/12 |
| 08 | Last Hope (lenta) | 7:08 | ambiente e piano triste, sem voz, volume parado | **sim**; em 1 viral (16/12, m06, espanhol) |
| 16 | Sundown | 3:05 | triste, de cinema; cresce depois de 30 s | **sim**; em 1 viral (14/12, m14, a @robincooktarot, 527 mil) |
| 11 | MUSICA 03 (insensible - ominous) | 1:31 | ambiente, volume parado | sim, em vídeo de até ~1:25 |
| 03, 04, 05 | Idea 10 (lenta), Idea 22, Idea 7 (lenta) | 2:39, 2:32, 3:04 | piano triste (Gibran Alcocer); a Idea 10 some depois de 2:20 | sim |
| 09 | MORNING LIGHTT | 2:15 | piano triste; some depois de 1:50 | sim |
| 01 | Grounded | 4:04 | ambiente que dá esperança; cresce aos 30 s | sim |
| 17 | In this shirt (instrumental) | 4:32 | órgão, bem cheio, volume parado | sim, mais pesado |
| 12 | MUSICA 04 | 1:39 | coro e ambiente; entra cheia aos 20 s, some depois de 1:20 | só em vídeo curto, com `"musica_ini": 15` |
| 06 | Jacob and the Stone | 1:39 | coro e cordas (trilha do filme Minari); some depois de 1:10 | só em vídeo de até ~1:10 |
| 02 | horizons | 3:03 | coro; os primeiros 18 s quase não se ouvem | sim, com `"musica_ini": 36` (testada) até ~1:50 de vídeo; em vídeo maior ela some no fim (a parte cheia vai de 30 a 150 s): esticar com o `esticar.py` (o nora101, 25/12/2026) |
| 13 | MUSICA 06 | 2:07 | ambiente que dá esperança; só entra aos 35 s | sim, com `"musica_ini": 40` (sobram ~1:20) |
| 14 | NOSTALGIA 955 | 2:15 | ambiente; **depois de 1:35 é silêncio** | só em vídeo de até ~1:30 |
| 07 | Skins (KREZUS) | 5:07 | eletrônica, com batida e pedaços de voz | não |
| 15 | Sailor Song (Gigi Perez) | 3:30 | violão com voz cantada no começo | não |

## Em que virais tocam (14 e 16/12/2026, 30 vídeos)
- **MUSICA 02, 5:** 14/12, m12 (@eleanorsoracle) e m13 (@iamlinda.bennett, 451 mil); 16/12, m04 (@iamlinda.bennett, 304 mil), m07 e m12 (conta não anotada).
- **Sundown, 1:** 14/12, m14 (@robincooktarot, 527 mil). **Last Hope, 1:** 16/12, m06 (conta não anotada).
- Nos outros 23, nenhuma das 17 (ou com a velocidade mudada, que a ferramenta não acha).

## O teste da "parecida" (24/12/2026)
Compara o timbre do fundo do viral, sem a voz e nas pausas da fala, com o de cada música. Nos 7 virais em que a música certa era conhecida, ela saiu em 1º em 6 (distância de 2,8 a 5) e em 2º em 1 (a Last Hope). Os 2 modelos de som (CLAP e AST) erraram bem mais, até o 16º lugar, e ficaram de fora. É medida de timbre: o gosto final é do ouvido do aluno, na amostra.

## Em que vídeos da Nora entraram
- (nenhum ainda; a amostra de 24/12 foi com a MUSICA 02 sobre 25 s do nora100)
