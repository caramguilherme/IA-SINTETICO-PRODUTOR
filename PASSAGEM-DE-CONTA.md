# Passagem para outra conta do Claude (refeita no pente fino de 16/12/2026 ~02h; as passagens de 29/11 a 15/12, como estavam, estão no `HISTORICO-CLAUDE-MD.md`, "Movido do PASSAGEM")

O aluno usa uma conta do Claude até o limite semanal acabar e passa para outra, sempre na mesma branch. **Todo o conhecimento do projeto está no repositório** (`caramguilherme/ia-sintetico-produtor`, branch `claude/lucid-planck-zz5ob8`). Fora dele ficam só os Artifacts (o Hub de Copies e o dashboard), as conversas dos agentes e o ambiente do Claude Code, que são de cada conta.

## 0-AGORA-2312 (onde estamos, 23/12/2026 ~02h30, na contatocaram; ler esta primeiro)
1. **A branch:** `git fetch origin claude/lucid-planck-zz5ob8` e `git merge --ff-only FETCH_HEAD`. **O commit vai para a branch e para a `main`** (o aluno, 23/12/2026 ~02h36: "sempre com o commit"; a 1.16).
2. **Ler:** o `CLAUDE.md` inteiro (a seção 1 é o estado de hoje) e o `PENDENCIAS-DO-ALUNO.md` (só o que está aberto). Para as conversas com os alunos: o começo do `CONTATOS` (as regras 2f a 2r) e as últimas entradas.
3. **O que mudou em 22 e 23/12:** a automação de DM virou assunto ★ (o 14); os não prioritários também são cobrados; a trava da pergunta repetida (as siglas, o `--manter` só depois do alarme); os fatos vencidos travam (o aluno tem **4 contas do Muse**; "criei 3 e na 4ª travou" não se diz mais); "quantas contas" sempre diz de qual ferramenta; "de video viral", nunca "do viral"; a mineração só com vídeo de até 2 dias; o último quadro do hook vira a imagem do 1º take falado (a 4d); o dinheiro na copy vai igual ao viral.
4. **Leituras do Discord:** a 49ª está registrada; os marcadores estão na seção 1 do `CLAUDE.md`, e o que entra na 50ª, no `HISTORICO-DISCORD/PARA-A-PROXIMA-LEITURA.md`.
5. **Mensagens que faltam sair:** o `PENDENCIAS`, "As mensagens que faltam mandar".
6. **As travas locais:** a marca do "passou" e os alarmes (`ferramentas-painel/fichas/.passou.json` e `.alarmes.json`) não vão no git: na conta nova, rodar o `conferir_volta.py` de novo antes de salvar uma volta.

