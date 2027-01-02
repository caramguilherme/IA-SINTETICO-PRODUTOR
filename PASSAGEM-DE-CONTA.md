# Passagem para outra conta do Claude (refeita no 4º pente fino, 23/12/2026 ~18h06; as passagens de antes, de 16 a 23/12, estão inteiras no `HISTORICO-CLAUDE-MD.md`, "Movido do PASSAGEM em 23/12/2026")

O aluno usa uma conta do Claude até o limite acabar e passa para outra, sempre na mesma branch. **Todo o conhecimento do projeto está no repositório** (`caramguilherme/ia-sintetico-produtor`, branch `claude/lucid-planck-zz5ob8`). Fora dele ficam só os Artifacts (o Hub de Copies e o dashboard), as conversas dos agentes e o ambiente do Claude Code, que são de cada conta.

## 0-AGORA (02/01/2027 ~9h58, na contatocaram; ler esta primeiro)
1. **A branch:** `git fetch origin claude/lucid-planck-zz5ob8` e `git merge --ff-only FETCH_HEAD`. O commit vai para a branch e para a `main` (a 1.16), com o envio autorizado sempre ("Enviar sempre"): depois do commit, `python3 -I ferramentas-painel/trava_envio.py --ok-do-aluno "Enviar sempre"` e o push, em comandos separados, sem perguntar.
2. **Ler** (com trava: a 1ª resposta só sai com tudo lido; `python3 -I ferramentas-painel/lido_inteiro.py sessao` diz o que falta): o `CLAUDE.md`, este arquivo, o `PENDENCIAS-DO-ALUNO.md`, o `REGRAS-DA-NORA.md`, o "HOJE" do `FATOS`, o começo do `CONTATOS` e as 2 últimas entradas do `COMUNIDADE`.
3. **Onde paramos:** o perfume (o nora106) é o recorde da Nora: 232.611 views e 3.760 seguidores no Face em ~33 h 30 (02/01/2027 ~9h20), já freando. **Leva muita gente ao checkout e vende pouco:** 5 vendas em 84 checkouts (às 09h39), contra 16 em 63 em dezembro. 22 vendas no total, R$ 1.631,10. O fixado do Face foi trocado às ~9h20: comparar a partir de 2.082 cliques, 82 checkouts e 5 vendas.
4. **A meta dele (02/01/2027 ~9h39):** 1 venda a cada 120 a 140 cliques e ~20% de venda no checkout. Aos 25 checkouts do vídeo novo: 5 vendas ou mais, na meta; 2 ou menos, igual ao perfume; 3 ou 4, esperar.
5. **O próximo passo, um vídeo por vez ("calma, vamos fazer o do gemeos, pra dps pensar em outro"):**
   a. **O Gêmeos (o nora107) AINDA NÃO FOI GERADO.** Ele avisa quando começar; não perguntar. Os 25 takes (com o 25 novo), a foto e os campos do app estão com ele. Quando o vídeo chegar pelo Drive: o `copy-ia/2027-01-01-familia-gemeos/EDICAO-PASSO-A-PASSO.md`, do 1 ao 10. **As datas da fala valem até ~2h de Brasília de 03/01;** depois, trocar antes de gerar (os takes com "January") e passar no `conferir_copy.py`.
   a2. **A escova de canela (o nora108), pronta para gerar depois do Gêmeos** (02/01/2027 ~10h20): `copy-ia/2027-01-02-escova-de-canela/COPY.md`, com os 24 takes, o prompt da imagem e os campos do app. Falta a imagem do Muse, para conferir os 10 pontos. A data da fala ("before Monday, January 4th") vale para postar até 03/01.
   b. **A voz igual em todas as cenas é obrigatória** (as pessoas repararam no perfume: "nao pode acontecer isso"): o `cortes_das_cenas.py` e o `voz_unica.py`, com trava no `editar_preset.py`. Antes, `trocar_voz.py baixar <pasta>` (1,1 GB, 1 vez por máquina). Ele ouve antes de postar.
   c. **As pessoas do Face que ele colar:** a resposta pronta primeiro, com a tradução (o `DM-AUTOMATICA-FACE.md`: a 1-padrão para "Yes", a 10-padrão para quem não tem dinheiro, com trava, e da 12a à 12v).
   d. **Os números que ele mandar:** na planilha, no Hub e no dashboard no mesmo turno.
   e. **Depois do Gêmeos:** a copy do limão com a escova de canela (o m11 de 31/12). A mineração de 31/12 vence em 02/01/2027: passou disso, pedir uma nova.
