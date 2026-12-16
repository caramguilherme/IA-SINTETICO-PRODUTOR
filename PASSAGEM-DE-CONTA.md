# Passagem para outra conta do Claude (refeita no pente fino de 16/12/2026 ~02h; as passagens de 29/11 a 15/12, como estavam, estão no `HISTORICO-CLAUDE-MD.md`, "Movido do PASSAGEM")

O aluno usa uma conta do Claude até o limite semanal acabar e passa para outra, sempre na mesma branch. **Todo o conhecimento do projeto está no repositório** (`caramguilherme/ia-sintetico-produtor`, branch `claude/lucid-planck-zz5ob8`). Fora dele ficam só os Artifacts (o Hub de Copies e o dashboard), as conversas dos agentes e o ambiente do Claude Code, que são de cada conta.

## 0-AGORA (a próxima troca, da contatocaram para outra conta, antes de 21/12 02h)
**Antes de sair (na contatocaram), quando o aluno avisar que o limite está no fim:**
1. Copiar o banco do Hub para o git: o `db_list` (`as_file`) de cada coleção e o `ferramentas-painel/hub/backup_para_seed.py` (abaixo, "O Hub de Copies…"); os prints enviados pela página, com o `read_asset`, para a pasta do backup.
2. Pôr em dia a seção 1 do `CLAUDE.md` e o topo do `PENDENCIAS-DO-ALUNO.md`; commit e push.

**Na conta nova, antes de tudo:**
1. `git fetch origin claude/lucid-planck-zz5ob8` e `git merge --ff-only FETCH_HEAD` (se o clone for raso, `git fetch --unshallow` antes de comparar com a `main`).
2. Ler o `CLAUDE.md` inteiro, esta seção e a "O Hub de Copies…", e o topo do `PENDENCIAS-DO-ALUNO.md`.
3. **O ambiente:** testar a rede (`curl -sS -o /dev/null -w "%{http_code}" https://drive.usercontent.google.com` e o mesmo para huggingface.co). Se der 403, a lista dos endereços e o setup estão no `FATOS-DO-ALUNO.md`, Infraestrutura (o ambiente `ia-sintetico-produtor`). O vídeo do Drive baixa com `curl -sS -L -o <arquivo> "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`.
4. **O Hub:** publicar de novo e gravar os dados (abaixo); trocar o link na seção 1 do `CLAUDE.md` e no `agentes/LEIA.md`.
5. **Os agentes:** criar de novo as 5 conversas com o `create_session` (o modelo no `agentes/LEIA.md`) e anotar os ids novos lá.
6. **O dashboard** (se o aluno ainda quiser, além do placar do Hub): recriar pelo `ferramentas-painel/dashboard/COMO-RECRIAR.md`.
7. Commit e push a cada mudança.

## O Hub de Copies e os agentes na troca de conta (16/12/2026 ~01h30; o aluno: "eu consigo migrar os agentes, o site, tudo, pra outra conta?")
- **O Hub** (https://claude.ai/artifact/CGnhFBV7oFXPgHb9wCsGHs, slug `5b48d776-e935-424f-8aed-323f2488c92e`, dono: a contatocaram).
  - **O jeito 1, sem migrar:** o aluno abre o Hub logado na contatocaram, vai em Compartilhar e convida os e-mails das outras contas dele como Editor, se o menu oferecer o convite por e-mail. Desde 16/12 ~01h30, as regras do banco deixam os Editores gravarem (`write: "admin"`). Assim o mesmo Hub, com os mesmos dados, abre em todas as contas.
  - **O aluno, 16/12 ~01h35: "nao tem a opçao de nao migrar, pq eu vou precisar migrar. meu limite semanal nao vai durar ate 2h da manha da segunda feira, dia 21".** Vale o jeito 2, com o `ferramentas-painel/hub/backup_para_seed.py` (testado em 16/12 ~01h35 nas copies: os documentos saem iguais aos do seed). **Quando o limite estiver no fim, o aluno avisa antes de sair, para dar tempo da cópia.**
  - **O jeito 2, publicar de novo na conta nova** (se o convite não existir): antes de sair, a conta velha copia o banco para o git (`db_list` de cada coleção: `dias`, `copies`, `refs`, `fatias`, `mineracao`, `ganchos_visuais`, `agentes`, `placar`, `recados`, `plano`, `futuras`, `rotina_dias` e o documento `rotina/modelo`, em `ferramentas-painel/hub/backup-<data>/`); a conta nova publica `ferramentas-painel/hub/index.html` e `boneco.webp`, declara o `db` e o `assets` e grava os documentos (`db_write_files`). **Os prints enviados pela página** são arquivos dessa página: um por um, `read_asset` na velha e `upload_asset` na nova, trocando o id dentro de `copies/<id>.imgs`. O link novo é outro.
- **Os agentes** são conversas do Claude Code desta conta e não mudam de conta. As regras deles estão no git (`agentes/`); na conta nova, a conversa principal cria de novo as 5 com o `create_session` (o mesmo título, a etiqueta `agentes`, o repositório, a branch e o papel no início; o modelo no `agentes/LEIA.md`). O histórico das conversas fica na conta velha.

