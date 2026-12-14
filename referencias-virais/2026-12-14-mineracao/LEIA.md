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

**A ordem:** o aluno roda os 5 lotes em seguida, e cada `mineracao-lote-NN.md` vai para `lotes/`. Eu confiro o formato do 1º que voltar. No fim: `python3 -I ferramentas-painel/mineracao/regua_v3.py referencias-virais/2026-12-14-mineracao/lotes/*.md` (no máximo 15 para baixar, 2 por conta). Depois, a análise da 3.1b só com os vídeos desta mineração.