6. **A regra nova da copy (a 3.1b g, 02/01/2027, com trava):** a cópia é 100%, e só a frase do CTA muda, só quando o viral não diz o nome do que a pessoa encontra no story. O empate na escolha do vídeo vai para a copy que bate com o funil (a 13.3b).
7. **O que ele já decidiu, e não é para voltar à pergunta:** a DM automática fica ligada; mandar mensagem à mão em massa, parou (ele responde quem escreve); quem não tem dinheiro recebe sempre a da metade, sem prometer; o 2º administrador da Página, "Agora não"; os países das 4 Páginas novas, "nao sei"; os vídeos de aquecimento com a copy de venda, "nao"; o Krea; nada pelo site do Flow, só pela ferramenta; sem hook mudo nas 2 redes; a camisa da foto de Gêmeos fica como está; a cópia é 100% (cenário, roupa, fala); a escolha do vídeo é pela nota de conjunto (a 13.3b); nenhuma mensagem diz que a Nora é IA; a mensagem "222" fica como está; o perfume não se refaz.
8. **O que ele já aprovou na edição, para não mudar:** a legenda B (a Merriweather), com cada palavra surgindo na hora em que é dita; a música do próprio viral, a -15 dB; a seta que pula; o som do hook dele quando há hook mudo; a voz trocada pela da Nora. A amostra de 10 s vai para ele só quando o estilo muda.
9. **As 4 avatares novas** (com a Nora, 5): o plano era aquecer até 03/01/2027 e postar em todas em 04/01. Falta ele dizer quais. **Segunda, 04/01, às 20h: o sprint da Risely,** no Discord.
10. **As conversas com os alunos:** o foco, na ordem: **as métricas (o assunto 20, novo: por que dá muito checkout e pouca venda)**; a Página de pé com a DM ligada; o que fazem depois que um vídeo estoura; o Avatar 3; o fixado; os países (com quem usa o HeyGen, o Avatar 3 primeiro). O `ASSUNTOS-POR-ALUNO.md`, a ficha de cada um e as travas de "O jeito das conversas", abaixo. A 1ª DM à Belle foi entregue (102 vendas em 862 checkouts). A mensagem ao Baran sobre o Claude no GeeLark, pronta, no fim da volta à próxima resposta dele (o `CONTATOS`). O que o briza pediu segredo está no `FATOS`, com a OBS; com o Ricardo Júnior, ler antes "O que não vai na DM", na conversa dele (`CONTATOS`).
11. **As leituras:** o Discord até 30/12/2026, ~12h19 (a 52ª; os marcadores na seção 1 do `CLAUDE.md`); o prompt da 53ª está com ele (sugeri rodar na segunda à noite); o grupo do WhatsApp até 02/01/2027, 09h45 (a 10ª).
12. **O Hub e o dashboard da contatocaram** iguais ao git em 02/01/2027 ~9h58 ("TUDO IGUAL", 107 fichas; a planilha, 237 linhas). **Os da tiklojinhadogui** estão em 01/01/2027 ~23h13: ao chegar lá, o `hub_troca.py` e a planilha no dashboard dela.
13. **O que cada conta tem de seu:** a chave da AssemblyAI (salva nas 2; testar, e se não funcionar, o formulário com o **Prefixo vazio**); os endereços da internet (a contatocaram é aberta; na tiklojinhadogui, a lista no "HOJE" do `FATOS`).
14. **O que fica só na máquina, e por quê:** as fichas (a `ficha_aluno.py` refaz), as músicas (o `baixar.py` traz), a música esticada do Gêmeos (o passo 6 da edição refaz), o modelo da voz (o `trocar_voz.py baixar`), os vídeos e os clipes (no Drive e no computador dele), as conversas do Face coladas e os prints delas (têm nome e rosto de pessoas), 3 imagens da 52ª leitura (um e-mail, o fim de um cartão e o nome de uma empresa) e os originais do grupo do WhatsApp (têm telefone).

