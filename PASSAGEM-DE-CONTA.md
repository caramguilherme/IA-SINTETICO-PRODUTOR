# Passagem para outra conta do Claude (refeita no 4º pente fino, 23/12/2026 ~18h06; as passagens de antes, de 16 a 23/12, estão inteiras no `HISTORICO-CLAUDE-MD.md`, "Movido do PASSAGEM em 23/12/2026")

O aluno usa uma conta do Claude até o limite acabar e passa para outra, sempre na mesma branch. **Todo o conhecimento do projeto está no repositório** (`caramguilherme/ia-sintetico-produtor`, branch `claude/lucid-planck-zz5ob8`). Fora dele ficam só os Artifacts (o Hub de Copies e o dashboard), as conversas dos agentes e o ambiente do Claude Code, que são de cada conta.

## 0-AGORA (23/12/2026 ~18h06, na contatocaram; ler esta primeiro)
1. **A branch:** `git fetch origin claude/lucid-planck-zz5ob8` e `git merge --ff-only FETCH_HEAD`. **O commit vai para a branch e para a `main`** (a 1.16), **só com o repositório privado** (`gh api repos/caramguilherme/ia-sintetico-produtor --jq .private` dando `true`; privado desde 23/12/2026 ~12h18).
2. **Ler:** o `CLAUDE.md` inteiro (a seção 1 é o estado de hoje) e o `PENDENCIAS-DO-ALUNO.md` (só o que está aberto). Para as conversas com os alunos: "O jeito das conversas", abaixo, o começo do `CONTATOS` (as regras 2f a 2s) e as últimas entradas.
3. **O que mudou em 22 e 23/12:**
   - **os horários:** 4 vídeos por dia, 13h, 17h, 19h e 0h, o mesmo vídeo no Insta e no Face (a 7.1);
   - **a copy:** a cópia 100% da mineração, com o dinheiro e o CTA iguais aos do viral, só as datas trocadas, conferida pelo `conferir_copy.py`; a mineração só com vídeo de até 2 dias;
   - **o hook:** o último quadro dele vira a imagem do 1º take falado (a 4d); o cenário pela referência, com o prompt do Felps (`.claude/skills/prompt-nano-banana/referencias/`);
   - **o Face:** não respondemos os comentários; a DM automática está aprovada e adiada pelo aluno ("depois vemos isso", 23/12 ~15h26), junto com o teste do 360p: só quando ele pedir;
   - **os fatos vencidos:** o aluno tem **4 contas do Muse** ("criei 3 e na 4ª travou" não se diz mais).
4. **As leituras:** a 50ª do Discord está registrada (os marcadores na seção 1 do `CLAUDE.md`; o que entra na 51ª, no `HISTORICO-DISCORD/PARA-A-PROXIMA-LEITURA.md`). O grupo do WhatsApp foi lido até 23/12/2026 15h01, pela skill `leitura-grupo-wpp`; a próxima exportação vai em outra pasta.
5. **As mensagens que faltam sair e as retomadas com data:** o `PENDENCIAS`, "As mensagens que faltam mandar".
6. **O que é local, fora do git:** as marcas em `ferramentas-painel/fichas/` (`.passou.json`, `.alarmes.json`, `.leitura.json`). Na conta nova, rodar a `ficha_aluno.py` e o `conferir_volta.py` de novo antes de salvar uma volta.

