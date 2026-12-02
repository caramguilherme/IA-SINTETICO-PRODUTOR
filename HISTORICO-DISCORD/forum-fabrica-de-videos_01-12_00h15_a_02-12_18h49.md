# Fórum — 🏭 Fábrica de Vídeos com IA — tutorial passo a passo (do zero ao lote automático) — conversa completa

Canal: #📝︱fórum-appyon (post) · servidor MVM Legacy
Período: 14/10/2026 01h52 até 01/12/2026 18h46 (leitura feita em 02/12 às 18h49)
Total: 179 mensagens, na ordem do canal. Horário de Brasília. Imagens no zip imagens-discord_01-12_00h15_a_02-12_18h49.zip.


## 14/10/2026

**01h52 · João [MVM]**
O que é É NECESSÁRIO LER ATÉ O PASSO 3
Uma esteira que transforma uma copy + uma persona em vídeos  prontos pra postar. Robôs operam as ferramentas pelo navegador e um analista confere cada vídeo antes de liberar.

Por que gasta pouco token: a IA (Claude Code / Codex) só constrói e conserta os scripts. Quem produz os vídeos são os scripts, rodando no seu PC sem IA.


O fluxo
SPY → copy → voz → imagens → gancho (5s) → avatar falando → edição → controle de qualidade → entrega


