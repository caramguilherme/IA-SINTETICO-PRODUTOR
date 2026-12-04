# Passagem para outra conta do Claude (atualizado em 04/12/2026 ~01h para a edição avulsa do nora92 e do aq01 numa outra conta; antes, 02/12/2026 ~10h50, na passagem pedida pelo aluno com 96% do limite semanal; a anterior foi em 29/11 ~22h50)

O aluno usa uma conta do Claude até o limite semanal acabar e passa para outra. Este arquivo diz o que a sessão nova faz primeiro. **Todo o conhecimento do projeto está no repositório** (regras, lições, estratégia, fatos, contatos, métricas, roteiros, painéis, histórico do Discord, aulas, VSL, briefings e a cópia principal do doc do MVM). Fora dele ficam só os Artifacts (painéis, dashboard) e o ambiente do Claude Code, que são de cada conta: a sessão nova recria os dois.

**Branch com tudo:** `claude/lucid-planck-zz5ob8` do repositório `caramguilherme/ia-sintetico-produtor` (a `main` foi atualizada igual a ela em 29/11 ~22h50; mesmo assim, a sessão nova traz a branch, como abaixo, para pegar o que veio depois).

## 0-AGORA. Só a edição do nora92 e do aq01 numa outra conta (04/12/2026 ~01h; o aluno, com 95% do limite de 5 h da tiklojinhodogui: "vou precisar usar a outra conta só pra editar o video do nora92 e de aquecimento01")
**A conta principal continua a tiklojinhodogui** (os painéis, o dashboard e o site da mineração estão nela). A outra conta entra **só para editar 2 vídeos** e devolve a branch.
1. **Antes de tudo:** `git fetch origin claude/lucid-planck-zz5ob8` e `git merge --ff-only FETCH_HEAD` (a branch estava em dia às ~01h de 04/12, commit `861bfa0` ou depois). Ler o `CLAUDE.md` (seções 0 e 1), o `REGRAS-DA-NORA.md` seção 12 (montagem e edição) e a skill `editar-video-nora`.
2. **O que editar (P45, pela skill `editar-video-nora`), quando o aluno mandar o montado de cada um:**
   - **nora92** (`PAINEL-NORA92.html`, o pacote dentro dele; gerador `ferramentas-painel/dia-0312/build_mineracao_0312.py`): **Insta** = T01 ao T17, com o texto do topo "SCORPIO: SOMETHING BIG IS ABOUT TO HAPPEN TO YOU BEFORE DECEMBER 7TH" o vídeo todo (a tela do m01 da mystikjam: caixa escura pequena no topo), o 777 no alto à direita e o 11:11 à esquerda, a legenda no meio da tela (12.3) e a seta grande no CTA do story; **Face** = T20 (o gancho gerado de novo) + T02, T03, T04, T05, T06, T07, T08, T09, T11, T14, T12 + T19 (o pedido "Comment two two two below if you believe what I just told you.") + T18 (o CTA do 1º comentário), sem texto no topo, com a caixa do comentário no fim. Postagem: ~02h30 a 03h00 de 04/12.
   - **noraaq01** (`PAINEL-NORAAQ01.html`; gerador `build_aquecimento_0312.py`): o aquecimento, sem oferta. **Insta** = T01 ao T04, sem texto no topo, o 11:11 e o 222 nos cantos de cima, a legenda no meio; **sem seta e sem faixa do story** (o aquecimento não manda para o story). **Face** = T05 (o gancho gerado de novo) + T02, T03, T04 (o pedido de seguir e comentar entra no Face desde 04/12, regra 4.1). Postagem: até 0h00 de 03 para 04/12.
   - **Nos 2:** o começo medido pela energia (sem o suspiro antes da 1ª palavra: o erro do nora91, `LICOES` 03/12); cortar palavra repetida ou trocada pelo Muse (conferir a fala contra o painel, take por take); a troca de plano por take (a aula 2 do sprint); abaixo de 3 min (12.6); crf 17 medium.
   - **[04/12 ~10h20] Os sons do nora92 (regra 12.4b, com trava no `editar_video.py`):** a linha do nora92 na seção "Na Nora" do `referencias-virais/2026-12-03-mineracao/som/ONDE-ENTRAM-OS-SONS.md`: o estalo de fogo entre o T15 e o T16 e, no fim, a subida e o impacto, pelos arquivos da galeria `ferramentas-painel/ferramentas/sons/galeria-mineracao/2026-12-03/` (skill `editar-video-nora`, passo 6d). O noraaq01 não leva som.
   - **[04/12 ~12h] Antes de editar, trazer a branch:** os editores (`editar_0412.py` e `editar_simples_2311.py`) mudaram para o `cortar_sincronizado.py`; o jeito antigo tirava o som da boca a cada corte (`LICOES`, 04/12 ~12h).
3. **O story do nora92** (novo, regra 6.1 de 04/12): o texto está no painel ("Scorpio… the universe tried to reach you four times. Don't ignore this one." e o adesivo "MY READING ✨"). O aluno faz no app; se ele mandar a imagem, a skill `story-nora` põe o texto.
4. **Não fazer na outra conta:** mexer nos painéis, nas regras ou nos geradores; republicar Artifact (os links são da tiklojinhodogui). Só editar, registrar (a spec em `ferramentas-painel/ferramentas/specs/`, a linha na `BIBLIOTECA-DE-TAKES.md` e, se o aluno disser que postou, o `METRICAS-NORA.csv` e o "Postado" do `CLAUDE.md`), commit e push na branch.
5. **Na volta para a tiklojinhodogui:** `git fetch` e `git merge --ff-only` antes de qualquer coisa. Os lembretes marcados na sessão da tiklojinhodogui (as métricas do nora91 às 02h de 04/12, a potencialização dos outros 13 painéis às 11h, a DM do Face às 14h, a proxy e o GeeLark às 11h de 05/12) chegam só nela.

## 0. Prioridade da próxima conta (02/12/2026 ~10h50; o aluno: "vc consegue deixar tudo no jeito? documentos, arquivos, skills, tudo atualizado certinho no github, sem nada pra tras, sem perdermos nada")
**A conta que sai:** a desta sessão. Pelo registro, é a **contatocaram**, em uso desde 29/11 ~23h10. O aluno a chamou de "caram.guilherme" em 02/12 ~10h45, então **a sessão nova anota na seção 1 do `CLAUDE.md` qual conta é, pelo que o aluno disser**.
- **Os Artifacts dela só abrem logados nela:** os painéis do nora90 ao nora97 (links no `CLAUDE.md`, seção 1) e o dashboard "Métricas da Nora".
- **Tudo está na branch `claude/lucid-planck-zz5ob8`:** regras, skills, painéis, specs, transcrições, slides e o CSV.
- **A `main` ficou 122 commits atrás.** Só se iguala com o ok do aluno.
- **Fora do repositório, de propósito:** os vídeos finais do nora90 (o aluno já tem os 4) e o Loom da aula 2 do sprint (a transcrição e os slides estão no repositório).