## O jeito das conversas (as regras inteiras no topo do `CONTATOS-ALUNOS.md`, os itens 2 a 2s)
1. **Salvar o colado** em `MATERIAIS-DMS-COLADAS/<data>-<nome>-<hora>.txt`; os áudios, numa pasta própria, transcritos com o `ferramentas-painel/transcrever_audios_dm.py <pasta> <saida.json>`.
2. **O RECEBIDO** no fim do `CONTATOS` (com o número do assunto: "Recebido (HHhMM, …; o ★ 14):", que a ficha conta) e o que for novo na linha do assunto do quadro vivo do `COMUNIDADE`.
3. **A ficha:** `python3 -I ferramentas-painel/ficha_aluno.py "<nome>" "<usuário>"`, lida inteira (o joao (Sargento) é "joao (Sargento"; o João Chubs é "Chubs").
4. **Os áudios:** `python3 -I ferramentas-painel/achar_audios.py <colado> --pessoa "<nome>"` (`--transcritos` quando já estiverem).
5. **Ler inteiro, com o Read, o `conversa-<nome>.md`** que o `conferir_volta.py "<nome>" <arquivo> --saida <scratchpad>` gera: o código de leitura está em 3 partes espalhadas, e a volta só passa com `--li <código>`. Nunca procurar o código com o grep.
6. **A volta:** rodar primeiro sem `--manter`; ele só entra depois do alarme, com um trecho da fala da pessoa entre aspas. O `--quadro-em-dia` diz o que entrou no quadro.
7. **Salvar a SUGERIDO num comando separado, só depois de ler "passou"** (nunca com `&&` depois de `| tail` ou `| grep`: o erro de 21/12, 2 vezes).
8. **O commit noutro comando, só com `git`** (`git add -A && git commit … && git push …`): a permissão casa com o comando que começa com `git`. A hora dos títulos sai do relógio (`TZ=America/Sao_Paulo date`). Texto com crase, só em heredoc `<<'EOF'`.
9. **O jeito do aluno:** minúsculas, uma pergunta por linha, o porquê com o caso dele, 2 assuntos = 2 mensagens, nunca "bizu" nem "do viral"; a desculpa da demora só com 24 h ou mais; com os do topo, uma pergunta por volta; o Muse primeiro; no HeyGen, nunca "como cria". Toda sugestão conta como enviada (o 2r).
10. **Ler uma DM inteira pelo claude.ai:** o modelo é `MATERIAIS-DMS-COLADAS/prompts/PROMPT-DM-LITO-21-12.md`, com o `-FONTES.md` ao lado.

## Os 2 tipos de troca
- **A pausa do limite de 5 horas** (volta no mesmo dia): na outra conta, só as conversas com os alunos. Não publicar o Hub nem criar agentes. Abrir a sessão no ambiente "ia-sintetico-produtor".
- **A troca de semana** (o limite semanal acabou): os 2 prompts abaixo e o passo a passo da conta nova.

## Os 2 prompts da troca (17/12/2026 ~15h36; o aluno: "que prompt eu posso usar pra te mandar quando eu for trocar de conta? que seja algo que eu possa usar, independente do dia")
**Na conta velha, antes de sair (aos ~98% do limite semanal):**
```
Vou trocar de conta agora. Antes, deixa tudo pronto para a conta nova:
1. Copia o banco do Hub para o git (todas as coleções e as imagens da página), num backup com a data de hoje.
2. Escreve no PASSAGEM-DE-CONTA.md um bloco 0-AGORA novo, com a data de hoje: o que foi feito desde a última troca, o que ficou em andamento e o passo a passo da conta nova.
3. Põe em dia a seção 1 do CLAUDE.md, o topo do PENDENCIAS-DO-ALUNO.md, as conversas dos alunos no CONTATOS e o quadro vivo do COMUNIDADE.
4. Confere que está salvo no git tudo o que conversamos desde a última troca: as copies e os roteiros (copy-ia/), as minerações e os sons (referencias-virais/ e a galeria), os hooks e os prompts de imagem, as métricas (o METRICAS-NORA.csv e o METRICAS-NORA-LEIA.md), a FILA, o FATOS, as LICOES, as regras, as travas e as skills. O que estiver só na conversa, salva agora.
5. Confere que os .py e os .js funcionam, faz commit e push na branch e iguala a main.
Me diz em 3 linhas o que ficou feito e o que só a conta nova consegue fazer.
```
**Na conta nova, a 1ª mensagem:**
```
Continuar o projeto da Nora, que vem de outra conta do Claude.
1. Use a branch claude/lucid-planck-zz5ob8: faça git fetch origin claude/lucid-planck-zz5ob8 e git merge --ff-only FETCH_HEAD antes de tudo.
2. Leia o CLAUDE.md inteiro e o PASSAGEM-DE-CONTA.md, o bloco 0-AGORA mais recente, e siga a ordem dele: o ambiente, o Hub (publicar de novo com o backup mais novo e a minha imagem), os agentes (só quando eu pedir) e o PENDENCIAS-DO-ALUNO.md.
3. Me responda em até 5 linhas: onde estamos, o que foi ao ar por último, o que ficou em andamento e qual é o próximo passo. E me manda o link novo do Hub.
```

