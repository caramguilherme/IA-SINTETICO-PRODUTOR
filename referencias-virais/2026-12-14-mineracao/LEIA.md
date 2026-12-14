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
