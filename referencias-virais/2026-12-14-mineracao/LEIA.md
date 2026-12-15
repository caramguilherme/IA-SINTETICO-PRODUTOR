# A mineração de 14/12/2026 (régua v3, o prompt econômico)

**O pedido (14/12 ~14h45):** o aluno mandou a exportação do Instagram de mineração (@_guilherme4real, `instagram-_guilherme4real-2026-12-14`), sem palavras. Depois: "fazer uma nova mineraçao, segue a lista dos novos perfis que estou seguindo, pra colocar nos prompts da mineraçao".

**A exportação (`seguindo-14-12/`):**
- **Salvos:** o `following.json` (126 perfis seguidos) e o `recently_unfollowed_profiles.json` (256 deixados de seguir, 241 deles em 31/10).
- **Não salvos:** o `followers_1.json` (44 seguidores), o `pending_follow_requests.json` e o `removed_suggestions.json`. São contas pessoais, e a mineração não usa.
- **O que a exportação mostra:**
  - Dos 87 perfis da lista de 12/12, 86 seguem seguidos. Só o @sophiahartreadings, que eu pus na lista em 14/12 pela DM da Isadora, não é seguido. Nenhum foi deixado de seguir.
  - Os novos: 2 em 13/12 (~18h50) e 11 em 14/12 (~11h07 a ~11h09).
  - Os outros 27 seguidos fora da lista ficam de fora:
    - os de 2024 e de 2025, que são contas pessoais;
    - o @appyon.io, o @mvmcreators e o @gstalves (08/12, o story da ferramenta do Gustavo);
    - o @jamestarotx, o @mastertomai, o @beverly.earhart e o @rileyvale.official, que não abriram em 11/12 e saíram da lista de 12/12.

**A lista (`perfis-seguidos.txt`, 95 perfis):**
- A de 12/12 (87), sem os 5 que não abriram nela: auraavamystic, cardssmichael, jasonmonroe222, juliannfrostt e tati.peterson. Vale a regra de 11/12: "os perfis 'sem recente' e 'não abre' saem da próxima mineração".
- Mais os 13 novos, no fim (o lote 05):
  - de 13/12: blessedwithmabel e giovanna.visnardi;
  - de 14/12: avamonroemanifest, averyquinn282, itsdannygrayy, jordangardner.official, drjulianrosscards, ines.salvatierra7, mymarthablack, thecharlottbennett, eduardameirelless, madisonrose8260 e younng.ammy.
- O @eduardameirelless e o @giovanna.visnardi podem ser contas pessoais. Entraram porque foram seguidos junto com os do nicho; se não forem, a régua não acha destaque e eles saem na próxima.

**Os prompts (`prompts/`):** 5 lotes de 19, gerados pelo `ferramentas-painel/mineracao/montar_lotes.py --por 19` a partir do `PROMPT-EXTENSAO-CHROME.md` (o jeito econômico, o mesmo texto de 12/12). Os 5 passaram na 1.9b (`conferir_fatos.py`, com o `-FONTES.md` de cada um).

**As autoridades do nicho também contam para a copy (14/12 ~16h10; a correção do aluno: "pq sao perfis do nicho, e o gustavo ja falou pra modelarmos a copy desses perfis tb, nao ficar copiando só copy de quem ja vende auraly / inclusive nessa aula ele fala sobre a soma, de modelar ela, pq agr é ela quem copia os alunos que vendem auraly").**
- **A fonte:** o Sprint 5 do Gustavo (04/12, de 21:40 a 23:19; `TRANSCRICOES/2026-12-04-sprint5-rodar-analisar-ajustar-gustavo.md`): "O garimpo de verdade é você buscar fora, buscar referências de, cara, autoridades no nicho. Por exemplo, vai lá e pega da soma chaiá… Por mais que hoje ela modela a gente, ela é genea e a gente já modelou muito ela… tudo você aproveita. Seja uma frase, seja uma sacada ali uma ideia, seja até um formato… a redline… Não se limitem a ficar apenas espionando o coleguinha."
- **Erro meu:** em 12/12, tirei o @mundoespiritualbrasil da escolha da copy porque vende o próprio serviço; em 14/12, disse ao aluno que a @soma_chhaya e ele não contam para a copy de venda. A aula já estava transcrita e lida desde 05/12 (`MATERIAIS-SPRINT-5-04-12/LEIA.md`), com o nome dela como "ilegível".
- **Nesta mineração:** os vídeos da @soma_chhaya e do @mundoespiritualbrasil (os 2 no lote 04) passam pela mesma régua v3; os que passarem entram na análise da 3.1b como os outros, para a copy que se repete e para o gancho, a frase, o formato e a headline.
- **O cuidado, na 3.1b (c), ponto a ponto:** o CTA deles vende o serviço próprio (o @mundoespiritualbrasil: "clica agora no link da BIO"); na Nora, o CTA leva ao nosso story e ao funil (a 2.1). O @mundoespiritualbrasil fala português: vale o mesmo do espanhol (a fala traduzida para o inglês).