**[02/12 ~13h45, feito na conta nova: branch trazida, ambiente `ia-sintetico-produtor` criado, painéis do nora91 ao nora97 em 1 versão e publicados, dashboard recriado (links no `CLAUDE.md`, seção 1). Faltam as perguntas do item 5.]**

1. **Trazer a branch:** `git fetch origin claude/lucid-planck-zz5ob8` e `git merge origin/claude/lucid-planck-zz5ob8`, na branch que o sistema der. Se for outra, trabalhar nela e anotar o nome no `CLAUDE.md`, seção 1.
2. **Ambiente:** `pip install -q faster-whisper gdown yt-dlp` (e, para o som da mineração, `pip install -q librosa scipy soundfile onnxruntime transformers matplotlib`) e testar a rede: `curl -sS -o /dev/null -w "%{http_code}" https://drive.usercontent.google.com` e o mesmo para https://huggingface.co e https://www.loom.com. Se der 403, o passo 1b da seção 3.
3. **Ler antes de responder:**
   - o `CLAUDE.md` inteiro (o estado da seção 1 e o diário de 02/12 na seção 4);
   - o `REGRAS-DA-NORA.md` inteiro, com as regras novas de 02/12:
     - a 10.13 (a fala do Muse, com trava);
     - a 12.3 (a legenda no meio da tela);
     - a 3.7b (o engajamento no Insta);
     - o item de processo da seção 1 (proposta de regra nunca fica parada);
   - o `FATOS-DO-ALUNO.md` (nunca perguntar o que está lá), o `CONTATOS-ALUNOS.md` e o `PENDENCIAS-DO-ALUNO.md`.

   Antes de roteiro, fala nova, prompt ou painel, a leitura obrigatória da seção 0, item 1, do `CLAUDE.md`.
4. **O dia 02/12 (detalhe no `CLAUDE.md`, seção 1, e no diário de 02/12):**
   - **O nora90 está no ar** desde 02/12 02h35. No Insta, só a V1, como reel normal; no Face, o nora90-final-FACE. Com ~8 h, o Insta estava em ~150 e o Face abaixo de 100. A medição de 24 h é por volta das 02h35 de 03/12.
   - **O reel de teste ("Trial") não existe na conta da Nora** (`FATOS`, 02/12). A V2 e a V3 do nora90 ficaram guardadas: o mesmo vídeo no feed é conteúdo repetido, e no Face o corte do Insta quebra a 4.1 e a 4.3.
   - **A variação do Face com o texto do V2:** não recomendada (regra 4.4; o Face está parado em ~200 desde 25/11).
   - **Os 7 painéis seguintes (nora91 a nora97)** já têm a regra 10.13, a contagem de palavras no aviso do Muse e o engajamento (o envio no T09 e o "So follow me" no T14). Antes de republicar nesta conta, falta:
     - **ajustar o Insta para 1 versão por vídeo** (o V1, sem texto no topo), porque o painel ainda fala em 3 reels de teste e na grade das 20h00, 22h30 e 01h00 com as 3 versões juntas;
     - **aplicar a "Nora menos perfeita", se o aluno aprovar** (a pergunta de 02/12 ~10h40).

     Depois: `node ferramentas-painel/conferir-painel.js` com "ERR: nenhum", `node ferramentas-painel/abrir-painel.js NN` com "falha: false", publicar e trocar os links no `CLAUDE.md`, seção 1.
   - **Na edição do nora91 em diante:** pôr no `separar_takes_2611.py` os começos novos:
     - o T09 começa em "an energy of";
     - o T10 em "now save this";
     - o T14 em "so follow me";
     - o T15 em "that's why i left you";
     - o T16 é o gancho de novo.

     Conferir pela energia o fim do T15 e o começo do T16 (`LICOES`, 02/12). A legenda já sai no meio, com o contorno grosso, pelo padrão do `editar_simples_2311.py`.
   - **Story:** repostado em ~01h55 de 02/12. Repostar antes do 1º post da noite.
   - **Sprint:** a aula 3 é hoje, às 20h (estrutura de contas e de conteúdo); pedir a gravação. A tarefa 02 vence hoje às 19h, e o rascunho e o print estão em `MATERIAIS-SPRINT-2-01-12/`.
   - **Em 05/12, renovar o GeeLark e a proxy.** Lembrar o aluno a partir de 04/12.
5. **As perguntas abertas ao aluno** (fazer 1 vez, numeradas):
   1. Ele faz a mineração nova hoje? A última é de 29/11, e o Face precisa de um corpo novo. Pedir que anote também a idade e a aparência das avatares que performam.
   2. Ajusto a "Nora menos perfeita" nos painéis do nora91 ao nora97? É a mesma Nora: pele com poros e textura, marquinhas, linhas finas nos olhos, fios soltos, quase sem maquiagem, luz comum de casa, cara de quase 40. Muda só o prompt da imagem.
   3. As propostas 16.2 e 16.3 do `REGRAS-DA-NORA.md` entram?
   4. Os horários do nora91 ao nora97 com 1 versão por vídeo.
   5. A pessoa mais velha numa conta nova entra na decisão das avatares.
