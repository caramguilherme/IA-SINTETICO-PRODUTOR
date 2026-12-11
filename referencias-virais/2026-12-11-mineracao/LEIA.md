# A mineração de 11/12/2026, pela extensão do Chrome (régua v3)

**O que veio (11/12 ~18h45):** o export do Instagram de mineração do aluno (`instagram-_guilherme4real-2026-12-11-….zip`, só a pasta `connections/followers_and_following`), mandado sem palavras, depois do combinado das ~18h15 ("depois eu vou te mandar todos os perfis que eu sigo, pra daí você separar em cada prompt"). O zip não vai para o repositório; daqui só sai a lista dos seguidos do nicho.

**A lista (`perfis-seguidos.txt`, 90 perfis, os seguidos mais recentes primeiro):** dos 113 seguidos, ficaram os 90 seguidos a partir de 22/10/2026 (o 1º do nicho, o @scarlletmorgantarot); saíram os 20 de dez/2024 a jul/2025, de antes do projeto (perfis pessoais; os nomes não entram aqui), e os 3 do curso (@gstalves, @mvmcreators e @appyon.io, seguidos em 08/12 pelo story da ferramenta). Os 16 perfis do Evair (11/12) estão todos na lista.

**Os prompts (`prompts/`):** 5 lotes de 18 (`PROMPT-LOTE-01.md` a `05`), gerados pelo `ferramentas-painel/mineracao/montar_lotes.py` a partir do prompt conferido; cada um com o seu `-FONTES.md`, e os 5 passaram na 1.9b (os pontos fracos são os números dos nomes dos perfis, copiados da lista, e os 12, 2 e 15 do modelo).

**A ordem:** o lote 01 primeiro; o `.md` que voltar eu confiro (se a tabela veio no formato que o `regua_v3.py` lê) antes de mandar o lote 02. Cada `mineracao-lote-NN.md` vai para `lotes/`; no fim, `python3 -I ferramentas-painel/mineracao/regua_v3.py referencias-virais/2026-12-11-mineracao/lotes/*.md` (no máximo 15 para baixar, 2 por conta).

**113 no export, 85 no perfil (o aluno, ~18h50: "No meu insta eu sigo 85 / E nao 113"):** o `following.json` tem 113 entradas, 2 delas marcadas como apagadas (`__deleted__…`); a diferença deve ser de contas apagadas ou desativadas, que o export guarda e o contador do perfil não conta, e do que mudou depois do export. Não muda a mineração: a extensão abre cada perfil pelo nome, seguindo ou não. Por isso o prompt ganhou o passo 6 (o perfil que não abre vira uma linha com a idade "não abre", e ela segue), e o `regua_v3.py` lista esses perfis à parte. Os 5 lotes foram gerados de novo e passaram na 1.9b; o lote 01 já mandado não tem o passo 6.

**O aluno (~18h55): "Se tirar o gustavo, appyon e mvm sao 82".** A lista tem 90: cerca de 8 devem ser contas que não abrem mais (apagadas, desativadas ou deixadas de seguir depois do export). O passo 6 cobre: a extensão anota "não abre" e segue.

**Os perfis parados (o aluno, ~18h55: "Tinha algumas contas que eu seguia do nicho que eu parei de seguir porque já não posta mais vídeo… 4, 5 dias, 1 semana, 2 semanas que não posta… provavelmente foi conta que caiu"):** do lote 02 em diante, o prompt abre primeiro o Reel mais recente e, se tiver mais de 2 dias, anota "sem recente" e pula o perfil sem calcular o normal (o passo 3 novo). O lote 01 ficou como foi mandado (com o passo 6). No fim, os perfis "sem recente" e "não abre" saem da próxima mineração.