## Na conta nova, o passo a passo
1. `git fetch origin claude/lucid-planck-zz5ob8` e `git merge --ff-only FETCH_HEAD` (se o clone for raso, `git fetch --unshallow` antes de comparar com a `main`).
2. Ler o `CLAUDE.md` inteiro, o 0-AGORA, a "O Hub de Copies…" e o `PENDENCIAS-DO-ALUNO.md`.
3. **O ambiente:** testar a rede (`curl -sS -o /dev/null -w "%{http_code}" https://drive.usercontent.google.com` e o mesmo para huggingface.co). Se der 403, a sessão abriu no ambiente errado: o certo é o "ia-sintetico-produtor", e a lista dos endereços e o setup estão no `FATOS-DO-ALUNO.md`, Infraestrutura. O vídeo do Drive baixa com `curl -sS -L -o <arquivo> "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`.
4. **O Hub:** se a conta já tem um (a contatocaram e a tiklojinhadogui têm), pôr em dia a página e o banco dele; se não tem, publicar de novo (abaixo). Trocar o link na seção 1 do `CLAUDE.md` e no `agentes/LEIA.md`.
5. **Os agentes:** as 5 conversas (Editor, Minerador, Analista, Estrategista, Ganchos Visuais) são de cada conta. Criar de novo com o `create_session` (o modelo no `agentes/LEIA.md`) só quando o aluno pedir, e anotar os ids lá.
6. **O dashboard** (se o aluno ainda quiser, além do placar do Hub): recriar pelo `ferramentas-painel/dashboard/COMO-RECRIAR.md`.
7. Commit e push a cada mudança.

## O Hub de Copies e os agentes na troca de conta (16/12/2026 ~01h30; o aluno: "eu consigo migrar os agentes, o site, tudo, pra outra conta?")
- **O Hub** existe em 2 contas, que não se falam: a contatocaram (https://claude.ai/artifact/CGnhFBV7oFXPgHb9wCsGHs, slug `5b48d776-e935-424f-8aed-323f2488c92e`) e a tiklojinhadogui (https://claude.ai/artifact/3y6PH13bAE2ErXccVg1F5F, slug `18073f19-e7cc-4e5d-b7a7-de416cb4221e`).
  - **O jeito 1, sem migrar:** o aluno abre o Hub logado na contatocaram, vai em Compartilhar e convida os e-mails das outras contas dele como Editor, se o menu oferecer o convite por e-mail. Desde 16/12 ~01h30, as regras do banco deixam os Editores gravarem (`write: "admin"`). Assim o mesmo Hub, com os mesmos dados, abre em todas as contas.
  - **O aluno, 16/12 ~01h35: "nao tem a opçao de nao migrar, pq eu vou precisar migrar. meu limite semanal nao vai durar ate 2h da manha da segunda feira, dia 21".** Vale o jeito 2, com o `ferramentas-painel/hub/backup_para_seed.py` (testado em 16/12 ~01h35 nas copies: os documentos saem iguais aos do seed). **Quando o limite estiver no fim, o aluno avisa antes de sair, para dar tempo da cópia.**
  - **O jeito 2, publicar de novo na conta nova** (se o convite não existir): antes de sair, a conta velha copia o banco para o git (`db_list` de cada coleção: `dias`, `copies`, `refs`, `fatias`, `mineracao`, `ganchos_visuais`, `agentes`, `placar`, `recados`, `plano`, `futuras`, `rotina_dias` e o documento `rotina/modelo`, em `ferramentas-painel/hub/backup-<data>/`); a conta nova publica `ferramentas-painel/hub/index.html` e `boneco.webp`, declara o `db` e o `assets` e grava os documentos (`db_write_files`). **Os prints enviados pela página** são arquivos dessa página: um por um, `read_asset` na velha e `upload_asset` na nova, trocando o id dentro de `copies/<id>.imgs`. O link novo é outro.
- **Os agentes** são conversas do Claude Code desta conta e não mudam de conta. As regras deles estão no git (`agentes/`); na conta nova, a conversa principal cria de novo as 5 com o `create_session` (o mesmo título, a etiqueta `agentes`, o repositório, a branch e o papel no início; o modelo no `agentes/LEIA.md`). O histórico das conversas fica na conta velha.
- **A imagem do aluno** (o boneco do topo): o arquivo é o `ferramentas-painel/hub/backup-2026-12-17/asset__54926d0d12ee1ff50ac2c2f45145ef3f__boneco-do-aluno.jpg`; na conta nova, `upload_asset` e trocar o id no campo `boneco` do `rotina/modelo`.
- **O backup mais novo do banco** é o `ferramentas-painel/hub/backup-2026-12-17/` (49 documentos e o `ARQUIVOS.json` para o `db_write_files`); o modelo da Rotina em vigor (13h, 17h, 19h e 0h) é o `ferramentas-painel/hub/rotina-1612.json`.