## 0-AGORA-2112c (a ida de novo à contatocaram, só para as conversas, 21/12/2026 ~15h46; o aluno: "meu limite de 5h ta em 99% nessa conta (tiklojinhadogui)")
**O mesmo jeito do 0-AGORA-2112 (os passos 1 a 7) e do 2112b, com o que mudou na tiklojinhadogui de ~15h a ~15h46:**
- **A prioridade das perguntas (o 2h3):** o hook visual (o 12), a mineração (o 6), copiar 100% ou mudar (o 7), o vídeo congruente (o 13) e as contas do Muse (o 2n), marcados com ★ na ficha; o 2h1 do `conferir_volta.py` só cobra os ★; **a data na copy (o 10) só se a pessoa tocar.**
- **Com os do topo (o 2h2):** uma pergunta por volta, a que mais destrava (o Felps, a Joana, o Chubs, o gustavintrem, o Vitor Kretzer).
- **O jeito do aluno (o 2m4 e o 2m5):** a pergunta de escolha com as 2 opções que fazem sentido; uma ponte antes da 3ª pergunta ("só mais uma kkkk"); a pergunta de processo com o exemplo concreto ("4 cortes, gera 4 videos, corta 2s de cada?") e o "nao sei se ficou claro kkkkk".
- **A trava da leitura (~18h59, na contatocaram):** a volta só passa com `--li <código>`, e o código está em 3 partes espalhadas no `conversa-<nome>.md`: ler o arquivo inteiro com o Read.
- **A ficha conta só o que a pessoa falou** (as nossas perguntas não contam mais como "já tocou").
- **As 2 travas do commit** (`ferramentas-painel/trava_contatos_commit.py`, o hook PreToolUse): a SUGERIDO só entra com a marca do "passou" do texto exato (a marca fica em `fichas/.passou.json`, que é local: na conta nova, rodar o `conferir_volta.py` de novo antes de salvar); a hora do título pelo relógio (`TZ=America/Sao_Paulo date`). **Cuidado ao escrever com heredoc sem aspas:** a crase vira comando (o erro de ~15h45 com 3 títulos); usar `<<'EOF'`.
- **As decisões do aluno de hoje:** a DM automática no Face entra (a seção 4 do `REGRAS-DA-NORA.md` mudou); a F3 depois dela; o Veo 3.1 Lite sem teste à parte.
- **A 47ª leitura registrada** (o `COMUNIDADE`, 21/12 ~15h46): o GS Focus Hub 1.0.46 (a prioridade no Flow), a cota de vídeo do Muse separada, a aula de hoje às 20h; quem responder: a Ivana e o gabriel. A próxima parte dos marcadores da seção 1 do `CLAUDE.md`.
- **As conversas desde ~15h (as voltas no fim do `CONTATOS`):** Ane & Clécia, Vinicius B, Caio1094, Lucas Dusi (mandada), Diego Lima, joaozmp (refeita pelo 2h1), Mary (mandada), Felps (o áudio das 200 views e o da variação mínima; mandada), briza (os 2 áudios; refeita pelo 2h3), Garbellotto, Larissa vilaca (os 3 áudios), Maycon Douglas, th (a call depois das 16h), Thiago, Vitor Kretzer (mandada), Khalil, Yago Huann, Chefinho.
- **Esperam o aluno:** o documento do Muse e o passo a passo (quando ele avisar); a DM automática para configurar (o guia, quando ele pedir); a V1 da `FILA` (a variação mínima do Felps).

## 0-AGORA-2112b (a volta à tiklojinhadogui, só para as conversas, 21/12/2026 ~13h35; o aluno: "meu limite de 5h ta em 99% nessa conta (contatocaram)… quero ir pra ela pra continuar te mandando as conversas, respondendo, etc. como se fosse aqui")
**O mesmo jeito do 0-AGORA-2112 abaixo (os passos 1 a 7), com o que mudou hoje na contatocaram (de ~11h46 a ~13h35):**
- **A trava da demora (o 2m2, no `conferir_volta.py`), em horas:** última mensagem da pessoa com **24 h ou mais**, a volta abre com "salve irmao, desculpa a demora kkk acabei ficando meio off esses ultimos dias"; **com menos de 24 h, a desculpa é barrada** (o aluno, ~13h05). A última nossa: a trava não vale.
- **O aluno nas travas é só "Guilherme"** (o "Guilherme Garbellotto" passava por ele; corrigido ~13h30).
- **O `achar_audios.py` lê o cabeçalho em 2 linhas** (o nome numa e o " — dd/mm/aaaa hh:mm" na de baixo; o Kaike, ~12h40).
- **O prompt dos áudios** já diz ao claude.ai para pedir a liberação do cdn.discordapp.com nos Sites permitidos (Configurações > Capacidades > Sites permitidos > Gerenciar), que o aluno já fez na conta dele.
- **Erro meu repetido hoje (o Lucas Dusi):** salvar antes de a trava passar. **O salvar é sempre um comando separado, depois de ler "passou".**
- **As conversas de hoje (as voltas no fim do `CONTATOS`):** Caio1094, Allan Mayer, Mary (17 áudios transcritos; o prompt da mineração mandado), Lívia, Wendell, Kaike, Cassia Y, Thiago (thiagomachado7196), Lucas Dusi, joaozmp, Davi Lopes, Lari, Evair, Chefinho, marcos costa, Pedro⚡, Maraisa (a F3 da `FILA`: o link do Face 1 a 3 h depois, decisão do aluno), Marcelo, th, Garbellotto, Raissa, Herick, Yago (o fechamento), BH Scale (o hack do HeyGen que o aluno prometeu), Larissa vilaca (o áudio de 11h22). **Sem resposta, sem volta:** o Eduardo Pinaffi, o Matheus baffa, a Eduarda Fernandes, o Ricardo Santana.
- **O aviso do Gustavo de 21/12 13h14** (o GS Focus Hub gerando pelo Flow; as contas grátis com 50 créditos por dia) e os custos do Flow pelos prints do aluno (o Omni 1.2 Flash 720p, 24 créditos por 8 s; o Veo 3.1 Lite, 10 por 8 s): o `COMUNIDADE` 21/12 ~13h15 e a `FILA` N4. O teste que decide: 1 take da Nora no Veo 3.1 Lite.
- **As decisões que esperam o aluno:** as do 0-AGORA-2112; a F3 (o link do Face depois); o teste do Veo 3.1 Lite.

