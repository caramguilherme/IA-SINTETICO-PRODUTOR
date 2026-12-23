# copy-ia: os 3 prompts da aula de copy com IA em cada copy nova (regra 4b do `REGRAS-DA-NORA.md`, desde 01/12/2026)

**Por que existe:** o aluno pediu (01/12 ~17h: "eu acho interessante da gente usar… isso ta registrado nas regras? vc nao vai esquecer novamente ne?"). De 23/11 a 01/12 os prompts ficaram parados, porque estavam só na leitura obrigatória e no diário, sem regra nem trava.

> **Desde 23/12/2026 ~10h47 (o aluno: "Aprovo tudo como sugeriu"):** os prompts só rodam quando a Nora voltar a modelar (a 4b). Na cópia 100% da mineração, a pasta tem os takes, a transcrição do viral e o `CONFERIDO.json` do `ferramentas-painel/conferir_copy.py` (a 3.1b e). A trava do painel, abaixo, não roda desde 15/12.

**Uma pasta por copy de base:** `copy-ia/<data>-<base>/` (ex.: `copy-ia/2026-12-02-nora81/`), com:
- `1-ESTRUTURA-INVISIVEL.md`: a análise frase por frase (skill `estrutura-invisivel-copy`);
- `2-MODELAGEM.md`: a versão mais forte, com o Gancho A e o Gancho B (skill `modelar-copy-vencedora`);
- `3-VARIACOES.md`: os 20 ganchos, os 5 corpos e os 2 CTAs, para peneirar (skill `variacoes-copy`). No fim, os ganchos que o aluno escolheu e os vídeos que saíram dele.

**A trava:** o pacote do painel aponta para a pasta no campo `copyIA`. Do nora90 em diante, o `ferramentas-painel/conferir-painel.js` dá erro, e o painel não sai, se faltar a pasta ou um dos 3 arquivos (o 2 precisa do Gancho A e do B; o 3, dos 20 ganchos, dos 5 corpos e dos 2 CTAs).

**Os prompts e o exemplo da aula:** `MATERIAIS-AULA-27-11-IORHAN/` (o doc dos 3 prompts e os 3 PDFs da receita de chia). A análise e a modelagem de 23/11, de antes desta pasta, estão em `referencias-virais/2026-11-23-mineracao/`.