**Os 5 lotes voltaram (14/12 ~16h25; `lotes/mineracao-lote-01.md` a `05.md`) e a mineração fechou.** A lista é o `RESULTADO-FINAL.md` (a régua v3: 90 Reels lidos; **14 para baixar**, de 12 contas). Fora: 16 perfis com o destaque de mais de 2 d, 31 sem destaque e 2 que não abrem (agnestarot_ e philjones.p92), que saem da próxima mineração.
- **A 15ª vaga, a @soma_chhaya** (https://www.instagram.com/soma_chhaya/reel/Dg4Ic38OsYx/; 2,3 mi, 15x o normal, 1 d): pela régua, ficou no "talvez" (só 1 número forte), e o "talvez" entra só se faltar vídeo; o teto é 15 e saíram 14. Entra pela correção de hoje (as autoridades do nicho contam para a copy). O CTA dela é o serviço próprio ("dm \"claim\" right now"), que não vai para a Nora.
- **O @mundoespiritualbrasil** não teve vídeo de até 2 dias fora da curva ("sem destaque").
- **O aluno baixa os 15** (o Instagram não abre sem login daqui) e manda pelo Drive; depois, a análise da 3.1b só com eles.

**A ordem:** o aluno roda os 5 lotes em seguida, e cada `mineracao-lote-NN.md` vai para `lotes/`. Eu confiro o formato do 1º que voltar. No fim: `python3 -I ferramentas-painel/mineracao/regua_v3.py referencias-virais/2026-12-14-mineracao/lotes/*.md` (no máximo 15 para baixar, 2 por conta). Depois, a análise da 3.1b só com os vídeos desta mineração.

## A análise da regra 3.1b (14/12/2026 ~20h)

**O que veio:** a pasta do Drive do aluno (14/12 ~17h) com os 15 vídeos. Baixados, transcritos e medidos pelo `minerar.py` (o registro no `processados.tsv`). As transcrições inteiras, com a conta de cada um: `TRANSCRICOES/2026-12-14-mineracao-15-videos.md`. As folhas: `folhas/folha-mNN.jpg`. O som: `som/` (um `mNN-som.md` por vídeo, o `COMPARACAO-SOM.md` e o `ONDE-ENTRAM-OS-SONS.md`); os recortes na galeria `ferramentas-painel/ferramentas/sons/galeria-mineracao/2026-12-14/`. **Só os 15 contam** (a 3.1b b).

**O que não deu:**
- **Qual dos 2 da @marlowe.reed1 é o de 204 mil e qual o de 66 mil** (o m04 e o m10), e o mesmo nos 2 da @hellenmanifest (o m06 e o m09) e nos 2 da @mystikjam (o m07 e o m11): os arquivos vieram sem o código do Reel. Na @hellenmanifest, o m09 é o "Taurus" (o mesmo vídeo de 12/12, já com 83,2 mil naquele dia), então é provável que seja o de 130 mil.
- **6 dos 15 são os mesmos vídeos de 12/12, ainda com até 2 dias** (o m03, o m05, o m07, o m09, o m11 e o m13): a régua os pegou de novo, com mais views.
- **Ouvir:** o som foi medido pela ferramenta, não ouvido.

### (a) Cada vídeo (lido nos quadros e na transcrição)
| | Conta · views | Língua · duração · palavras | Gancho | Na tela | Quem e cenário | Objetos e mãos | CTA |
|---|---|---|---|---|---|---|---|
| m01 | @dresmith001 · 153 mil | en · 1:02 · 248 | não: fala desde 0,04 s | o cartão na mão é o título ("CANCER, SCORPIO, AND PISCES · BETWEEN DECEMBER 12TH AND DECEMBER 15TH"); 12:12 e 222 | homem de ~25, tranças, jaqueta marrom de capuz | o cartão acima da cabeça, com as 2 mãos | as perguntas ao "seu número" ("Why is money always slipping through your hands?…"); o corpo A no começo ("keep your mouth shut… I don't know your name") |
| m02 | @drjulianrosscards · 618 mil | en · 2:28 · 450 | não: fala desde 0,14 s | só a legenda | homem de ~35, barba ruiva, camisa verde-escura; fundo escuro, vela | a estátua de São Miguel numa mão, o indicador da outra para cima | "Tap my profile picture and check my frequency… frequency aligner… Your portal is about to close" |
| m03 | @_master.wei · 37 mil | en · 2:11 · 435 | a ação com a fala junto (o sal nos dedos) | "PUT SALT ON YOUR PEE"; 333 | homem asiático de ~55, óculos, suéter bordô | o sal na palma | o mesmo do m02 (o "frequency aligner") |
| m04 | @marlowe.reed1 · 204 ou 66 mil | en · 2:28 · 468 | não: fala desde 0,17 s | 222 e 444 | mulher negra de ~65, cabelo grisalho curto, óculos, regata preta, colar; parede bege, luz de teto | aponta para a câmera | "So open my stories before they disappear because I left a secret there just for you" (sem "follow" e sem "link") |
| m05 | @soymercedes.rodriguez · 38 mil | es · 2:47 · 505 | não | 222 | mulher de ~30, óculos, quimono; o mesmo de 12/12 | a estátua de São Miguel | "Sígueme. Toca mi foto de perfil y abre el enlace de mi historia…" |
| m06 | @hellenmanifest · 40 ou 130 mil | en · 2:22 · 475 | não: fala desde 0,36 s | 222 e 11:11 | mulher negra de ~28, tranças longas, blusa vinho; parede escura com luzinhas | a carta de São Miguel na mão | o mesmo do m13 ("follow me, tap my profile picture and open the link in my story…") |
| m07 | @mystikjam · 220 ou 174 mil | en · 1:24 · 336 | a ação com a fala junto (aponta para o olho grego) | "AQUARIUS: THIS CRACKED THIS MORNING…"; 777 | a moça asiática de 12/12, na porta | aponta | "Then tap on my story" |
| m08 | @soma_chhaya · 2,3 mi | en · 0:55 · 171 | não: fala desde 0,01 s | 7:07 | mulher de ~35, cabelo escuro, luz vermelha baixa, close | nenhum | o serviço dela ("dm claim"; não vai para a Nora) |
| m09 | @hellenmanifest · 130 ou 40 mil | en · 1:18 · 248 | não | o papel "TAURUS, LIBRA, CAPRICORN"; 222 e 11:11 | o mesmo vídeo de 12/12 (o m07) | o papel e a palma aberta | "Tap on my profile picture and check my stories because the second part of this sign is waiting for you" |
| m10 | @marlowe.reed1 · 66 ou 204 mil | igual ao m04 | igual | 222 do outro lado | **o m04 espelhado** (a mesma fala, a mesma música e os mesmos efeitos, nos mesmos segundos) | igual | igual ao m04 |
| m11 | @mystikjam · 174 ou 220 mil | en · 1:33 · 319 | não | "SCORPIO: THIS IS THE LAST TIME YOU REBUILD ALONE"; 777 | o mesmo vídeo de 12/12 (o m08) | as mãos na bancada, cartas, vela, ametista | "Then tap on my story, your personal reading is there." |
| m12 | @eleanorsoracle · 73 mil | en · 2:29 · 469 | não: fala desde 0,30 s | 111 | mulher negra de ~30, tranças, argolas, blazer preto; árvore de Natal atrás | a carta de São Miguel na mão | o "frequency aligner" (a abertura é a da "Família no céu"; o corpo é o do m02) |
| m13 | @iamlinda.bennett · 451 mil | en · 2:47 · 476 | **sim, 8,6 s, mudo** (a tesoura no copo de sal) | "This only works once…"; 11:11 | o mesmo vídeo de 12/12 (o m06), a base do nora99 | o copo de sal com a tesoura | "follow me, tap my profile picture and open the link in my story before it vanishes…" |
| m14 | @robincooktarot · 527 mil | en · 2:12 · 427 | a ação com a fala junto (a mão põe a chave debaixo do travesseiro; o riser antes, a fala a 1,26 s) | "PUT YOUR KEY UNDER YOUR PILLOW AND DON'T TELL ANYONE…"; 11:11 e 777 | homem asiático de ~30, camisa jeans; quarto, cama | a chave e o travesseiro (no gancho) | "Tap my profile picture and see my aligner… abundance aligner" |
| m15 | @aurelia.vance0 · 112 mil | en · 1:31 · 286 | não | "Aries, Capricorn or Libra Sunday 13th or Sat 14th" | mulher de ~50, cabelo curto com mecha rosa, blusa preta; bancada clara, vela | aponta para a câmera | "click my profile picture and check what I left in my stories… the second part of this sign is waiting for you" |

**O som** (medido, não ouvido): a fala desde o 1º segundo em 13 dos 15; o m13 abre com 8,6 s mudos (o estalo, a música subindo e o riser), e o m14 com um riser curto (0,8 a 1,3 s) antes da fala. O detalhe de cada um no `som/COMPARACAO-SOM.md`.

### (b) A copy que se repete nos 15 (a semelhança das palavras, pelo `difflib` nas transcrições)
| Copy | Vídeos | Contas | Igual | Views somadas |
|---|---|---|---|---|
| **"Família no céu"** ("Someone in your family who's gone on to heaven is standing right beside you now…") | **5:** m04, m10, m06, m13 (inglês) e m05 (espanhol, a mesma fala traduzida) | **4:** @marlowe.reed1 (2), @hellenmanifest, @iamlinda.bennett e @soymercedes.rodriguez | **95 a 100%** entre os 4 em inglês | **~799 mil** (204 + 66 + 40 + 451 + 38, com a dúvida das 2 contas de 2 vídeos) |
| O "frequency aligner" (o corpo que termina no "check my frequency… Your portal is about to close") | 3: m02, m03 e m12 (e o m14 com o mesmo fim, 27 a 39%) | 3 (4 com o m14): @drjulianrosscards, @_master.wei e @eleanorsoracle (e @robincooktarot) | 79 a 89% | 728 mil (1,26 mi com o m14) |
| Os signos "be very careful… keep this to yourself" | 2: m09 e m15 | 2: @hellenmanifest e @aurelia.vance0 | 73% | 170 ou 242 mil |
| "A mulher deitada com o celular" | 2: m07 e m11 | 1: @mystikjam | 71% | ~394 mil |

O m01 (o corpo A com as perguntas do "seu número") e o m08 (a @soma_chhaya, o 7:07) não se repetem.

**A copy a repetir é a "Família no céu": a que mais se repete (5 vídeos, 4 contas, 95 a 100% igual) e a mesma do nora99.** O "aligner" tem mais views somadas com o m14, mas aparece em 3 (79 a 89%). ~~e o CTA promete um "frequency aligner", que não é o nosso funil~~ **Erro meu, corrigido em 14/12 ~20h10 (o aluno: "eles vendem aurally, todos"):** as 4 contas do aligner vendem o Auraly; o "aligner" é o nome que o CTA dá ao funil. Nas VSLs de hoje (o Abundance Numbers e o Life Path, `TRANSCRICOES/2026-12-14-vsl-*`) a palavra não aparece, então, se essa copy for a escolhida um dia, o "aligner" entra na lista da (c) (a promessa sobre o produto); o "frequency activator… limited time" e o "portal is about to close" já foram liberados pelo aluno em 29/11.

**As diferenças entre as 4 versões em inglês** (o `difflib`, palavra por palavra):
- **@hellenmanifest (m06):** igual à da Linda, só com as datas do dia do post dela.
- **@marlowe.reed1 (m04 e m10):** igual, com as datas do dia do post dela ("12th, 13th or 14th"; "before Monday, December 14th"), e **o CTA sem o "follow me" e sem o "link"**: "So open my stories before they disappear because I left a secret there just for you." E **postou o mesmo vídeo 2 vezes, uma delas espelhada**, com a mesma fala, a mesma música e os mesmos efeitos.
- **@iamlinda.bennett (m13):** a de 12/12, com o gancho mudo de 8,6 s.

### O gancho nos 15
- **Gancho visual mudo antes da fala: 1,** o m13 (8,6 s: a tesoura no copo de sal, com o riser no fim).
- **Gancho visual com a fala junto (uma ação desde o 1º segundo, falando): 3,** o m03 (o sal na palma, "PUT SALT ON YOUR PEE"), o m07 (aponta para o olho grego) e o m14 (a chave debaixo do travesseiro, "PUT YOUR KEY UNDER YOUR PILLOW…", com um riser de 0,5 s antes).
- **Fala desde o 1º segundo, sem gancho (um objeto parado na mão ou nada): 11,** o m01, o m02, o m04, o m05, o m06, o m08, o m09, o m10, o m11, o m12 e o m15. Nas 4 versões da "Família no céu" sem o gancho (m04, m05, m06 e m10), ela fala desde o 1º quadro.

### (c) Os pontos de repetir a "Família no céu" que batem nas nossas regras (14/12 ~20h)
O nora99 já foi com as 6 decisões de 13/12 (1B, 2A, 3A, 4C, 5A, 6A). O que é novo para o próximo:
1. **A abertura repete a do post anterior do Insta** (o nora99) contra a 3.2b. As 4 contas repetem a mesma abertura; o Maycon repete a mesma copy 1 vez por dia, mudando o gancho, o cenário e a roupa. **Manter:** a abertura igual, outra roupa e outro cenário (a 3.2 e a 8.2). **Mexer:** só a 1ª frase ou uma ação no T01 com a fala junto (a 4c).
2. **Qual versão copiar:** a da @marlowe.reed1 (a 2ª em views, fala desde o 1º quadro, o CTA "open my stories before they disappear…", sem "follow" e sem "link") ou a da Linda (a que o nora99 copiou). **A da marlowe** já cumpre a 4c e a 3.4 sem exceção; a da Linda pede de novo a exceção do "link" (a 5A de 13/12).
3. **As datas:** as 4 contas põem as datas do dia do post (a exceção à 3.9 da 2A de 13/12). Manter a mesma decisão.
4. **O espelhado da marlowe** (o mesmo vídeo postado 2 vezes, um espelhado: 66 mil em 20 h): contra a 3.2 (cada post gerado de novo) e a 4.4 (variação só de edição não entra no Face). **Fica como dado,** a não ser que o aluno queira testar no Insta.
5. **O Face:** como no nora99 (a seção 4).
6. **Os números do nora99 com 24 h** ainda não vieram (a hora e os prints do Insta e do Face): eles dizem se a copy pegou na Nora. O Caio1094 testou a "do heaven" em mais de 20 cenários e roupas antes de largar numa avatar (DM de 14/12 15h01).

**O que já bate, sem decisão:** o parente no céu (a 2.4 saiu em 29/11); a fala desde o 1º quadro (a 4c); o CTA pela foto do perfil e o story (a 5.1); a cena e a roupa novas com a bandeira (a 8.3 e a 8.5).

## Os vídeos (15/12/2026 ~03h20, na passagem de conta)
Os 15 vídeos baixados vieram do Drive do aluno (a pasta https://drive.google.com/drive/folders/1BIVn8gbjQsWuLOvnbJhIgSnLs4XfPzy1, a mesma de 12/12; mandada em 14/12). Não vão para o git pelo tamanho; ficaram no scratchpad da tiklojinhadogui. As folhas de quadros (`folhas/`), as transcrições (`TRANSCRICOES/2026-12-14-mineracao-15-videos.md`) e os sons da galeria estão no git.