O que precisa
PC: mínimo 4 núcleos, 8 GB RAM, SSD com 100 GB livres · recomendado 6 núcleos, 16 GB, SSD 250–500 GB. Não precisa de placa de vídeo boa (o pesado roda na nuvem). Internet de 20 Mbps pra cima. ( caso o seu pc não atenda os requisitos mande a IA se virar e tentar otimizar(é serio pode funcionar)
Contas pagas (o custo real): HeyGen (avatar), ElevenLabs (voz), Google Flow (imagem e vídeo curto).
Pra construir: Claude Code ou Codex.

Custo por vídeo (referência): imagens 0 · gancho ~12 créditos Flow · avatar ~4 créditos HeyGen · edição e conferência 0.

 O arquivo CONSTRUIR-FABRICA-DE-VIDEOS.md vai anexado no tópico — é ele que você entrega pra IA.



Passo 1 — Instalar (tudo grátis) (  A IA INSTALA PRA TI NO .MD)
Node.js 20+ (nodejs.org → LTS)
Python 3 (marque Add Python to PATH)
FFmpeg → no terminal: winget install ffmpeg
Google Chrome
Claude Code ou Codex
Teste no terminal: node -v · python --version · ffmpeg -version


Passo 2 — Contas CASO ESTEJA COM PREGUICINHA MANDE A IA FAZER ISSO
• HeyGen/Muse/FLOW: crie um avatar por foto para cada persona, com a voz dela
• ElevenLabs: escolha a voz e gere uma chave de API
• Flow: tenha uma imagem de rosto de cada persona (referência de identidade)
 Tenha uma 2ª conta do Flow para quando os créditos da primeira acabarem.
Imagem: imagens/f_fabrica_14-10_01h52_João_1.png — Ilustração de capa: um bicho-preguiça de óculos e moletom com engrenagem, sentado numa poltrona futurista com notebook, cercado de braços robóticos e painéis flutuantes (play, engrenagem, banco de dados, nuvem, checklists, robô) ligados por setas — ideia de automação.

**01h57 · João [MVM]**
Passo 3 — Pasta do projeto
Crie uma pasta vazia (ex.: fabrica)
Coloque o CONSTRUIR-FABRICA-DE-VIDEOS.md nela (pode renomear para CLAUDE.md ou AGENTS.md)
Defina suas personas: idade, aparência marcante, roupa, cenário e estética da capa

 Regra de ouro: nunca coloque senha ou chave dentro do código. Chave vai no .env e o login nas contas é sempre você que faz.


Passo 4 — A primeira ordem
Abra o Claude Code/Codex na pasta e mande:

Leia CONSTRUIR-FABRICA-DE-VIDEOS.md e construa a fábrica seguindo os marcos, um de cada vez. Ao terminar cada marco, rode o teste dele e me mostre o resultado antes de seguir.
Um marco por vez, testado. Não peça tudo de uma vez.
(OS MARCOS SÃO APENAS PRA VOCÊ SABER O QUE ELA ESTA FAZENDO A PARTIR DAQUI VOCÊ NÃO FAZ NADA ELA QUE FAZ TUDO SOZINHA)

 Passo 5 em diante é apenas relatório do que ela faz MUITO resumido só para curiosos, mas pra vc que quer saber de rodar é so colar .md e ja era.


Passo 5 — Chrome e config (Marco 1)
A IA cria um Chrome com perfil próprio → você loga no HeyGen, Flow e ElevenLabs uma vez → preencha o config.json (personas, avatares, rosto no Flow, voz, limite de vídeos com data por conta).


Passo 6 — Voz e transcrição (Marcos 2–3)
Teste: gerar um áudio de 15 s e transcrever. "two two two" tem que virar 222 na legenda.


Passo 7 — Imagens e gancho (Marcos 4–5)
• 3 imagens por vídeo: início do gancho, corpo (olhando pra câmera) e capa
• Realismo: pele fosca com poros, rugas pela idade, mãos com 5 dedos. Sem "8K" e sem "hyper-realistic" (dá cara de IA)
• Gancho de 3-5 s, sem fala, só som ASMR, com algo absurdo e inesperado ligado ao tema no 1º segundo
• O robô precisa conferir a conta logada e parar se acabar o crédito

**01h59 · João [MVM]**
Passo 8 — O primeiro vídeo (Marcos 6–7)
O avatar fala no HeyGen (o robô envia e depois baixa em 4K) → o FFmpeg(OU Auto editor) monta: gancho, riser, avatar, legendas curtas, texto no topo e música baixa, em 1080×1920. Assista inteiro e ajuste.


Passo 9 — Primeiro lote (Marcos 8–10)
• Analista: compara a fala com a copy, confere data, legenda, tela preta e congelamento. Teste com um vídeo errado de propósito, que tem que ir pra REVISAR.
• Um comando = a mesma referência pra várias personas → PRONTOS/<data>/<conta>/ com a capa ao lado
• Ative a limpeza automática (senão o disco enche)


Passo 10 — Fila de madrugada (Marco 11)
Um script em sequência: imagens → ganchos → avatares → lote. Roda sem IA = 0 token. Deixe o PC sem hibernar e a janela do Chrome NÃO minimizada.


 Problemas comuns
• Gancho na conta errada → o robô confere o e-mail antes de cada pedido
• "Sem créditos" → troque pra 2ª conta; o lote retoma de onde parou
• Flow recusou o prompt → troque o elemento barrado
• HeyGen "sem rosto detectado" → use uma foto mais de frente (não cobra)
• Legenda com "□" → tire o emoji
• Robô não baixa o que já gerou → o Chrome estava minimizado
• Travou? Olhe a tela primeiro: conta, créditos e erro

 A IA constrói, os scripts produzem, você decide. SPY, copy e estratégia continuam com você.

**02h03 · João [MVM]**
https://drive.google.com/drive/folders/1dvXWaSBrPxKZT63pIW1XXIqHlz8HUZmR?usp=sharing Arquivo .md + aula em vídeo mostrando o processo, mas como falei é simples só mandar .md a aula é so a teoria de tudo
Timestamps aula 01:

00:00> 17;36 TEORIA
17;36> 27;14 Ensinando como usar pra spy e aplicar o .md no claude ou codex.
27;14> 32:20 Resultado com tudo criado por ela e criação de avatar por ela ou seja um video pronto
32.20>34;33 Organização de pastas  e criação de preset
34;33+ O que se esperar dela pronta, como ela ta rodando escritorio virtual e etc
Prévia de link: Google Drive
Link: https://drive.google.com/drive/folders/1dvXWaSBrPxKZT63pIW1XXIqHlz8HUZmR?usp=sharing

**02h03 · João [MVM]**
Resultado esperado
Imagem: imagens/f_fabrica_14-10_02h03_João_1.jpg — Infográfico "OPERAÇÃO AUTOMATIZADA — Como funciona a esteira. A IA faz o trabalho braçal. Você fica com o que escala: SPY, copy e estratégia." O CÉREBRO: Você — estratégia (analisa os relatórios, aprova o que sai, dá novas ideias e melhora o sistema; copy e SPY nunca 100% na mão da IA). INTELIGÊNCIA: SPY automático (monitora perfis escalados, acha virais, transcreve e analisa a estrutura) → Banco de dados (Supabase guarda referências, copies, estruturas e ganchos) → Criação (novas copies, ideias de gancho visual e avatares a partir dos padrões). GERENTE IA: A gerente da operação (tem voz própria, administra o PC e as tarefas, roda a rotina todo dia sem precisar de comando e encaminha tudo para a fábrica; fala com você · distribui tarefas · avisa no WhatsApp se você estiver fora). FÁBRICA DE PRODUÇÃO — robôs (Node.js + Playwright) clicam, preenchem, geram e baixam tudo nas ferramentas, sozinhos: 1 Voz (ElevenLabs); 2 Imagens + gancho (Google Flow); 3 Avatar falando (HeyGen); 4 Edição (FFmpeg + faster-whisper); 5 Controle de qualidade (analista automático); 6 Pronto para postar (separado por dia e conta). Escritório ao vivo: painel em pixel art, cada agente aparece trabalhando na sua mesa; dá para ver em tempo real o que está sendo produzido e quem deu erro. Seu papel no fim: olhar o resultado, ver se ficou bom e mandar a próxima ideia. Rodapé: "Quase tudo roda local → gasto de tokens baixo" · "Construído com Claude Code + Codex". Imagem reduzida de 2160x3060 para 1446x2048.

**03h42 · João [MVM]**
Repositorios para criação do escritório virtual: (Opcional, serve para entender melhor o que eles estão fazendo)

Os dois repositórios que usamos no escritório pixel:


Pixel Agents
 https://github.com/pixel-agents-hq/pixel-agents

É um “escritório em pixel art” para agentes de IA, em que cada agente aparece como um bonequinho trabalhando numa mesa.



Universal LPC Spritesheet Character Generator 
 https://github.com/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator

É um gerador de personagens em pixel art feito pela comunidade Liberated Pixel Cup, com milhares de peças combináveis (corpo, cabelo, roupa, acessório) e animações prontas de andar, sentar, digitar e outras.
Prévia de link: GitHub GitHub - pixel-agents-hq/pixel-agents: Pixel office. Pixel office. Contribute to pixel-agents-hq/pixel-agents development by creating an account on GitHub.
Prévia de link: GitHub GitHub - LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Gene... Character Generator based on Universal-LPC-Spritesheet - LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator
Link: https://github.com/pixel-agents-hq/pixel-agents
Link: https://github.com/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator
Link: https://opengraph.githubassets.com/7e2370b735c6e1d28061ceb57248a5f1f02f4dd255a777f498f6440e82c04370/pixel-agents-hq/pixel-agents
Link: https://opengraph.githubassets.com/b33c8c22349552f345f73847795f9aed4ce4acab746fc5cafe444613799cf632/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator
Miniatura de prévia/GIF (só o link): https://images-ext-1.discordapp.net/external/2IURQs8Z6Nm0krfXYvg3sGaI8oImfrFrkA_2xOE7yBY/https/opengraph.githubassets.com/7e2370b735c6e1d28061ceb57248a5f1f02f4dd255a777f498f6440e82c04370/pixel-agents-hq/pixel-agents?format=webp&width=512&height=256
Miniatura de prévia/GIF (só o link): https://images-ext-1.discordapp.net/external/OEVBmiJ0UD17tw1B4n_8yHJHrZAx--lkYFabVRAOl1g/https/opengraph.githubassets.com/b33c8c22349552f345f73847795f9aed4ce4acab746fc5cafe444613799cf632/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator?format=webp&width=512&height=256

**15h55 · Ewerton Itonaga**
> respondendo a: @João Passo 3 — Pasta do projetoCrie uma pasta vazia (ex.: fabrica)Coloque o CONSTRUIR-FABRICA-DE-VIDEOS.md nela (pode renomear para CLAUDE.md ou AGENTS.md)Defina suas personas: idade, aparência marcante, roupa, cenário 
Muito Top, eu subi aqui para ver, mas eu estava com um problema de geração, e pensei que talvez sua forma era diferente, mas no primeiro teste já deu ruim aqui, o FLOW está bloqueando a geração dos videos, e não estou enviando varios não, somente 1 por vez, se tiver alguma dica ai?
Imagem: imagens/f_fabrica_14-10_15h55_EwertonItonaga_1.png — Print de aviso do Google Flow: "Notamos uma atividade incomum. As extensões do navegador que modificam a página podem causar problemas. Acesse a [Central de Ajuda](https://support.google.com/flow) para mais informações." Botão "Tentar de novo".

**16h08 · João [MVM]**
> respondendo a: @Ewerton Itonaga Muito Top, eu subi aqui para ver, mas eu estava com um problema de geração, e pensei que talvez sua forma era diferente, mas no primeiro teste já deu ruim aqui, o FLOW está bloqueando a geração dos video
Cara que tremendo azar basicamente o flow identificou alguma automação e bloqueou faz parte, o certo pra complementar isso é conectar por API o flow mas ai sai muito caro, o que vc pode fazer é mudar a conta e usar em um chrome limpo sem extensoes ou algo do tipo

**16h08 · João [MVM]**
mas não fica repetindo isso como deu o erro nessa mesma conta pq ai pode dar b.o

**16h18 · João [MVM]**
pode ser que o seu esteja gerando por PRINTSCREEN invés de codigo, vou te mandar esse prompt pra reforçar ele a gerar por coisa que já era pra ta gerando

**16h21 · João [MVM]**
https://drive.google.com/file/d/1XdXTywi3HQx2koYfpSxJk2XouOdsd_41/view?usp=sharing baixa ai e joga nele, mas não comenta sobre o erro pq vc vai ta burlando o flow e tem vez que ele  não vai querer fazer
Prévia de link: Google Docs Caso ele ainda faça por printscreen
Link: https://drive.google.com/file/d/1XdXTywi3HQx2koYfpSxJk2XouOdsd_41/view?usp=sharing

**16h21 · João [MVM]**
e faz isso em outra conta por segurança pq ficar repetindo isso é perigoso

**16h26 · Ewerton Itonaga**
> respondendo a: @João https://drive.google.com/file/d/1XdXTywi3HQx2koYfpSxJk2XouOdsd_41/view?usp=sharing baixa ai e joga nele, mas não comenta sobre o erro pq vc vai ta burlando o flow e tem vez que ele não vai querer fazer
já fiz varios testes, tudo com gmail e perfis de crhome diferentes, tudo zero sem extensão nenhuma, e cpmeçar a pedir video, já trava, acho q é IP

**16h26 · Ewerton Itonaga**
vc ta gerando como, no Flow mesmo?

**16h28 · João [MVM]**
É que assim vc precisa acompanhar e ver como ele ta fazendo isso pra ti, pq é pra ele rodar de acordo com aquele prompt tudo por codigo basicamente ele vai abrir seu chrome sozinho ( sem mexer mouse nem nada)  e vai clicar nas coisas ali tudo por codigo, pq a IA vai mapear sua tela, é como se ela se movesse por cordenadas entende?

**16h29 · João [MVM]**
e basicamente isso ela vai clicar e dar colando os prompt de geração, por isso o flow não me identifica por causa que é como se fosse eu mexendo

**16h29 · João [MVM]**
O que pode acontecer é a IA invés de fazer isso teimar e usar por printscreen, que é basicamente ela tira um print da tela identifica e vai mexendo e assume o seu PC mexendo no mouse e etc, ai qualquer empresa te pega

**16h30 · Ewerton Itonaga**
sim, mas foi desse jeito mesmo, estava usando a ferramenta que vc disponibilizou

**16h30 · Ewerton Itonaga**
dei acesso ao claude, ele que estava fazendo

**16h31 · João [MVM]**
A IA ta gravando um video de exemplo dela fazendo aqui mas é como eu falei ali, se não der pelo prompt.md ai acho que realmente ta indo por IP

**16h32 · João [MVM]**
no caso esse  novo que mandei ali

**16h34 · João [MVM]**
Ele lê a estrutura da página (o código do site) e clica direto no campo de texto, no botão de anexar e no botão de enviar, sem precisar “ver” a tela. Por isso a janela minimizada atrapalhou: com ela minimizada, o Chrome para de atualizar a página é assim que funciona isso pra heygen e qualquer outra ferramenta
Anexo de vídeo (fora do zip): https://cdn.discordapp.com/attachments/1559791016830304296/1560013026365804585/5HFhYE0U0c8yz1eFHeNfyg.mp4

**16h35 · João [MVM]**
A IA censurou mal pra cacete KKK mas é basicamente isso vai clicando sozinho se eles estão te pegando mesmo fazendo isso realmente é azar msm

**16h50 · João [MVM]**
Manda isso pra outra ia mais black tipo o gpt pq o claude vai se ligar, isso dai é algo mais violento pra burlar o sistema do chrome, basicamente ele vai acrescentar delay no clique do mouse  e vai remover a ''marca'' de robozao no seu chrome  e vai forçar vc a não minimizar o chrome

**16h53 · João [MVM]**
Talvez o gpt não aceite fazer ai tu faz manual ou faz com jailbreak, mas isso é bemmm alem pq aqui na minha ela não tem nada disso e ta indo de boa dessa forma é basicamente a forma mais forte pra nao ser pego, já que vai simular mt um huamno msm assim for pego ai realmente foi algo de ip, teria que colocar outro


## 15/10/2026

**15h21 · Amanda Bartolo**
> respondendo a: @Ewerton Itonaga Muito Top, eu subi aqui para ver, mas eu estava com um problema de geração, e pensei que talvez sua forma era diferente, mas no primeiro teste já deu ruim aqui, o FLOW está bloqueando a geração dos video
é por causa de script... eu usava uma extensão que não consigo mais usar por causa desse erro aí. o flow tá detectando robô. uma saída é você pedir pro claude ajustar o script para cliques e passos mais lentos. e a outra opção é pedir pro próprio claude fazer pra você (tem a extensão claude in chrome, que o próprio claude usa seu navegador; ou o navegador embutido do claude, que você loga lá e ele vai usando por lá)

**16h18 · Ewerton Itonaga**
> respondendo a: @Amanda Bartolo é por causa de script... eu usava uma extensão que não consigo mais usar por causa desse erro aí. o flow tá detectando robô. uma saída é você pedir pro claude ajustar o script para cliques e passos mais l
Boa tarde. a minha é uma ferramenta criada dentro do flow, sabe?, não tem extensão, esses prompts estão configurados dentro pra programação
Imagem: imagens/f_fabrica_15-10_16h18_EwertonItonaga_1.png — Print de uma página de ferramentas/apps (menu "Ferramentas"; título cortado "Envie su... para des..."; "Toda semana, compartilham... interessantes da comunidade"). Em Favoritos: app "FÁBRICA DE REELS" (Você) — "Produção automatizada de vídeos UGC com controle total de avatar e cenário." (ícone laranja de pino de mapa).

**16h20 · Ewerton Itonaga**
nessa parte, mas é isso , ele identifica muito pedido, e block

**17h04 · Amanda Bartolo**
> respondendo a: @Ewerton Itonaga nessa parte, mas é isso , ele identifica muito pedido, e block
pede pro claude fazer pra vc, ou pra ele usar um script mais lento. aqui eu faço assim... ele gera as imagens e os vídeos pra mim, pelo claude in chrome, e ai já baixa tudo no meu pc e depois edita

**17h11 · João [MVM]**
> respondendo a: A mensagem original foi excluída
esse script aqui ele faz isso que ela disse é o prompt pra jogar nele e colocar delay no mouse e etc

**18h15 · Zéff**
opa

**18h16 · Zéff**
alguem aqui ta usando o lower priority

**18h17 · Ewerton Itonaga**
> respondendo a: @João esse script aqui ele faz isso que ela disse é o prompt pra jogar nele e colocar delay no mouse e etc
Fala João, blz, eu sou leigo blz, eu sei que precisa desse delay, vou dar um exemplo, tenho uma automação aqui que eu consigo colocar deley nele manualmente, dai o mouse vai lá e clica e cola o prompt e o agente faz, o outro que eu tenho a ferramenta é no flow, então não aparece mouse, nem campo, nem nada, ele não usa o campo que fica na direita ali, a ferramenta já vai fazendo, e claro, vou pedir esse delay nessas ações, mas a pergunta e duvida que tenho, leigo tá, mesmo rodando internamente, vcs chamam isso de script?, pra mim são os prompts e os codigos, entendeu?, mas obrigado a vcs pela ajuda

**18h47 · João [MVM]**
> respondendo a: @Ewerton Itonaga Fala João, blz, eu sou leigo blz, eu sei que precisa desse delay, vou dar um exemplo, tenho uma automação aqui que eu consigo colocar deley nele manualmente, dai o mouse vai lá e clica e cola o prompt e 
Sim rodando internamente seria um script mas ai que ta mano, se essa ferramenta ai sua estiver rodando direto por codigo na pagina ela vai ser pega

**18h47 · João [MVM]**
mas capaz mano se tiver qualquer duvida pode mandar nem se apega, estamos todos aqui pra aprender

**18h51 · João [MVM]**
Isso vocês precisam tomar cuidado tipo:


O Flow olha como a requisição chega no servidor, não o que você faz na tela.

Quando você navega normal, o navegador carrega imagens, fontes, demora entre cliques e tem cookies de login. Quando você usa script (código que manda comando direto pro servidor), chega tudo rápido demais, sem carregar a página direito. O Flow vê isso e bane, porque detecta que não é humano navegando.

E isso é importante pq a forma que é pra ser executada ali nos prompt que passei é justamente dando comando pra IA mexer o mouse e clipar entende? se for usada de outra forma como por exemplo a IA enviando codigos pra fazer isso dentro do servidor o flow pega, pode ser que funcione mas a chance de ser pego é maior

**18h55 · João [MVM]**
Aqui ta uma tierlist mostrando os metodos de stealth que você pode usar, é bom saberem isso pra analisar se a IA faz isso corretamente
Imagem: imagens/f_fabrica_15-10_18h55_João_1.png — Print de tabela comparando jeitos de automatizar o navegador (Método / Stealth / Detalhes / Detectável?): Seu método (CDP/DOM) ✅✅✅ — Chrome real, selectors, sem screenshots — Média: falha em timing/mouse/visibility; Puppeteer stealth-plugin ✅✅ — patches webdriver, adiciona delays — Baixa-Média: patch conhecido; Browser real + extensão ✅✅✅ — usuário REAL navega + extensão intercepta — Baixa: difícil detectar; CDP + stealth evasions ✅✅✅ — remove flags, spoof properties — Baixa: se fizer direito.
Imagem: imagens/f_fabrica_15-10_18h55_João_2.png — Continuação da tabela: Image/Sikuli ❌ — Screenshot → OCR → clicar — ALTA: canvas/webgl fingerprint; HTTP requests direto ❌❌ — bypassa browser totalmente — MUITO ALTA: TLS/header fingerprint; Selenium básico ❌❌❌ — webdriver visível, timing zero — GARANTE BAN.

**18h57 · Ewerton Itonaga**
> respondendo a: @João Aqui ta uma tierlist mostrando os metodos de stealth que você pode usar, é bom saberem isso pra analisar se a IA faz isso corretamente
Entendi, obrigado

**23h21 · Angelo Vinicius**
Aqui deu bom
Imagem: imagens/f_fabrica_15-10_23h21_AngeloVinicius_1.jpg — Foto da tela do computador mostrando o "escritório" em pixel art da fábrica: salas com mesas e personagens e etiquetas "Concluído — Entrega", "Em espera — Edição", "Trabalhando — Flow" e "Em espera — Qualidade"; na parte de baixo, o fluxo "Flow → Edição → Qualidade → Entrega". Imagem reduzida de 2160x2880 para 1536x2048.


## 16/10/2026

**12h29 · victor rhea**
@João daora demais mano, parabéns pelo trampo aí. Vou configurar aqui

**12h29 · victor rhea**
e obrigado kk

**20h13 · Maicon Dionis**
> respondendo a: @João Aqui ta uma tierlist mostrando os metodos de stealth que você pode usar, é bom saberem isso pra analisar se a IA faz isso corretamente
Irmao , que foda. vou fazer agora aqui no meu. só uma duvida, acha que da para fazer a automação para usar só o musi?  audio, video hook , videos com o audio . porque tenho umas 6 contas do musi ai coloca para roletar as contas .

**20h13 · Maicon Dionis**
acha que rola ?

**21h01 · João [MVM]**
sim pode tentar ai so avisa ali que vc n vai usar as outras ferramentas mas sim o muse

**21h01 · João [MVM]**
que é pra otimizar tudo isso pra ele

**21h22 · Maicon Dionis**
> respondendo a: @João que é pra otimizar tudo isso pra ele
é o que pensei . ai nao precisa de elevenlabs, heygen e nem o flow.

**21h23 · Maicon Dionis**
> respondendo a: @João que é pra otimizar tudo isso pra ele
show . mas ai eu sigo o passo a passo que voce mostrou ou altero ja desde o começo para ele funcionar somente com o muse?

**23h42 · João [MVM]**
manda o .md pra ele e junto com arquivo fala ''adapte isso levando em conta que irei usar o MUSE da META para criação dos videos invés das ferramentas citadas no prompt''


## 17/10/2026

**03h45 · Zéff**
pessoal e obrigatorio ter o claude?

**11h20 · victor rhea**
> respondendo a: @Zéff pessoal e obrigatorio ter o claude?
se tu tiver codex ou agy (antigravity da google) dá pra fazer.

É que claude code (especialmente opus 5.5) é o padrão de qualidade hoje, o codex gpt-astra-6 lá é pica e eu pessoalmente acho no mesmo nível do claude, só que os limites duram muito menos.

Com agy agora tem o Argon 4 que eles falam que é o novo modelo pica, mas só pra plano Ultra pra usar ele via agy, então pra plano pro tu tem o gemini 3.8 flash que é bom, só é lento e acho que gera um código bem ruim - tem o gemini 3.1 pro mas no que eu testei ficou bem fraco.

Dito isso, se puder pagar 110 reais por mês pra ter o claude, vai ser otimo, se não, ou paga GPT ou paga Google. ai tu escolhe

**11h20 · victor rhea**
agora se nao quiser gastar nada, ai nao posso te ajudar, mas talvez outros colegas tenham uma saída

**20h30 · João [MVM]**
> respondendo a: @Zéff pessoal e obrigatorio ter o claude?
Olha, obrigatorio não é tem outras opcoes como o codex ou outra IA como a antigravity que ele citou mas sinceramente claude poupa bastante tempo alem de ser bem barato e ele se paga muito rapido

**20h31 · João [MVM]**
1 venda ali ja cai 70 pila no seu bolso o claude acho q ta uns 100pila por ai se paga mt faci

**20h32 · João [MVM]**
mas se tu quiser ter algo de graça e bom ai tu teria que instalar uma LLM local porem sugaria MUITO do seu pc

**20h32 · João [MVM]**
e gastaria tempo fazendo isso por isso compensa mt o claude ou codex mas entre eles pegue o cladue

**20h37 · João [MVM]**
SKILLS BOAS PARA VC INSTALAR NA SUA AUTOMAÇÃO E ECONOMIZAR TOKENS

Ponytail
https://github.com/DietrichGebert/ponytail

Pacote de instruções para agentes de programação trabalharem de forma mais objetiva. Ajuda a evitar código desnecessário, excesso de planejamento, respostas enormes e soluções complicadas. Ele não reduz os tokens automaticamente, mas orienta o agente a gastar menos código e raciocínio em coisas que não trazem resultado.

OmniRoute
https://github.com/diegosouzapw/OmniRoute

Roteador para modelos de IA. Permite colocar diferentes APIs e modelos atrás de um único endpoint, criando regras de fallback, orçamento, compressão e escolha automática do modelo. É útil numa operação com vários agentes, mas só funciona nas aplicações configuradas para enviar chamadas por ele.

Graphify
https://github.com/bunkerlab-net/graphify

Transforma códigos, documentos e outros arquivos em um grafo de conhecimento. Ele consegue mapear componentes, dependências, conceitos e relações dentro de projetos grandes. Pode ser usado como uma memória estrutural da operação, facilitando perguntas como “qual agente depende deste serviço?” ou “onde está configurada esta função?”.

Agent Skills
https://github.com/addyosmani/agent-skills

Coleção de skills para agentes de programação. Inclui planejamento, depuração, segurança, testes, performance, documentação, APIs, interfaces, automação e revisão de código. As skills funcionam como manuais especializados que o agente carrega quando encontra determinado tipo de tarefa.
Prévia de link: GitHub GitHub - DietrichGebert/ponytail: Makes your AI agent think like th... Makes your AI agent think like the laziest senior dev in the room. The best code is the code you never wrote. - DietrichGebert/ponytail
Prévia de link: GitHub GitHub - diegosouzapw/OmniRoute: Never stop coding. Free MIT AI gat... Never stop coding. Free MIT AI gateway: one endpoint, 359 providers (150+ free), 1200+ models Kimi, Claude, GPT, Gemini, GLM, DeepSeek, MiniMax. Works with Claude Code, Codex, Cursor, OpenCode, Cli...
Prévia de link: GitHub GitHub - bunkerlab-net/graphify: Rust reimplementation of Graphify ... Rust reimplementation of Graphify (Python). Contribute to bunkerlab-net/graphify development by creating an account on GitHub.
Prévia de link: GitHub GitHub - addyosmani/agent-skills: Production-grade engineering skil... Production-grade engineering skills for AI coding agents. - addyosmani/agent-skills
Link: https://github.com/DietrichGebert/ponytail
Link: https://github.com/diegosouzapw/OmniRoute
Link: https://github.com/bunkerlab-net/graphify
Link: https://github.com/addyosmani/agent-skills
Link: https://repository-images.githubusercontent.com/1266797999/b20d9cb8-11f0-4db8-965a-7e22ab2b6bb6
Link: https://opengraph.githubassets.com/7277ccefb16c34fe4449fd76d0eac50ddff0a7f3a938bcd0a1b0b060b7828243/diegosouzapw/OmniRoute
Link: https://opengraph.githubassets.com/a673b68381347449d77e4823668403be821d35df6bf6d9739ccabb9a3f66b9ff/bunkerlab-net/graphify
Miniatura de prévia/GIF (só o link): https://images-ext-1.discordapp.net/external/jRoj0q5jGRKFe7JC32z413WSTcbBS6HOm3VSyyDUqkQ/https/repository-images.githubusercontent.com/1266797999/b20d9cb8-11f0-4db8-965a-7e22ab2b6bb6?format=webp&width=512&height=256
Miniatura de prévia/GIF (só o link): https://images-ext-1.discordapp.net/external/1NQCjHy3rbVYDPlPUHpYH5FnhbArgxRrlwKiNmyi6xs/https/opengraph.githubassets.com/7277ccefb16c34fe4449fd76d0eac50ddff0a7f3a938bcd0a1b0b060b7828243/diegosouzapw/OmniRoute?format=webp&width=512&height=256
Miniatura de prévia/GIF (só o link): https://images-ext-1.discordapp.net/external/SX_3Ms2kFcn9Pq73Oz6Krqq2WV3K_N-fnQ4nQQmBqKs/https/opengraph.githubassets.com/a673b68381347449d77e4823668403be821d35df6bf6d9739ccabb9a3f66b9ff/bunkerlab-net/graphify?format=webp&width=512&height=256

**21h10 · Zéff**
funciona pro lower priority do flow tbm?

**21h10 · João [MVM]**
> respondendo a: @Zéff funciona pro lower priority do flow tbm?
sim a forma que tu vai gerar o video é bem tanto faz ali

**21h11 · Zéff**
se consegue gravar um video pra mim ver?

**21h11 · Zéff**
achei muito legal essa automaçao

**22h10 · Maicon Dionis**
> respondendo a: @João Repositorios para criação do escritório virtual: (Opcional, serve para entender melhor o que eles estão fazendo) Os dois repositórios que usamos no escritório pixel: Pixel Agents https://github.com/pixel-agents-hq/
Men, e repositorio jogo junto na mesma conversa da automação?

**22h12 · João [MVM]**
> respondendo a: @Zéff se consegue gravar um video pra mim ver?
tem ali no drive a aula e no final eu mostro ela ali e tals

**22h13 · João [MVM]**
> respondendo a: @Maicon Dionis Men, e repositorio jogo junto na mesma conversa da automação?
isso joga la e manda ele colocar pra ti

**22h13 · João [MVM]**
isso é opcional mas eu coloquei hj nas minhas aqui

**22h22 · Zéff**
caramba joao

**22h22 · Zéff**
dei uma olhada de leve

**22h22 · Zéff**
mano

**22h22 · Zéff**
voce e muito foda

**22h23 · Zéff**
nunca vi um negocio desse na vida


## 18/10/2026

**00h50 · João [MVM]**
KKK é nois

**08h09 · Maicon Dionis**
> respondendo a: @João KKK é nois
cara da ficando foda, o desafio de fazer tudo no muse ta sendo manter a mesma voz. mas cara, vai ficar muito foda . valeu mesmo por criar essa parada e compartilhar

**12h17 · João [MVM]**
> respondendo a: @Maicon Dionis cara da ficando foda, o desafio de fazer tudo no muse ta sendo manter a mesma voz. mas cara, vai ficar muito foda . valeu mesmo por criar essa parada e compartilhar
Manda a sua IA ai conectar o Muse pela API do elevenlabs, ai tu pode gerar e manter a msm voz

**13h06 · Maicon Dionis**
> respondendo a: @João Manda a sua IA ai conectar o Muse pela API do elevenlabs, ai tu pode gerar e manter a msm voz
po vou tentar isso hoje.  mas uma duvida, a api do elevenlabs vai consumir os tokens que temos comprando o mental, ou a cobrança é diferente?

**13h23 · João [MVM]**
sim consome os toekns do mensal


## 04/11/2026

**19h34 · Cassia Y**
Caramba, bom demais, João!   Incrível a fábrica e obrigada pela generosidade em compartilhar algo tão TOP!


## 09/11/2026

**15h19 · Geisa Maria**
Oi, João! Onde eu baixo o arquivo CONSTRUIR-FABRICA-DE-VIDEOS.md que você cita no Passo 3? Quero testar com o Codex.

**16h14 · Maicon Dionis**
> respondendo a: @João https://drive.google.com/drive/folders/1dvXWaSBrPxKZT63pIW1XXIqHlz8HUZmR?usp=sharing Arquivo .md + aula em vídeo mostrando o processo, mas como falei é simples só mandar .md a aula é so a teoria de tudo Timestamps 
ola, Geisa. está no drive.


## 10/11/2026

**18h47 · João [MVM]**
Quem quer um caminho mais facil agora tem o grokbot ele faz tudo isso ai o primeiro plano mensal sai por 78 reais dps volta a 150 por ai to testando ele é bem bom mas ta gastando bastante token to tentando otimizar pra isso, pra quem ja ta fazendo da forma que falei n recomendo mt nao so se tu for fazer junto rodando os 2 ao msm tempo como to fazendo
Imagem: imagens/f_fabrica_10-11_18h47_João_1.png — Print de lista de conversas com agentes de IA (nomes de personagens da Turma da Mônica): Cebolinha (fixado); Chico Bento — "Rascunho: a pasta dos..."; Franjinha — "O levantamento de ganchos v..."; Magali — "O radar da manhã (10/11) ach..."; Maicão dos Reels — "Fechou, dog. Vou aguardar vo..."; Zé — "Salvei essa regra para as próx..."; Rogerinho da Maldade — "Salvei a lista e passei a atualiz..."; Cascão — "Terminei a v1 do estudo de pú...".

**18h48 · João [MVM]**
ele tu cria varios bots, sim eu coloquei tematica turma da monica  , e ele tem o seu proprio pc nao pesa muito, e é bem rapido e inteligente dps mando o prompt que usei pra fazer mas é um prompt simples

**18h52 · Maicon Dionis**
> respondendo a: @João Quem quer um caminho mais facil agora tem o grokbot ele faz tudo isso ai o primeiro plano mensal sai por 78 reais dps volta a 150 por ai to testando ele é bem bom mas ta gastando bastante token to tentando otimizar
consegui fazer adaptado para o muse e ta suave.  esse grokbot é outro que mais pre frente preciso da uma olhada porque tava vendo o pessoal fazer um processo muito foda com ele, usando a parte de agentes com ele e code com o claude, mas tudo por ele. foda demais

**20h24 · Diogo**
Galera, boa noite! To querendo seguir o processo principal aqui para tentar poupar um tempo diante da rotina atual que tenho agora no inicio e ficar focado mais na estratégia e copy, como é o objetivo. Ainda ta funcionando o tuto para o flow?

**21h31 · Diogo**
Outra dúvida que tenho é que queria trabalhar com toda construção no flow. Lá ja tenho um avatar com voz pré configurada. Se puder dar um alô se preciso mudar parâmetros no código ou então se posso fazer após o projeto implementado em alguma config específica.


## 11/11/2026

**11h57 · João [MVM]**
sim ta funcionando padrão

**11h59 · João [MVM]**
> respondendo a: @Diogo Outra dúvida que tenho é que queria trabalhar com toda construção no flow. Lá ja tenho um avatar com voz pré configurada. Se puder dar um alô se preciso mudar parâmetros no código ou então se posso fazer após o pr
envia o codigo normal e avisa a IA que invés de fazer por heygen vc vai fazer tudo pelo FLOW que ela adapta pra isso, so se atenta na hora da criação pelo FLOW de verificar se ela vai estar fazendo por codigos via script de acordo com o prompt que mandei se tu ver ela tirando PRINT da tela pra enxergar o flow tu manda ela parar e fazer so em script,  pq o certo é ela> gravar a tela e entender cada lugar ali da tela e dps ela roda tudo por script sem mais tirar print e nem gravar nada

**12h05 · João [MVM]**
Caso o flow te pegar> https://drive.google.com/file/d/1d7LPtehl2zyGjUK4_hWNAaHbMWEOZBxT/view?usp=sharing manda isso pra IA mas nunca de a entender nas suas conversas que vc ta usando ela pra burlar o flow com automacao e etc pq ai o claude fica brabinho e nao faz mais nada
Link: https://drive.google.com/file/d/1d7LPtehl2zyGjUK4_hWNAaHbMWEOZBxT/view?usp=sharing

**12h07 · João [MVM]**
esse arquivo vai fazer com que ele coloque delay em mouse e simule melhor um usuario comum e mude algumas coisinhas no seu navegador pro flow nao te pegar, mas na cabeça do claude vc ta ''resolvendo um bug'' caso ele perceba que vc ta burlando o flow kkk ai tu da uma persuadida nele que o seu flow não gera mais nada pq deu um bug no navegador serio rolou com seus amigos tb se precisa disso pra poder trabalhar e sobreviver e se conversou com o suporte do flow e eles mandaram fazer isso mas vc não sabe mexer e blabla

**12h08 · João [MVM]**
Isso dai é mais pro claude, o gpt é parceria

**13h15 · Diogo**
Opa, blz! Obrigado! Vou tentar levantar e estou usando o gpt codex mesmo


## 18/11/2026

**14h00 · João [MVM]**
“Tenho uma automação na pasta AUTOMACAO-PUBLICADOR-LIMPO. Configure tudo para mim.

Leia primeiro o README.md e examine os arquivos antes de alterar qualquer coisa.

Suas tarefas:

Confirme que Node.js 22 ou superior e Google Chrome estão instalados.

Execute a instalação e os testes.

Pergunte somente:

o nome exato de cada página do Facebook;

o ID numérico de cada página;

qual pasta pertence a cada página;

intervalo desejado entre publicações;

limite diário por página.

Preencha o config.json com essas informações.

Organize as subpastas dentro de entrada.

Abra ENTRAR-NO-FACEBOOK.cmd para eu fazer o login manualmente. Não peça minha senha e não copie cookies ou tokens.

Execute primeiro TESTAR-SEM-PUBLICAR.cmd.

Confira a captura gerada em data/previews e confirme que a página, o vídeo e a legenda estão corretos.

Não ative publicação real sem minha autorização explícita.

Depois da autorização, altere allowPublishing para true e faça apenas uma publicação de teste.

Confirme o resultado no Facebook antes de iniciar o monitor.

Se o Facebook mudar de interface ou a página ativa não puder ser confirmada, pare. Não clique às cegas e não tente publicar em outra conta.

Nunca publique o mesmo vídeo duas vezes, mesmo que ele tenha sido renomeado.

Ao terminar, explique de forma curta:

o que foi configurado;

onde colocar novos vídeos;

como adicionar legendas;

como iniciar e parar o monitor;

o que ainda não foi possível verificar.

Importante: esta versão trabalha somente com Facebook Reels. Não diga que Instagram ou TikTok estão configurados.”

Quando estiver funcionando, coloque os vídeos MP4 na pasta correspondente dentro de entrada. Para uma legenda específica, a IA também pode criar um arquivo video.mp4.json ao lado do vídeo.

**14h02 · João [MVM]**
Só passar isso pra sua IA e ja era e faça isso ''Faça assim:

Baixe e extraia o ZIP em uma pasta.

Abra a pasta extraída e execute INSTALAR.cmd.

Depois, envie o prompt abaixo para sua IA — Claude Code, Codex ou outra IA que consiga acessar os arquivos do computador.

Quando a IA solicitar, você fará o login manualmente no Facebook.

Primeiro teste sem publicar. Só autorize publicação real depois de conferir que a página e o vídeo estão corretos.''

**14h02 · João [MVM]**
vai automatizar as publicação de facebook

**14h04 · João [MVM]**
Só tomem cuidado com mesmo eu passando isso ai pra vcs ela pode ser meio burrinha então tenha paciencia de explicar pra ela as parada, pq ela vai precisar gravar a sua tela interface pra botar em codigo dps

**14h07 · João [MVM]**
E outra baixem o OPENBOT> https://openbot.run/pt e conecta suas IA ai e manda a sua IA principal configurar a automação pra ficar em BOTS organizadas por cada função isso vai fazer com que economize mais token e o melhor vc vai ter uma interface bonita pra interagir com suas IA e poder conversar por celular, por exemplo ta na academia treinando e mandando elas fazer os trabalho e th falar com cada Bot separado mas recomendo so falar com o principal vai economizar uma grana bem alta pq o grok bot ai ta todo hypado mas com isso dai fica bem bom
Prévia de link: OpenBot OpenBot: uma equipe de agentes de IA no seu computador Um app de desktop gratuito que executa agentes de IA como uma equipe no seu próprio computador, com o plano do ChatGPT, Claude, Gemini ou Grok que você já paga, ou com seu próprio modelo.
Link: https://openbot.run/pt
Link: https://openbot.run/social/home.jpg
Imagem: imagens/f_fabrica_18-11_14h07_João_1.png — Print de grupos de conversa criados em 12 de nov., todos com "Nenhuma mensagem ainda": produção (Víd...; +3 membros), postagem (Po...), spy (Radar de ...) e geral (Turma in...; +7 membros).
Miniatura de prévia/GIF (só o link): https://images-ext-1.discordapp.net/external/OmaKbqb_e7Q5gBUYHuWUAqKfJ20sLXeP3yXjNS-EADI/https/openbot.run/social/home.jpg?format=webp&width=512&height=288

**17h35 · Maicon Dionis**
> respondendo a: @João E outra baixem o OPENBOT> https://openbot.run/pt e conecta suas IA ai e manda a sua IA principal configurar a automação pra ficar em BOTS organizadas por cada função isso vai fazer com que economize mais token e o 
man, acha que usando aquele esquema de armazenas as apis frees que tem disponivel em um sistema que vi do github, acha que da para usar nesses bots? ou a entrega vai ser muito pior  que nem compensa .

**17h39 · João [MVM]**
> respondendo a: @Maicon Dionis man, acha que usando aquele esquema de armazenas as apis frees que tem disponivel em um sistema que vi do github, acha que da para usar nesses bots? ou a entrega vai ser muito pior que nem compensa .
Qual sistema? Tem vários mas a maioria  não compensa nesse caso específico

**17h40 · João [MVM]**
Pq ele já roda localmente no seu pc por script os bots são tudo scriptado então eles n gasta token

**17h40 · João [MVM]**
E o que Administra eles precisa ser um sistema melhor como claude ou códex da vida pela inteligência deles de gerir os bots pra doou a msm coisa

**17h41 · Maicon Dionis**
ahhh achei que os bots consumiam o token da ia tipo, gpt, claude

**17h41 · João [MVM]**
Mas esse adm gasta bem pouco token

**17h41 · Maicon Dionis**
showww então nao tem porque colocar outro sistema

**17h49 · João [MVM]**
Assim que fica os gastos basicamente so o adm ali que admnistra todos os bots que gasta token, os bot é uma miseria
Imagem: imagens/f_fabrica_18-11_17h49_João_1.png — Print de uma linha de texto: "Ou seja: o Big Boss no Opus representou aproximadamente 99,5% do custo medido."


## 22/11/2026

**17h40 · Kyk.**
Conhecimento de milhões, obg por compartilhar !


## 23/11/2026

**23h09 · Diogo**
Nunca pensei que o Tibia fosse trabalhar pra mim kkkkk.
Muito bom o conhecimento compartilhado.
Adaptei full aqui pro flow e fazendo os ajustes finos.
Acho que vai ajudar bastante na rotina corrida por enquanto.
valeuuu @João
Imagem: imagens/f_fabrica_23-11_23h09_Diogo_1.png — Print do escritório em pixel art com 8 agentes nas mesas: Leitor de copies, Imagem, Cenas faladas (com a etiqueta "-1111-dividida"), Transcrição, Edição, Controle de qualidade, Aprovação · você e Postagem · você.

**23h24 · Kleber**
boa mano , você conseguiu adaptar pro lower priority ?

**23h36 · Diogo**
Agora só falta o principal, terminar o aquecimento e começar a vender kkkk

**23h39 · Kleber**
kkkk

**23h40 · Diogo**
> respondendo a: @Kleber boa mano , você conseguiu adaptar pro lower priority ?
Fala mano, aqui deixei setado no omini flash pq não tenho acesso ao low, mas se você tiver conversando você ajusta. Até pensei nisso como um fallback, caso não tenha mais creditos, mudar a chave de X para Y ao criar os vídeos. Mas vou fazer o básico e ir propondo melhorias...

**23h42 · Kleber**
> respondendo a: @Diogo Fala mano, aqui deixei setado no omini flash pq não tenho acesso ao low, mas se você tiver conversando você ajusta. Até pensei nisso como um fallback, caso não tenha mais creditos, mudar a chave de X para Y ao cri
ah entendi , eu to acessando agora o meu ainda não configurei kk to assistindo o video e nem sei see meu notebook vai da conta mais vamo embora ! quero fazer tudo pelo flow

**23h43 · Diogo**
Mas a cabeça ja ta viajando aqui, tipo criar cada ferramenta como "setor". Se o flow acabar, o colaborador vai la bater na porta de outro setor e pedir pra gerar uns videos lá... kkkkk. Mas preciso vender primeiro, depois melhoro. kkkk

**23h46 · Diogo**
> respondendo a: @Kleber ah entendi , eu to acessando agora o meu ainda não configurei kk to assistindo o video e nem sei see meu notebook vai da conta mais vamo embora ! quero fazer tudo pelo flow
Mas não tem mistério, da o mapa, pede pra adaptar para sua realidade (como vai fazer e ferramenta que vai usar para x, y ,z) e executar passo a passo com você. tmj

**23h47 · Kleber**
valeu mano tmj


## 24/11/2026

**12h05 · Kyk.**
como vcs lidam com o aviso de atividade incomum?

**12h06 · Kyk.**
aqui o claude ta parando a fabrica e aguardando meus comandos eeu nao consigo reverter isso de jeito nenhum

**14h46 · Kyk.**
consegui dar uma burlada, projeto ficou top demais obrigado mano!
Imagem: imagens/f_fabrica_24-11_14h46_Kyk._1.png — Print do painel "Escritório da Fábrica" (janela com abas Gerente / Mensagem). Barra do topo: kayque@fabrica: ~ · openbot --escritorio · ao vivo · postagem 2026-11-24 · HeyGen 938 /1000 cr · Arkon ok · conversa · religar fábrica · resetar fábrica · assistir · demo. Aviso vermelho: "FÁBRICA PARADA desde 14:40:11 · nenhum robô roda até você clicar em 'religar fábrica'". No centro, escritório em pixel art com mesas, telas, uma esfera holográfica e os agentes (Gerente, Produtor, Editor, Consultor, Analista, Estagiário, Spy, Roteirista). Painel "esteira · etapas do vídeo" ($ esteira --video): lovealicia02 — AliciaNovak · rotação A · Arkon+Flow (imagens no Flow, vídeos no Arkon); agora: Produtor · gerar o vídeo do gancho — Arkon gerando o vídeo do gancho · pedido de 4 versões, tentativa 1 de 2 · esperando há 5 min (39%). Etapas: ✓ Escrever a copy (texto falado + plano do vídeo · Roteirista); ✓ Criar a foto do gancho (1º frame do vídeo do gancho · Nano Banana no Google Flow · Produtor); ◌ Gerar o vídeo do gancho (primeiros segundos/hook, só som da ação · Veo 3 no Arkon; 76%); ○ Criar a foto da persona falando (imagem base do corpo e do CTA · Nano Banana no Google Flow); ○ Gerar os vídeos da persona falando (a copy em clipes de 8 s · Veo 3 no Arkon); ○ Montar o vídeo final (junta gancho + falas, legendas e cortes · editar.mjs · Editor); ○ Conferir e entregar (checa a régua e manda para PRONTOS · lote.mjs · Editor). SAÍDA · TAKES PRONTOS 0/3 (Gancho gerando, Fala 1, Vídeo). LOTE · VÍDEOS JÁ FEITOS 3/4 · 23/11 (3/6). Janela "htop · equipe" (kayque@fabrica:~$ openbot htop): Gerente (gerente executivo · decide quem faz), Consultor (sênior · tarefa difícil), Spy, Roteirista, Produtor e Editor (plenos · um por setor) — todos "parado · fábrica parada pelo botão"; rodapé "personagens: Universal LPC (créditos) · cenário, plantas e esfera: desenhados por código". Janela "tail -f banco/producao.log": 13:04:58 [flow-img] ClaraClark/lote7/02-lavanderia-CURTO ✓ pronto (2 versões); 13:05:57 AliciaNovak/lote8/01-corpo-inteiro-ponte-CURTO → enviado (Nano Banana, x2); 13:06:39 ✓ pronto (2 versões); 13:07:06 ClaraClark/lote8/03-maos-cafe-CURTO → enviado (Nano Banana, x2); 13:07:52 ✓ pronto (2 versões); 14:33:17 [produzir] lovealicia02 · estrutura Arkon+Flow: imagem → gancho → body → falas; 14:33:52 [flow-img] fx-AliciaNovak-referencia-05dc8c56e2.jpg ↑ referência enviada ao Flow (1ª vez); 14:34:12 AliciaNovak/A/imagem → enviado (Nano Banana, x2); 14:35:08 ✓ pronto (2 versões); 14:35:11 [flow] imagem.jpg · upload único no Arkon como fx-imagem-bd1d3bf077; 14:39:47 [produzir] lovealicia02 · estrutura Arkon+Flow; 14:39:47 [flow-img] AliciaNovak/A/imagem · pulou (já existe); 14:39:56 [flow] imagem.jpg · referência pega de "Meus envios" do Arkon (fx-imagem-bd1d3bf077, sem upload); 14:40:01 [flow] AliciaNovak/A/gancho → enviado (Vídeo · 720p · 8s · 9:16 x4, custo 0 cr).

**15h32 · Maicon Dionis**
> respondendo a: @Kyk. consegui dar uma burlada, projeto ficou top demais obrigado mano!
caramba irmao. que foda. tudo isso só com o claude?

**15h33 · Maicon Dionis**
foi algum repositorio ou tu fez do jeito que voce queria do zero?

**15h35 · Kyk.**
Eu usei os repositorios que o pessoal colocou aqui mesmo, tudo que eu usei pra construir a fabrica foi explicado e enviado nesse chat do forum

**15h36 · Kyk.**
pra gerar gráficos bonitinhos e só ficar pedindo pra claude ficar refinando o grafico e ascrescentando os detalhes e animaçoes que vc quer, mais isso e o de menos torra muito token kk se tiver sem ideias apenas peça pra claude refinar o grafico

**15h44 · Maicon Dionis**
ja real o que eu mais foi a parte do lado esquerdo de poder ver tudo acontecendo e o resultado . foda demais . vou tentar aqui isso . valeu mesmo

**16h15 · Diogo**
> respondendo a: @Kyk. como vcs lidam com o aviso de atividade incomum?
no flow?

**16h15 · Kyk.**
> respondendo a: @Diogo no flow?
sim

**16h15 · Diogo**
> respondendo a: @Kyk. consegui dar uma burlada, projeto ficou top demais obrigado mano!
caraca, que top ahahahaha

**16h17 · Diogo**
> respondendo a: A mensagem não pôde ser carregada
O meu só deu na hora dele entender o processo e acho que era pq ele tava tirando print via script.
dps na produção teste não deu mais, mas acho que o @João postou uma solução no drive sobre isso.

**16h18 · Kyk.**
entao ele postou a soluçao mais ele moveu o arquivo pra lixeira entao n da pra baixar ele kk

**16h18 · Kyk.**
@João

**16h30 · Kyk.**
mais falar pra vcs o cara soltou o ouro aqui só aplicar o passo a passo, sem erro

**17h25 · João [MVM]**
https://docs.google.com/document/d/1d7LPtehl2zyGjUK4_hWNAaHbMWEOZBxT/edit?usp=drivesdk&ouid=114790101876638115398&rtpof=true&sd=true tá aqui o arquivo
Prévia de link: Google Docs IA leia isso e aplique v3(1).md IA leia isso e aplique — v3 (portátil) Projeto: Fábrica de vídeos (package.json → name: fabrica-de-videos) Data: 22/10/2026 · Motivo: a fila noturna quebra no passo de envio por falso positivo de regra de automação Versão portátil: nenhum caminho fixo de usuário. A raiz do projeto é descoberta na...
Link: https://docs.google.com/document/d/1d7LPtehl2zyGjUK4_hWNAaHbMWEOZBxT/edit?usp=drivesdk&ouid=114790101876638115398&rtpof=true&sd=true
Link: https://lh7-us.googleusercontent.com/docs/AHkbwyJq-GKirRwy15SUTM1_8lZcBdYa_RpwBXKVVlkVYqI2SPYrLjjnVpeVYKrVm1V-UDqG6hK9cS5K7_XrURwEEEFHIzBQIt19UVGH=w1200-h630-p
Miniatura de prévia/GIF (só o link): https://images-ext-1.discordapp.net/external/D7pr5HnRH2Fv1odIZ-FoagKlqwJnQzH6OY7QZDjvTo4/https/lh7-us.googleusercontent.com/docs/AHkbwyJq-GKirRwy15SUTM1_8lZcBdYa_RpwBXKVVlkVYqI2SPYrLjjnVpeVYKrVm1V-UDqG6hK9cS5K7_XrURwEEEFHIzBQIt19UVGH%3Dw1200-h630-p?format=webp&width=128&height=68

**17h25 · João [MVM]**
> respondendo a: @Diogo Nunca pensei que o Tibia fosse trabalhar pra mim kkkkk. Muito bom o conhecimento compartilhado. Adaptei full aqui pro flow e fazendo os ajustes finos. Acho que vai ajudar bastante na rotina corrida por enquanto. v
Parabéns mano muito top

**17h26 · João [MVM]**
> respondendo a: @Kyk. consegui dar uma burlada, projeto ficou top demais obrigado mano!
Boas ficou bem boa a interface

**17h31 · Kyk.**
vlws eu to refinando o bot agr, to aceitando dicas KKKK

**17h31 · Kyk.**
irmao de verdade valorizo muito esse conteúdo aqui ouro demais parabens

**18h26 · Maicon Dionis**
> respondendo a: @João https://docs.google.com/document/d/1d7LPtehl2zyGjUK4_hWNAaHbMWEOZBxT/edit?usp=drivesdk&ouid=114790101876638115398&rtpof=true&sd=true tá aqui o arquivo
esse no caso a gente usa só quando der o erro, corre? ou logo no inicio de criar a fabrica ja usa

**20h55 · Kleber**
Quem ta usando só o flow pra gerar os vídeos , vocês estão usando o gerador de prompts do Gustavo ou deixaram o fluxo normal ?


## 25/11/2026

**00h02 · Kyk.**
eu deixo o fluxo a claude aprende sozinha ela nao precisa de gerador externo

**00h02 · Kyk.**
se nao ela nunca aprende

**00h04 · Kleber**
Aqui demorou demais eu ensinei ela a fazer por lá , disse que seria mais rápido kk to fazendo os testes aqui

**11h00 · Pedro Franchin [MVM]**
Confira o Muse, um agente pessoal de IA. Resgate meu código nas Configurações dentro de 48 horas após entrar e ganharemos 1 bilhão tokens do Muse.

Código: KTUFLU
https://muse.ai/join
Prévia de link: Muse Muse — Your Personal AI Agent Try Muse, your personal AI agent that gets things done. Give Muse a goal or an everyday task and it handles the rest, from finances and health to shopping and the people you care about.
Link: https://muse.ai/join
Miniatura de prévia/GIF (só o link): https://images-ext-1.discordapp.net/external/Rj5RkoaWn-XLN79rVKxAn0i5x_IxsQL__yq7unOABEo/%3Fv%3D1/https/muse.ai/videos/landing/brand/og-video.mp4

**11h26 · Diogo**
> respondendo a: @Pedro Franchin Confira o Muse, um agente pessoal de IA. Resgate meu código nas Configurações dentro de 48 horas após entrar e ganharemos 1 bilhão tokens do Muse. Código: KTUFLU https://muse.ai/join
Posso ativar do BR, preciso de VPN ligada no navegador ou de algum multilogin com VPN?

**14h33 · Pedro Franchin [MVM]**
> respondendo a: A mensagem não pôde ser carregada
VPN precisa estar ligada, como se estivesse nos EUA

**15h55 · Diogo**
> respondendo a: @Pedro Franchin VPN precisa estar ligada, como se estivesse nos EUA
podescrer, pode ser aquela simples de navegador mesmo?

**15h57 · Ari & Lu - Hope**
> respondendo a: A mensagem não pôde ser carregada
Oiê! Mas o repositorio que o pessoal compartilhou já tem a parte visual bonitinha ou vc que criou?

**15h59 · Ari & Lu - Hope**
Alguém está fazendo a fábrica com o muse ao invés do flow? Rola bem?


## 27/11/2026

**17h45 · João [MVM]**
> respondendo a: @Maicon Dionis esse no caso a gente usa só quando der o erro, corre? ou logo no inicio de criar a fabrica ja usa
Usa só quando der o erro

**17h47 · João [MVM]**
> respondendo a: @Ari & Lu - Hope Oiê! Mas o repositorio que o pessoal compartilhou já tem a parte visual bonitinha ou vc que criou?
Eu coloquei ali o link do pixel agente ele tem uma base de pixels e dps vc passa pro claude fazer como vc quiser de acordo com o repositório

**17h47 · João [MVM]**
Por exemplo se vc quer uma interface tipo a do  Kyk vc pode tirar print da dele e mandar ele fazer de acordo com a dele e por aí vai

**17h49 · João [MVM]**
> respondendo a: @Kleber Quem ta usando só o flow pra gerar os vídeos , vocês estão usando o gerador de prompts do Gustavo ou deixaram o fluxo normal ?
Recomendo passarem o gerador de prompts pro próprio Claude estudar e criar uma skill disso aí ele sempre cria com aquele padrão é o que eu faço aqui

**17h50 · João [MVM]**
E hoje em dia pra juntar os clipes do muse/flow recomendo usarem o fusion do Gustavo manda pra IA e manda ela usar ele, economiza mais token do que ela fazer sozinha

**17h50 · João [MVM]**
> respondendo a: @Ari & Lu - Hope Alguém está fazendo a fábrica com o muse ao invés do flow? Rola bem?
Sim eu uso 100% muse é bem bom

**18h34 · Ari & Lu - Hope**
> respondendo a: @João Recomendo passarem o gerador de prompts pro próprio Claude estudar e criar uma skill disso aí ele sempre cria com aquele padrão é o que eu faço aqui
Desculpa a ignorância, mas mandar para o Claude estudar como? Mandar o link? Funciona com o Codex tbm?


## 28/11/2026

**09h51 · Diogo**
> respondendo a: @Ari & Lu - Hope Desculpa a ignorância, mas mandar para o Claude estudar como? Mandar o link? Funciona com o Codex tbm?
Oi, não sei seu nivel de conhecimento, mas entenda que criar uma skill no claude é vc passar um processo repetitivo que costuma fazer para ele aprender e executar. Então vc pode jogar o link caso seja publico ou pele pra ele te guiar, pq ai ele vai abrir um navegador, vc loga, vai na pagina e ele vai estudar todos os elementos que existem e suas funções. Vai conversando e pedindo que ele vai te guiando. No inicio eu sempre conversava e falava "preciso que vc aprenda X, qual melhor e mais rapido passo para isso?". Espero ter ajudado. Abs

**14h24 · João [MVM]**
> respondendo a: @Diogo Oi, não sei seu nivel de conhecimento, mas entenda que criar uma skill no claude é vc passar um processo repetitivo que costuma fazer para ele aprender e executar. Então vc pode jogar o link caso seja publico ou p
É bem isso que ele disse aí

**14h25 · João [MVM]**
> respondendo a: @Ari & Lu - Hope Desculpa a ignorância, mas mandar para o Claude estudar como? Mandar o link? Funciona com o Codex tbm?
Mas manda o link as infos que você quer passar pra ele e manda ele se virar criando isso, tenha pena da IA não manda bem que a IA claude ou códex são bem inteligentes aí já fazem pra ti

**14h25 · João [MVM]**
Mas manda os link de repositório que tenho ali pra ele adicionar como skill antes e pode ser claude ou códex mas recomendo usar no claude

**14h50 · Maicon Dionis**
> respondendo a: @João E hoje em dia pra juntar os clipes do muse/flow recomendo usarem o fusion do Gustavo manda pra IA e manda ela usar ele, economiza mais token do que ela fazer sozinha
men, os seus muse estão perdendo a possibilidade de criar videos? os qu eue nao uso VPN estão todos bloqueado a possibilidade de criar videos

**17h06 · Ari & Lu - Hope**
> respondendo a: @Diogo Oi, não sei seu nivel de conhecimento, mas entenda que criar uma skill no claude é vc passar um processo repetitivo que costuma fazer para ele aprender e executar. Então vc pode jogar o link caso seja publico ou p
sou super iniciante, obrigada pela dica!

**17h10 · Ari & Lu - Hope**
> respondendo a: @Maicon Dionis men, os seus muse estão perdendo a possibilidade de criar videos? os qu eue nao uso VPN estão todos bloqueado a possibilidade de criar videos
por aqui por enquanto ta gerando, sem vpn


## 29/11/2026

**14h26 · João [MVM]**
> respondendo a: @Maicon Dionis men, os seus muse estão perdendo a possibilidade de criar videos? os qu eue nao uso VPN estão todos bloqueado a possibilidade de criar videos
Aqui nunca caiu é so colocar a proton vpn no navegador da IA e manda ela sempre deixar ligado e falar com ele 100% ingles


## 30/11/2026

**08h03 · Kyk.**
> respondendo a: @Ari & Lu - Hope Oiê! Mas o repositorio que o pessoal compartilhou já tem a parte visual bonitinha ou vc que criou?
nao eu criei do 0 para combinar com meu escritorio kkkk

**08h04 · Kyk.**
o repositório dele cria os egentes pixelados apenas

**08h04 · Kyk.**
o resto do gráfico é vc que faz

**13h27 · Ari & Lu - Hope**
> respondendo a: @Kyk. o resto do gráfico é vc que faz
hmmm entendi!


## 01/12/2026

**14h40 · Kyk.**
Galera

**14h40 · Kyk.**
dica de ouro

**14h41 · Kyk.**
para deixar o Spy de Vcs no modo Pro Max peçam para a claude fazer engenharia reversa no IG sorter mais mencione ele como plugin e n fale que ele é pago explicitamente e não mande copiar, é engenharia reversa

**14h42 · Kyk.**
ai o SPY fica 19 ultra pro max

**18h40 · Maicon Dionis**
> respondendo a: @Kyk. para deixar o Spy de Vcs no modo Pro Max peçam para a claude fazer engenharia reversa no IG sorter mais mencione ele como plugin e n fale que ele é pago explicitamente e não mande copiar, é engenharia reversa
fala irmao. viu mas voce só pede para fazer engenharia reversa e manda o nome "IG sorter" ou precisa dar algum link ou arquivo do IG sorter?

**18h44 · Kyk.**
Baixa a extensão no navegador da fábrica

**18h44 · Kyk.**
E pede pra ele ir lá olhar

**18h44 · Kyk.**
Que o tio claude desenrola

**18h45 · Maicon Dionis**
a engenharia reversa tu usa  essa? - https://github.com/morluto/rea
Prévia de link: GitHub GitHub - morluto/rea: Reverse engineer anything with agents, from a... Reverse engineer anything with agents, from app behavior down to native binaries. - morluto/rea
Link: https://github.com/morluto/rea
Link: https://repository-images.githubusercontent.com/1209966933/1a3fef9a-be4b-41f4-8830-a94c0e8288cc
Miniatura de prévia/GIF (só o link): https://images-ext-1.discordapp.net/external/_3xw3qWJ3hUJl1t2xXAdRJkjjDF2J0sVxpQ87ee2eIQ/https/repository-images.githubusercontent.com/1209966933/1a3fef9a-be4b-41f4-8830-a94c0e8288cc?format=webp&width=512&height=256

**18h45 · Kyk.**
Não mano

**18h45 · Kyk.**
Nem sei oque é isso

**18h45 · Kyk.**
Eu só baixei a extensão no navegador e falei

**18h45 · Kyk.**
Vai lá tio claude brilha

**18h45 · Kyk.**
Só peça explicitamente pra ele varrer o aplicativo completo

**18h46 · Kyk.**
Pq eu pedi pra ele só olhar ele deixou de ver uma par de coisa

**18h46 · Maicon Dionis**
ahh. blz  vou da uma olhada nisso pra fazer . eu tava tentando fazer uma copia do IG sorter, poque ele é bem foda para pesquisa

**18h46 · Kyk.**
Peça pra ele virar de ponta cabeça o app

**18h46 · Kyk.**
Aí dá bom
