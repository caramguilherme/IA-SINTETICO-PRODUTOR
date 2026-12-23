# O que espera você (16/12/2026 ~02h, no pente fino; a versão anterior inteira, de 27/11 a 15/12, está no `HISTORICO-CLAUDE-MD.md`, "Movido do PENDENCIAS")


**As de 21/12/2026 ~14h55:** a F3, depois da DM automática, que você vai configurar na Página; o Veo 3.1 Lite, sem teste (os prints são só o custo, para comparar o Flow com o Muse).

**As respostas de 21/12/2026 ~11h44:** o Lito, não ("ainda"); o documento do Muse, quando você avisar; a legenda do joao (Sargento), sim (a Merriweather Black, a mais parecida pela imagem); o 4K da Joana, sim, depois de ela dizer como faz; os vídeos de 17/12, esquecidos ("quero resolver o muse agora"); os números de 24 h, depois.

**Parou em 20/12/2026 (as conversas antigas com os alunos):** enviadas as voltas ao Eduardo Pinaffi, ao Lucen, ao Matheus baffa, ao Thiago (thiagomachado7196), à Eduarda Fernandes, ao Rodrigo Rechmann e ao Gabriel (gabriellps7) (toda sugestão conta como enviada; o aluno, 21/12). As 2 dúvidas do Gabriel respondidas em 21/12 (o "gabriel" de minúscula é ele; a avatar veio da DM). Próximo: os próximos nomes.

**Retomadas com data (o item 2, 14 dias):** o Rafael Maia, **o Patryck Junior (o texto já pronto no fim do `CONTATOS`, 23/12/2026 ~02h06)**, o Eric & Marcos e o Leo Nogueira (se não responderam), todos a partir de 25/12 (as DMs de 11/12). O aluno avisa no dia, e eu escrevo pelas travas.
Aqui fica só o que ainda está aberto, para você responder pelo número ou pelo nome do item.

---