## O jeito das conversas (as regras inteiras no topo do `CONTATOS-ALUNOS.md`, os itens 2 a 2v)
1. **Salvar o colado** em `MATERIAIS-DMS-COLADAS/<data>-<nome>-<hora>.txt`; os áudios, numa pasta própria, transcritos com o `ferramentas-painel/transcrever_audios_dm.py <pasta> <saida.json>`.
2. **O RECEBIDO** no fim do `CONTATOS` (com o número do assunto: "Recebido (HHhMM, …; o ★ 14):", que a ficha conta) e o que for novo na linha do assunto do quadro vivo do `COMUNIDADE`.
3. **A ficha:** `python3 -I ferramentas-painel/ficha_aluno.py "<nome>" "<usuário>"`, lida inteira (o joao (Sargento) é "joao (Sargento"; o João Chubs é "Chubs").
4. **Os áudios:** `python3 -I ferramentas-painel/achar_audios.py <colado> --pessoa "<nome>"` (`--transcritos` quando já estiverem).
4b. **O assunto em tudo (24/12/2026, com trava; o aluno: "meu medo eh vc nao ler tudo, e deixar passar coisas importantes"):** `python3 -I ferramentas-painel/buscar_assunto.py "<nome>" <colado ou TRANSCRICAO.md> --saida <scratchpad>`, depois do RECEBIDO e da ficha. Procura cada assunto das falas dela em todas as outras conversas, no Discord, no grupo, nas aulas, no `FATOS`, na `FILA` e no quadro vivo. Ler inteiro o `assunto-<nome>.md` com o Read (o código está em 2 partes) e usar o que servir na volta.
5. **(Desde 30/12/2026 ~08h29: e também o `discord-<nome>.md`; a trava confere pelo registro da sessão se cada linha foi lida; e desde 30/12/2026 ~08h41 a volta pede o `--entendi`, e a 1ª resposta de uma sessão nova só sai com os documentos do item 6 lidos.) Ler inteiro, com o Read, o `conversa-<nome>.md`** que o `conferir_volta.py "<nome>" <arquivo> --saida <scratchpad>` gera: o código de leitura está em 3 partes espalhadas, e a volta só passa com `--li <código>` e, respondendo a uma conversa recebida, com `--assunto <código>`. Nunca procurar os códigos com o grep.
6. **A volta:** rodar primeiro sem `--manter`; ele só entra depois do alarme, com um trecho da fala da pessoa entre aspas. O `--quadro-em-dia` diz o que entrou no quadro.
7. **Salvar a SUGERIDO num comando separado, só depois de ler "passou"** (nunca com `&&` depois de `| tail` ou `| grep`: o erro de 21/12, 2 vezes).
8. **O commit noutro comando, só com `git`** (`git add -A && git commit … && git push …`): a permissão casa com o comando que começa com `git`. A hora dos títulos sai do relógio (`TZ=America/Sao_Paulo date`). Texto com crase, só em heredoc `<<'EOF'`.
9. **O jeito do aluno:** minúsculas, uma pergunta por linha, o porquê com o caso dele, 2 assuntos = 2 mensagens, nunca "bizu" nem "do viral"; a desculpa da demora só com 24 h ou mais; com os do topo, uma pergunta por volta; o Muse primeiro; no HeyGen, nunca "como cria". Toda sugestão conta como enviada (o 2r).
9b. **A conversa é de 2 pessoas (24/12/2026, o 2t, com trava):** partir só do que foi dito na DM; o que a pessoa disse em canal ou grupo, só com menos de 24 h; reagir, contar algo do aluno e uma pergunta por volta; a amizade também conta. Na 1ª DM, o motivo de chamar pode ter até 7 dias.
9c. **Volta curta (24/12/2026, o 2u, com trava):** de 5 a 6 linhas e até 90 palavras (era 4 e 65 até 24/12/2026 ~16h49): reagir, dar algo nosso, perguntar; maior só em assunto técnico que a pessoa pediu (`--detalhado`). O modelo é a do Diego Lima, no 2u.
9d. **Cada trecho com a mensagem que ele responde (24/12/2026, o 2v, com trava):** a sugestão sai em blocos, um por mensagem respondida, com **Responde a:** "a fala da pessoa" em cima; no arquivo, a linha `>> <a fala>` antes de cada trecho. **O assunto novo vai no fim da última resposta, nunca numa mensagem à parte, e o caso do aluno é contado inteiro antes da pergunta (28/12/2026, o 2m12, com trava).**
10. **Ler uma DM inteira pelo claude.ai:** o modelo é `MATERIAIS-DMS-COLADAS/prompts/PROMPT-DM-LITO-21-12.md`, com o `-FONTES.md` ao lado.

