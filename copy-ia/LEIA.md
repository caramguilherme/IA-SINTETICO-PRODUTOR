# copy-ia: os 3 prompts da aula de copy com IA em cada copy nova (regra 4b do `REGRAS-DA-NORA.md`, desde 01/12/2026)

**Por que existe:** o aluno pediu (01/12 ~17h: "eu acho interessante da gente usar… isso ta registrado nas regras? vc nao vai esquecer novamente ne?"). De 23/11 a 01/12 os prompts ficaram parados, porque estavam só na leitura obrigatória e no diário, sem regra nem trava.

> **Desde 23/12/2026 ~10h47 (o aluno: "Aprovo tudo como sugeriu"):** os prompts só rodam quando a Nora voltar a modelar (a 4b). Na cópia 100% da mineração, a pasta tem os takes, a transcrição do viral e o `CONFERIDO.json` do `ferramentas-painel/conferir_copy.py` (a 3.1b e). A trava do painel, abaixo, não roda desde 15/12.

**Uma pasta por copy de base:** `copy-ia/<data>-<base>/` (ex.: `copy-ia/2026-12-02-nora81/`), com:
- `1-ESTRUTURA-INVISIVEL.md`: a análise frase por frase (skill `estrutura-invisivel-copy`);
- `2-MODELAGEM.md`: a versão mais forte, com o Gancho A e o Gancho B (skill `modelar-copy-vencedora`);
- `3-VARIACOES.md`: os 20 ganchos, os 5 corpos e os 2 CTAs, para peneirar (skill `variacoes-copy`). No fim, os ganchos que o aluno escolheu e os vídeos que saíram dele.

**A trava de hoje:** na cópia 100%, o `ferramentas-painel/conferir_copy.py`, que grava o `CONFERIDO.json` (o hook do commit barra os takes sem ele). A do painel (o `copyIA` no `conferir-painel.js`, do nora90 em diante) saiu com os painéis, em 15/12.

**Os prompts e o exemplo da aula:** `MATERIAIS-AULA-27-11-IORHAN/` (o doc dos 3 prompts e os 3 PDFs da receita de chia). A análise e a modelagem de 23/11, de antes desta pasta, estão em `referencias-virais/2026-11-23-mineracao/`.