## Do pente fino de 22/12/2026 ~02h21 (o aluno: "Leia este projeto inteiro… Corrija o que você tem certeza e liste o restante para eu revisar"; o que corrigi está no diário do `CLAUDE.md`, 22/12/2026 ~02h21)
1. **[FEITO em 22/12/2026 ~07h46 (o aluno: "1- aprovado"): as 26 estão em `arquivo/paineis/scripts/`, com os caminhos acertados (423 menções nos documentos e nos scripts, os 4 que se chamavam entre si, as 2 ferramentas de hoje); compilam todas, e o `build_muse_0812.py` roda e para no aviso de sempre]** As 26 pastas `ferramentas-painel/dia-*` (os scripts dos painéis, de 11/11 a 13/12, ~27 MB, sem registro no `ferramentas-painel/LEIA.md`): com o fim dos painéis (15/12), não rodam mais, mas 2 ferramentas de hoje leem arquivos delas (o `hub/gerar_seed.py` lê o `dia-1312/build_nora99.py`; o `ferramentas/variacao_sem_espelho.py` roda o `dia-2311/editar_simples_2311.py`). **Proposta:** levar todas para `arquivo/paineis/scripts/` e acertar esses 2 caminhos; ou deixar como estão.
2. **[22/12/2026 ~07h46, o aluno: "vou mandar jaja": espera os números] O dashboard parado em 11/12** (217 linhas, até o aq05; o CSV já tem o nora99 e o nora100, ainda sem os números de 24 h). **Proposta:** atualizar quando você puser os números no Hub; ou já agora, com o que o CSV tem.
3. **[FEITO em 22/12/2026 ~07h54 (o aluno: "aprovado o 3 e o 4 com as salvaguardas"): conta só as seções com a fala da pessoa, pelo conteúdo; testado]** A trava do quadro vivo conta as minhas SUGERIDO como conversa nova e pede o "--quadro-em-dia" mesmo quando não há nada novo para o quadro (hoje, 3 vezes: a Ane, a Isadora e a volta refeita do Marcus). **Proposta:** contar só as RECEBIDO, e a SUGERIDO só quando não houver RECEBIDO da mesma pessoa (o caso do #vitórias de 16/12, que fez a trava passar a contar as SUGERIDO).
4. **[FEITO em 22/12/2026 ~07h54 (aprovado com a salvaguarda): o código só muda com a fala da pessoa; as linhas novas de fora da conversa aparecem inteiras na saída; testado]** A trava da leitura relê a conversa inteira quando muda qualquer linha com o nome da pessoa, também as do `FATOS` e as de outras seções (o Marcus, ~57 KB, lido 2 vezes em 10 min hoje porque eu pus no `FATOS` a call de 23/12; a da Ane tem 78 KB). **Proposta:** o código mudar só com fala nova da pessoa (o RECEBIDO dela), sem as linhas do `FATOS` e das outras seções. A leitura inteira continua a cada fala nova, como você pediu ("vc precisa ler a conversa toda").

## Do pente fino do projeto (21/12/2026 ~20h02; o aluno: "corrija o que você tem certeza e liste o restante para eu revisar")
1. **[FEITO em 21/12 ~23h11 (o aluno: "corrigir todas as horas e datas, no horario de brasilia"): 141 trocas pela hora do commit, em 25 arquivos] As horas de 21/12 escritas pela outra conta saíram erradas** (pelo commit, ~25 entradas do diário do `CLAUDE.md` e os títulos do `CONTATOS`, do `FATOS` e do `COMUNIDADE`): várias marcadas "20/12 ~22h11 a ~04h" foram escritas em **20/12, de 22h11 a 23h38**, e as de "~14h50 a ~17h35" foram escritas entre **10h21 e 15h42**. Corrigi só a do futuro ("~20h50" → ~11h37). Em 21/12 ~15h40 ficou decidido deixar as horas antigas como estão: **corrijo todas pela hora do commit, ou deixo?**
2. **[FEITO em 21/12 ~23h11 (o aluno: "concordo"); testado] A trava da leitura faz reler a conversa inteira cada vez que eu mesmo salvo algo** (a da Ane, 77 KB, foi lida 3 vezes em 20 min): **proposta:** o código de leitura mudar só quando entra fala nova da pessoa (o RECEBIDO), e não com as minhas SUGERIDO e ENVIADO.
3. **[NÃO, em 22/12/2026 ~00h35 (o aluno: "nao, quero mander todas as conversas do contatos. nao é pra mexer em nada")] O `CONTATOS-ALUNOS.md` tem 1 MB (11.900 linhas):** a proposta de 16/12, um `CONTATOS-ATIVO.md` só com as conversas abertas, segue parada.
4. **[FEITO em 22/12/2026 ~00h35 (o aluno: "aprovado"): os vídeos novos do Discord no `.gitignore`] O repositório tem 816 MB, e o histórico do git mais 818 MB;** ~150 MB são vídeos (.mp4/.mov) das leituras do Discord e dos materiais. **Proposta:** os vídeos novos fora do git (no `.gitignore`, guardados no Drive); encolher o histórico exige reescrever o git, só com o seu ok.
5. **[FEITO em 21/12 ~23h11 (o aluno: "pode tirar, nao tem mais painel"); a trava nova da copy segue esperando] O `REGRAS-DA-NORA.md` ainda tem as regras dos painéis** (que saíram em 15/12), à espera da sua revisão; e as travas que só rodavam no `conferir-painel.js` seguem sem nada que as rode (a proposta do `conferir_copy.py` e do `conferir_entrega.py`, de 15/12).
6. **[FEITO em 22/12/2026 ~00h35 (o aluno: "aprovado"): as 10 no `LEIA-TUDO-ANTES.md`] 10 pastas de prints** (`MATERIAIS-PRINTS-DMS-*` e `MATERIAIS-PRINTS-METRICAS-*`) não estão no `LEIA-TUDO-ANTES.md`: registro ou deixo de fora (são só prints, já lidos nas conversas)?
7. **[APAGADO em 21/12 ~23h11 (o aluno: "pode")] O `ferramentas-painel/ferramentas/som_impressao_digital_rodar.py`** foi feito para uma vez (os caminhos dele apontam para o scratchpad de 16/12) e não roda mais: apago?
8. **[EM PARTE: o Hub posto em dia na contatocaram em 22/12 ~00h12 (o aluno: "vamos usar eles ainda, os agentes e o hub"); os agentes seguem parados até você abrir um; o dashboard é o item 2 de 22/12, abaixo] O dashboard "Métricas da Nora" está na contatocaram e parado em 11/12; o Hub está na tiklojinhadogui;** os 5 agentes de 16/12 eram da contatocaram e estão parados.
9. **Os blocos antigos daqui** ("Da 44ª leitura", "Agora (16/12)", "Para você decidir") têm itens que talvez já tenham sido feitos (os links dos funis, o rótulo de IA): você confirma e eu passo para o histórico.

## Da 49ª leitura (23/12/2026 ~01h33)
- **Fechar e abrir o GS Focus Hub** antes do próximo vídeo: a 1.0.50 (22/12 23h27) resolveu o erro que refazia o mesmo clipe e gastava os créditos do Flow.
- **O suporte do MVM em recesso de 24 a 27/12** (volta em 28/12): o que precisar deles, mandar em 23/12 (por exemplo, se o STORYIG ou o FACE abrirem o numerologia no teste dos links).

## Da 48ª leitura (22/12/2026 ~01h18)
- **Os briefings novos do Content Hub** (o Gustavo, 21/12 19h12: os 3 funis, "saíram os materiais antigos"): baixar o do Tarot Manifest (o do link da Nora) e o do Life Path e me mandar, como em 14/12.
- **A checagem das 4 contas do Muse no GS Focus Hub:** Ajustes → Contas do Muse → Rodar checagem (o uso da semana e o dia que renova de cada uma).
- **O N5 (o Google Vids) e o M1 (trocar a avatar na mesma conta do Insta)** na `FILA`, esperando o seu ok.

## Da 45ª leitura (19/12/2026 ~18h56)
- **Cadastrar a conta na Appyon Payouts** (o Gustavo, 18/12 20h17: os saques vão sair cada vez mais por ela e menos pela Stripe; "é importante cadastrem pra continuarem sacando suas comissões normalmente").
- **Os links dos funis:** mesmo os links novos seguem caindo no A/B (relatos de 17/12); quando criar o do numerologia, me manda para o `FATOS`. **22/12 21h16:** o Thales Cruz viu o mesmo (o link separado abrindo o numerologia) e falou com o suporte. **22/12 23h42:** o suporte respondeu a ele que, mesmo com o link separado, o teste A/B continua. **23/12 00h15:** ele testou o link de novo e "voltou ao normal"; vai subir uma conta nova para o funil de numerologia.

## Na troca de conta (17/12/2026 ~16h27)
- **[FEITO em 19/12 ~15h15] O Hub na conta nova:** https://claude.ai/artifact/3y6PH13bAE2ErXccVg1F5F. **19/12 ~15h25, o aluno: "Nenhum foi ao ar"** (nem a chave nem a tesoura, de 17 a 19/12); o último no ar segue o nora100 (15/12). À pergunta de qual gerar primeiro, o aluno: "nenhum" (19/12 ~15h30): os 2 roteiros ficam parados. Falta você: os números de 24 h do nora100 e do nora99 no Hub.
- **[ENVIADAS em 17/12; respondidas em 21/12 pelo BH Scale, o Yago Huann e a Ane & Clécia, o resto no `CONTATOS`] As voltas do HeyGen** para mandar (o fim do `CONTATOS-ALUNOS.md`): Marcus, BH Scale, Yago Huann, Adão Gomes, gustavintrem e Ane & Clécia; e ao Wendell, o resultado do teste. Quando responderem, me manda que eu faço a conta de quanto sai.

## Agora (17/12/2026 ~15h33, na troca de conta)
- **O vídeo 2 (a tesoura):** os 12 takes do Muse foram só o teste do limite (o aluno, 17/12 ~15h35: "deixa esses takes, foi so teste"; os 12 takes do Muse não serão usados); falta decidir como gerar o vídeo (o GS Focus Hub ou o Muse, com o limite da semana) e o hook no Flow (o PLANO A do roteiro).
- **[RESPONDIDO em 19/12 ~15h30: nenhum dos 2 foi gerado nem vai ao ar; em 21/12 ~11h44, "quero resolver o muse agora"] O vídeo 1 (a chave):** se foi gerado ou não.
- **Os números de 24 h do nora100 e do nora99** (no Hub, quando ele estiver na conta nova).
- **As voltas aos alunos:** as sugeridas no fim do `CONTATOS-ALUNOS.md` (17/12).
- **Os testes que rendem mais vídeo sem conta nova (a `FILA`, N4):** o clipe de 30 s do Muse 2 e o Flow grátis de todo dia para os clipes (a v1.0.38 do GS Focus Hub deixa mandar o Flow fazer os clipes).

## Da 44ª leitura (17/12/2026 ~10h40)
- **Os links dos funis:** na dash, conferir os 2 funis separados (o "Tarot Manifest" e o de numerologia) e criar o link novo do numerologia para o STORYIG e o FACE (o Gustavo, 16/12: "vai ter que atualizar"). Me manda os links novos que eu ponho no `FATOS`.
- **O rótulo de IA:** marcar o perfil e **cada post** como IA, no Insta e no Face (o Gustavo, 14 e 16/12: contas caindo e pedindo documento por falta disso).

## Agora (16/12/2026 ~02h, no pente fino)
- **O nora100 (15/12 14h20, Insta e Face):** os números de 24 h (~14h20 de 16/12) no Hub, no cartão dele; os prints nos 4 espaços do cartão.
- **O nora99 (13/12 à tarde):** a hora, as redes e os números de 24 h, aqui na conversa.
- **[FEITO em 17/12 ~16h27 e 19/12 ~15h15] A troca de conta (antes de 21/12 02h):** quando o limite estiver no fim, me avise antes de sair, para eu copiar o banco do Hub para o git (`PASSAGEM-DE-CONTA.md`).
- **Os 4 vídeos por dia (12h, 16h, 19h e depois das 23h):** as contas novas do Muse no GS Focus Hub; as palavras por cena no app (20 hoje; a minha recomendação é 24).
- **[22/12/2026 ~00h23: o T1, o T2 e o CTA falado descartados; 22/12/2026 ~00h35: o LP1 a LP5 guardados para quando modelar (o aluno: "por enquanto to copiando os virais, entao guarda isso"); o W1 guardado para depois da DM automática (22/12/2026 ~00h38, "Guardar para depois")] Os testes que esperam o seu ok (a `FILA`):** o T1 (a tesoura no copo de sal, do Thales) e o T2 (o sal queimando, da Eduarda); o LP1 a LP5 (o debriefing do Life Path); o W1 (o story da Página do Face, do Wendell); o CTA falado mandando para o comentário fixado (o Marcus, o Thales e a sua venda; com um vídeo só nas 2 redes, a fala vale para o Insta também).
- **[DECIDIDO em 22/12/2026 ~00h38: vai igual ao viral, nas 2 redes (o aluno voltou atrás da 2.13 de ~00h23: "a copy mineirada vai igualzinha no face e no insta, sem mudar nada")] O dinheiro na copy do Face (o Maycon, 16/12 08h53):** um aluno que escalava manifestação no Face perdeu a operação inteira pela copy de dinheiro e tirou o dinheiro da fala e da imagem. A Família no céu, que vai igual nas 2 redes desde 15/12, tem a linha "If your bank account doesn't receive a shocking sum of money…" (o take 7). Tirar essa linha (e o dinheiro da imagem) no vídeo do Face, ou seguir o teste do nora100?
- **[DECIDIDO em 22/12/2026 ~00h23: não respondemos mais os comentários; a DM automática para quem comenta] A contradição da regra 5.6** (as respostas do Face "apontando para o comentário da Página") contra a seção 4 de 15/12 ("nada de respostas em série apontando para o link"): qual vale? Hoje eu sigo a seção 4 (16/12 ~01h50, os comentários do nora100).
- **[FEITA em 17/12; a última é a 47ª, de 21/12] A 44ª leitura do Discord**, quando quiser (o canal `#gs-focus-hub` e os 6 posts novos entram: `HISTORICO-DISCORD/PARA-A-PROXIMA-LEITURA.md`).
- **Os pontos 4 a 6 da (c) da mineração de 14/12** (`referencias-virais/2026-12-14-mineracao/LEIA.md`).
- **[FEITA a parte do painel em 21/12 ~23h11: a seção 11 e as regras 1.5 e 1.7 foram para o `HISTORICO-REGRAS.md`] A revisão das regras** (o `REGRAS-DA-NORA.md`; você: "depois eu vou passar um pente fino nela"): as regras de painel ficaram sem uso desde 15/12.
- **Depois:** a DM automática do Face (08/12: "DEPOIS LIGAMOS ISSO"); a foto de perfil nova (a Nora com ~40 anos; o prompt foi mandado em 10/12).

## O PC com o ladrão de senha (15/12/2026 ~00h05; o aluno: "nao vou fazer nada disso agora, nem sei fazer e nao tenho tempo agora")
- O falso AnyDesk de 09/06 instalou um ladrão de senha ("trojanpsw"), já contido e na quarentena (`FATOS-DO-ALUNO.md`, a linha do PC). Quando ele tiver tempo, eu passo o passo a passo, um de cada vez:
  1. O mínimo, pelo celular (~10 min): o Gmail (trocar a senha e "sair de todos os aparelhos") e a Hotmart e a Appyon (conferir os dados de saque e trocar a senha).
  2. As outras senhas e sessões: a Meta, o Discord, o Claude, o GeeLark e o Dropbox; avisar a mãe e a Athina (o LinkedIn e o e-mail).
  3. A Verificação Offline do Defender e o resultado da verificação completa.
  4. Reinstalar o Windows (o backup dos arquivos antes), quando der.
- Feito em 15/12 ~00h25: a extensão "Não Seguidores" removida pelo aluno; o "Permitir que seu celular e o claude.ai iniciem sessões aqui" desligado.
- Até lá: não entrar em conta nova pelo PC e não trocar senha por ele.

## Para mandar quando você pedir (14/12/2026 ~17h20; o aluno: "coloca na lista de pendencias, pra dps vc me mandar quando eu pedir")
**As propostas da conversa da Ane & Clécia (14/12 14h32; `CONTATOS-ALUNOS.md`, 14/12 ~17h15, e `MATERIAIS-ANE-CLECIA-HUB-DE-COPIES-14-12/LEIA.md`). O que muda na Nora; esperam o seu ok:**
1. **[FEITO em 15/12 ~18h: o Hub de Copies montado com o cartão dela] O HC da Nora seguiria o modelo do cartão dela:** cada dia com as suas copies; cada copy com de onde veio e o que foi ajustado, o tipo de teste (o quê e com qual avatar), o que olhar, o que vai na tela, a tabela de números por avatar e a copy em português e a em inglês (a `FILA`, o HC da Nora).
2. **A % de não seguidores e os comentários por view entrariam na leitura de 24 h** (o CSV já tem views, comentários e follows; a % de não seguidores vem do print do Insights). **E a régua dela (14/12 17h20): "Sempre olho se deu pelo menos acima de 100 comentarios, se deu é pq dá pra melhorar ainda mais até viralizar."**
3. **A mineração também leria os posts salvos e a #manifestation, além da lista de perfis:** você salva pelo celular, no Insta de mineração, os vídeos que vê ao longo do dia; o prompt da extensão lê os salvos e a hashtag e passa todos pela régua v3 (a `FILA`; a ideia também é do gustavintrem).
4. **Subir mais contas (16/12: o Kaike de Lima, "conta é um ativo… insista em outra, mas eu também continuaria postando nessa"):** a proposta de 13/12 (`COMUNIDADE-E-ESTRATEGIA.md`, 13/12 ~02h19) continua esperando a sua decisão. A Ane & Clécia é a 7ª a dizer isso ("pelo menos 3 contas… 1 conta é muito pouco pra testar"). E ela põe a mesma copy nas 3 avatares americanas no mesmo dia (17h20), para ver em qual pega.

## Para você decidir (os que seguem abertos; os decididos e os feitos estão no histórico)

### 1. A série das cores e dos cristais de 2027 por signo (nova, 27/11) **[parada: de 28/11 a 01/12 entraram as cópias da astróloga, e a série não rodou; volta junto com a decisão 9]**
A minha opinião completa está na conversa. A proposta, para você aprovar ou mudar:
- **(a)** 1 vídeo por signo, com o signo dito e escrito no 1º segundo;
- **(b)** de 30 a 35 s, em 3 takes de até 10 s, e não de 20 s;
- **(c)** 3 por dia no Insta, em 4 dias (28/11 a 01/12), e não 6 por dia em 2 dias;
- **(d)** no Face, os signos às 17h e às 20h30, e o que vende (as letras + o corpo da maioria) às 12h e à 0h00;
- **(e)** a série é o teste desses 4 dias (regra 13.3b), e a 2ª frase como pico passa para 02/12;
- **(f)** Sagitário primeiro;
- **(g)** o trio de signos no papel do Face sai da fila, porque a série cobre o mesmo assunto.

### 3. As avatares novas (em aberto desde 25/11)
- **02/12 ~14h40, o aluno:** uma avatar mais velha (da idade de quem compra) entra na decisão da próxima conta nova ("é algo pra pensarmos na prox conta").
- **A divisão:** você acha que vai ser 3 do Manifestation + 2 do Risely, mas não decidiu.
- **Faltam:** quando começar e qual vai primeiro.
- **Já decidido:** sem aquecimento, postando desde o 1º dia.
- **Novo (27/11, 35ª leitura):** a sua pergunta no Discord teve resposta do Caio1094: "Eu já em conta BR, flop total". Isso contradiz o "sem aquecimento", e a minha proposta é testar quando as contas forem criadas: uma com os 10 de aquecimento e uma sem.

### 4. O 2º administrador da Página (em aberto)
- A Cassia Y não sabe o que derrubou os perfis dela e comprou com o fornecedor que o Gustavo indicou "há uns 4 anos".
- O Inaldo não respondeu.
- **Se fizer:** 1 perfil só, antigo (6 meses ou mais) ou comprado, com 2FA, e nunca vários convites de uma vez.
- **Novo (27/11, 36ª leitura):**
  - A Página "que mais vende" do Pedro⚡ foi suspensa (27/11 11h58), e a Luana perdeu as melhores dela.
  - A saída que o gabrielbfrota deu: cada Página numa BM separada, dentro do Business Suite, para poder movê-la para outro perfil se der problema. "O cenário ideal seria 1 página por perfil."
  - O fornecedor de perfis que o Gustavo indicou: https://araujoed.online/araujocontingencia-mvm
- **Novo (28/11, DM do Cardoso.eth, 4 Páginas só no Face, 2 do Manifestation e 2 do Risely):** "Está todos no meu perfil pessoal / Caso caiu e mais fácil de recuperar": o contrário do gabrielbfrota (1 Página por BM ou por perfil). A pergunta seguinte a ele (outro administrador ou 2FA?) está no `CONTATOS-ALUNOS.md`, 30/11.
- A decisão é sua.

### 5. O "free" e a série dos signos nos mesmos dias (nova, 27/11 ~15h45; você: "depois vejo")
- **O "free" já está decidido:** entra em todos os vídeos a partir de 28/11, no CTA ("a quick, free reading in my stories"). Ele se mede pelo checkout e pela venda por clique.
- **A série dos signos (item 1), se você aprovar para 28/11 a 01/12, muda o ângulo nos mesmos dias.** São 2 mudanças juntas. Dá para ler as duas separadas, porque o "free" se mede pelo checkout e a série pelas views e pelas visitas ao perfil. Mesmo assim, uma pode atrapalhar a leitura da outra.
- **As opções:**
  - (a) as duas juntas a partir de 28/11;
  - (b) o "free" em 28/11 e a série depois de uns dias, quando o "free" já tiver algum número;
  - (c) a série primeiro e o "free" depois.
- O mapa dos 3 eixos (formato × ângulo × persona) está no topo da `FILA-DE-IDEIAS-E-TESTES.md`.

### 13. Uma versão curta dos contatos (nova, 01/12 ~10h30, do pente fino) **[NÃO, em 22/12/2026 ~00h35: o CONTATOS fica inteiro, sem mexer]**
O `CONTATOS-ALUNOS.md` tinha 168 KB em 01/12 e **tem 662 KB em 16/12**; é lido inteiro em toda leitura do Discord (desde 15/12, nas voltas, o `conferir_volta.py` junta só a conversa da pessoa). **A proposta:** um `CONTATOS-ATIVO.md` só com as conversas abertas, como as `LICOES-ATIVAS` e o `CLONE-ATIVO`; o arquivo inteiro fica como histórico.

### 14. A limpeza técnica (nova, 01/12 ~10h30, do pente fino; não muda nada no seu dia) **[PARTE FEITA em 11/12 ~00h50: os 14 geradores de 19/11 a 30/11 travados (param com aviso se rodados); mover as pastas para `arquivo/` e juntar os editores seguem abertos.]**
- mover para `arquivo/` as ferramentas antigas (`dia-1411`, `dia-1611`, `dia-2011`, `kit-portal` e `conferir_signos.py`), que não rodam mais porque os painéis que elas leem já estão em `arquivo/paineis/`;
- juntar os 3 editores de vídeo, um por vídeo (`editar_astro_3011.py`, `editar_nora88.py` e `editar_nora89.py`), num só, com os cortes de cada vídeo num arquivo de dados.

## Para você fazer
- **[FEITO: a conversa com o Pedro⚡ seguiu em 21/12 (o aluno, 22/12/2026 ~00h23: "eu ja respondi o pedro")] 12. Responder o Pedro⚡** (você disse que ia responder). A resposta sugerida está no `CONTATOS-ALUNOS.md`.
- **14. Os Trial Reels** (o teste aprovado em 26/11): achar a opção no Insta da Nora, no celular do GeeLark. **[02/12 ~06h30: procurado na tela de postar, em Audience, Profile display e More options, e não existe na conta (`FATOS`). Próximo passo: atualizar o Instagram na Play Store do GeeLark e olhar de novo; ou o app Edits ("Add a version").]**
- **15. Limpar os stories antigos do destaque "Part 2".**

## Material que espera você
- **O post da astróloga** (as fotos ou os prints das cores e dos cristais de cada signo), para a série do item 1.
- A missão 08 ("Dúvidas frequentes") da área de membros.
- O PDF "Muse IA: o workflow completo" (faltam as páginas 5 e 6) e os arquivos dos materiais do sprint (a Central pede o seu login).

- **(21/12/2026 ~11h30) Junto, o documento único do Muse** (o aluno: "junta com o passo a passo depois das conversas / irei te avisar"): tudo o que a turma contou (quem cria como, por onde, quantas, o que deu certo, o que caiu, a fonte de cada um), juntado do quadro vivo, das leituras, do `CONTATOS`, do `FATOS` e da call de 14/12; o passo a passo sai dele. **Espera o aviso do aluno.**
- **(21/12/2026 ~11h29) O passo a passo para farmar contas do Muse, para depois** (o aluno: "agora nao, mas vamos usar esse passo a passo depois, ainda nao terminei de mandar as conversas"): montar quando ele pedir, com o jeito do Ricardo Santana (o Firefox, um perfil por conta, o Firemail, sem proxy; 28 contas de pé), a call do Gustavo de 14/12 (0:20:40) e o que a turma contou no quadro vivo (a produção) e no `COMUNIDADE` (21/12, o item 4: o IP, o Opera com VPN, o lugar diferente, o código de convite, o tmailor, o cartão trocado do Lito).