## Os 2 tipos de troca
- **A pausa do limite de 5 horas** (volta no mesmo dia): na outra conta, o que o aluno pedir. Levar os dados do Hub (abaixo); não criar agentes. Abrir a sessão no ambiente "ia-sintetico-produtor".
- **A troca de semana** (o limite semanal acabou): os 2 prompts abaixo e o passo a passo da conta nova.

## O prompt "Salva tudo", para mandar durante o dia (28/12/2026 ~01h18; o aluno: "quero um promtp pra smp mandar durante o dia, a cada 2/3 hrs, pra vc nunca esquecer de salvar as coisas no seu devido lugar")
**Vale nas 2 contas. Quem recebe:** usar o `--desde` com a hora da linha abaixo, fazer só o que mudou, e trocar a hora no fim. Tela de app, extrato e volta que ele recusou não precisam entrar.
**A última conferência geral (UTC, para o `--desde`):** 2027-01-02T12:51
```
Salva tudo. Olha a nossa conversa inteira desde a última vez que te mandei isto e confere se cada coisa está no lugar certo. Não confia na memória: roda o ferramentas-painel/conferir_passagem.py, relê as minhas mensagens uma por uma e abre os arquivos para ver se está lá mesmo.

1. PRIMEIRO, commit e envio para o GitHub (branch e main) do que já tem, porque o limite pode acabar no meio.
2. Conversas: os alunos (o que eles mandaram, as respostas que você sugeriu e o que eu mudei nelas), o grupo do WhatsApp, o Discord e as pessoas do Face, com as respostas prontas. Refaz o ASSUNTOS-POR-ALUNO.
3. Regras e travas: tudo o que eu decidi, aprovei, recusei ou corrigi. O que eu corrigi mais de uma vez vira trava testada.
4. Fatos: o que eu contei das contas, do funil, das vendas e da minha rotina, no FATOS-DO-ALUNO.
5. Vídeos e stories: o que foi gerado, editado e postado, com a hora e a rede, a copy, a legenda, o comentário fixado, o story e o que falta em cada um.
6. Métricas: todo número e print que eu mandei, na planilha, no dashboard e no placar do Hub, com os valores iguais nos 3.
7. Ideias, dicas e testes: na FILA, ou no GUARDADO-PARA-UM-DIA se não for para agora.
8. Ferramentas, skills, prompts e agentes: o que mudou está salvo, os testes das travas passam e nada importante existe só nesta máquina. Não cria nem abre agente sem eu pedir.
9. Hub: hub_troca.py até dar "TUDO IGUAL". Se der conflito, me mostra e eu decido.
10. Põe em dia o CLAUDE.md (o estado e o diário), o PENDENCIAS-DO-ALUNO, o 0-AGORA do PASSAGEM-DE-CONTA e o LEIA-TUDO-ANTES. O que venceu vai para o histórico, sem apagar.
11. Não põe no GitHub senha, chave, dado pessoal nem o que alguém pediu segredo.
12. Commit e envio, e confere que a branch, a main e o GitHub estão iguais e que não sobrou nada sem salvar.

O que não mudou, não refaz. No fim, me responde curto: o que estava faltando e entrou agora, o que ficou de fora e por quê, e o que falta de mim.
```