**Na tiklojinhadogui:** `git fetch` e `git merge --ff-only` antes de tudo. Não publicar o Hub (ele já é de lá) e não criar agentes, a não ser que o aluno peça.

## 0-AGORA-2112 (a ida à contatocaram só para as conversas, 21/12/2026 ~11h37 (a hora pelo commit; estava "~20h50"); o aluno: "meu limite de 5h ta em 95% nessa conta (tiklojinhadogui)… quero ir pra ela pra continuar te mandando as conversas… do mesmo jeito que esta sendo feito aqui")
**É uma pausa do limite de 5 horas, não a troca de semana:** na contatocaram, só as conversas com os alunos. **Não publicar o Hub de novo** (ele vive na tiklojinhadogui: https://claude.ai/artifact/3y6PH13bAE2ErXccVg1F5F) e não criar agentes. Abrir a sessão no ambiente "ia-sintetico-produtor" (o Drive, o huggingface.co e o Loom).

**O jeito das conversas (o mesmo de hoje; as regras no topo do `CONTATOS-ALUNOS.md`, os itens 2 a 2s):**
1. O aluno cola a conversa (ou o .md, o .zip e os áudios que o claude.ai entregou). Salvar o colado em `MATERIAIS-DMS-COLADAS/<data>-<nome>.txt` (o .md e os anexos numa pasta `MATERIAIS-DMS-COLADAS/<nome>-<datas>/`).
2. `python3 -I ferramentas-painel/ficha_aluno.py "<nome>" "<usuário>"` e ler a ficha (o nome de 1 palavra repetido: o joao (Sargento) é "joao (Sargento"; o João Chubs é "Chubs").
3. `python3 -I ferramentas-painel/achar_audios.py <colado> --pessoa "<nome>"`. Com áudio ou anexo sem transcrição, mandar o prompt que ele gera; o áudio que chegar, transcrever com `python3 -I ferramentas-painel/transcrever_audios_dm.py <pasta> <saida.json>` e marcar `--transcritos`. Os áudios antigos já transcritos no `CONTATOS` também se marcam `--transcritos` com o lugar.
4. Salvar o RECEBIDO no `CONTATOS` e pôr no quadro vivo do `COMUNIDADE` (as linhas da produção, do gancho, da legenda, do aquecimento) o que for novo.
5. A volta num arquivo; `python3 -I ferramentas-painel/conferir_volta.py "<nome>" <arquivo> --saida <scratchpad>` com os `--manter` (motivo de cada um), o `--quadro-em-dia` e, se citar post, o `--post-recente`. **Só depois de ler "passou", num comando separado** (nunca `… | tail && salvar`: o erro de 21/12 com o Herick), salvar a SUGERIDO e fazer commit e push na branch e na `main`.
6. **O jeito do aluno (o 2m a 2m3):** uma pergunta por linha; "outra duvida kkk"; o Muse primeiro (o 2n1); no HeyGen, nunca "como cria" (o 2j1); abrir com "salve irmao, desculpa a demora kkk acabei ficando meio off esses ultimos dias" quando a resposta da pessoa tem dias; fechar o pedido grande com "precisava resolver esse gargalo ai"; dar algo em troca (o que outros contaram); toda sugestão conta como enviada (o 2r); mensagem encaminhada é de outra pessoa (o 2s); nada de post velho (o 2q, só até 7 dias); a trava dos 14 dias só para quem nunca respondeu.
7. **Ler uma DM inteira pelo claude.ai:** o modelo é `MATERIAIS-DMS-COLADAS/prompts/PROMPT-DM-LITO-21-12.md` (com o "Como baixar, sem depender de mim", o 2p1) e o `-FONTES.md` ao lado, que passa no `conferir_fatos.py`. O ponto de partida é a última mensagem da pessoa salva no `CONTATOS`.

**As conversas de 21/12 (as voltas no fim do `CONTATOS`, todas pelas travas):** Vitor Kretzer, Felps, Khalil, Mattias (mandada, com print), Maycon Douglas, Vinicius Almeida (os 2 áudios), Herick, João Chubs, Garbellotto, gustavintrem, Yago Huann (o áudio; a volta refeita pelo 2j1), Raissa Cedro, Marcus (refeita: a call não aconteceu), Ane & Clécia, joao (Sargento) (lida pelo claude.ai; mandada, com print), Lito.Miguelito (lida pelo claude.ai), Larissa vilaca (lida inteira), Adão Gomes, Castanho, Thales Cruz, Diego Lima, Ricardo Santana (sem volta: a pergunta do aluno de 20/12 15h39 espera), briza, Joana.

**Esperando o aluno:** (a) o Lito propôs "rodar junto a operação msm": a decisão é dele (a volta só pergunta como seria); (b) o documento único do Muse e o passo a passo de farmar, quando ele avisar (o `PENDENCIAS`); (c) as ideias de hoje para a Nora: a legenda do CapCut do joao (Sargento) e o 4K da Joana; (d) as retomadas: o Rafael Maia a partir de 25/12, o Evair a partir de 26/12.

**Na volta à tiklojinhadogui:** `git fetch` e `git merge --ff-only` antes de tudo; o que a contatocaram fizer estará na branch.

## 0-AGORA-1912 (a conta nova, tiklojinhadogui, 19/12/2026 ~15h15)
- **Feito:** a branch em dia (nada novo desde o 0-AGORA-1712b); **o Hub publicado de novo**: https://claude.ai/artifact/3y6PH13bAE2ErXccVg1F5F (slug `18073f19-e7cc-4e5d-b7a7-de416cb4221e`), o banco declarado (`db` com leitura `view` e gravação `admin`; `assets`), os 49 documentos do `backup-2026-12-17/` gravados e a imagem do aluno subida de novo (o asset `9d484653d69abd73c7fad11b05b0f800`; o `rotina/modelo` com o id novo em `ferramentas-painel/hub/conta-nova-1912/`). O link trocado na seção 1 do `CLAUDE.md` e no `agentes/LEIA.md`.
- **O ambiente:** esta sessão abriu no ambiente "Default" (sem os hosts do projeto): o Drive e o huggingface.co dão 403. O ambiente certo, "ia-sintetico-produtor", existe nesta conta (com o Drive, o HF, o Loom, o Muse e o setup), mas a troca daqui foi recusada (a lista de hosts é longa demais para o cartão). **Na próxima conversa, abrir já no "ia-sintetico-produtor".**
- **Os agentes:** não criados (só quando o aluno pedir).
- **19/12 ~15h20, a 2ª conversa (já no ambiente certo):** a rede testada (o Drive, o huggingface.co e o muse.ai respondem); o Hub conferido nesta conta (a imagem do aluno e os dias 13/12 e 15/12 no banco); nada publicado de novo, para não duplicar.

## 0-AGORA-1712b (a troca de verdade, 17/12/2026 ~16h27; o aluno, com o prompt da conta velha: "Vou trocar de conta agora")
**Feito na contatocaram antes de sair:**
- **O banco do Hub copiado de novo** em `ferramentas-painel/hub/backup-2026-12-17/` (49 documentos e a imagem do aluno): igual, arquivo por arquivo, à cópia das ~15h40 (o Hub não mudou desde então). Na conta nova, o passo a passo é o do 0-AGORA-1712, logo abaixo (o 3 e o 4).
- **O que aconteceu desde as ~15h33:**
  - os 12 takes do Muse foram só o teste do limite (o aluno: "deixa esses takes, foi so teste"); o vídeo 2 (a tesoura) ainda vai ser gerado de verdade;
  - **o HeyGen** (o `FATOS`, 17/12): as contas da API (Avatar 3, ~R$ 3.900 por mês de foto ou ~R$ 2.360 de vídeo próprio, para 15 vídeos por dia de ~1 min 45 s); pelo Discord (a 44ª), o Avatar 3 ilimitado só para quem assinou antes de maio, ~20 créditos por vídeo de 2 min; o Felps gasta ~R$ 4 mil por mês (o dado é do aluno); **o esquema da prévia grátis (baixar pelo "inspecionar página") é decisão do aluno**: as voltas perguntam se funciona;
  - **as voltas do HeyGen sugeridas** (o fim do `CONTATOS-ALUNOS.md`): Marcus (com o que ele contou de 16/12: 80% dos cliques do fixado), BH Scale, Yago Huann (a 1ª DM), Adão Gomes (o POV só do ritual, o cenário com a copy), gustavintrem, Ane & Clécia; e ao Wendell, o resultado do teste (os vídeos dele eram de antes do limite);
  - **a ferramenta nova `ferramentas-painel/quem_falou.py "<termo>"`**: lista todo mundo que falou de um assunto nas conversas salvas; rodar sempre que o aluno pedir "quem usa / quem falou de X" (o erro de 17/12: deixei o Adão, o gustavintrem e a Ane de fora);
  - **os 2 prompts da troca** (logo abaixo), para usar em qualquer dia.
- A seção 1 do `CLAUDE.md`, o topo do `PENDENCIAS-DO-ALUNO.md`, o `CONTATOS` e o quadro vivo do `COMUNIDADE` em dia; os 207 `.py` e os 10 `.js` conferidos; a `main` igualada à branch.

**Na conta nova:** o prompt "Na conta nova, a 1ª mensagem" (logo abaixo) e o passo a passo do 0-AGORA-1712.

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

## 0-AGORA-1712 (a troca de 17/12/2026 ~15h33: da contatocaram para a próxima conta; o aluno: "vou precisar trocar de conta em breve… tudo vai pra outra conta")
**Feito na contatocaram antes de sair:**
- **O banco do Hub copiado para o git:** `ferramentas-painel/hub/backup-2026-12-17/` (49 documentos: dias 2, copies 2, refs 15, mineracao 15, ganchos_visuais 4, agentes 6, placar 2, plano 1, rotina_dias 1, rotina 1; as coleções fatias, recados e futuras estavam vazias) e o `ARQUIVOS.json` para o `db_write_files`. **O único arquivo da página** é a imagem do aluno (o boneco, que ele trocou na página): `asset__54926d0d12ee1ff50ac2c2f45145ef3f__boneco-do-aluno.jpg`; no `rotina__modelo.json`, o campo `boneco` aponta para esse id.
- A seção 1 do `CLAUDE.md` e o topo do `PENDENCIAS-DO-ALUNO.md` em dia; a `main` igualada à branch (o pedido do aluno). **Conferido de novo às ~15h36** (o 2º pedido do aluno): o banco do Hub igual ao backup (nada mudou desde as ~15h40); as conversas dos alunos até o Wendell de 17/12 ~17h no `CONTATOS`.

**A troca de verdade (o aluno, 17/12 ~15h35: "ainda vou usar aqui, falta 5% do semanal / quando der 98% do semanal, ai eu paro e vou pra outra conta e peço pra vc atualizar com o que veio de agora ate o momento de para"):** quando ele avisar, copiar de novo o banco do Hub (se mudou), pôr em dia este bloco, a seção 1 e o `PENDENCIAS`, e igualar a `main`.

**Na conta nova:**
1. `git fetch origin claude/lucid-planck-zz5ob8` e `git merge --ff-only FETCH_HEAD`; ler o `CLAUDE.md` inteiro, esta seção, a "O Hub de Copies…" e o topo do `PENDENCIAS-DO-ALUNO.md`.
2. **O ambiente:** testar a rede (o passo 3 de baixo).
3. **O Hub:** publicar de novo o `ferramentas-painel/hub/index.html` (com o `boneco.webp`), declarar o banco como na 1ª vez, gravar os documentos de `backup-2026-12-17/ARQUIVOS.json` com o `db_write_files`; **subir a imagem do aluno** (`asset__…__boneco-do-aluno.jpg`) com o `upload_asset` e trocar o id no campo `boneco` do `rotina/modelo` pelo id novo; trocar o link na seção 1 do `CLAUDE.md` e no `agentes/LEIA.md`.
4. **Os agentes:** as 5 conversas (Editor, Minerador, Analista, Estrategista, Ganchos Visuais) são desta conta e não vão; criar de novo com o `create_session` (o modelo no `agentes/LEIA.md`) só quando o aluno quiser usar um, e anotar os ids novos lá. As regras de cada um estão em `agentes/<pasta>/CLAUDE.md`.
5. **O que estava em andamento (17/12):**
   - **O vídeo 2 (a tesoura, `copy-ia/2026-12-17-familia-tesoura/`):** 12 dos 23 takes prontos numa conversa do Muse (a conta de VPN americana, "Ativação do Muse de vídeo V3"); o T13 ao T23 travaram no limite da semana. Os 12 takes foram só o teste do limite (o aluno, 17/12 ~15h35: "deixa esses takes, foi so teste"; os 12 takes do Muse não serão usados); o vídeo ainda não foi gerado para valer. O hook pelo PLANO A (Omni no Flow) ainda não foi gerado. Depois, a edição comigo (a legenda, o 222, a seta, os sons do m03).
   - **O vídeo 1 (a chave, `copy-ia/2026-12-16-parente-chave/`):** sem notícia de que foi gerado; a data é "before Saturday, December 19th".
   - **O limite do Muse:** ~12 takes por conta a cada 7 dias, confirmado no teste da conta americana com 5 bi de tokens (o `FATOS` e a `FILA`, N4); o aluno tem 3 contas do Muse.
   - **As voltas aos alunos:** a última sugestão de cada um está no fim do `CONTATOS-ALUNOS.md` (17/12): Wendell (o resultado do teste), Thales Cruz, th, Lívia, Kaike, Raissa, Herick, João Chubs, joao (Sargento), Adão, Garbellotto, Castanho, Lito; o quadro vivo do `COMUNIDADE` em dia (o marcador do `conferir_volta.py`).

## [VENCIDA, a troca já foi feita] 0-AGORA (a próxima troca, da contatocaram para outra conta, antes de 21/12 02h)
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