6. **Métricas:** testar se o dashboard abre nesta conta (Artifact `read` de https://claude.ai/artifact/HDHhSEAgHf82TWckygZFSx). Se não abrir, recriar pelo `ferramentas-painel/dashboard/COMO-RECRIAR.md`, a partir do `METRICAS-NORA.csv` (199 linhas; as do nora90 ainda sem números) e trocar o link no `CLAUDE.md`.
7. **Skills:** as do projeto estão em `.claude/skills/` e carregam sozinhas: `editar-video-nora` e `estilo-visual-nora`, com a legenda no meio desde 02/12, `metricas-nora`, `leitura-discord-nora`, `story-nora` e as 3 dos prompts de copy (`estrutura-invisivel-copy`, `modelar-copy-vencedora`, `variacoes-copy`). As do claude.ai (`leitura-discord-mvm` v3 e `doc-mvm-legacy` v2) ficam na conta do claude.ai do aluno, com os zips em `ferramentas-painel/skills/`.

## 0-anterior. A passagem de 29/11/2026 ~22h50 (da caram.guilherme para a contatocaram; histórico)
 (revisto em 29/11/2026 ~22h50, na passagem da conta caram.guilherme para a contatocaram, pedida pelo aluno: "deixar tudo no jeito… sem nada pra trás, sem perdermos nada")
**Tudo está no GitHub:** a branch `claude/lucid-planck-zz5ob8` e a `main` (igual à branch em 29/11 ~22h50, com o ok do aluno). **A conta que sai é a caram.guilherme** (em uso de 18/11 ~08h46 a 29/11 ~22h50, no ambiente `ia-sintetico-produtor`); os Artifacts dela (os painéis do nora70 ao nora88, os extras do Face e o noracurto2611) só abrem logados nela. **Nada ficou só no scratchpad dela** além dos vídeos finais já entregues ao aluno; as specs, as palavras, os cortes e os mapas de cada edição estão em `ferramentas-painel/ferramentas/specs/`. Ordem na conta nova:

1. **Trazer a branch:** `git fetch origin claude/lucid-planck-zz5ob8` e `git merge origin/claude/lucid-planck-zz5ob8` na branch que o sistema der à sessão nova (se o sistema mandar usar outra branch, trabalhar nela e anotar o nome na seção 1 do `CLAUDE.md`). Anotar também que a conta é a contatocaram.
2. **Ambiente:** testar o "Default" (`curl -sS -o /dev/null -w "%{http_code}" https://drive.usercontent.google.com` e o mesmo para https://huggingface.co). Se der 403, propor ao aluno (create_environment, ele aprova no cartão) um ambiente pessoal `ia-sintetico-produtor` com os hosts scoped.com.br, www.scoped.com.br, drive.google.com, drive.usercontent.google.com, huggingface.co, cdn-lfs.hf.co, cdn-lfs.huggingface.co, cas-bridge.xethub.hf.co, us.aws.cdn.hf.co, www.instagram.com, i.instagram.com, docs.google.com, chat-muse-vinicius-7f29c1.netlify.app, www.transfernow.net, muse.ai, storage-do-nyc3.transfernow.net, tnow-bucket-cf-enam-f.transfernow.net, us06web.zoom.us, www.loom.com, cdn.loom.com, luna.loom.com, player-vz-cf4d4554-397.tv.pandavideo.com.br, b-vz-cf4d4554-397.tv.pandavideo.com.br e cdn.pandavideo.com, os registros de pacotes ligados e o setup `pip install -q faster-whisper gdown`. Sem o Drive e o Hugging Face não dá para baixar o montado nem transcrever.
3. **Ler antes de responder:** o `CLAUDE.md` inteiro (o estado na seção 1 e o diário de 29/11 na seção 4), o `REGRAS-DA-NORA.md` (o único documento de regras), o `FATOS-DO-ALUNO.md` (nunca perguntar o que está lá) e o `CONTATOS-ALUNOS.md`. Antes de roteiro, fala nova, prompt ou painel: a leitura obrigatória da seção 0, item 1, do `CLAUDE.md`.
4. **Republicar como Artifacts os painéis ainda não postados** (desde o pente fino de 01/12, na raiz só fica o `PAINEL-MODELO.html` e os painéis novos; os postados estão em `arquivo/paineis/`). Para cada um: ler o arquivo inteiro, `node ferramentas-painel/conferir-painel.js PAINEL-NORANN.html` com "ERR: nenhum" e `node ferramentas-painel/abrir-painel.js NN` com "falha: false"; publicar e trocar o link na seção 1 do `CLAUDE.md`. Em 01/12 ~06h, não havia painel sem postar.
5. **O dia:** o que está no ar, as réguas, o story e o que espera o aluno estão no `CLAUDE.md` (seção 1, "Agora") e no `PENDENCIAS-DO-ALUNO.md` (o "Hoje" no topo). O dashboard é o da contatocaram (o link e o asset na seção 1).
6. **Pendências do aluno:** perguntar uma vez, numeradas, só o que estiver aberto no `PENDENCIAS-DO-ALUNO.md`. As de 29/11 (o rosto da avatar nova, a capa e a bio do Face, as horas do nora79-VAR2911-FACE e do nora86 e os prints) foram respondidas em 29/11 ~23h50.
7. **Métricas:** testar se o dashboard da 6ª conta abre nesta conta (Artifact `read` de https://claude.ai/artifact/HDHhSEAgHf82TWckygZFSx). Se abrir, esta é a 6ª conta e os links dela valem; se não, recriar pelo `ferramentas-painel/dashboard/COMO-RECRIAR.md`.
8. **Skills:** as do projeto estão em `.claude/skills/` e carregam sozinhas. As do claude.ai (`leitura-discord-mvm` v3 e `doc-mvm-legacy` v2) ficam na conta do claude.ai onde o aluno faz a leitura do Discord; os zips estão em `ferramentas-painel/skills/`, se ele precisar instalar de novo.

## 1. Antes de colar a mensagem (aluno)
1. Na conta nova, abrir o Claude Code na nuvem (claude.ai/code) e começar uma sessão **com o repositório `caramguilherme/ia-sintetico-produtor`**.
2. Se o repositório não aparecer ou o envio (push) falhar: conectar o GitHub na conta nova e instalar o Claude GitHub App no repositório (já aconteceu em 26/10; `FATOS-DO-ALUNO.md`, GitHub).
3. Colar a mensagem da seção 2 como primeira mensagem.

## 2. Mensagem para colar na sessão nova
> Sou o Guilherme. Estou trazendo o projeto da Nora da minha outra conta do Claude para esta. Todo o trabalho está no repositório `caramguilherme/ia-sintetico-produtor`, na branch `claude/lucid-planck-zz5ob8` (a `main` está atrás; use a branch). Primeiro traga essa branch para a sua: `git fetch origin claude/lucid-planck-zz5ob8` e `git merge origin/claude/lucid-planck-zz5ob8`. Depois leia o `PASSAGEM-DE-CONTA.md` e siga a seção 0 na ordem. Me responda sempre em português, curto, começando pelo que eu faço agora. No fim, me mande os links novos dos painéis e me pergunte o que eu já fiz desde a última mensagem na outra conta.

(A mensagem que o aluno cola fica também na resposta do chat de 02/12 ~10h50, no formato de copiar.)

## 3. Passo a passo da sessão nova
1. **Trazer a branch** (comandos acima) e conferir que chegaram `CLAUDE.md`, `FATOS-DO-ALUNO.md`, `CONTATOS-ALUNOS.md`, `LICOES-FLOW-E-PROMPTS.md`, `COMUNIDADE-E-ESTRATEGIA.md`, `METRICAS-NORA.csv` e os `PAINEL-NORANN.html` dos vídeos ainda não postados (`CLAUDE.md`, seção 1). Anotar na seção 1 do `CLAUDE.md` a conta nova (e a branch, se for outra).
1b. **Ambiente do Claude Code (06/11/2026; revisto em 11/11):** **primeiro testar o "Default" da conta nova** (`curl -sS -o /dev/null -w "%{http_code}" https://drive.usercontent.google.com` e o mesmo para huggingface.co): na 6ª conta ele já tinha rede sem restrição e bastou `pip install -q faster-whisper gdown`. Só se der 403: cada conta do Claude tem os seus ambientes. Na conta nova, o padrão costuma liberar pouca coisa (na 5ª conta, só scoped.com.br): o Google Drive (vídeos acima de 30 MB) e o modelo da transcrição davam 403. Criar um ambiente pessoal chamado `ia-sintetico-produtor` (create_environment, com o aluno aprovando no cartão), com os hosts scoped.com.br, www.scoped.com.br, drive.google.com, drive.usercontent.google.com, huggingface.co, cdn-lfs.hf.co, cdn-lfs.huggingface.co, cas-bridge.xethub.hf.co, us.aws.cdn.hf.co, docs.google.com (ler doc público pela visão `/mobilebasic`), www.instagram.com e i.instagram.com (o Insta não entrega reel sem login; reel vem do aluno como arquivo), e o setup `pip install -q faster-whisper gdown`; ou o aluno adiciona esses hosts em Allowed domains do ambiente padrão. Baixar vídeo do Drive com `curl -sS -L -o <pasta>/noraNN-montado.mp4 "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"` (o `gdown` cai num servidor do Google que a rede não libera).
2. **Ler antes de responder:** o `CLAUDE.md` inteiro, o `REGRAS-DO-AGENTE.md` (P1 a P47), o `FATOS-DO-ALUNO.md` (nunca perguntar o que está lá), o `CONTATOS-ALUNOS.md` (toda resposta sugerida conta como enviada; não lembrar de novo) e as últimas entradas do `COMUNIDADE-E-ESTRATEGIA.md`. **Antes de qualquer roteiro, fala nova ou painel: a leitura completa do `LEIA-TUDO-ANTES.md`**, com o registro no roteiro e no painel.
3. **Recriar o dashboard "Métricas da Nora"** pela receita de `ferramentas-painel/dashboard/COMO-RECRIAR.md` (tipo Dashboard da conta; CSV sem o BOM como asset; os documentos do banco a partir de `ferramentas-painel/dashboard/store/` e o `index.html`). Trocar o link no `CLAUDE.md` (seção 1), no `METRICAS-NORA-LEIA.md` e no `COMO-RECRIAR.md`.
4. **Doc do MVM (atualizado em 06/11):** a cópia principal é `PLANO-MVM-LEGACY-APPYON.md`, no repositório; a sessão nova só lê e atualiza esse arquivo (doc do claude.ai não abre entre contas). Recriar um doc para ler só se o aluno pedir. Histórico: o vivo era https://claude.ai/artifact/2KP736NhHJUXjF4s4JkANs, mantido também pela conversa do aluno no claude.ai (que faz as leituras do Discord e guarda a skill `doc-mvm-legacy`). A sessão nova tenta ler esse doc. **Se abrir, segue editando ele. Se não abrir** (é de outra conta), avisar o aluno: ou ele compartilha o doc com a conta nova, ou a sessão recria o doc a partir de `PLANO-MVM-LEGACY-APPYON.md` (cópia exportada do doc vivo em 05/11 ~14h, revisão 138, idêntica a ele) e troca o link na skill do claude.ai. **Não instalar o zip da skill do repositório** sem conferir com o aluno: ele é só cópia da skill do claude.ai.
5. **Painéis:** republicar como Artifacts os `PAINEL-NORANN.html` dos vídeos que ainda não foram postados (a seção 1 do `CLAUDE.md` diz quais), depois de ler cada arquivo inteiro e rodar `node ferramentas-painel/conferir-painel.js` ("ERR: nenhum"). Se a imagem da cena ainda não foi aprovada, fechar o LIVRE e as movimentações pela imagem aprovada antes de publicar (P32). Painéis novos saem do `PAINEL-MODELO.html` e dos scripts de `ferramentas-painel/` (o mais recente: `ferramentas-painel/dia-1711/build_dia_1711.py`; os do kit e do dia 11 em `kit-portal/` e `dia-1111/`; os antigos em `arquivo/ferramentas-antigas/`).
6. **Edição automática (P45):** o ambiente do passo 1b instala o `faster-whisper` e o `gdown` (o modelo "small" baixa no 1º uso, com `HF_HUB_DISABLE_XET=1`). A fonte, as imagens do desejo e as avaliações estão no repositório (`ferramentas-painel/ferramentas/fontes/`, `ferramentas-painel/imagens-fixas/`, `provas-trustpilot/`). Specs prontas em `ferramentas-painel/ferramentas/specs/`: desde 15/11, no padrão de alto contraste do Clone R50, o modelo é a `spec-nora65-v2.json` (e a `-FACE-v2`); com hook, tela dividida e imagens do desejo, as do nora67 e do nora68 (`spec-nora67.json`, `desejo-nora67.json` e as `-FACE`, com o `ferramentas-painel/ferramentas/montar_desejo.py`); o visual limpo do modelo da claire_mayaus (teste de 17/11) sai do `ferramentas-painel/dia-1711/editar_nora69_limpo.py`; o POV parte da `spec-nora61.json` (montado pelo `ferramentas-painel/dia-1211/pov/montar_pov.py`); as antigas (corpo A `spec-nora48.json`, kit `spec-nora52.json`, `spec-nora59.json` e `spec-nora60.json`) ficam de consulta; o tempo de cada palavra sai de `ferramentas-painel/ferramentas/transcrever_palavras.py`. Os tempos mudam a cada vídeo: transcrever o novo e conferir um quadro de cada trecho. O aluno só manda o `noraNN-montado` (Drive acima de 30 MB).
7. **Commit e push** na branch da sessão nova a cada mudança, com a assinatura que o sistema der.

## 4. Onde está cada coisa
| O quê | Onde |
|---|---|
| Onde paramos, regras em vigor, links, skills do projeto | `CLAUDE.md` (seções 0 a 6) |
| Regras completas do agente (P1 a P47) | `REGRAS-DO-AGENTE.md` |
| Diário antigo (22/10 a 16/11) e os estados superados | `HISTORICO-CLAUDE-MD.md` |
| Regras em vigor, resumidas | `CLAUDE.md`, seção 2 (a versão única desde 06/11) |
| Fatos da conta, funil, telas do quiz, links do story, contatos (linha de cada pessoa) | `FATOS-DO-ALUNO.md` |
| Conversas com outros alunos (P44): método e quadro de cada contato, rascunhos enviados | `CONTATOS-ALUNOS.md` |
| Lições do Flow, dos prompts, do painel e do CapCut (checklist; a de 05/11 sobre o agente que recusou frame inicial e final com fala está no fim) | `LICOES-FLOW-E-PROMPTS.md` |
| Discord, DMs, aulas, estratégia | `COMUNIDADE-E-ESTRATEGIA.md` (conversas inteiras em `HISTORICO-DISCORD/`; até onde foi lido: o marcador "Discord lido até" da seção 1 do `CLAUDE.md`) |
| Funil de Manifestation e a VSL | `BRIEFING-MANIFESTACAO.md` e `ANALISE-FUNIL-MANIFESTATION-VSL.md` |
| Funil do 2º perfil (Love Reading) | `BRIEFING-LOVE-READING.md` (PDF em `BRIEFING-LOVE-READING-AURALY.pdf`) |
| Aulas e materiais | `AULA-IORHAN-30-10-COPY-QUE-CONVERTE.md` (P42), `AULA-02-11-DO-MEDO-AO-DESEJO.md`, `AULA-03-11-TURBINANDO-CRIATIVOS-IORHAN.md` (materiais em `MATERIAIS-CALL-03-11/`), `AULA-06-11-VARIACOES-E-COPY-COM-IA-IORHAN.md` (links em `MATERIAIS-CALL-06-11/LEIA.md`), `AULA-09-11-DO-ZERO-AO-VIDEO-GUSTAVO.md`, `AULA-07-09-ANALISE-DE-FUNIL.md`, `CLONE-DO-GUSTAVO-RESPOSTAS.md` |
| Base dos vídeos de hoje | **desde 29/11: `ROTEIRO-DIA-2911-NORA86-88.md`, `PAINEL-NORA86.html` a `PAINEL-NORA88.html` e `ferramentas-painel/dia-2911/build_dia_2911.py`; a receita e a mineração em `referencias-virais/2026-11-23-mineracao/RECEITA-DA-MAIORIA.md` e `referencias-virais/2026-11-29-mineracao/LEIA.md`; as regras em `REGRAS-DA-NORA.md`.** Antes: `ROTEIRO-DIA-1711-NORA69-70.md` (17/11: o modelo da claire_mayaus, a fala dela com a data de hoje e sem o "free"; análise em `referencias-virais/2026-11-17-claire-mayaus/LEIA.md`); a pesquisa oficial do Manifestation (`MATERIAIS-MANIFESTATION-OFICIAL/`); as falas e as regras nas R39 a R67 do `CLONE-DO-GUSTAVO-RESPOSTAS.md`; a `FILA-DE-IDEIAS-E-TESTES.md`; `BIBLIOTECA-VIDEOS-VIRAIS.md` (seções 49 a 53), `referencias-mineracao/`, `BANCO-DE-HEADLINES.md`; os roteiros dos dias já postados estão em `arquivo/roteiros/` |
| Quando insistir, trocar gancho, copy ou avatar; perfis novos | `VALIDACAO-CONTA-E-AVATAR.md` |
| Números de cada vídeo, Tracker e o diário das leituras | `METRICAS-NORA.csv` e `METRICAS-NORA-LEIA.md` |
| Peças geradas e postadas | `BIBLIOTECA-DE-TAKES.md` |
| Vídeos de referência, pré-ganchos, provas reais | `BIBLIOTECA-VIDEOS-VIRAIS.md`, `BIBLIOTECA-PRE-GANCHOS.md`, `PROVAS-REAIS-TRUSTPILOT.md` |
| Roteiros e painéis | Na raiz, só os dos vídeos ainda não postados (em 18/11: `ROTEIRO-DIA-1711-NORA69-70.md` e `PAINEL-NORA70.html`); os dos postados (até o nora69) em `arquivo/roteiros/` e `arquivo/paineis/` (os geradores acham os pacotes lá); reservas em `arquivo/roteiros/RESERVA-ROTEIRO-*.md` |
| Doc do MVM (curso, Appyon, contas, custos, dicas) | `PLANO-MVM-LEGACY-APPYON.md` (a cópia principal desde 06/11, atualizada a cada leitura do Discord, aula ou aviso) |
| Dashboard, skill, ferramentas | `ferramentas-painel/dashboard/`, `ferramentas-painel/skills/`, `ferramentas-painel/ferramentas/LEIA.md` (`editar_video.py`, fonte Poppins, transcrição) |
| Imagens para a edição | `ferramentas-painel/imagens-fixas/` (as 3 do desejo) e `provas-trustpilot/` (7 avaliações reais; as `-sem-hora` são as de uso) |

Os vídeos e prints que o aluno mandou ficaram só nas sessões antigas; a análise de cada um está nos arquivos acima. Se a sessão nova precisar rever algum (por exemplo o `nora47-montado`, base do nora49), o aluno manda de novo.

## 5f. Feito na conta nova (18/11/2026 ~08h46; era a caram.guilherme, confirmado pelo aluno em 29/11 ~22h45; usada até 29/11 ~22h50)
- Branch trazida (já estava em dia). Ambiente: o "Default" tem rede sem restrição (Drive, Hugging Face e Google Docs responderam); `faster-whisper` e `gdown` instalados por pip; o modelo "small" baixou.
- Painel do nora70 republicado: https://claude.ai/artifact/YTK7NxRB5F6uhmfbrDW2Cz (do `PAINEL-NORA70.html`, com 4 textos acertados: o horário, Insta às 19h30 de 18/11; o comentário fixado e as respostas do Insta, porque as 24 h depois da verificação acabaram; a legenda do Insta pedindo "the time you're watching this" em vez do "I believe" do nora69, regra da 24ª leitura; os créditos, ~510 nos 17 takes em 720p. Prompts e falas iguais).
- Falta: o dashboard, depois dos vídeos do dia.

## 5e. Links da 6ª conta (10 a 18/11; abrem só logado nela; não são mais atualizados depois da passagem)
- Dashboard Métricas da Nora: https://claude.ai/artifact/HDHhSEAgHf82TWckygZFSx (asset do CSV `/_blob/31b021d77fd62a6004732440e933ece1`, dataset na versão 54, 147 linhas, leituras até 18/11 01h18).
- Painéis de 17/11: nora69 (postado) https://claude.ai/artifact/VKqyDHZXP3QAp2MqNj6k6Z · nora70 (ainda não postado; versão 4, em 720p x1) https://claude.ai/artifact/6abRpvkHM6XfnP2Wup1ef8. Os links dos painéis de 10 a 16/11 estão no `HISTORICO-CLAUDE-MD.md`.
- Ambiente: o "Default" da 6ª conta (rede sem restrição).

## 5d. Feito na 6ª conta (10/11/2026 ~17h50)
- Branch trazida (já estava em dia). Ambiente: o "Default" da 6ª conta tem rede sem restrição (Drive, Hugging Face, Google Docs): não foi preciso criar o `ia-sintetico-produtor`; `faster-whisper` e `gdown` instalados por pip.
- Painéis do kit publicados (como estavam, provisórios no LIVRE, nas movimentações e nos números): nora51 https://claude.ai/artifact/NFiaeVauh8MXL3FrmyFQep · nora52 https://claude.ai/artifact/86Jyhq4mszfWEnD2bsaSQS · nora53 https://claude.ai/artifact/Mmuaa3uhuLvRqg88G2KRKi · nora54 https://claude.ai/artifact/2HN7pVF2Z5nJCCWbSo2RaG
- Falta: a `kitportal-IMG` aprovada, o fechamento do LIVRE e das movimentações, a republicação nos mesmos links, as edições de hoje e o dashboard.

## 5c, 5b e 5. Os links e o feito da 5ª e da 4ª conta: movidos em 26/11/2026 para o `HISTORICO-CLAUDE-MD.md` (fim do arquivo), a pedido do aluno (item 6 do pente fino de 18/11).

## 6. Estado (desde 06/11/2026 o estado atual fica no `CLAUDE.md`, seção 1, atualizado a cada mudança; a sessão nova lê de lá e pergunta ao aluno o que mudou desde a hora escrita nele). Abaixo, o estado de 05/11 ~14h, só como histórico
- **Último vídeo postado:** nora47 em 04/11 às 01h35 (tsunami + Take 1 novo + corpo B). Nada saiu em 04/11 depois dele. **Tracker:** 04/11 = 0 clique o dia todo; 05/11 = 0 até 12h36 (o story-0311 venceu ~22h45 de 04/11; repost pedido para 05/11). Manifestation de 27/10 a 05/11: 17 cliques reais (todos do Insta), 9 no fim do quiz, 0 checkout. **Face: 0 clique real desde o início.**
- **Plano de 05/11 (em produção na hora da passagem):** story-0311 repostado; **nora48 às 17h** (tsunami + Take 1 de Câncer/Escorpião/Peixes na `nora37-IMG` + corpo A limpo, os 7 takes do nora40) e **nora49 às 19h30** (tsunami espelhado + Take 1 de Áries/Leão/Sagitário na `nora46-IMG` + corpo B a partir do `nora47-montado`). O aluno estava gerando o Take 1 do nora48 quando o **agente do Flow recusou "frame inicial e frame final" com fala**; a saída é gerar à mão no modo Frames (Início = a imagem, Fim vazio, Omni 1.1 Flash, 9:16, 10 s), já escrita nos dois painéis e nas lições. Eu edito os dois pela P45 quando ele mandar o `nora48-montado` e o `nora49-montado`.
- **A sessão nova pergunta:** o que saiu em 05/11 e em 06/11 e a que horas; se o story foi repostado; o Tracker de 05 e 06/11; as leituras do nora47 (~24 h) e do nora48 e nora49 (visitas ao perfil, comentários de outras pessoas, viewers do story); se o GeeLark (vencia 05/11) e a proxy (vencia 06/11 14h52) foram renovados; créditos do Flow (~78 na conta grande depois dos dois Takes 1 e 53 na outra).
- **Regras do teste dos corpos:** uma variável por vez (mesmo gancho, muda o corpo); **só julgar um corpo com 800 a 1.000 views somadas no Insta** (Ricardo, 05/11): o corpo B já soma ~420 (0 visita ao perfil); o corpo A limpo começa no nora48. Se nenhum dos dois levar ao perfil, o próximo teste é o **gancho realista ou sem pré-gancho, com o hook no texto do topo** (Marcus, 05/11: o vídeo da 1ª venda dele foi assim), que dá para fazer sem crédito cortando o tsunami de um vídeo pronto.
- **Postagem:** horários fixos 17h, 19h30, 22h e 00h30 no Insta e no Face, ao vivo; **desde 06/11, nenhum horário vazio** (Lari): sem vídeo novo pronto, entra uma variação de 0 crédito. Face: plano da semana de volume em `COMUNIDADE-E-ESTRATEGIA.md` (05/11, "Por que o Face da Nora não anda").
- **Créditos e Muse:** sem crédito no Flow para corpo novo (8 takes = 120). O aluno decidiu tentar o Muse AI pelo vídeo que o Ricardo mandou ("sem cartão, sem verificação"); a sessão não acompanha esse passo de acesso. Com o Muse aberto (plano oficial ou não), a sessão adapta o prompt da Central e testa 1 take antes de um corpo.
- **nora50:** direção na seção 0 do `CLAUDE.md` (fatia "manifesta e nada chega", "STOP CHASING MONEY", CTA em 4 partes, quarto à noite), modelado de um viral que o aluno minerar. Antes do roteiro: a leitura obrigatória completa. Nada com portal 11:11 depois de 11/11.
- **Avatar:** a janela de 40 vídeos (corrigido em 06/11: são 40 vídeos, não uma data; eram 15 no Insta em 06/11). O teste: a Nora sem a lua e as estrelinhas pintadas, com um traço real (sardas leves ou uma pinta), o resto igual (`VALIDACAO-CONTA-E-AVATAR.md`). 2º perfil (Love Reading) realista, com 1 traço real.
- **Conversas (P44, `CONTATOS-ALUNOS.md`):** esperando resposta de Felps, Kaike, Lari, Castanho, Marcelo, Allan e Letícia (não mandar outra mensagem sem resposta). Ricardo e Marcus fechados em 05/11: voltar em 2 ou 3 dias com o resultado. Jessica: voltar em 06/11 com o resultado do teste dos corpos. Não chamar o joao nem o Rechmann de novo.
- **Datas:** call de sexta 06/11 às 19h (pedir a gravação ou a transcrição e o swipe de criativos); portal 11:11 em 11/11; Masterclass do Kobata 14/11 às 13h, ao vivo (o aluno já fez o check-in).

## 7. Painéis e métricas iguais na conta nova (pedido do aluno, 03/11/2026: "as regras dos painéis e das métricas precisam ser iguais, pro layout e o modelo continuar o mesmo")
**Painéis**
- **O modelo é um só: `PAINEL-MODELO.html`** (versão de 03/11 com as bordas do Face do P43). Não redesenhar, não trocar cores, seções nem textos fixos. Painel novo = o modelo inteiro com só a linha `const PACOTE = null;` trocada pelo pacote. Mudança no modelo só quando uma regra nova pedir, registrada nas lições e no `ferramentas-painel/LEIA.md`.
- **Regras do conteúdo do painel:** o checklist da seção 1 do `LICOES-FLOW-E-PROMPTS.md` (P36 painel enxuto; mapa da tela 720×1280; Poppins Bold e tamanhos; números espalhados; margem do Face; respostas no Face; edição enxuta; registro da leitura obrigatória).
- **Republicar sem mudar nada:** os painéis do nora48 e do nora49 vão como estão nos arquivos, idênticos aos publicados na 4ª conta em 05/11 ~13h45.
- **Conferir antes de entregar:** `node ferramentas-painel/conferir-painel.js PAINEL-NORAxx.html` (tem que dizer "ERR: nenhum").

**Métricas e dashboard**
- **A página do dashboard é a `ferramentas-painel/dashboard/index.html`** e o banco usa os arquivos de `ferramentas-painel/dashboard/store/` (título "Métricas da Nora"; filtros iniciais período "v2" e rede "Instagram"; a planilha como arquivo CSV). Recriar exatamente assim (`COMO-RECRIAR.md`) e, depois, ler de volta o `files/index.html` publicado e conferir que é igual ao do repositório.
- **A planilha é a `METRICAS-NORA.csv`:** UTF-8 com BOM e linhas em CRLF; colunas `ordem,video,rede,funil,postado,views,viewers,likes,comentarios,salvos,compart,reposts,follows,skip,ret3s,tempo,pais1,pais2,pais3,pais4,pais5,print,legenda,obs,nota_face,id`; **uma linha por vídeo e rede** (id `noraNN-ig` / `noraNN-fb`, `faceNN-fb` / `faceNN-ig`). A cada leitura nova, a linha recebe os números novos e a hora em `print`; no Face, `nota_face` acumula "Leitura dd/mm hh (~X h): …"; `ret3s` = views de 3 s ÷ views × 100 e `skip` = 100 − `ret3s`. **No Insta, anotar quantos comentários são de outras pessoas** (sem o fixado nem as respostas).
- **Cada leitura também vai para o `METRICAS-NORA-LEIA.md`** (uma entrada datada, com a leitura e a decisão); o Tracker da Appyon vai só nele.
- **Atualizar o dashboard:** `python3 -I ferramentas-painel/dashboard/preparar_csv.py <pasta>` (gera a cópia sem o BOM e o `rows.json`) → `node ferramentas-painel/dashboard/conferir-dados.js ferramentas-painel/dashboard/index.html <pasta>/rows.json` → subir a cópia como asset do dashboard → `update` em `datasets/metricas` (`source.url`, `source.name`, `updated`) com `if_version`.

**Como responder ao aluno (05/11):** começar pelo que ele faz agora; texto para copiar pronto, com quebras de linha de verdade; dizer antes qual arquivo anexar; nada de "essa aí" ou "o de cima".

## Passagem de 16/11 08h19 (da 5ª para a 6ª conta)
- Tudo está na branch `claude/lucid-planck-zz5ob8`, sem nada pendente. A sessão nova, antes de qualquer coisa: `git fetch origin claude/lucid-planck-zz5ob8` e `git merge --ff-only origin/claude/lucid-planck-zz5ob8`.
- **Ler primeiro:** o `CLAUDE.md` inteiro (a seção 1 tem o "Agora" de 16/11, e a seção 4 as entradas de 15 e 16/11), as R49 a R57 do `CLONE-DO-GUSTAVO-RESPOSTAS.md`, o fim do `METRICAS-NORA-LEIA.md`, a `FILA-DE-IDEIAS-E-TESTES.md` e a seção "Hooks de evento grande" do `BIBLIOTECA-PRE-GANCHOS.md`.
- **As regras que mudaram em 15/11:**
  - o pré-gancho tem ~4,8 s em 3 cortes, sem brilho de IA (R51 e R57);
  - o 222 sai da fala e os falados têm 40 a 60 s (R54);
  - no Face, sem pedido, sem post só de texto e sem loop (R54);
  - a pergunta ao Clone tem até ~4.000 caracteres e, quando ele contradisser algo, volta para ele com a citação;
  - as imagens do desejo entram pela `ferramentas-painel/dia-1511/montar_bases_nora66.py` (a skill `editar-video-nora` explica).
- **Os vídeos finais do nora66** ficaram no scratchpad da 5ª conta e já foram postados. As specs e o script estão no repositório.

## Passagem de 18/11 ~08h45 (da 6ª para a próxima conta, pedida pelo aluno)
- Tudo está na branch `claude/lucid-planck-zz5ob8` e na `main` (atualizada igual à branch, com o ok do aluno: "atualiza as documentos, regras, tudo que temos na branch e no repositório"). Nada pendente fora do repositório.
- **Ler primeiro:** o `CLAUDE.md` inteiro (a seção 1 tem o "Agora" de 18/11 e a seção 4 as entradas de 17 e 18/11), a seção 0 daqui (a ordem e as 7 decisões), as R62 a R67 do `CLONE-DO-GUSTAVO-RESPOSTAS.md`, o fim do `METRICAS-NORA-LEIA.md`, a `FILA-DE-IDEIAS-E-TESTES.md`, a pesquisa oficial do Manifestation (`MATERIAIS-MANIFESTATION-OFICIAL/`) e o `ROTEIRO-DIA-1711-NORA69-70.md`.
- **O que mudou de 16 a 18/11 (está nas seções 1, 2 e 4 do `CLAUDE.md`):**
  - a abertura: nada de ritual antes da fala; a Nora abre falando, com uma ação de carta no Take 1 (17/11 01h40); exceção em teste: o nora69 e o nora70 no modelo da claire_mayaus, com o hook de ação comum, a copy original (a P42 suspensa só neles) e o visual limpo (17/11 16h45);
  - o aquecimento antes de postar não precisa (R62 e R63); a rajada de ações deu a 2ª verificação facial em 17/11;
  - o pedido de comentário na legenda do Insta muda a cada post (24ª leitura);
  - o link sempre inteiro, com o `&aff=dl7zx6ks`, copiado do `FATOS` (17/11 19h39);
  - "tudo é teste": contradição entre fontes vira teste A/B na `FILA` (17/11 01h28);
  - a pesquisa oficial do Manifestation é leitura obrigatória sempre (17/11);
  - as 4 contas Flow Ultra e o padrão de 720p em x1 (18/11 00h22);
  - a escala: mais 3 avatares, 1 no Manifestation e 2 no Risely (18/11 00h39); o protocolo de conta nova está no `PLANO-MVM-LEGACY-APPYON.md` ("### Aquecimento");
  - toda leitura de números compara com o histórico inteiro, pelo `ferramentas-painel/recordes.py` (18/11 01h14);
  - o pente fino de 18/11 ~08h05 (o `CLAUDE.md` de 148 para 72 KB; o que saiu está no `HISTORICO-CLAUDE-MD.md`).
- **Os vídeos finais do nora69** ficaram no scratchpad da 6ª conta e já foram postados; o script da edição limpa, o do hook e os arquivos da edição (palavras, cortes, mapa) estão no repositório.
- **A skill `leitura-discord-mvm` (v3)** está no claude.ai do aluno ("gui · Pro"); se ele fizer a leitura do Discord por outra conta do claude.ai, instalar pelo zip em `ferramentas-painel/skills/leitura-discord-mvm.zip`.

## Passagem de 29/11/2026 ~22h50 (da caram.guilherme para a contatocaram, pedida pelo aluno)
O limite semanal da caram.guilherme chegou a 92%. A seção 0 e a mensagem da seção 2 foram reescritas; abaixo, as de 18/11, como histórico.

### A seção 0 de 18/11 (histórico)
#### 0. Prioridade da próxima conta (revisto em 18/11/2026 ~08h45, na passagem da 6ª para a próxima conta, pedida pelo aluno: "não quero perder nada nessa mudança")
**O estado do dia está na seção 1 do `CLAUDE.md`** ("Agora", "Esperando do aluno", "Postado", links). Em 18/11: o Insta em recuperação, 2 por dia (19h30 e 0h00; R35 a R38); o Face com 6 horários (9h, 12h, 16h, 19h30, 21h30 e 0h00); o painel de um dia novo sai de um gerador novo, no molde do `ferramentas-painel/dia-1711/build_dia_1711.py` (o mais recente, em 720p x1), só depois do "pode montar" do aluno. Os créditos vêm de 4 contas Flow Ultra (~40 mil por mês, até 18/11/2027; `FATOS-DO-ALUNO.md`), e nunca se pergunta o saldo. **Nada ficou fora do repositório:** os vídeos finais do nora69 ficaram no scratchpad da 6ª conta e já foram postados; as palavras, os cortes de silêncio e o mapa da edição dele estão em `ferramentas-painel/ferramentas/specs/` (`palavras-nora69-montado.json`, `cortes-silencio-nora69.json`, `mapa-nora69-insta.json` e `mapa-nora69-FACE.json`). Ordem na conta nova:
1. **Trazer a branch:** `git fetch origin claude/lucid-planck-zz5ob8` e `git merge --ff-only origin/claude/lucid-planck-zz5ob8` (a `main` foi atualizada igual à branch em 18/11 ~08h45, com o ok do aluno). Anotar na seção 1 do `CLAUDE.md` qual conta é a nova.
2. **Ambiente** (passo 1b da seção 3): `pip install -q faster-whisper gdown` e testar o Drive e o Hugging Face; sem eles não dá para baixar o montado nem transcrever.
3. **Republicar o painel do nora70** (o único ainda não postado): ler o `PAINEL-NORA70.html` inteiro, `node ferramentas-painel/conferir-painel.js PAINEL-NORA70.html` ("ERR: nenhum") e publicar como Artifact nesta conta; trocar o link na seção 1 do `CLAUDE.md`. **Não rodar o `build_dia_1711.py` sem precisar:** ele regrava também o `PAINEL-NORA69.html` na raiz (que já está em `arquivo/paineis/`); se rodar, apagar a cópia da raiz.
4. **Apresentar ao aluno as 7 decisões do pente fino de 18/11** (ele disse que responde na conta nova; texto abaixo), uma lista numerada, para ele dizer os números.
5. **O dia 18/11:**
   - o story (repostado em 17/11 ~19h39) vence ~19h39: repostar antes, no Insta e no Face; o story em rodízio é o `story-1211`, repostado desde 12/11 (o adesivo com o link STORYIG no Insta e FACE no Face, sempre inteiro, com o `&aff=dl7zx6ks`, copiado do `FATOS`);
   - **o nora70:** quando o aluno mandar os 2 clipes do hook (o alçapão com a estátua) e o `nora70-montado`, montar o hook pelo `ferramentas-painel/dia-1711/montar_hook_nora69.py` adaptado (os trechos e o texto do topo mudam) e editar pelo `editar_nora69_limpo.py` adaptado (as constantes `V0` e `FIM_HOOK`, os cortes de silêncio e o corte das repetições são do nora69: transcrever o novo com o `transcrever_palavras.py` e refazer; o Face sem o T10 a T12). A minha recomendação era Insta às 19h30 e o Face quando editado;
   - **os horários do Face** (9h, 12h, 16h, 21h30): lembrar o aluno perto de cada um (regra de 17/11 18h50), só com peça dentro das regras do Face;
   - **a leitura do nora69 com ~24 h** (Face ~22h, Insta ~22h20; régua da R67), o Tracker de 17/11 fechado e o dashboard recriado (passo 6 abaixo) antes de anotar;
   - a resposta do carloscs, quando chegar.
6. **Recriar o dashboard "Métricas da Nora"** nesta conta (passo 3 da seção 3); trocar o link na seção 1 do `CLAUDE.md`.
7. **Edição (P45) de cada montado** pela skill `editar-video-nora` (o padrão de alto contraste) ou, no teste da claire_mayaus, pelo visual limpo do `editar_nora69_limpo.py`.

**As 7 decisões pendentes (do pente fino de 18/11 ~08h05; o aluno responde na conta nova):**
1. **O loop hoje (18/11), entre 20h00 e 21h30** (Clone R53). A minha recomendação é não voltar: o Caio1094 diz que vídeo curto "não vende nada", o loop teve 54% de Índia e as fitas de outubro tiveram 83% de público 45+ e 0 checkout.
2. **Encurtar a leitura obrigatória:** o `LEIA-TUDO-ANTES.md` tem umas 40 entradas "antes de todo roteiro", e não dá para ler tudo de verdade toda vez. A proposta: fixos só a pesquisa oficial do Manifestation, a `FILA-DE-IDEIAS-E-TESTES.md`, o `REGRAS-DO-AGENTE.md`, o `LICOES-FLOW-E-PROMPTS.md` e o `CLONE-DO-GUSTAVO-RESPOSTAS.md`; o resto pelo assunto do roteiro.
3. **Mover para `arquivo/` as regras que só servem de histórico** (P6 a P10, P19, P30, P37 e P39: Dana, Soulmate, Love Chart, Nora v1), para o `REGRAS-DO-AGENTE.md` ficar menor.
4. **Um pente fino nos arquivos grandes** (`PLANO-MVM-LEGACY-APPYON.md` 457 KB, `COMUNIDADE-E-ESTRATEGIA.md` 333 KB, `CLONE-DO-GUSTAVO-RESPOSTAS.md` 255 KB, `METRICAS-NORA-LEIA.md` 209 KB): mover o que é de antes de 15/11 para os `arquivo/HISTORICO-*.md`, como no pente fino de 14/11.
5. **Tirar do repositório ~177 MB de vídeos, áudios e PDFs já analisados** (os hooks já usados, os virais de referência, os vídeos do fórum), que deixam cada sessão nova mais lenta; as análises ficam nos `.md`.
6. **Mover para o histórico os links da 4ª e da 5ª conta** deste arquivo (seções 5, 5b, 5c e 5d), que não servem mais.
7. **Uma contradição:** a regra é nunca perguntar o saldo do Flow, e na 26ª leitura eu pedi para o aluno conferir se as 4 contas seguem com o Ultra (o Google tirou o Ultra de 1 conta de pelo menos 5 alunos na madrugada de 18/11). Não é o saldo, é saber se o plano continua. Se ele preferir, não se pede mais e ele avisa se alguma cair. **[Deixou de existir em 18/11 ~09h40: o Flow caiu nas 4 contas Ultra e nas 2 com o Pro; o aluno vai para o Muse.]**


### A mensagem de 18/11 (histórico)
#### 2. Mensagem para colar na sessão nova
> Sou o Guilherme. Estou trazendo o projeto da Nora de outra conta do Claude. Todo o trabalho está na branch `claude/lucid-planck-zz5ob8` do repositório `caramguilherme/ia-sintetico-produtor`. Primeiro traga essa branch para a sua: `git fetch origin claude/lucid-planck-zz5ob8` e `git merge origin/claude/lucid-planck-zz5ob8`. Depois leia o `PASSAGEM-DE-CONTA.md` e siga a seção 0 na ordem (o ambiente do Claude Code, o painel do vídeo ainda não postado publicado nesta conta, as 7 decisões que eu tenho para responder e a edição de cada vídeo quando eu mandar o montado). Antes de mexer nos painéis, leia o `CLAUDE.md` inteiro (estado atual na seção 1), o `REGRAS-DO-AGENTE.md` (P1 a P47), o `FATOS-DO-ALUNO.md`, o `CONTATOS-ALUNOS.md`, as últimas entradas do `COMUNIDADE-E-ESTRATEGIA.md` e o roteiro do dia (o `ROTEIRO-…` citado na seção 1 do `CLAUDE.md`). O dashboard fica para depois dos vídeos do dia. No fim, me diga os links novos e me pergunte o que eu já fiz desde a última mensagem da outra conta.