## Os 2 prompts da troca (refeitos em 27/12/2026 ~12h48; o aluno: "outro pra deixar salvo toda vez que for mudar de conta, pra eu mandar e vc saber tudo que precisa fazer, pra salvar tudo no github, e nao ficar nada pra tras")
**O de sair, na conta que está acabando (o ideal é antes dos ~90% do limite, porque a conferência também gasta):**
```
Vou trocar de conta. Deixa tudo pronto para a outra conta continuar sem perder nada. Faz nesta ordem e só me diz que está salvo depois de conferir:

1. PRIMEIRO, faz commit e envia para o GitHub (branch e main) o que já tem, porque o limite pode acabar no meio.
2. Roda o ferramentas-painel/conferir_passagem.py: ele compara tudo o que eu colei aqui e as respostas que você me sugeriu com o que está salvo. Completa o que faltar das conversas com alunos, do WhatsApp, dos canais e do fórum do Discord, das respostas prontas e das minhas decisões.
3. Procura o que existe só nesta máquina e a outra conta vai precisar: hook, imagem, voz de referência, pedido de edição, prompt, script. Põe no GitHub.
4. Põe em dia: CLAUDE.md (a seção 1 e o diário), PENDENCIAS-DO-ALUNO, FATOS-DO-ALUNO, CONTATOS-ALUNOS, o quadro dos alunos no COMUNIDADE, o ASSUNTOS-POR-ALUNO (roda o assuntos_por_aluno.py), a FILA, as métricas, o dashboard, as regras, as skills e o LEIA-TUDO-ANTES.
5. Leva o Hub para o GitHub com o hub_troca.py, até dar "TUDO IGUAL".
6. Escreve um 0-AGORA novo no PASSAGEM-DE-CONTA.md: onde paramos, o próximo passo explicado um por um, o que eu já aprovei e não é para mudar, o que falta de mim, o que só a outra conta resolve e até que hora o Discord e o grupo foram lidos.
7. Testa numa cópia limpa do projeto, como a outra conta vai receber: os arquivos do trabalho de agora existem, as músicas baixam, os testes e as travas passam.
8. Confere que a branch, a main e o GitHub estão iguais e que não sobrou nada sem salvar.
9. Não põe no GitHub senha, chave, dado pessoal nem o que alguém me pediu segredo. Me diz o que ficou de fora e por quê.

No fim, me responde curto: o que estava faltando e entrou agora, o que ficou de fora, o que eu preciso fazer, e o PROMPT PRONTO para eu colar na outra conta, já com o trabalho do momento e com as chaves que ela vai ter que me pedir.
```
**O de chegar, na conta nova (o genérico; o de sair já entrega um com o trabalho do momento):**
```
Continuar o projeto da Nora, que vem de outra conta do Claude.

1. Use a branch claude/lucid-planck-zz5ob8: faça git fetch origin claude/lucid-planck-zz5ob8 e git merge --ff-only FETCH_HEAD antes de tudo.
2. Leia o CLAUDE.md inteiro, o 0-AGORA do PASSAGEM-DE-CONTA.md e o PENDENCIAS-DO-ALUNO.md, e siga a ordem do 0-AGORA.
3. Confira o ambiente: a internet abre o Drive e o Hugging Face, as ferramentas da edição estão instaladas (checar_edicao.py; instale as que eu já aprovei) e as minhas músicas baixam (baixar.py).
4. A chave da AssemblyAI não vem sozinha: teste e, se não funcionar, abra o formulário seguro para mim (api.assemblyai.com, cabeçalho Authorization, Prefixo VAZIO), me explique onde pegar a chave e teste depois. Não me peça a chave no chat nem escreva ela em arquivo.
5. Traga os dados do Hub com o hub_troca.py, até dar "TUDO IGUAL", e me mande o link do Hub desta conta.
6. Me responda em até 5 linhas: onde estamos, o que falta de mim e qual é o próximo passo.
```
**O que a troca de 27/12/2026 ensinou:** eu disse que estava tudo salvo, e não estava: o hook, a voz e o pedido de edição só existiam na máquina, uma conversa estava pela metade, as respostas às pessoas do Face não tinham entrado, e 70 menções a assuntos estavam fora da lista. Por isso o passo 2 é uma ferramenta, e não a memória. E o que alguém pediu segredo quase foi junto: reler o que entra antes do commit.

## Na conta nova, o passo a passo
1. `git fetch origin claude/lucid-planck-zz5ob8` e `git merge --ff-only FETCH_HEAD` (se o clone for raso, `git fetch --unshallow` antes de comparar com a `main`).
2. Ler o `CLAUDE.md` inteiro, o 0-AGORA, a "O Hub de Copies…" e o `PENDENCIAS-DO-ALUNO.md`.
3. **O ambiente:** testar a rede (`curl -sS -o /dev/null -w "%{http_code}" https://drive.usercontent.google.com` e o mesmo para huggingface.co). Se der 403, a sessão abriu no ambiente errado: o certo é o "ia-sintetico-produtor", e a lista dos endereços e o setup estão no `FATOS-DO-ALUNO.md`, Infraestrutura. O vídeo do Drive baixa com `curl -sS -L -o <arquivo> "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`.
4. **O Hub:** levar os dados pelo `hub_troca.py` (abaixo); se a conta não tem Hub, publicar antes. Trocar o link na seção 1 do `CLAUDE.md` e no `agentes/LEIA.md`.
5. **Os agentes:** as 5 conversas (Editor, Minerador, Analista, Estrategista, Ganchos Visuais) são de cada conta. Criar de novo com o `create_session` (o modelo no `agentes/LEIA.md`) só quando o aluno pedir, e anotar os ids lá.
6. **O dashboard** (se o aluno ainda quiser, além do placar do Hub): recriar pelo `ferramentas-painel/dashboard/COMO-RECRIAR.md`.
7. Commit e push a cada mudança.

