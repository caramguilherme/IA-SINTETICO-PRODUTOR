# A mineração de 11/12/2026, pela extensão do Chrome (régua v3)

**O que veio (11/12 ~18h45):** o export do Instagram de mineração do aluno (`instagram-_guilherme4real-2026-12-11-….zip`, só a pasta `connections/followers_and_following`), mandado sem palavras, depois do combinado das ~18h15 ("depois eu vou te mandar todos os perfis que eu sigo, pra daí você separar em cada prompt"). O zip não vai para o repositório; daqui só sai a lista dos seguidos do nicho.

**A lista (`perfis-seguidos.txt`, 90 perfis, os seguidos mais recentes primeiro):** dos 113 seguidos, ficaram os 90 seguidos a partir de 22/10/2026 (o 1º do nicho, o @scarlletmorgantarot); saíram os 20 de dez/2024 a jul/2025, de antes do projeto (perfis pessoais; os nomes não entram aqui), e os 3 do curso (@gstalves, @mvmcreators e @appyon.io, seguidos em 08/12 pelo story da ferramenta). Os 16 perfis do Evair (11/12) estão todos na lista.

**Os prompts (`prompts/`):** 5 lotes de 18 (`PROMPT-LOTE-01.md` a `05`), gerados pelo `ferramentas-painel/mineracao/montar_lotes.py` a partir do prompt conferido; cada um com o seu `-FONTES.md`, e os 5 passaram na 1.9b (os pontos fracos são os números dos nomes dos perfis, copiados da lista, e os 12, 2 e 15 do modelo).

**A ordem:** o lote 01 primeiro; o `.md` que voltar eu confiro (se a tabela veio no formato que o `regua_v3.py` lê) antes de mandar o lote 02. Cada `mineracao-lote-NN.md` vai para `lotes/`; no fim, `python3 -I ferramentas-painel/mineracao/regua_v3.py referencias-virais/2026-12-11-mineracao/lotes/*.md` (no máximo 15 para baixar, 2 por conta).
