# A mineração de 12/12/2026, do zero (régua v3, o prompt econômico)

**O pedido (12/12 ~20h40, na conta nova):** "acho que nao compensa rodar o lote 4 e 5, pq eu ja rodei o lote 1 faz tempo / o ngc é começar do zero mesmo. / me manda o lote 1 novamente, que vou rodar os 5 tudo agora, um atras do outro". A mineração de 11/12 (`../2026-12-11-mineracao/`) parou no lote 03 e fica como histórico; os 9 "baixar" dela não entram nesta, que olha de novo os mesmos perfis.

**A lista (`perfis-seguidos.txt`, 86 perfis):** a de 11/12 (90) sem os 4 que não abriram nela (jamestarotx, mastertomai, beverly.earhart e rileyvale.official), como o `LEIA.md` de 11/12 mandava ("os perfis 'sem recente' e 'não abre' saem da próxima mineração"; não houve "sem recente"). Os "sem destaque" e os "destaque antigo" ficam (são contas ativas).

**Os prompts (`prompts/`):** 5 lotes (18, 18, 18, 18 e 14), gerados pelo `ferramentas-painel/mineracao/montar_lotes.py --por 18` a partir do `PROMPT-EXTENSAO-CHROME.md` (o jeito econômico: só a grade e os destaques de 3x o normal e 15 mil views ou mais, até 2 dias). O texto é o mesmo do lote 04 de 11/12, só com a lista e o número do lote trocados. Os 5 passaram na 1.9b (`conferir_fatos.py`); os 48 pontos fracos do `--mutar` são os números do modelo (12, 3, 2, 5 e 15) e os dígitos dos nomes dos perfis, lidos contra o modelo e a lista.

**A ordem:** o aluno roda os 5 em seguida; cada `mineracao-lote-NN.md` vai para `lotes/`; eu confiro o formato do 1º que voltar. No fim, `python3 -I ferramentas-painel/mineracao/regua_v3.py referencias-virais/2026-12-12-mineracao/lotes/*.md` (no máximo 15 para baixar, 2 por conta); depois, a análise de cada vídeo pela 3.1b, antes de qualquer painel. **O consumo:** ~14% do limite de 5 h por lote (o lote 02 de 11/12), ~70% nos 5.