## O Hub de Copies e os agentes na troca de conta (16/12/2026 ~01h30; o aluno: "eu consigo migrar os agentes, o site, tudo, pra outra conta?")
- **O Hub** existe em 2 contas, que não se falam: a contatocaram (https://claude.ai/artifact/CGnhFBV7oFXPgHb9wCsGHs, slug `5b48d776-e935-424f-8aed-323f2488c92e`) e a tiklojinhadogui (https://claude.ai/artifact/3y6PH13bAE2ErXccVg1F5F, slug `18073f19-e7cc-4e5d-b7a7-de416cb4221e`).
  - **Os dados vão e voltam pelo git, a cada troca (23/12/2026 ~20h30; o aluno: "eu uso essa conta e quando o limite dela chega, né, eu vou para outra conta. Então tem que transferir de uma conta para outra sempre").** A cópia que vale é a `ferramentas-painel/hub/banco/`. O passo é o mesmo para sair e para chegar:
    1. `db_list` com `as_file: true` nas 13 coleções do Hub da conta em que estou (`dias`, `copies`, `refs`, `fatias`, `mineracao`, `ganchos_visuais`, `agentes`, `placar`, `recados`, `plano`, `futuras`, `rotina_dias`, `rotina`);
    2. `python3 -I ferramentas-painel/hub/hub_troca.py <contatocaram ou tiklojinhadogui> <coleção>=<arquivo ou vazio> …` (as 13);
    3. o que o aluno preencheu nesta conta entra no `banco/`; o que veio da outra sai no `gravar/GRAVAR.json`: mandar no `db_write_files` (até 50 por vez), no slug desta conta, e repetir 1 e 2 até dar "TUDO IGUAL";
    4. commit. **Mudou nos 2 lados: ele diz "CONFLITO" e não escolhe; eu mostro os campos e o aluno decide** (`--fica hub <documento>` ou `--fica git <documento>`).
  - **Quando rodar:** na 1ª mensagem de toda sessão que troca de conta, sempre que o aluno disser que preencheu algo no Hub, e antes de sair. **O limite pode acabar sem aviso:** por isso a cópia não espera a saída.
  - **As imagens e os prints** têm um id em cada conta: no `banco/` vão como `@@nome@@`, com o arquivo em `hub/imagens/` e os ids no `banco/SINCRONIA.json`. Print novo: `read_asset` na conta de origem, o arquivo em `imagens/`, `upload_asset` na outra e o id na tabela.
  - **A página** (`hub/index.html` e `boneco.webp`): se mudou no git depois da última publicação nesta conta, publicar de novo no mesmo slug. Conta nova, sem Hub: publicar, declarar o `db` (gravação `admin`) e o `assets`, pôr a conta em "imagens" no `SINCRONIA.json` e rodar o passo acima.
  - **O estado em 30/12/2026:** o da tiklojinhadogui, igual ao `banco/` (81 documentos; em 01/01/2027, 107); o da contatocaram, igual em 01/01/2027 ~23h59 (107).
- **Os agentes** são conversas do Claude Code desta conta e não mudam de conta. As regras deles estão no git (`agentes/`); na conta nova, a conversa principal cria de novo as 5 com o `create_session` (o mesmo título, a etiqueta `agentes`, o repositório, a branch e o papel no início; o modelo no `agentes/LEIA.md`). O histórico das conversas fica na conta velha.
- **A imagem do aluno** (o boneco do topo): `ferramentas-painel/hub/imagens/boneco-do-aluno.jpg`; os ids das 2 contas estão no `banco/SINCRONIA.json`.
