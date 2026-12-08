# Aula ao vivo "(07/12) MUSE IA - Do zero ao avançado c/ @gstalves" (07/12/2026, segunda, à noite), com o Gustavo Alves

Loom: https://www.loom.com/share/654c430042db4d1bb20f2ebe197fe202 (2:13:32 publicados; a página fala em 2:41 porque a gravação crua tem ~27,5 min a mais no começo, cortados; postado pela conta do Diogo Kobata; mandado pelo aluno em 08/12 ~15h45, por um link do meta.ai). Baixado pelo `yt-dlp` (o áudio e o vídeo 720p; o trecho do PDF também em 1080p) e transcrito aqui com o faster-whisper "small", pt, com VAD, em 08/12/2026 de ~15h50 a ~16h45, sem edição. Os nomes saem trocados: "Muzi"/"Muzil"/"musi"/"museum"/"músico"/"mousse"/"Muz" = Muse; "Cloud"/"cloud"/"Cloud Code" = Claude/Claude Code; "anti gravity" = Antigravity (Google); "assembly ai"/"assembly.ai" = AssemblyAI; "nano banana"/"Nano Banana Pro" = o gerador de imagens do Google Flow; "Appian"/"Apion"/"Apple"/"App"/"apião" = Appyon; "NVM"/"MVM" = MVM; "aurale" = Auraly; "rise"/"risele"/"Ryzele" = Risely; "redline" = headline; "scoped" = Scoped (a ferramenta de mineração); "Blopim, a Páblo Casarotti" = o Pablo Casarotti, da MVM; "GES Grinder"/"GS Grinding"/"GS Grinder Starter" = o nome antigo da ferramenta, que na aula virou "GS Focus Hub"; "jazz-bunchin"/"Bunchin" = outra ferramenta dele (um emulador, só para o MVP; o nome não dá para ler); "Gilaarque" = GeeLark; "Multiloguinho" = Multilogin; "Iorra" = Iorhan; "Madu"/"Maduro" = a esposa dele; "Rose Connor", "Eva", "Tara Sazim" = avatares de teste; "cal"/"calma"/"calf" = call; "rook" = hook; "Fable", "Opus", "Sonet", "High-Q" = os modelos do Claude. O PDF mostrado na tela (~0:45:20) está lido em `MATERIAIS-AULA-MUSE-07-12/PDF-WORKFLOW-MUSE-LIDO-DOS-QUADROS.md`, e as telas da ferramenta em `MATERIAIS-AULA-MUSE-07-12/telas-ferramenta/`. Leitura e o que serve: `MATERIAIS-AULA-MUSE-07-12/LEIA.md`.

[0:00:00] Tá boa, tá boa. Bora começar rapaziada, vamos?
[0:00:06] Sim ou não? Beleza, então larigou.
[0:00:14] Lembrando, podem acontecer erros e imprevistos aqui, porque eu literalmente terminei a ferramenta há uma hora,
[0:00:22] que a intenção não era liberá-la agora, mas Deus tocou meu coração.
[0:00:27] Então rapaziada, deixa eu botar minha telinha.
[0:00:30] A primeira coisa que vamos fazer, olha aqui, o spoiler, o roteiro do Google, tá?
[0:00:37] Roteiro, roteiro, nós estamos organizadíssimos.
[0:00:47] Deixa eu botar aqui vocês para cima, beleza.
[0:00:51] E aí rapaziada, a primeira coisa que teremos que fazer é entrar em muse.ei.join, beleza?
[0:00:58] Entrou aqui, o que a gente vai fazer? Criar uma conta, porque vocês precisarão de contas de muse para usar nessa ferramenta.
[0:01:09] Vocês vão pegar aqui, eu estou numa banana unima, porque eu já tenho a conta criada aqui,
[0:01:14] então vocês vão pegar primeiramente um e-mail, deixa eu pegar aqui um e-mail que não tenha conta,
[0:01:20] acho que esse aqui não tem, vocês vão utilizar aí um e-mail de vocês, vou pegar esse aqui.
[0:01:29] E vão cadastrar a conta, vai pedir código aqui, código chegou, colocou o códigozinho,
[0:01:38] dá uma continuada aqui, essa conta aqui deu isso, porque ela tinha Instagram vinculado, tá ligado?
[0:01:50] Precisa demais de uma conta do muse, o ideal é você ter umas 5 contas do muse pelo menos,
[0:01:56] para que isso aqui funcione de uma forma escalável, e provavelmente depois você vai ter que criar mais contas do muse, fechou?
[0:02:02] Não, não precisa de um bilhão de tokens, não, beleza, entramos no muse, porém ainda não temos tokens,
[0:02:10] como que eu vou conseguir tokens? Vou tirar esse bagulho daqui, vou clicar aqui nesse menuzinho sandwich,
[0:02:15] vou clicar em configurações, e aqui vai ter resgatar código de convite, onde eu encontro um código de convite?
[0:02:24] mvmlegacy discord, e vamos aqui chat e a, olha que beleza, muitos códigos do muse que a galera está mandando.
[0:02:34] Quando você usa o código de uma pessoa rapaziada, a pessoa ganha um bilhão de tokens e você também,
[0:02:39] então vocês podem mandar lá os códigos de vocês, beleza? Ativamos aqui o código do Lucas, obrigado Lucas.
[0:02:48] E aí, beleza, ativei aqui o meu código, veja, tokens adicionais, um bilhão de tokens.
[0:02:55] E depois eu venho aqui em convidar, raspe para revelar, vou copiar aqui o meu link de indicação,
[0:03:01] e vou mandar lá também no chat e a para ajudar a galera, e quando eu ajudo a galera, a galera me ajuda,
[0:03:08] porque você pode receber até 31 bilhões de tokens, tá ligado?
[0:03:14] Então cara, cada conta que você faz, você vai ter 30 convites, 30 pessoas vão poder usar,
[0:03:20] e você pode acumular aqui até 31 bilhão de tokens, como, deixa eu ver se tem aqui, se essa conta aqui tá,
[0:03:28] aqui ó, 31 bilhão de tokens. Não, não precisa criar abanônima não, eu criei agora em abanônima,
[0:03:43] só porque eu não tava com, sabe que eu já tinha contálogada aqui no navegador.
[0:03:48] E galera, como que eu gosto de trabalhar com isso? Eu gosto de trabalhar em no máximo 5 contas por IP,
[0:03:55] e se você quiser usar mais, aí eu já recomendo usar um anti-detect, beleza? Fechou.
[0:04:03] Criamos aqui a nossa conta, eu vou usar, deixa eu ver quantos contas eu tenho,
[0:04:08] acho que eu tenho umas, vou botar umas 4 contas aqui, para mostrar para vocês hoje como funciona.
[0:04:13] E por que que é bom ter mais contas de MUSE? Porque quando ele bateu o limite semanal, olha aqui,
[0:04:18] ele tem um limite semanal, uma hora vai bater o 100%, entende? Então quando bateu o limite semanal,
[0:04:25] você vai ter que usar outra conta de MUSE. E a ferramenta que eu criei para vocês,
[0:04:29] você vai conectar várias contas lá dentro, e quando conectar várias contas lá dentro,
[0:04:34] ela vai fazer rotizio, acabou o limite semanal de uma conta, ela já vai puxar automaticamente da outra,
[0:04:41] entenderam? Inclusive, um cara muito, muito foda, que foi ele quem teve a ideia inicial da ferramenta,
[0:04:52] eu só fui aprimorando depois, foi o Blopim, a Páblo Casarotti, que da MVM mesmo, moleque foda mano.
[0:04:58] Ele teve a ideia inicial da ferramenta, todo back end inicial ele que fez, eu fui aprimorando depois.
[0:05:03] Moleque insano mano. Beleza, criamos aqui nossas contas do MUSE, agora o que eu vou fazer?
[0:05:12] Além de contas do MUSE rapaziada, eu vou precisar também de contas do Flow, porém as contas do Flow
[0:05:20] podem ser contas grátis, porque o nosso Flow, ele vai ser responsável apenas pela criação de imagens,
[0:05:26] beleza? E como todo mundo sabe, você consegue criar imagens de graça sem custo nenhum,
[0:05:31] aqui dentro do Flow, com o nosso querido nano banana, não é mesmo, deixa eu fechar aqui,
[0:05:39] não quero mais da gente, zero créditos então você consegue criar ilimitado, por que não criar do MUSE?
[0:05:45] Por que não? Beleza, agora vocês terão a ferramenta, deixa eu catar aqui, eu vou enviar pra vocês
[0:05:53] um instalador da ferramenta, deixa eu pegar aqui, direitinho, vou enviar pra vocês um instalador,
[0:06:03] vocês vão instalar aí, mano, simples como qualquer outro programa, vai esperar,
[0:06:19] e pra Mac, depois eu faço o ponto app pra Mac, eu tinha esquecido desse detalhe, mas fiquem tranquilos,
[0:06:25] deixa eu botar aqui, até eu se queira também, vou botar aqui, a anotar, relaxa, Mac vai ter também,
[0:06:33] tinha esquecido, e pra Linux, quem usa Linux tem que pular da varanda, caraca mano,
[0:06:49] vocês assistem no Mudo né, eu acabei de falar que vai ter pra Mac sim mano,
[0:06:52] caraca, pare de ser bizarro mano, beleza, vou falar aqui e vou abrir,
[0:07:01] ele já cria um atalho na área de trabalho, cadê ele? Aqui está ele, é uma versão Starter,
[0:07:08] uma versão inicial, beleza? O que a gente vai ter que fazer agora? Rapaziada, pra que ele funcione
[0:07:15] perfeitamente, o ideal é que você tenha uma conta de cloud assinada, você vai gastar
[0:07:20] ali 100 reais, acho que é 100 reais do plano do cloud inicial, então mano, vale muito a pena,
[0:07:25] tá ligado? Porque aí o cloud vai ser responsável do cloud, o cloud vai ser responsável por
[0:07:30] arquitetar ali, todas os promptes e animações e coisarada, tá ligado? Prompete de voz inclusive,
[0:07:36] beleza, vou conectar aqui o meu cloud, abro a navegador, não meu filho? E aí meu filho?
[0:07:51] Como eu falei, erros poderiam acontecer, aí ó, já temos o primeiro erro e sim,
[0:08:11] você pode usar anti gravity e pode usar cloud também, eu vou consertar agora ao vivo mano,
[0:08:17] relaxa, não, não coloquei pra vocês usarem duas contas de cloud não, beleza, enquanto conserto
[0:08:24] o cloud aqui, o que você vai fazer? Ou você conecta cloud ou você conecta o anti gravity
[0:08:30] caso você tenha uma conta ultra, vale a pena tá ligado? Porque o anti gravity também
[0:08:34] é muito bom, deixa eu ver, não, vai abrir, mas eu já estou arrumando, beleza, enquanto
[0:08:41] isso rapaziada, vocês vão fazer o que? Vamos colar as chaves de assembly ai, por que vocês
[0:08:46] vão pegar chave de assembly ai? Porque ele vai ser responsável por fazer tipo a transcrição
[0:08:51] do teu vídeo pra legendar, tá ligado? Sim, você pode usar no cloud e no anti gravity,
[0:08:57] beleza, vamos lá no assembly ai, assembly ai, o carai, assembly ponto ai né, deixa eu botar
[0:09:06] aqui, você pode criar infinitas contas com o google mesmo, deixa eu botar o email aqui,
[0:09:17] nem precisa ir por aqui, vamos pelo navegador normal mesmo, porque eu já tenho conta alogada,
[0:09:27] vai entrar aqui assembly ponto ai, assembly ai ponto com agora né, que mudou, e o que
[0:09:32] que você vai fazer? Você vai procurar aqui, por api, manage api case, você vai aqui,
[0:09:41] create new api, vai botar um nome, criar uma chave api, beleza, ela já tá aqui, você
[0:09:49] vai copiar ela, copiei a chave api, eu vou clicar aqui em ajustes, ajustes, transcrição,
[0:09:55] e aqui vai ter o assembly ai, minha chave, colei uma chave aqui, salvei, beleza, já
[0:10:03] testou aqui, a chave api do assembly, tá funcionando 100%, e aí, se você quiser
[0:10:09] botar várias contas de assembly ai, pra você não se preocupar nunca com questão de acabar
[0:10:14] os créditos api de uma conta, cada conta te dá 50 dólares, cara, com duas contas você
[0:10:18] faz vídeo o ano inteiro, tá ligado? Mas se você quiser colocar mais, você vai criar
[0:10:22] um monte de contas no assembly ai, e bota todas as api, as apis aqui, fechou? Você
[0:10:28] pode criar com email, ela te dá 50 dólares de graça sempre, coloquei aqui, deixa
[0:10:35] eu ver como é que tá o negócio do cloud, eu vou ter que instalar de novo, rapaziada, vou
[0:10:41] ter que reinstalar, porque pra consertar o bagulho do cloud, o caralho, beleza, ai, tá
[0:10:57] buildando, velho, tá buildando a ferramenta, não oxiga agora não, beleza, configurou
[0:11:07] o assembly ai, enquanto isso, enquanto ele conserta aí pra gente, configurei o assembly
[0:11:15] ai, agora eu vou logar contas flow, que é literalmente gmail, cliquei aqui né, tá,
[0:11:21] começar aqui ele vai te orientando tudo que você tem que fazer, cliquei aqui, ajuste
[0:11:25] conta flow, adicionar conta, aqui ó tem contas do flow e contas do muzi, adicionar
[0:11:31] conta, aqui ele fica recolhido, tá ligado? Você pode abrir, abrir fazer login, é pra
[0:11:42] ele abrir um google chrome aqui, beleza, abrir o google chrome, agora eu só vou
[0:11:47] logar um gmail aqui, cara um gmail qualquer porque ele não precisa ter créditos, ele
[0:11:55] abre em navegadores separados, tá ligado? Porque ele consegue usar mais de uma vez, mais
[0:11:59] de uma mesmo tempo, loguei aqui uma conta do flow, avanço, continua, vou ver o novo
[0:12:17] projeto, só pra conferir que a conta vai funcionar o flow, sempre bom conferir, caso
[0:12:21] você nunca tenha usado, se for um gmail novo, beleza, vai funcionar, olha aqui, ela
[0:12:26] fala que tá logada, que tá livre, tranquilo, tá no teu IP normal porque não tem um
[0:12:32] detect aqui no momento, e agora, se eu quiser eu posso colocar mais contas, vou
[0:12:36] colocar aqui ó, na real vou logar uma principal aqui também, e aí depois eu coloco
[0:12:40] outra, o ideal que você tem aí pelo menos umas 5 contas de flow logada, porque
[0:12:50] aí ele faz o rodiz, né, o flow é muito conhecido por dar atividade em comum e
[0:12:55] parar de produzir, então por isso a gente coloca 5, 10, eu tenho 30 poucas contas
[0:13:00] do flow logado no meu, e aí você burla essa atividade em comum, porque pô, uma
[0:13:05] conta de uma atividade em comum, você já vai pra próxima, entendeu? Beleza,
[0:13:09] loguei a principal aqui e vou adicionar mais uma, abrir, fazer o login, você
[0:13:14] consegue adicionar quantas contas você quiser, mas o login tem que ser manual
[0:13:17] por enquanto, beleza, por enquanto não, sempre vai ser manual o login, deixa eu pegar
[0:13:22] outra, acho que essa, espereça que vai pedir código, mas esse aqui vai pedir
[0:13:35] código, deixa eu logar outra, achei, vou abrir e fazer login de novo, beleza,
[0:13:56] loguei aqui, tenho 3 contas de flow, por que eu loguei as contas de flow?
[0:14:00] Porque elas serão usadas para fazer imagens no nano banana pro, fechou?
[0:14:04] Ok, etapa das contas de flow configurada, e agora eu vou aqui em contas do
[0:14:09] Muzi, clico aqui pra abrir, adicionar conta, abrir e fazer o login, e agora eu vou
[0:14:17] entrar aqui na minha continha do Muzi, aqui vou botar, cara, ideal 5 contas,
[0:14:26] mas se você tiver mais contas, pode colocar também, eu botei as 72 contas
[0:14:31] no pelo e não perdi nenhuma quando eu tava com 72, só depois que eu fui
[0:14:35] pra gente detect, então pode colocar várias contas, fechou? Mas o ideal
[0:14:41] ali pra ter segurança mesmo é até 5 e depois teria que trabalhar com a gente
[0:14:45] detect, mas cara, 5 contas você vai conseguir fazer muita coisa, beleza,
[0:14:48] loguei uma conta do Muzi, já posso fechar o navegador aqui, aqui ele
[0:14:52] tá, Muzi aberto, vai atualizar que logou, acham que atualiza que logou,
[0:14:57] mas não meu querido, vou abrir de novo aqui, aí logou, canalha,
[0:15:10] esperar um pouquinho, eu vou abrir o próximo aqui e já vou fazer login
[0:15:15] mais uma conta do Muzi, beleza, venho aqui, pego o código, sempre você vai
[0:15:30] ter que pegar o código, jetei certinho, sim, porque que não chega?
[0:15:51] Chegou, beleza, Codiguin, inclusive você pode começar a criar
[0:15:59] contas aqui dentro também, tá ligado? Opa, essa aqui pediu pra confirmar
[0:16:06] minha idade, cara, como que eu confirmo minha idade aqui? Bota pra usar um cartão
[0:16:10] de crédito, todo mundo aqui sabe usar no bank, né? Se você não sabe usar no bank
[0:16:14] não é meu papel te ensinar, você vai no YouTube e pesquisa como criar
[0:16:18] um cartão de 24 horas no no bank, beleza? E aí você vai fazer isso,
[0:16:23] vai criar um cartão de 24 horas aqui no no bank, deixa eu criar um,
[0:16:36] e vai preencher os dados aí só pra verificar idade, eu vou tirar pra ninguém
[0:16:40] tirar uma moto no meu cartão, tirar da tela aqui, senão alguma pessoa aí
[0:16:50] teria 24 horas para criar um cartão, mas por que vocês estão usando a thinner?
[0:17:02] Beleza, verificamos aqui e aí depois que você botar o cartãozinho ali,
[0:17:15] ele já vai passar, vamos ver se isso conta que tá com 31B.
[0:17:23] Não, isso conta que eu criei de novo, criei nova, caraca, beleza,
[0:17:26] Acabei de criar uma conta nova aqui, achei que essa conta já estava criada, vou pegar o código aqui do nosso querido Bitcoin
[0:17:32] Eita, nossa, essa conta já é velha, eu que não resgatei código nela
[0:17:37] Alguém bota, alguém bota o código aí rapaziada, que está criando conta aí ó
[0:17:41] Vai eu ganhar um, vou ganhar um bit of tokens aqui nessa conta, bota aí o meu
[0:17:46] Beleza, temos aqui dois muses logados
[0:17:59] Eu queria botar um que tem 31 bilhões, mas bueno, acho que dois muses já dá conta
[0:18:04] Beleza, ó, ferramenta já está bugada, lembra que eu falei que ia acontecer? Erros
[0:18:14] Ele não está colocando como logado, tá ligado? Mas vou arrumar também
[0:18:19] Beleza, fiz essas etapas aí, agora eu vou reinstalar
[0:18:31] Deixa eu só pegar aqui o diretório, vou reinstalar para corrigir aquele problema do cloud
[0:18:38] Vocês lá, praticamente, vão instalar só uma vez, porque de vocês já vai arrumar a desenha
[0:18:43] Beleza, cadernos um quanto isso, deixa eu ver vocês
[0:19:42] Vamos ver se agora o cloud vai logar, entrar no cloud, vai abrir, vai abrir, vai abrir
[0:19:50] Ah, aqui eu falei que nós arrumamos tudo, filho
[0:19:53] Vai aqui, vai logar que eu estou aconhecendo o cloud, qual que eu usei?
[0:19:57] Autorize aí, tá pedindo isso, deixa eu ver, vou ter que colocar isso aqui
[0:20:15] Isso aqui eu nunca fiz, a maioria é diferente
[0:20:20] Beleza, o cloud conectado já era, deu certo, não preciso colar, nem o código não
[0:20:25] Vocês vão me fuder, vocês vai copiar esse código aqui e vai usar todo o meu cloud, hein?
[0:20:30] Seus canares, deixa eu já tirar isso aqui
[0:20:33] Quem fizer isso é gay, já tirei já, beleza
[0:20:48] Ok, cloud conectado, caso você não queira assinar cloud e você tenha uma conta ultra do flow
[0:20:56] Pode ser as contas que vocês como em 5 pessoas e dividem
[0:21:00] Mano, vai funcionar muito bem, tá ligado?
[0:21:02] Você vai baixar o anti gravity, o que é o anti gravity?
[0:21:06] É como se fosse o cloud code do Google, você vai instalar o anti gravity e vai colocar para entrar no anti gravity
[0:21:11] E aí você vai logar com a sua continha do Google, beleza?
[0:21:15] Aqui eu tenho que deixar mais newbie friendly mano, senão vocês não vão saber logar isso aqui
[0:21:21] Deixa eu deixar mais newbie friendly para abrir o navegador, beleza?
[0:21:25] Chamando aí de burro não, deixa eu só ajeitar aqui
[0:21:34] Vamos arrumando em tempo real, beleza?
[0:21:48] Com isso galera, a gente já tem conta do cloud logada, já temos apis do assembly i
[0:21:54] E já temos contas do Google logada e também as continhas do museum
[0:21:58] Que eu vou arrumar, que ele não tá botando como logada, beleza?
[0:22:02] Mas vai arrumar, ele vai detectar direitinho
[0:22:04] Agora o que a gente vai fazer?
[0:22:06] A gente irá pegar um blueprint de um avatar
[0:22:09] A gente vai aqui para avatars, novo avatar e vai colocar aqui
[0:22:15] Enviar blueprint, deixa eu ver se eu tenho um blueprint aqui fácil
[0:22:18] Tá, porra, moleque, quanto Google Chrome
[0:22:22] Vamos enviar aqui um blueprint do personagem, vamos dar aqui da nossa querida Rose Connor
[0:22:29] Observações, ela fala, oops, ela fala inglês americano
[0:22:38] Tem uma voz de cerca de 50 anos, roca do cigarro
[0:22:44] Rose Connor, Nicho Taro, público, 35 mais
[0:22:51] Leiro blueprint com a A, vai até aqui, ele vai usar o Claudinho
[0:22:56] E ele vai já criar uma descrição aqui, olha aqui
[0:23:10] Ele mesmo cria a descrição, cria o plâmpit da voz aqui, o bloco de voz que vai ser usado sempre
[0:23:14] A gente coloca salvar, beleza?
[0:23:17] Temos aqui o nosso avatar acetado
[0:23:20] Agora rapaziada, o que iremos fazer?
[0:23:24] A gente vai para meu roteiro, deixa eu ver se tá tudo certinho
[0:23:31] Se vai tá logada a conta, provavelmente a gente vai ter que esperar arrumar o login de conta do Muzi
[0:23:36] Mas, vamos ver se vai funcionar
[0:23:38] A gente vai aqui para meu roteiro e iremos pegar um roteirinho
[0:23:44] Eu não vou escrever roteiros hoje, porque não é o tema da cal, então
[0:23:48] Eu vou lá no scoped e vou roubar um roteiro, beleza?
[0:23:52] Deixa eu pegar um roteirinho aqui do scoped, deixa o atp um
[0:24:00] Queria um curtinho, porque senão ele vai demorar muito para fazer o vídeo
[0:24:10] Tenho um minutinho, não, só um minutinho
[0:24:12] Um minutinho, tchintinho
[0:24:18] Cara, que tem um minuto encraulado
[0:24:22] Queria um vídeo curtinho, olha
[0:24:26] Capricor
[0:24:31] E eu quero ele em inglês, deixa eu traduzir no chat e a pt
[0:24:39] Traduz para inglês, por favor
[0:24:46] Beleza, vou pegar o roteiro aqui
[0:24:48] Obviamente, aqui vocês iriam colar um roteiro que vocês escreveram
[0:24:51] Não iriam só roubar o roteiro do amiguinho
[0:24:54] Analisar com a IA
[0:24:56] E aí ele vai me dar algumas opções da Oarinha
[0:25:00] Espera no escraudinho analisar ela
[0:25:10] Cara, é cada pergunta
[0:25:26] Eu não dou uma letra safada
[0:25:41] Aqui, o que a IA entendeu
[0:25:43] O Enicho de Tarot
[0:25:45] Idioma inglês
[0:25:47] Já botou um título, palavra do CTA
[0:25:49] E aqui, cara, algumas palavras que vamos ficar em destaque na legenda
[0:25:53] Que a própria é acerta
[0:25:55] Mas se você quiser pegar outra palavra da legenda
[0:25:57] Para colocar, você consegue também
[0:26:00] Aqui ela já escolheu uma carta para colocar na mão
[0:26:03] Um objeto para ter na mesa
[0:26:05] Isso aqui tudo a IA que escolheu mano
[0:26:07] E aqui, rapaziada, vai estar os takes do teu roteiro
[0:26:10] Ele vai fazer 26 takes
[0:26:12] E aqui ele, mano, eu criei alguns negócios
[0:26:15] Tipo, uma animação mais séria
[0:26:17] Tá ligado? Mais fiel ali
[0:26:19] Se ela está falando
[0:26:21] Pega uma carta, ela vai estar pegando uma carta
[0:26:23] Se ela vai falar assim, ralho em macenoura
[0:26:25] Ela vai estar ralando em macenoura enquanto fala
[0:26:27] Beleza?
[0:26:29] E aqui tem também um modo divertido
[0:26:31] Que ela mete louco mano
[0:26:33] Tipo, ela vai falar ralho em macenoura
[0:26:35] Ela vai estar de ponta cabeça
[0:26:37] Pegando um ralador e passando um ralador no dedo
[0:26:39] Cara, coisa bizarra, tá ligado?
[0:26:41] E aqui no padrão de estilo, é tipo um negócio mais ingessado
[0:26:43] Mas de leve
[0:26:45] Você pode colocar aqui uma ideia de cenário
[0:26:47] Se não colocar
[0:26:49] IA, vai escolher
[0:26:51] Eu vou criar aqui um fiel a fala
[0:26:53] E aqui cara, temos algumas opções
[0:26:55] De ângulo de câmera
[0:26:57] Você pode escolher um ângulo de câmera
[0:26:59] Exato, ou você pode colocar
[0:27:01] Vários ângulos de câmera
[0:27:03] Aí você vai só marcar vários aqui, tá ligado?
[0:27:05] E aí beleza, já deixa marcado aqui
[0:27:07] Já provar roteiro, já produzir sozinho
[0:27:09] Adicionar a fila de lots
[0:27:11] Adicionando a fila de lots
[0:27:13] Você vai vir aqui do lado, fila de lots
[0:27:15] E já vai ver que ele está gerando
[0:27:17] Só vamos ver se ele consertou
[0:27:19] Beleza
[0:27:21] Ele consertou já a parte do
[0:27:25] Da detecção lá que estava errada
[0:27:27] Então eu vou parar e vamos começar
[0:27:29] De novo, porque eu terei que re-instalar
[0:27:31] Vou me falar aí pra vocês
[0:27:33] A ferramenta ficou pronta
[0:27:35] Literalmente no início da aula
[0:27:37] E caralho
[0:27:39] Aí tá buildando essa merda
[0:27:41] Desculpa pela virada
[0:27:43] Espera aí, já vai ficar pronta
[0:27:45] Quanto isso?
[0:27:47] Duvidas
[0:27:49] Um PC com 16GB de RAM
[0:27:51] Consegue rodar ou tem que ser melhor?
[0:27:53] Qualquer PC vai rodar, sabe porquê?
[0:27:55] Porque tudo que a gente faz aqui
[0:27:57] A gente está usando a APIs de terceiros
[0:27:59] A gente está usando
[0:28:01] Pô, ferramentas
[0:28:03] De fora que rodam na nuvem
[0:28:05] Sabe? Nada está usando no teu PC
[0:28:07] Com uma foto tua na capa do app
[0:28:12] O que significa essa sigla de S?
[0:28:14] Conhece?
[0:28:21] Esse cara aqui, onde está a ferramenta?
[0:28:26] Ainda não soltei para ninguém
[0:28:28] Calma, primeiro eu mostro
[0:28:30] E depois eu salto pra vocês usarem
[0:28:32] Senão ninguém vai prestar atenção
[0:28:34] No uso da ferramenta
[0:28:36] E depois vocês não vão saber usar
[0:28:38] Né?
[0:28:45] Estou errado ou estou correto?
[0:28:47] Terminou build aqui
[0:28:50] Vai mostrar a ferramenta?
[0:28:52] Não
[0:29:04] Já tinha pt no lugar do cloud?
[0:29:06] Não criei negócio para botar o gpt não
[0:29:08] Criei para cloud ou anti gravity
[0:29:10] Não dá para aposentar um cap cut?
[0:29:18] Sim
[0:29:24] Vai liberar para pegar essa ferramenta ou tem meta mínima?
[0:29:26] Não tem meta
[0:29:28] Todo mundo que vendeu, todo mundo que não vendeu
[0:29:30] Vai receber essa ferramenta aqui
[0:29:32] Porém, eu vou querer uma mediazinha no instagram
[0:29:34] Só isso, que eu vou pedir
[0:29:36] Mais nada
[0:29:38] Quem não fizer a mediazinha no instagram
[0:29:40] Marcando papai, marcando MVM
[0:29:46] No meu instagram caiu
[0:29:48] Você tem essa semana aí para recuperar o instagram
[0:29:52] Se não postar não vai ganhar, simples assim
[0:29:56] Sou low profile
[0:30:00] Fica aí que eu estou vergonha de fazer as coisas
[0:30:02] E fica assim a ferramenta
[0:30:04] Porque não pode ser o gpt
[0:30:06] Porque eu não quis
[0:30:12] Pô mano, cada pergunta
[0:30:14] Beleza, rapaziada
[0:30:16] Pô, postar no facebook não
[0:30:18] Então vou fazer um speedrun agora
[0:30:20] Então, você pode entrar no cloud
[0:30:22] Entrou aqui, cara, tem literalmente um tutorial
[0:30:24] Vai clicar para entrar no cloud
[0:30:26] Vai logar, estou com a tia do cloud
[0:30:28] E aqui, loguei, autorizei
[0:30:30] Ele vai dar um código aqui
[0:30:32] Que vazou na tela também, que eu vou ter que tirar de novo depois
[0:30:34] Se você quiser
[0:30:36] Você não quiser usar o cloud
[0:30:38] Caso você tenha google ultra
[0:30:40] Assinado, você pode conectar o seu
[0:30:42] Anti gravity
[0:30:44] Beleza?
[0:30:46] Vai dar para aposentar o radio também
[0:30:48] Sim, e quem tem os dois?
[0:30:50] Conecta os dois, meu filho
[0:30:54] Anti gravity, já conectou aqui
[0:30:56] Beleza, colocar chaves da API do assembly.ai
[0:30:58] Como que coloca uma chave API do assembly.ai
[0:31:00] Você vai entrar no site do assembly.ai
[0:31:02] O que é o assembly.ai, Gustavo
[0:31:04] É uma ferramenta de transcrição
[0:31:06] de áudio
[0:31:08] Ela que vai ser responsável por identificar
[0:31:10] rapidamente as coisas que estão
[0:31:12] sendo faladas no teu vídeo
[0:31:14] e transcrever para gerar a legenda
[0:31:16] Você consegue, vindo aqui
[0:31:18] em ajustes, colocar
[0:31:20] até 11 chaves de assembly.ai
[0:31:22] Cada chave te dá 50 dólares
[0:31:24] quando você cria uma conta nova de graça
[0:31:26] Então você vai vir aqui
[0:31:28] Abrir o assembly.ai, assembly.ai.com
[0:31:30] Criar uma conta, seja com Gmail
[0:31:32] Você pode usar até e-mail temporário
[0:31:34] Qualquer coisa serve e você ganha
[0:31:36] 50 dólares de graça
[0:31:38] Você vai vir aqui manage apk
[0:31:40] Create API
[0:31:44] Já tem duas
[0:31:46] Mas não, vai ter um botão de
[0:31:48] Create API, vou até criar uma conta nova
[0:31:50] que vocês verem
[0:31:52] Muito mais fácil de vocês verem na prática
[0:31:54] senão depois vai ter gente como criar uma conta de assembly.ai
[0:31:56] Continuar com o Google
[0:31:58] Você com certeza tem gmail no seu pc
[0:32:00] Vai usar qualquer um
[0:32:03] Continuar
[0:32:05] Criar uma nova conta de assembly.ai
[0:32:07] Simples assim, em 3 clicks
[0:32:09] você tem uma conta de assembly.ai
[0:32:11] Com 50 dólares gratis para usar
[0:32:13] Beleza
[0:32:15] E aqui em cima
[0:32:17] A conta já tem aqui em cima
[0:32:19] Sua chave API
[0:32:21] Para não conseguir achar o API do assembly.ai
[0:32:23] Tem que
[0:32:25] não querer muito
[0:32:27] Tem que olhar assim a patela
[0:32:29] Tava olhando a patela assim com a mão na frente do olho
[0:32:31] Beleza, copiei a minha chave API
[0:32:33] E vou vir aqui na ferramenta
[0:32:35] Colar e clicar em salvar
[0:32:37] Aqui, chave 1 já está ok
[0:32:39] Se eu quiser fazer isso em 11 contas
[0:32:41] e colocar aqui todas as APIs
[0:32:43] Eu vou ter 550 dólares de crédito
[0:32:45] e isso dá para você fazer vídeo a vida inteira
[0:32:47] Eu acho que você vai ficar 100 anos fazendo vídeo
[0:32:49] dia inteiro sem parar e não vai gastar isso
[0:32:51] Porque cara, eu nunca consegui usar
[0:32:53] 2 dólares de assembly.ai
[0:32:55] Mesmo quando eu transcrevi é tipo 100 roteiros por dia
[0:32:57] Ele não gasta, é bizarro
[0:32:59] Beleza, coloquei aqui
[0:33:01] o cloud que eu já está conectado
[0:33:03] Aqui eu consigo mexer no modelo
[0:33:05] Mas deixa no app que vai fazer as coisas
[0:33:07] muito bem com muita qualidade
[0:33:09] E vai gastar muito pouco também
[0:33:11] Beleza
[0:33:13] Quem assina ai cloud de planos maiores
[0:33:15] de 5x ou 20x
[0:33:17] Você ganha a chave API do cloud também
[0:33:19] E você ganha crédito da API de graça
[0:33:21] Então você consegue colar a chave API do cloud aqui
[0:33:23] E usar de lá
[0:33:25] Mas caso você use cloud de 100 dólares
[0:33:27] Só laga ele ai, tranquilo
[0:33:29] Vai te atender muito bem também
[0:33:31] Voltamos aqui para começar
[0:33:33] Já colei, já loguei meu cloud
[0:33:35] Já loguei meu antigravity se eu quiser
[0:33:37] Você pode logar os dois
[0:33:39] Já coloquei minhas chaves
[0:33:41] Já loguei minhas contas do google
[0:33:43] Se você não logou as contas do google
[0:33:45] Você vem em ajustes
[0:33:47] Aqui embaixo vai ter contas flow
[0:33:49] Vai clicar em abrir e ele vai mostrar
[0:33:51] As contas logadas aqui
[0:33:53] Tenho três contas logadas
[0:33:55] Esse e meio
[0:33:57] E esse e meio
[0:33:59] Beleza
[0:34:01] Caso eu tenho uma conta ultra
[0:34:03] Por exemplo, e eu quero usar imagens
[0:34:05] Gerados na conta ultra
[0:34:07] Vou trocar aqui a prioridade primeiro
[0:34:09] Para começar os vídeos
[0:34:11] Com a conta que você deu prioridade
[0:34:13] Recolhi aqui
[0:34:15] Conectei minhas contas do musi
[0:34:17] Aqui vamos ver se agora ele vai
[0:34:19] Arromar um negócio que estava errado
[0:34:21] Dito
[0:34:23] Vou clicar aqui em abrir login
[0:34:25] Abrir barro fazer login
[0:34:27] Ele vai abrir um general do chrome
[0:34:29] E eu vou fazer login igual eu mostrei pra vocês antes
[0:34:33] Beleza, estou com tokens aqui
[0:34:35] Cara, ele não está identificando que está logado
[0:34:37] Não sei porquê, mas ele vai funcionar igual
[0:34:39] Eu acho
[0:34:41] Vamos descobrir
[0:34:43] Que como eu falei pra vocês
[0:34:45] Eu estava usando ferramentos só para os internos
[0:34:47] E eu decidi liberá-la para vocês
[0:34:49] Soltando uma hora para a cal
[0:34:51] Logicamente não deu tempo de testar
[0:34:53] Beleza
[0:34:55] Esqueci de um detalhe
[0:34:57] Se você vem aqui em músicas
[0:34:59] Você consegue soltar
[0:35:01] Todos os arquivos de música que você quiser
[0:35:03] Deixa eu vir aqui pegar umas musiquinhas
[0:35:05] Não é aqui
[0:35:07] Músicas aqui
[0:35:09] Você pode vir aqui
[0:35:11] Pegar suas músicas e arrastar aqui
[0:35:13] E ele vai botar aqui todas as músicas
[0:35:17] Você consegue regular o volume
[0:35:19] E geral
[0:35:21] Música de fundo, cara, consegue fazer um rodízio
[0:35:23] Tá ligado?
[0:35:25] E consegue
[0:35:27] Botar as músicas por prioridade
[0:35:29] Por exemplo, eu quero
[0:35:31] Que minha música mais usada seja essa
[0:35:33] Então eu vou jogar ela lá pra cima
[0:35:35] Eu joguei um inter-estelar aqui pra cima
[0:35:37] Beleza
[0:35:39] O volume dela eu vou deixar 15%
[0:35:43] Beleza
[0:35:45] Temos 17 músicas
[0:35:47] O nosso avatar já está pronto
[0:35:49] Se você não criou um avatar
[0:35:51] Ainda você vem novo a avatar
[0:35:53] Envia um blueprint
[0:35:55] Você sabe fazer, não tem porque eu entrar
[0:35:57] Na parte de blueprint agora
[0:35:59] E você vai enviar o blueprint aqui
[0:36:01] Eu vou colocar aqui observações
[0:36:03] Em inglês britânico
[0:36:05] E tem cerca de 35 anos
[0:36:07] Vou botar um nome aqui
[0:36:09] Eva, feminino
[0:36:11] Ela é do Tarot também
[0:36:13] Público, 35 mais
[0:36:15] Mano, aqui eu vou colocar
[0:36:17] Leiro blueprint com Iá
[0:36:19] O Cloud já vai fazer todo o resto que a gente precisa
[0:36:24] Por isso que é importante que a gente conecte
[0:36:26] Ou o Cloud ou o anti gravity
[0:36:31] Beleza, salvar
[0:36:33] Salvei aqui o nosso avatar
[0:36:35] Agora, vou vir um meu roteiro
[0:36:37] E eu vou colar um roteiro
[0:36:39] Igual eu mostrei pra vocês antes
[0:36:41] Mano, estou recapitulando tudo
[0:36:43] Zero, colei o roteiro
[0:36:45] Analisar com Iá
[0:36:49] Ele vai fazer a análise aqui pra gente
[0:36:51] E aqui você vai poder escolher
[0:36:57] Se é estilo saúde, para risele
[0:36:59] Ou estilo tarot, para aurale
[0:37:01] Idioma, título do vídeo
[0:37:03] Palavra para CTA
[0:37:05] Palavras que vão ficar em destaque na legenda
[0:37:07] A carta que ela vai ter na mão
[0:37:09] E também uma redline nos quadros primeiros segundos
[0:37:11] Se deixar vazia, não vai ter nada
[0:37:13] Beleza?
[0:37:15] Aqui está os takes dela
[0:37:17] E aqui os estilos, igual eu expliquei pra vocês antes
[0:37:19] Caso você queira colocar uma ideia de cenário
[0:37:21] Você pode, se não colocar
[0:37:23] Ele mesmo vai escolher o cenário
[0:37:25] Eu vou gerar aqui uma fiel afala
[0:37:27] E aqui embaixo, eu vou escolher
[0:37:29] Uma selfie do auto de baixo pra cima
[0:37:31] Isso aqui eu vou usar, esses ângulos
[0:37:33] E aqui você pode selecionar
[0:37:35] Se você quer o mesmo vídeo para os dois avatários
[0:37:37] Estão vendo que está mudando aqui
[0:37:39] Ou se você quer
[0:37:41] Só um avatar, vou gerar só na rose
[0:37:43] E vou colocar a adicionar a fiela de lots
[0:37:45] Caso eu queira mexer aqui
[0:37:47] Tirei a rose e eu quero um modo divertido
[0:37:49] Na Eva, vou botar aqui
[0:37:51] Adicionar a fiela de lots também
[0:37:53] Cara, tudo que eu for adicionando a fiela de lots
[0:37:55] É tudo editável aqui
[0:37:57] Eu consigo editar o que eu quiser
[0:37:59] E adicionar a fiela de lots
[0:38:01] E ele vai começar a fazer
[0:38:03] Beleza? Olha aqui
[0:38:05] Gerando agora
[0:38:07] Aqui fica o status
[0:38:09] E aqui ele está
[0:38:11] Mexendo no da Eva
[0:38:13] Está esperando
[0:38:15] Se eu quiser eu posso mudar a prioridade
[0:38:17] Passar para primeiro
[0:38:19] Vou tirar da fiela para usar
[0:38:21] Tranquilo
[0:38:23] Aqui, no Acontecendo agora
[0:38:25] Tem um log do que está acontecendo
[0:38:27] E depois ele vai ficar aqui
[0:38:29] O progresso, uma barriga de progresso
[0:38:31] Com a porcentagem do vídeo
[0:38:33] Ele vai mostrar a criação
[0:38:35] De takes do vídeo para cada roteiro
[0:38:37] Fechou? Aqui a gente vai ter que esperar
[0:38:39] Ele não é rápido, rapaziada
[0:38:41] Não é a coisa mais rápida do mundo
[0:38:43] O que que é a intenção aqui?
[0:38:45] É liberar tempo para vocês
[0:38:47] Pô, eu estou escrevendo um roteiro
[0:38:49] Já tenho um roteiro pronto
[0:38:51] Eu vou gerar um vídeo de um avatar
[0:38:53] Não é algo que vai ficar pronto em 5 minutos
[0:38:55] É algo que demora um pouquinho
[0:38:57] Então, é para quando você está fazendo
[0:38:59] Outras coisas
[0:39:01] E você vai deixar um milhão de vídeos fazendo
[0:39:03] Vou deixar ali, tá ligado?
[0:39:07] Então, aqui a gente vai ter que esperar um pouquinho
[0:39:09] Enquanto a gente espera
[0:39:11] Duvidas
[0:39:13] E depois vocês vão ver
[0:39:15] O vídeo
[0:39:17] Eu não estou no da X
[0:39:19] Não, eu estou muito devagarinho
[0:39:21] Como fica a consciência de vós?
[0:39:23] Você vai ver depois
[0:39:25] Eu vou pegar aqui, calma
[0:39:27] Deixe eu pegar aqui para vocês verem um
[0:39:29] Saclaude pago?
[0:39:31] Uidal é que sim
[0:39:33] Deixa eu pegar aqui
[0:39:35] O roteiro pronto
[0:39:37] Para vocês verem a consistência de vós
[0:39:39] Diz a lista de ferramentas para iniciarmos
[0:39:41] Muzi, Flow e
[0:39:43] Cloud
[0:39:46] Consistência de vós para quem pediu
[0:39:48] Vamos mostrar para os senhores
[0:39:52] Aqui, mano, quando ele começar a fazer
[0:39:54] Ele vai ficar abrindo navegadores
[0:39:56] E você não vai conseguir mexer no navegador
[0:39:58] Isso é normal, ok?
[0:40:00] Ele vai abrir isso aqui
[0:40:02] E você não vai conseguir mexer
[0:40:04] Porque é ele quem está mexendo e vai rodar em segundo plano
[0:40:06] Faz para tarou ou rise ele também?
[0:40:09] Se você visse a cal com os ouvidos abertos
[0:40:11] Você veria que faz para os dois
[0:40:13] Aqui está um vídeo feito nele
[0:40:15] Para vocês verem
[0:40:31] Beleza. Mais um?
[0:40:57] e veja as minhas histórias.
[0:41:03] Ame a alho, mas a sua bela não.
[0:41:08] Aqui é um trecho de pão.
[0:41:09] Take a bunch of green onions
[0:41:11] and cut off the white bulbs.
[0:41:13] Keep only the green tops
[0:41:15] and slice them thin.
[0:41:17] Stir them into rice, eggs or soup, right at the end.
[0:41:20] The part of an onion that ferments fast
[0:41:23] is mostly in the white bulb.
[0:41:25] The green tops bring the flavour.
[0:41:28] With much less of the trouble.
[0:41:29] You don't have to eat bland food
[0:41:31] to be kind to your gut.
[0:41:33] Imagine a plate that tastes like home
[0:41:36] and a belly that stays calm.
[0:41:38] Small swaps like this add up
[0:41:41] and you don't have to figure them out alone.
[0:41:43] There's a step by step guide
[0:41:45] to make your gut type.
[0:41:47] And it starts with a quick quiz.
[0:41:50] A weight loss specialist
[0:41:52] shows you what to keep
[0:41:54] and what to pause for now.
[0:41:56] I'll see you later.
[0:41:58] I'll see you later.
[0:42:26] Age changes things, yes.
[0:42:56] 5 coisas que você pode encontrar em qualquer restaurante.
[0:42:58] O primeiro é para ajudar o seu guto hoje.
[0:43:00] O terceiro é o que muda o sucesso.
[0:43:02] Imagine ir à cama de noite com uma bela...
[0:43:26] A gente começa a animar as imagens.
[0:43:28] Dentro dele tem embutido
[0:43:30] como se fosse um auditor.
[0:43:32] Por exemplo, esse auditor
[0:43:34] vai passar revisando todos os takes
[0:43:36] gerados, todos os vídeos gerados, todas as animações.
[0:43:38] Ele vai conferir
[0:43:40] o que está acontecendo, o que está feito na animação,
[0:43:42] se sumiu algum objeto, se duplicou alguma coisa.
[0:43:44] Às vezes ele deixa passar
[0:43:46] como a tigelinha ali que estava voando.
[0:43:48] Você pode gerar o take de novo.
[0:43:52] Que beleza.
[0:43:54] Você pode gerar o take de novo.
[0:43:57] Caralho.
[0:43:59] O que deu de erro?
[0:44:01] Vamos descobrir.
[0:44:03] Fazer que poderiam acontecer erros, mas vamos arrumar.
[0:44:05] Eu erro.
[0:44:07] O que eu estava falando mesmo?
[0:44:09] Ele passa esse auditor
[0:44:11] e vai verificar
[0:44:13] se aconteceu algum erro
[0:44:15] e ele vai regerar o vídeo.
[0:44:17] Ele gera até duas vezes de novo
[0:44:19] caso não fique bom.
[0:44:21] Ele vai usar daquele jeito mesmo.
[0:44:23] Você pode botar para gerar o vídeo novamente.
[0:44:25] Beleza?
[0:44:32] Enquanto arruma aqui, rapaziada.
[0:44:34] E quando o músico muda o rosto várias vezes,
[0:44:36] aqui não vai acontecer, pai.
[0:44:38] Aqui não vai acontecer.
[0:44:40] O músico não precisa ter constância aprendizado.
[0:44:45] Aí, eu vou te mostrar
[0:44:47] uma coisa.
[0:44:49] Sim, ele já tem a constância aprendizado.
[0:44:51] Por quê?
[0:44:53] Porque o meu hub já tem
[0:44:55] esses ensinamentos.
[0:44:57] Deixa eu mostrar aqui o negócio.
[0:45:00] O cara aí não era isso.
[0:45:02] Padaaaam.
[0:45:04] Aqui, ó.
[0:45:24] Todos os músicos que vocês colocarem dentro da ferramenta
[0:45:26] terão todas essas informações
[0:45:28] através do grinder.
[0:45:30] Tá?
[0:45:35] Então,
[0:45:37] você não precisa treinar ele
[0:45:39] antes de começar a rodar.
[0:45:47] Obrigado, Madu.
[0:45:51] Pdf vocês não vão precisar não.
[0:45:55] Olha, a ideia da Cal
[0:45:57] era entregar esse PDF
[0:45:59] para vocês apenas.
[0:46:01] Mas nada, tá ligado? Eu não ia entregar ferramenta.
[0:46:03] Eu ia só entregar o PDF.
[0:46:05] Aí eu falei que é saber.
[0:46:07] Eu ia me dar ferramenta para eles.
[0:46:09] Que PDF? O que?
[0:46:11] Então, é com o PDF, mano.
[0:46:13] Tá duro para ficar dando PDF, mano.
[0:46:15] Não.
[0:46:21] Pdf também não precisa.
[0:46:25] Deixa eu ver o que que deu aqui.
[0:46:27] O erro no flow.
[0:46:31] Olha, o flow de merda.
[0:46:33] Corrição aplicada.
[0:46:35] Flow mudou e devolve-se ao código bem mais.
[0:46:37] Beleza.
[0:46:39] Vamos ver se vai dar certo aqui.
[0:46:53] Mesmo sem vendas, vamos ter a ferramenta? Sim.
[0:47:03] Porém, é aquilo que eu falei.
[0:47:07] Vai ter que postar um story marcando papai
[0:47:09] e marcando e me ver marcando a Appian.
[0:47:11] Quem não postar não vai ganhar.
[0:47:13] Se não der a minha mídiazinha...
[0:47:15] Opa! Olha aí!
[0:47:17] Resolvemos, hein?
[0:47:19] Resolvemos, papai. Voltou.
[0:47:21] Produzindo.
[0:47:23] Vamos ver aqui como é que tá?
[0:47:25] Qual que...
[0:47:27] Essa aqui tá produzindo.
[0:47:29] Um quanto ela produz pra gente.
[0:47:32] Sabe o que eu vou fazer?
[0:47:34] Eu vou fazer um xixinho.
[0:47:36] Se você postar o story, você não vai perder a ferramentada.
[0:47:40] E se alguém reclamar,
[0:47:42] ai, eu não quero postar um story.
[0:47:44] Não vai ganhar, simples.
[0:47:46] Já volto.
[0:49:08] Voltei.
[0:49:13] Achei difícil. Não é difícil não.
[0:49:15] Então, se você começar a usar, você vai ver que é muito simples.
[0:49:17] Por que? Aqui no começar,
[0:49:19] tem literalmente lavo as mãos. Sim.
[0:49:21] Jou no quarto? Não, tem banheiro aqui, cara.
[0:49:25] Porque aqui tem todo o passo a passo, rapaziada.
[0:49:29] Mano, o story, eu vou mostrar pra vocês
[0:49:31] como vai ter que ser o story.
[0:49:33] Vocês já podem começar a fazer. Calma aí.
[0:49:35] Vamos ver aqui a produção.
[0:49:38] O que que tá gerando?
[0:49:40] Tá demorando os anjos.
[0:49:42] E aí, Flowzinho?
[0:49:44] Tá gerando? Não tá. Aqui o Flow deu merda.
[0:49:46] Deixa eu redover aqui.
[0:49:53] Cara, o story, opa, abre o outro flow.
[0:49:57] É basicamente, eu vou botar todo no celular aqui, vem.
[0:50:01] Não tem Instagram como faz? Cria.
[0:50:03] Não vai ter stories?
[0:50:14] Não vai ter ferramentas?
[0:50:22] Minha mulher não deixa o Instagram? Termina.
[0:50:26] Não tem o celular?
[0:50:30] Contra. Usa milador.
[0:50:32] Usa o celular da tua avó.
[0:50:34] Calma, deixa eu botar aqui.
[0:50:44] E deu erro de novo, mano.
[0:50:46] Vai arrumar, fica tranquilo.
[0:50:48] Receber uma tela.
[0:50:50] Calma, já tem ocioso. Não era pra fazer ainda.
[0:50:57] Calma aí, cara. Cadê o meu teu celular?
[0:50:59] Não foi?
[0:51:01] Esse é o teu celular.
[0:51:03] Não é o teu celular? Não quer aí, mano.
[0:51:25] Vou baixar esse pro teu celular.
[0:51:28] Aí, aí.
[0:51:32] Como tu vai saber?
[0:51:34] Se não for do NVM, não vai receber.
[0:51:36] Você vai botar aqui.
[0:51:38] Seu story.
[0:51:40] Vai tirar uma fotinha da calma.
[0:51:42] Assim.
[0:51:44] Cúbubu aparecendo.
[0:51:46] Gugu aparecendo, telinha da calma aparecendo.
[0:51:48] Telinha que eu estou compartilhando.
[0:51:50] Para mim não aparece.
[0:51:52] Tira uma fotinha.
[0:51:54] Deixa eu botar até o celular.
[0:51:58] Tira uma fotinha.
[0:52:00] Vai escrever ali.
[0:52:02] Game changer.
[0:52:04] Bota como você quiser.
[0:52:06] Apoio de ST Alves.
[0:52:08] Arroba NVM Creators.
[0:52:10] Arroba...
[0:52:12] Ape...
[0:52:14] Arrobaapion.io
[0:52:16] Deixa aparecendo na tela.
[0:52:21] E posta.
[0:52:23] Pronto. Seu story.
[0:52:25] Bota uma musiquinha.
[0:52:27] Pode postar no Instagram.
[0:52:29] Al vivo.
[0:52:31] Isso.
[0:52:33] Vocês vão me mandar o nome de usuário de vocês no Discord.
[0:52:35] Porque a autenticação é feita pelo Discord.
[0:52:37] Vai marcar ali.
[0:52:39] Nossa risão aí.
[0:52:41] Serímos.
[0:52:43] Vai postar o story ali.
[0:52:45] E vai me mandar na DM do Instagram mesmo.
[0:52:47] Cadê?
[0:52:50] E vai me mandar na DM do Instagram mesmo.
[0:52:52] Discord.
[0:52:54] Tá ligado?
[0:52:56] O nome de usuário do Discord.
[0:52:58] Achei que era meme.
[0:53:00] Seu errado.
[0:53:02] Seu nome é o que vai ganhar.
[0:53:04] Essa é a única regra.
[0:53:06] Bonitas.
[0:53:08] Não vai funcionar.
[0:53:10] Meu zoom não saiu até lá.
[0:53:12] Eu corro.
[0:53:16] Eu vou usar uma praga.
[0:53:18] Você vai desgear aí.
[0:53:26] Meu Deus.
[0:53:28] Vou ter que parar a tela.
[0:53:34] Eu vou voltar.
[0:53:36] Não quer minimizar.
[0:53:38] Pode ser print da tela do celular?
[0:53:40] Pode.
[0:53:42] Deixa eu botar a tela de novo.
[0:53:46] Tá arrumando aqui.
[0:53:51] Vai dar certo.
[0:53:56] Descreve as regras do story pra não esquecer.
[0:53:58] Eu vou botar aqui no Discord.
[0:54:00] No aviso do App.
[0:54:02] Regras do story.
[0:54:06] Marcar.
[0:54:08] Arrobar gest elves.
[0:54:10] Arrobar mesmos creators.
[0:54:21] Aí agora vai.
[0:54:25] Caralho, moleque. Não consigo escrever sem me marcar automaticamente.
[0:54:27] Que isso.
[0:54:29] Sinistro.
[0:54:42] Arrobar.app.io.
[0:54:44] Isso vai fechar não vale?
[0:54:46] Vai ter que desprimar.
[0:54:49] Descrevei um negócio ali.
[0:54:54] Game changer.
[0:54:56] Vou marcar a roba app.
[0:54:59] Beleza.
[0:55:01] Caralho, o bagulho saiu.
[0:55:03] O bizarríssimo.
[0:55:05] Vou botar assim.
[0:55:12] Vou se ficar melhor.
[0:55:24] Vamos ver como é que tá.
[0:55:26] Agora dá pra tentar de novo.
[0:55:30] Me marca no Instagram.
[0:55:32] Já manda o Arroba do Discord.
[0:55:34] Fechou?
[0:55:36] O Arroba do Discord.
[0:55:38] Não é o nome.
[0:55:40] É esse aqui.
[0:55:42] Fechou?
[0:55:44] Fica mais fácil pra identificar.
[0:55:47] Até domingo.
[0:55:49] Até domingo.
[0:55:51] Até domingo pra fazer.
[0:55:57] Manda por onde?
[0:55:59] Manda no Instagram mesmo.
[0:56:01] Porra, moleque.
[0:56:03] Tem que me seguir.
[0:56:05] É o que o Paquia seguidou.
[0:56:07] É um crescer.
[0:56:09] Vai pra esse bagulho.
[0:56:11] Posta o livro.
[0:56:15] A ferramenta nem tá pronta.
[0:56:17] Você está vendo que ela tá cheia de erro.
[0:56:19] Assim que ela estiver pronta, vou começar a liberar pra vocês.
[0:56:21] Beleza?
[0:56:27] Vou marcar e seguir os 3.
[0:56:29] Isso.
[0:56:31] Nessie.
[0:56:37] Não escarale aqui.
[0:56:39] Vou botar uma tela bonita.
[0:56:51] Eu ia botar uma foto da Madu, mas vocês não tem que ver a Madu não.
[0:56:53] Deixa eu botar essa aqui.
[0:56:57] Tela bonita.
[0:57:02] Já era.
[0:57:04] Ela não marcaria.
[0:57:06] Faz uma pose.
[0:57:12] Já tô fazendo pose.
[0:57:14] Não preciso de pose não.
[0:57:16] Não precisa ser bonito.
[0:57:20] Vai arrumar isso aqui.
[0:57:22] Vai ficar igual esse aqui.
[0:57:24] Só vamos descobrir o que está acontecendo.
[0:57:26] Vai no banheiro de novo pra tela ficar bonita.
[0:57:35] Quero afado.
[0:57:56] Enquanto ele conserta aqui.
[0:57:58] Olha aí de novo.
[0:58:00] Algo de errado não está certo.
[0:58:02] Mas eu sempre encontro que está errado.
[0:58:04] E eu sempre conserto.
[0:58:06] E sempre vai dar certo.
[0:58:08] Se precisar não vai ficar na cal.
[0:58:10] Na cal até 11 horas da noite mano.
[0:58:12] Vou fechar a cal quando o bagulho se enar sempre cento.
[0:58:14] Mandou a rouba onde mesmo?
[0:58:16] Na minha dame do Instagram mesmo.
[0:58:18] Faz a história.
[0:58:20] Já mandou a rouba do Discord lá.
[0:58:22] Não tem rep não mano.
[0:58:29] Vou soltar ferramenta direto pra vocês.
[0:58:31] Beleu o sã.
[0:58:33] Como marcar alguém na história?
[0:58:45] Bota uma rouba.
[0:58:47] E bota de progester alvos.
[0:58:49] Tá ligado?
[0:59:07] Aqui como é que está a imagem?
[0:59:09] Aí moleque.
[0:59:11] Tá indo hein.
[0:59:13] Aula do musicando.
[0:59:19] Eu vou te matar.
[0:59:25] Você vai me fazer coringar.
[0:59:27] Você vai me fazer coringar.
[0:59:29] Vocês querem o PDF também?
[0:59:31] Eu dou o PDF também pra vocês mano.
[0:59:33] Deixa eu achar ele aqui.
[0:59:35] Deixa eu achar ele aqui.
[0:59:37] Ainda tudo.
[0:59:47] Este.
[0:59:49] Este.
[0:59:51] Mas vocês não vão precisar do PDF.
[0:59:53] Mas eu mando também.
[0:59:57] Vou botar aqui.
[1:00:14] Tá aí.
[1:00:16] O Kelvin.
[1:00:18] O teu rouba do Discord não é Kelvin e André.
[1:00:20] Esse é o seu nome do Discord.
[1:00:22] O seu rouba do Discord
[1:00:24] é o Kelvin Carlos.
[1:00:26] Beleza?
[1:00:28] Este aqui é o seu arroba do Discord.
[1:00:30] Este aqui é o seu nome do Discord.
[1:00:32] Entendeu bebê?
[1:00:34] Com certeza lá por favor.
[1:00:36] Instagram novo que precisa criar não tem que ser quanto do ZLA?
[1:00:38] Sim tem que ser quanto do ZLA.
[1:00:40] Não entendi.
[1:00:44] Através do roteiro que gera essas informações de mostrar os alimentos sendo cortados? Sim.
[1:00:51] Sim ainda vai ser liberado Gabriel.
[1:00:53] E sim a aula vai ficar gravada.
[1:00:56] Vamos ver aqui.
[1:01:01] Beleza.
[1:01:03] A imagem já está baixando certinho agora.
[1:01:05] E sim teremos
[1:01:07] a
[1:01:09] ferramenta para o Mac.
[1:01:11] As imagens são geradas na ferramenta.
[1:01:13] As imagens são geradas no Google Flow, no Nano Banana.
[1:01:17] E aí ela puxa aqui pra dentro
[1:01:19] e automaticamente já joga pro Muzi
[1:01:21] e anima dentro do Muzi.
[1:01:23] Entendeu? Contas do Muzi criadas com VPN e Stasins da Prozá? Sim.
[1:01:27] Inclusive, olha aqui.
[1:01:29] Não posso mostrar aqui porque vai evasar meus emails.
[1:01:33] O Cloud Gratis da BO?
[1:01:35] Cara, o Cloud Gratis não vai te atender como deveria estar ligado.
[1:01:37] Como criar a História no Insta?
[1:01:39] Você tá de sacanagem.
[1:01:41] Você tá de sacanagem?
[1:01:43] Você já vendeu pra caralho, seu safado.
[1:01:45] No vídeo você vai mandar 5 mil no Pix, Gabriel.
[1:01:51] Desafio lançado, hein?
[1:01:53] Contra plus do Flow na roda?
[1:01:55] Roda.
[1:01:57] Conta do Flow você pode usar até as Gratis.
[1:01:59] Arraímos daqui.
[1:02:25] Não, no Discord não precisa não.
[1:02:27] É só mandar no Instagram lá que depois eu vou conferir.
[1:02:29] Fechou? Muzi aquele carro da F1?
[1:02:31] Ainda não.
[1:02:33] Funcionou o... Vamos caralho, vamos caralho.
[1:02:35] Rapaziada.
[1:02:37] Agora a gente está...
[1:02:39] A ferramenta eu já presentei pra vocês.
[1:02:41] Já mostrei pra vocês. Vai tomar não. Vai tomar não. Vai tomar não.
[1:02:43] Ó, ó, ó, tá gerando papai.
[1:02:45] Quero ver se respondendo nós.
[1:02:47] Repostarei, bebê.
[1:02:49] Libera umas músicas de fundo pra nós.
[1:02:53] Será que eu consigo botar embutido?
[1:02:55] Ah, mas você querer músicas de fundo é muita preguiça, né?
[1:02:57] Você já tá fazendo vídeo sem fazer nada.
[1:02:59] Vai lá e baixe minha música, pai.
[1:03:01] E aqui, ó, você pode ver o Framing que foi gerado
[1:03:10] e também o Prunkt que foi usado
[1:03:12] para gerar o Framing.
[1:03:14] E aí depois ele vai gerar o clipe aqui,
[1:03:16] mas o clipe ainda não foi gerado.
[1:03:18] Mano, a gente tá literalmente agora
[1:03:20] corrigindo os erros que tinha ao vivo.
[1:03:26] Por quê?
[1:03:28] Não alucina muito? Não.
[1:03:30] Já era mais de vídeo de uma vez?
[1:03:32] Depende de quantas contas você colocar.
[1:03:34] Deixa eu botar.
[1:03:36] Não consigo tirar o print.
[1:03:38] Quantes tokens do Muzi?
[1:03:46] Cara, eu não sei quantos tokens do Muzi
[1:03:53] gasta, porém, mano, com um bilhão de tokens
[1:04:09] você consegue fazer vídeo
[1:04:11] para um caralho.
[1:04:13] Por que a gente...
[1:04:15] Mas por que a gente usa várias contas do Muzi?
[1:04:17] Porque o Muzi, gratuito,
[1:04:19] ele tem um limite semanal.
[1:04:21] Então, se você criar muitos vídeos,
[1:04:23] seria legal o Muzi.
[1:04:25] Você vai fazer um vídeo de um tempo,
[1:04:27] mas você vai fazer um vídeo de um tempo,
[1:04:29] e se você fizer muitos vídeos,
[1:04:31] seria legal você
[1:04:33] ter, sei lá, mais 20 contas do Muzi, tá ligado?
[1:04:37] Ada, aqui,
[1:04:39] a aula de criação do Instagram
[1:04:41] fica nesse link aqui.
[1:04:43] Membros.mvmcreators.com.br
[1:04:45] foi te mandar aqui também.
[1:04:47] Nesse link fica
[1:04:49] as aulas gravadas
[1:04:51] missão 4.
[1:04:53] Você vai fazer login com o teu usuário 100,
[1:04:55] que foi para o seu e-mail de compra do NVM.
[1:04:57] Você vai procurar aqui,
[1:04:59] NVM Legacy, mais app,
[1:05:01] aplicativos em dólar.
[1:05:03] E aqui vai estar missão 4.
[1:05:05] E aí você vai assistir essas aulas, entendeu?
[1:05:07] Onde colocou as arrubas para marcar,
[1:05:09] botei aqui no Discord,
[1:05:11] em avisa o app,
[1:05:15] manda aqui também.
[1:05:20] Vou deixar na tela aqui então.
[1:05:22] Qual a sua dúvida? Eu não entendi.
[1:05:30] Ah, deu certo, entendeu?
[1:05:32] Vou deixar aqui que vocês veem.
[1:05:34] Já dá para postar o história agora?
[1:05:36] Pode, já podia ter postado.
[1:05:38] Deixa eu deixar a tela bonita aqui.
[1:05:40] Quando vai mandar um programa para cada um?
[1:05:43] Eu vou o Pai e ele no Drive
[1:05:45] e vou enviar para vocês.
[1:05:47] Onde eu te marco? Instagram, simane.
[1:05:49] Eu vou o Pai e ele no Drive e vou enviar para vocês.
[1:05:51] Beleza? E aí?
[1:05:53] O que eu quero? A roupa do Discord de cada um.
[1:05:55] Porque, olha aqui, no Discord,
[1:05:57] eu criei o cargo
[1:05:59] GES Grinder Access.
[1:06:01] Tendo esse cargo,
[1:06:03] é a forma de você conseguir usar o programa
[1:06:05] ferramenta.
[1:06:07] Porque só com ele você vai conseguir acessar,
[1:06:09] vai conseguir autenticar. Beleza?
[1:06:11] Facebook não está convertendo mais,
[1:06:13] está vendendo para caralho.
[1:06:17] Grinder é de Grind, mano.
[1:06:19] Você sabe o que é Grind? O que significa Grindar?
[1:06:26] Grind é um app gay?
[1:06:28] Eita porra, vamos dar um nome.
[1:06:32] Dá ideia de nome aí.
[1:06:34] Caralho, mano, eu fui de... Que isso?
[1:06:36] Bem essa cara,
[1:06:38] filaço que ela é,
[1:06:40] é no Grind para mim.
[1:06:42] É porra, Grindata,
[1:06:44] ficar com um cracudo fazendo as coisas.
[1:06:46] Dá uma ideia de nome aí, mano.
[1:06:50] Dá uma ideia de nome aí.
[1:06:52] Onde eu envio a roupa do Discord?
[1:06:56] No meu Instagram, mesmo.
[1:06:58] É Grindite, jogo de RPG.
[1:07:00] É também, mano. E de Faceit.
[1:07:02] Factory. Legal.
[1:07:04] O nome vai ser obrigado, Maduro.
[1:07:08] Não, eu estou flamendo feio.
[1:07:13] GES Grinding, pode ser?
[1:07:15] Aí não fica de app gay?
[1:07:18] Não?
[1:07:27] Aqui Grind é muito legal, mano.
[1:07:32] Caraca, vocês estão zoando muito.
[1:07:34] App de Gustavo, deixa eu lá ficar, mano.
[1:07:48] App de criação de vídeos do Gustavo Marido da Maduro.
[1:07:50] Pronto.
[1:07:52] GES Focus Hub. Já era.
[1:07:58] GES Focus Hub.
[1:08:00] Pronto.
[1:08:02] Vocês não me deram uma ideia boa.
[1:08:06] Onde vai ser GES Focus Hub?
[1:08:08] Eu vou até mudar o nome do negócio aqui.
[1:08:10] Vamos de W, rapaz.
[1:08:12] No chat não vai receber o negócio.
[1:08:14] Cargos, cargos.
[1:08:16] Deixa eu mandar aqui o nome.
[1:08:34] Beleza.
[1:08:41] Olha aqui, se melhorou.
[1:08:43] A aula está gravada?
[1:08:45] Sim. Aqui, olha.
[1:08:49] GES Focus Hub.
[1:08:51] Tá bom?
[1:08:54] Agora está da hora, né?
[1:08:56] Agora vocês vão falar que tem um app gay também de chamado Focus.
[1:08:58] Agora não tem.
[1:09:03] Fechou um...
[1:09:12] Fechou um entrafado, cara.
[1:09:15] Cadê o nosso negócio aqui?
[1:09:17] Olha, que beleza. Olha, já comecei a gerar clip.
[1:09:19] Já comecei a gerar clip enquanto a gente fala merda aqui.
[1:09:21] Mudo nome do negócio.
[1:09:23] Comecei a gerar clip. Vamos ver o primeiro clip gerado?
[1:09:25] Se ficou legal.
[1:09:35] Inclusive, ele tira silêncios também, tá?
[1:09:37] Ele gera os takes, depois tira silêncios,
[1:09:39] edita, bota tudo junto.
[1:09:41] E aqui, ele fala
[1:09:43] quanto por cento da semana do Muzi
[1:09:45] ele usou.
[1:09:47] Paralistitek, ele usou 2% da semana.
[1:09:49] E depois ele fala...
[1:09:51] Opa, já gerou lá na frente, mais 2%.
[1:09:53] E depois ele fala quanto no total
[1:09:55] foi usado pra gerar, tá ligado?
[1:10:02] Qual que tá a mineração e em escrita de copies.
[1:10:06] Também gera pré-hooks?
[1:10:08] Por enquanto não.
[1:10:10] Dá pra colocar em mais de que eu crer?
[1:10:12] Se quiser sim.
[1:10:17] Te marcaram? Como que os caras sabem ter Instagram?
[1:10:19] Era maluco, velho.
[1:10:24] Quem te marcou?
[1:10:26] É que eu tenho você lá, né?
[1:10:28] Nos Vistax.
[1:10:33] Dá pra acelerar a voz? Não.
[1:10:49] Ele clona a voz da minha avatar.
[1:10:51] O outro? O de influencia?
[1:10:53] Ah, que é fácil, né?
[1:10:55] Só pesquisar teu nome.
[1:10:57] Ahn...
[1:10:59] O Muzi pode gerar quantas coisas no PC?
[1:11:01] Quantas você quiser?
[1:11:03] Que dia você vai liberar essa ferramenta?
[1:11:05] Assim, tiver 100%.
[1:11:07] Porque, como vocês veem,
[1:11:09] tá cheio de bugzinhos pra gente arrumar, né?
[1:11:11] Relembrando...
[1:11:13] Eu...
[1:11:15] Relembrando, eu decidi liberar a ferramenta
[1:11:17] uma hora antes da cal,
[1:11:19] e ela só tava configurada pro meu uso próprio,
[1:11:21] o meu uso pessoal aqui, porque eu tava fazendo vários testes.
[1:11:23] Então eu falei, porra, vou liberar.
[1:11:25] A palestrada merece, então aí com a gente
[1:11:27] estão dando a vida, vamos recompensar eles por isso.
[1:11:29] E mesmo quem não está vendo merece,
[1:11:31] não merece, tá ligado?
[1:11:44] Já ouviu falar sobre com o show? Ah, já.
[1:11:46] Já usei.
[1:11:57] Baita economia e acelero, né, na operação.
[1:11:59] Não acontece, ele tá gerando
[1:12:07] as senhas do outro aqui.
[1:12:09] Olha, o que que deu erro aqui, meu querido?
[1:12:11] Vamos ver o que que deu erro aqui.
[1:12:13] Vamos ver na condição agora. Aqui está 30%
[1:12:15] gerando clips. Vamos ver o que que deu erro aqui.
[1:12:17] Como eu falei,
[1:12:25] não é rápido pra fazer o vídeo, né?
[1:12:27] Olha aí, vocês estão vendo que pra fazer o vídeo
[1:12:29] ele demora bastante.
[1:12:31] Por que que ele é configurado assim?
[1:12:33] A gente poderia colocar ele abrindo
[1:12:35] tipo, mil abas de
[1:12:37] de musi, mil abas de flow, ao mesmo
[1:12:39] tempo, poderia. Porém,
[1:12:41] o PC de vocês iria pegar fogo.
[1:12:43] Dá pra fazer quantos vídeos ao
[1:12:46] mesmo tempo? Todos que você quiser. Aqui ele
[1:12:48] tá fazendo dois. Se você botar vários ali,
[1:12:50] ele vai fazendo, tipo, sem
[1:12:52] causar gargalo no teu PC. Onde mandar
[1:12:54] roba do discórdio? Na DM da minha Instagram mesmo.
[1:12:56] Cara, ele vai demorar,
[1:12:58] rapazes, ele vai demorar, não vai
[1:13:00] dar rápido. A intenção dele,
[1:13:02] é a cabeça da festa, a intenção dele
[1:13:04] é você colocar o
[1:13:06] vídeo gerar. Enquanto isso,
[1:13:08] tem tempo pra se dedicar a outras coisas,
[1:13:10] beleza? Ou, pô, você criou ali
[1:13:12] as suas copes do dia e aí você vai
[1:13:14] dormir. Você deixa o PC ligado e deixa
[1:13:16] ele rodando, deixa ele fazendo os vídeos.
[1:13:18] No outro dia, você vai ter os vídeos
[1:13:20] prontos. Igual, aqui, ó, eu tenho um monte
[1:13:22] de vídeo pronto, tá ligado? Tem 74 vídeos
[1:13:24] prontos aqui. Aqui não tá todos,
[1:13:26] porque os postados, ele tira.
[1:13:28] Eu postei bastante pra testar.
[1:13:30] Ele tira os postados aqui, ó.
[1:13:32] Eu só postei pra testar, tá ligado? São apenas
[1:13:34] contas testes aqui.
[1:13:36] Sim, sim, você pode, Hope.
[1:13:38] Quanto esse vídeo dá pra fazer por dia?
[1:13:40] Sei lá, mano. Quanto você quiser fazer.
[1:13:42] Não, que vai pro barulh Qviter?
[1:13:44] Não, mano, se alguém...
[1:13:46] Mano, se alguém postar um histórico,
[1:13:48] você já vai ver, falando que
[1:13:50] você estou, o ferramento do Gustavo
[1:13:52] tá trabalhando, eu vou tirar o acesso,
[1:13:54] velho.
[1:13:56] E o cara ainda vai postar com
[1:13:58] notificação de venda, né?
[1:14:00] Eu frente. Do jeito que você
[1:14:04] são safados, mano.
[1:14:06] Não devido nada.
[1:14:08] Tá lendo do mente agora?
[1:14:10] É, eu sempre leio mente, mano.
[1:14:12] Não era pra isso.
[1:14:14] É, ainda marca eu.
[1:14:16] E o pior é que eu vou repostar, mano.
[1:14:18] Eu vou repostar, eu vou escrever lá.
[1:14:20] Barzinho remunerado.
[1:14:23] Juro que aqui, por enquanto
[1:14:25] só dois clips, tá dando alguns erringos.
[1:14:27] Mas estamos corrigindo juntos.
[1:14:29] Não está conseguindo me mandar,
[1:14:36] teu nickname? Por que?
[1:14:38] O que que tá acontecendo?
[1:14:43] E rapaziada, todo mundo
[1:14:49] que está aqui na cal agora, conseguiu
[1:14:51] entender o uso da ferramenta,
[1:14:53] configuração da ferramenta, sim
[1:14:55] ou não? Se ficou alguma dúvida,
[1:14:57] essa é a hora, rapaziada.
[1:14:59] Depois eu vou gravar também um
[1:15:01] tutorial tipo Rápido de Configuração
[1:15:03] pra soltar pra vocês, tá legal?
[1:15:05] Tutorialzinho de, pô, cinco minutos,
[1:15:07] três minutos.
[1:15:09] Só pra deixar pra vocês, poderia fazer um resumão?
[1:15:11] Posso. Só agora não posso.
[1:15:13] Porque ele tá gerando aqui.
[1:15:15] Mas depois eu posso.
[1:15:19] Tô com dúvidas, mas tenho que tentar
[1:15:21] assistir de novas aulas, pode mandar as dúvidas
[1:15:23] que você tem. Vamos ver aqui o que temos.
[1:15:29] Para quem já tem avatar no Muz, consegue
[1:15:31] migrar pra ele com a tenda da mesma voz?
[1:15:33] Consegue, só pediu o negócio de
[1:15:35] consistência da voz e colocar lá,
[1:15:37] na parte dos avatários aqui,
[1:15:39] você pode botar o bloco de voz.
[1:15:41] Aqui aparece do vel, mas não é do vel, tá?
[1:15:43] É do Muz mesmo.
[1:15:45] Porque antes eu usava essa ferramenta para o vel.
[1:15:47] Já não troquei isso aqui. Vou trocar.
[1:15:49] Vai ficar jeitosco pra ninguém se confundir.
[1:16:02] Mostra onde fica o ID novamente no Discord?
[1:16:04] Sim. Cadê o Discord?
[1:16:06] Aqui. Você vai clicar no seu
[1:16:08] nomezinho, vamos pegar aqui o Andel.
[1:16:10] O nome dele no Discord é o Andel.
[1:16:12] O usuário dele é o que fica aqui embaixo.
[1:16:14] O Andel calista com um ponto.
[1:16:16] Beleza? Esse é o Arroba do Discord.
[1:16:18] New Flow Low Priority? Calma,
[1:16:25] calabresa. Uma coisa para ver
[1:16:27] se a sua funciona se tiver ultra e cloud
[1:16:32] pago? Não. O Flow você pode
[1:16:34] usar Flow Gratis. E se você tem Flow
[1:16:36] Pro, como Gustavo falou, você pode
[1:16:38] usar o Anti-Gravity no lugar do Cloud.
[1:16:40] Ambos funcionam muito bem.
[1:16:42] Muito bem.
[1:16:44] Beleza? Onde pega o bloco de
[1:16:49] voz do meu avatar?
[1:16:51] Depende de onde você está fazendo, Edmand.
[1:16:53] Se não, o próprio e a ferramenta vai
[1:16:55] gerar uma para você. Não entendi uma coisa.
[1:16:57] O que gera os takes é o Muzi? Sim,
[1:16:59] é o Muzi. Porque eu uso Flow de
[1:17:01] rataio com Low Priority, mas não tenho crédito
[1:17:03] para usar. Mano,
[1:17:05] o Nano Banana
[1:17:07] vai gerar as imagens. O Flow é o
[1:17:09] responsável para gerar as imagens.
[1:17:11] Olha aqui. Deixa eu vim aqui
[1:17:14] produção.
[1:17:16] Isso aqui, o Flow gera.
[1:17:18] Imagem, beleza? A imagem que
[1:17:20] gerou no Flow, a ferramenta vai pegar,
[1:17:22] vai jogar para o Muzi e vai
[1:17:24] gerar o Clip. Então aqui, frame
[1:17:26] gerado no Flow. Clip
[1:17:28] gerado no Muzi.
[1:17:32] Você vai ser a primeira pessoa
[1:17:34] na sua família. Entendeu?
[1:17:36] Para se tornar muito
[1:17:40] muito valente. Clip
[1:17:42] gerado no Muzi.
[1:17:44] After watching this, frame
[1:17:56] gerado no Flow. A contingência
[1:17:58] que mais está precisando da operação
[1:18:00] aqui, muitas as pessoas estão perdendo
[1:18:02] conta, eu vi no seu histórico que você
[1:18:04] está usando a ferramenta própria,
[1:18:06] que a gente detecte o próprio
[1:18:08] aquecimento automático da página.
[1:18:10] Pode ser automático, pode ser automático
[1:18:12] aqui não. Mas isso não tem nada a ver
[1:18:14] com contingência. Não é no
[1:18:18] Discord Fernanda, no Instagram que você
[1:18:20] manda. Bota uma tela bonita aí, da
[1:18:25] tela bonita. O Codex roda
[1:18:29] não coloquei para Codex não.
[1:18:40] Plano para a Notígra, a gente ainda
[1:18:42] vai usar no GS Grant, sim? Pode?
[1:18:46] Aqui pode, mano. Então é
[1:18:48] uma caifirinha assistindo a CalPod,
[1:18:50] Alessandra, ela está liberada.
[1:18:55] O resto, cara. Calma aí.
[1:19:00] É só pedir para o Muzio, Gabriel.
[1:19:02] Você pode colocar mais de 5 contas
[1:19:06] assim. Difícilmente
[1:19:08] vai cair? Pode acontecer de cair
[1:19:10] é mais fácil, caso você não
[1:19:12] exole, tá ligado? Mas, mano, para
[1:19:14] ferramenta aqui, bota aí, 30 contas
[1:19:16] se você vai fazer bastante vídeo,
[1:19:18] tá ligado? Methe mais de 30 contas.
[1:19:20] Se cair, a gente arruma.
[1:19:22] Se cair eu trago a gente de teste
[1:19:24] para vocês. Fechou? Aí eu insiro
[1:19:26] na ferramenta e arrumar para vocês.
[1:19:28] É muito difícil cair, mano.
[1:19:30] Botei 72 contas sem exolar nada.
[1:19:34] E não caiu.
[1:19:37] O vídeo já sai pronto para postagem?
[1:19:39] Ele já gera com algum item do Zé lá?
[1:19:44] Aham, olha aqui.
[1:19:48] A bandeira, a bandeira.
[1:19:59] O Muzio é gratuito? Sim.
[1:20:03] Tem uma ideia de quantos vídeos dá para fazer um dia
[1:20:05] com plano plano para o Cloud Jordan de Gravit? Não.
[1:20:07] Não sei.
[1:20:09] Joguei a transcrição da aula no Muzio.
[1:20:11] Tá me liberado? Ah, se você
[1:20:13] não quer ver, o resto sim.
[1:20:15] Se você quer dormir, pode ir, mano.
[1:20:17] Sais sem legenda? Não,
[1:20:21] você com legenda.
[1:20:26] Dá para levar a mesma voz do flow para o Muzio? Sim.
[1:20:28] Tem como plugar o flow ultra
[1:20:30] para gerar os vídeos no lugar do Muzio?
[1:20:32] Nessa versão, não. Peguei o Csindian?
[1:20:36] Peguei Csindian.
[1:20:38] Faz com o rook do Omni? Não.
[1:20:45] Tem como eu já subir uma imagem gerada
[1:20:47] para ele animar?
[1:20:49] Tem. Se você botar ela com uma imagem do Avatar
[1:20:53] o Cloud que editor o vídeo? Não.
[1:20:58] Só fazer a copa colocar na ferramenta e pronto? Sim.
[1:21:00] Cara, se você quer botar o rook animado, mano.
[1:21:11] Joga no auto editor, cria um rook
[1:21:13] e joga lá. Tá ligado?
[1:21:28] Ah, olha aqui porque que deu ele, mano?
[1:21:30] Porque eu estou com poucas
[1:21:32] contas de Muzi.
[1:21:34] E aí, olha aí. E aí, ele automaticamente
[1:21:36] alternou para o flow
[1:21:38] usando créditos lá do flow. Olha que safadinha.
[1:21:40] Não era o que eu gostaria
[1:21:42] que acontecesse.
[1:21:44] Mano, porque as contas do Muzi
[1:21:46] pararam, tá ligado? Porque eu tinha só duas contas.
[1:21:48] Na real, eu estava com uma conta só, né?
[1:21:50] Porque a outra estava sem crédito.
[1:21:52] Então, eu tinha que ter mais contas do Muzi.
[1:21:56] Por isso que deu ruim.
[1:21:59] Aí, aí. Que safadeza.
[1:22:01] Mas ele não vai fazer porque a minha conta
[1:22:10] está por sem crédito, tudo falida. Não vou botar nenhuma conta outra aqui.
[1:22:12] Mas, ó, eu vou mostrar para vocês, mano.
[1:22:18] De outra forma,
[1:22:20] aqui, tá?
[1:22:22] Várias contas do Muzi
[1:22:24] com crédito.
[1:22:26] Com só muito crédito do Muzi? Não, não é muito não.
[1:22:28] Isso aqui, pô, uma conta
[1:22:30] deu BO e como eu não tinha outra conta para ele correr
[1:22:32] ele não fez isso, tá ligado?
[1:22:37] Por exemplo, se eu estivesse aqui, ó,
[1:22:39] deixa eu botar aqui para vocês ver.
[1:22:41] Isso aqui eu tenho que esconder
[1:22:43] meus emails, não se vai pegar minhas contas.
[1:22:45] Se eu estivesse aqui, ó,
[1:22:47] que eu tenho 72 contas do Muzi,
[1:22:51] aí ele faria todas, tá ligado?
[1:22:55] Enquanto isso do Flow tem aqui,
[1:22:57] também, deixa eu ver.
[1:23:10] Quanto do Flow dá para mostrar? Tem 32 do Flow
[1:23:13] logadas.
[1:23:15] Uma delas é outra.
[1:23:17] O que que é falar para vocês?
[1:23:19] Escritor,
[1:23:21] eu vou mostrar aqui para vocês um vídeo.
[1:23:23] Como eu fazer faria.
[1:23:25] Meu roteiro.
[1:23:27] É esse aqui que tem lá para vocês, tá ligado?
[1:23:32] Cadê o Scoped? Sumiu?
[1:23:39] Vou pegar um roteiro aqui do Scoped
[1:23:41] e vou mostrar para vocês.
[1:23:43] Eu me meto em cada uma também, né?
[1:23:45] Resolvi fazer a ferramenta.
[1:23:47] Liberar ela uma hora antes da cal.
[1:23:51] Sem conta logada, sem nada.
[1:23:55] Ah, estava no chat de IPT, né?
[1:23:57] Tá aqui, ó.
[1:23:59] Vou pegar aqui meu roteiro,
[1:24:07] analisar com o IA.
[1:24:09] Vou colocar a conta no Instagram,
[1:24:11] o Gilaarque, um emulador,
[1:24:13] e vai colocar lá o
[1:24:18] a próxima dos Estados Unidos.
[1:24:20] Vou colocar aqui, vai.
[1:24:22] Vou botar essa verma.
[1:24:24] E vou adicionar na fila de Lattes.
[1:24:26] Aí vocês vão ver como seria se eu tivesse várias contas.
[1:24:28] Sim, você pode adicionar quantas lindas
[1:24:30] que você quiser de uma vez, Diego.
[1:24:34] Como seria se você tivesse várias contas
[1:24:36] de Musi no negócio, tá ligado?
[1:24:38] Fiquei ali na ferramenta e só estou com duas.
[1:24:40] Então, obviamente, ele não vai fazer tudo.
[1:24:42] Errei e fui, moleque.
[1:24:44] Sim, tem que ter Tolkien, Vinicius,
[1:24:48] pelo menos um birão.
[1:25:06] Eu estou de olho, tá?
[1:25:08] Se parar de me seguir depois, perdi acesso.
[1:25:10] Cuidado, cuidado.
[1:25:14] Se sai causa de agenda, sai.
[1:25:20] Em meio a uma conta Musi, sim.
[1:25:22] Se postar o story depois apagar, perde também.
[1:25:24] Tem que ficar as 24 horas.
[1:25:26] Quantos clipes vai gerar de seu roteiro?
[1:25:36] Vamos descobrir.
[1:25:38] Vamos ver o que não aconteceu agora.
[1:25:40] É essa?
[1:25:42] O outro está uma merda também, né?
[1:25:50] Essa é a outra.
[1:25:52] Ainda bem, deixa eu tirar essa daqui.
[1:25:54] Para não se confundir.
[1:25:58] No anterior, foi um clipe pra caralho.
[1:26:00] Olha aqui.
[1:26:03] 26?
[1:26:10] Esse aqui que ela está fazendo.
[1:26:12] Não foi para lá ainda.
[1:26:14] Estou tirando agora.
[1:26:25] Tomara, Gustavo.
[1:26:27] Pode ter ficado um pouco confuso
[1:26:29] para algumas pessoas.
[1:26:31] O vídeo salva automaticamente no teu P6.
[1:26:33] Eu estou com um pouco confuso para algumas pessoas.
[1:26:35] Isso... Pô, normal.
[1:26:37] Porque a ferramenta não estava 100% pronta.
[1:26:39] Agora que eu mostrei pra vocês,
[1:26:41] não estava sempre sendo preparado como eu falei no início da cal.
[1:26:43] Erros e imprevistos aconteceriam.
[1:26:45] Porque literalmente estaria fazendo...
[1:26:47] Não, mano.
[1:26:49] Eu vou fazer outra cal depois.
[1:26:51] E a ferramenta se tivesse 100% pronta.
[1:26:53] Para mostrar pra vocês, cara.
[1:26:55] Speedrun rapidinho, tá ligado?
[1:26:57] Sem erro.
[1:26:59] Só falo pelo computador? Sim.
[1:27:01] Aqui ele saiu da fila.
[1:27:03] Já foi para a aba de acontecendo agora.
[1:27:05] 1% gerando as imagens.
[1:27:07] E a gente vai ver aqui na aba de produção.
[1:27:09] O que ela está fazendo em tempo real.
[1:27:11] Deu para entender muito bem.
[1:27:13] Amém.
[1:27:15] Aqui tem gente que tem um pouco mais dificuldade
[1:27:17] em entender as coisas que a gente mostra.
[1:27:19] Já estou falando de uma vez.
[1:27:30] Em real vai dar 26 takes.
[1:27:32] Então assim que eu estou abrindo o histórico das pessoas que eu sigo,
[1:27:48] está lá o marcado.
[1:27:50] Depois eu vejo pela DM.
[1:27:52] Caralho, né?
[1:27:56] Aqui no Instagram nunca teve tanta DM assim.
[1:27:58] O Instagram está limitando as DM que eu recebo.
[1:28:01] Está só 20, 20, 20.
[1:28:03] Instagram é trolo, acho.
[1:28:08] Não, trolo não.
[1:28:10] Caralho. Beleza, vai dar certo.
[1:28:25] Vou ter um trampinho depois para liberar esse aqui na mão.
[1:28:27] Ó, comece já, hein?
[1:28:30] Começou.
[1:28:32] Quando a conta está direitinho,
[1:28:34] todas as contas conectadas, ele vai rapidinho.
[1:28:36] Rapidinho não, né? Ele demora.
[1:28:38] Mas ele vai bem mais rápido.
[1:28:46] O que você recebeu?
[1:28:48] Só o roteiro.
[1:28:50] Ele próprio já usa as roupas dela de acordo com o blueprint.
[1:28:52] Só essa roupa que ela estava vestindo, ela é a Tara Sazim.
[1:28:54] Ele é o Tara.
[1:28:56] Pode ver que se clipei aqui, tinha vindo com uma roupinha diferente.
[1:28:58] Geralmente ele usa a mesma.
[1:29:00] Mas se você quiser alterar,
[1:29:02] só trocar o blueprint lá com outra roupa.
[1:29:04] Mas também na parte de descrição do cenário,
[1:29:06] você pode colocar, porra,
[1:29:08] ela muda as roupas para tal coisa, sabe?
[1:29:14] Aqui, ó, ela já mudou a roupa.
[1:29:16] É...
[1:29:18] A menção é a história que você está usando na ferramenta própria
[1:29:20] quando a gente detecta o próprio e aquecimento automático.
[1:29:22] Vai ser essa ou vai ser outra? Não.
[1:29:24] A que eu vou mandar para vocês, ela só vai fazer o vídeo a partir do teu roteiro.
[1:29:26] Beleza?
[1:29:28] Logicamente você vai ter custo zero.
[1:29:30] O que você vai ter de custo é um cloud de 100 reais, tá ligado?
[1:29:32] Ou seja, custo zero.
[1:29:34] Porque você não vai gastar com ferramenta de geração de vídeo,
[1:29:36] não vai gastar com nada além do cloud.
[1:29:38] Quantas contas do Muzi,
[1:29:40] no mínimo, você recomenta a gente pegar?
[1:29:42] Caro, mas dez contas, mano.
[1:29:47] Será que o Instagram limita a quantidade de DM que eu posso receber?
[1:29:49] Ou não?
[1:29:54] Não, não, né?
[1:29:56] O que tem gente que fala que não está chegando?
[1:29:58] É, ou fazer...
[1:30:05] Cara, ou você faz assinatura.
[1:30:07] Tipo, ah, se você
[1:30:09] não quer pegar tantas contas do Muzi,
[1:30:11] tipo, pô,
[1:30:13] não quer pegar dez, trinta contas do Muzi,
[1:30:15] você pode assinar, sim, pode assinar também.
[1:30:17] Porque assinando ele dá um limite
[1:30:19] muito grande, muito, muito, muito, muito grande.
[1:30:21] Deixa eu pegar aqui para você estar para vocês.
[1:30:23] Tem 30 milhão de toques aqui,
[1:30:25] vem fazer o upgrade, ele é barato, mano.
[1:30:36] 86, 500 milhão de toques,
[1:30:38] e ainda te dá um bom limite semanal
[1:30:40] para você usar, tá ligado?
[1:30:42] No power mesmo.
[1:30:44] Muzi, eu ensinei a criar no começo da aula,
[1:30:46] Matheus.
[1:30:52] Vinte vídeos com um bilhão cada, dá de gerar um vídeo de boa,
[1:31:03] dá, mano?
[1:31:05] Dá sim.
[1:31:07] No Instagram precisa ser uma fada do Google,
[1:31:09] uma fatinha da Cal, mano.
[1:31:11] Você achou Muzi melhor que o Flow?
[1:31:15] Tira as suas próprias conclusões, meu querido.
[1:31:17] Há um vídeo que a gente não viu ainda.
[1:31:19] Vou pegar um postado.
[1:31:21] Vamos ver esse aqui.
[1:31:23] Uma conta com 30 bilhões de parodá de boa?
[1:31:27] Não, uma conta só,
[1:31:31] mesmo tendo 30 bilhões,
[1:31:33] não vai dar parodá de boa,
[1:31:35] porque ela vai ter limite semanal.
[1:31:37] Se a sua bela sepada mais nos dias que você comer salada,
[1:31:39] isso é para você.
[1:31:41] Você faz tudo certo.
[1:31:43] Big salad, frutas, vegetais,
[1:31:45] e por 3 horas você parece...
[1:31:47] Opa, olha aqui, esse aqui, mano.
[1:31:49] Criativo 32, eu estava testando ainda,
[1:31:51] por isso que eu vou dar.
[1:31:53] Depois eu arrumei esse aqui.
[1:31:55] Fibre raw é maravilhoso quando o gato pode se transformar.
[1:31:57] Mas quando o gato está irritado,
[1:31:59] aquele mesmo fibre pode se sentar e fermentar,
[1:32:01] e sua bela paga para isso.
[1:32:03] Isso não é você falando em comida cheia.
[1:32:05] Isso pode ter um outro tipo de coisa.
[1:32:07] Imagine finalizar um salado
[1:32:09] e seu gato ainda...
[1:32:31] Imagine finalizar um salado
[1:32:33] e seu gato ainda...
[1:32:35] E aí ele caiu o garfo
[1:32:37] e ele continuava...
[1:32:39] Ele sobrepova e mano, ficava por cima da voz do cara.
[1:32:41] Nossa, mano.
[1:32:43] Para um barulho de garfo, cara.
[1:32:59] Não, era mais fácil colocar o cacete, isso não.
[1:33:01] Não, não, não.
[1:33:03] Vamos ver o outro aqui.
[1:33:05] 46, não sei como é que estava 46 não.
[1:33:16] O ramo leque.
[1:33:35] Então, não pode ser o seu almoço.
[1:33:37] Pode ser o que você achou depois.
[1:33:39] Imagine um dia com um fresco de dor
[1:33:41] e um barulho de garfo.
[1:33:43] Você já está recendo labores para calores.
[1:33:45] Ninguém te disse para olhar isso.
[1:34:10] Então, não é ele?
[1:34:12] Refazer frames mais clips, refazer só os clips.
[1:34:14] Beleza, só refaz o clip aqui.
[1:34:18] E aqui, mano, em algum vídeo gerado
[1:34:20] no log aqui, vai aparecer o X2.
[1:34:22] O que significa esse X2?
[1:34:24] O auditor viu que o primeiro vídeo,
[1:34:26] o primeiro frame gerado ficou ruim.
[1:34:28] Então, ele gerou novamente.
[1:34:30] Ele faz no máximo duas vezes. Beleza?
[1:34:32] Gera de novo e de novo depois, no máximo duas regeradas
[1:34:34] para não gastar todo crédito.
[1:34:36] E aí, o depoio você vê na mão
[1:34:38] que você tem que fazer o que precisar
[1:34:40] caso não esteja ficando bom.
[1:34:44] Se assinar uma conta do Muzi pode ser só uma?
[1:34:46] Não, porque...
[1:34:48] Vai bater a limita semanal, eu acho.
[1:34:50] Nunca assinei conta do Muzi
[1:34:52] porque, como eu tenho muitas, não sei, mano.
[1:34:57] Praticamente, Kevin.
[1:35:01] Ele gera legenda também, enfim, mano.
[1:35:14] Beleza. Aqui, ele terminou
[1:35:16] de gerar os frames agora.
[1:35:18] Provavelmente ele vai começar a gerar os vídeos.
[1:35:20] Vamos ver aqui,
[1:35:22] o quanto é sendo agora.
[1:35:26] Cena 6, vídeo 1 recebido.
[1:35:28] Cena 10, vídeo 1 recebido.
[1:35:30] Está gerando aqui os clips agora, mano.
[1:35:33] Ó, já gerou um clip, olha.
[1:35:35] Aqui a gente vê em tempo real, o que está acontecendo.
[1:35:37] Deixa eu vir aqui na produção
[1:35:39] e ver se já atualizou o clip aqui.
[1:35:41] Ainda não.
[1:35:43] O clip se não Muzi, 4 minutos.
[1:35:45] Não consigo jogar Faceit no IPC, Victor.
[1:35:51] Explica a Saba Postagens.
[1:35:53] No de vocês não vai ter a Saba Postagens.
[1:35:55] A minha esposa paga flor,
[1:35:57] a gente deixa o que está aqui.
[1:36:11] Então ela vem de tuxa,
[1:36:13] você acha que se eu pagar uma música,
[1:36:15] eu pensar mais e outra daria
[1:36:17] para eu usar essa nova ferramenta?
[1:36:19] Logando que o seu Discord
[1:36:21] você vai conseguir usar.
[1:36:23] E o modelar não vai ter também.
[1:36:26] Vai ter só a Saba de roteiro, porque
[1:36:28] o meu intuito com esta ferramenta
[1:36:30] é fazer vocês terem tempo
[1:36:32] hábil para se dedicar
[1:36:34] a acertar copywriting.
[1:36:36] Se eu libero a Saba de modelar
[1:36:38] para vocês, eu sei.
[1:36:40] Eu sei que vocês vão só ficar modelando.
[1:36:42] Não vão fazer copy,
[1:36:44] não vão escrever roteiro, não vão fazer nada.
[1:36:46] Tá?
[1:36:48] Eu conheço vocês, vocês se conhecem.
[1:36:50] Vocês sabem que isso iria acontecer.
[1:36:52] Estão errados?
[1:36:54] Vocês iam pegar lá um vídeo da Jessica
[1:36:58] e iam colar.
[1:37:00] Vocês iam fazer isso aqui.
[1:37:02] Eu abri o scoped gratis.
[1:37:04] Sim, porque já faço isso.
[1:37:06] Olha aí.
[1:37:08] Vocês iam fazer isso aqui.
[1:37:10] Iam pegar o vídeo 1.
[1:37:14] Ainda bem que não aparece o link
[1:37:16] para vocês. Deixa eu pegar o link.
[1:37:18] Só para ficar fácil.
[1:37:20] Meu Deus, eu vazei a conta do cara.
[1:37:22] Me desculpa, dona da Marloi.
[1:37:24] Todo mundo já sabe também.
[1:37:26] Não sei.
[1:37:28] Não sei.
[1:37:30] Eu vou ver isso aqui.
[1:37:32] Iam clicar em modelar.
[1:37:36] Opa.
[1:37:38] Iam colar aqui.
[1:37:40] Iam baixar e pronto.
[1:37:42] Eu não sei.
[1:37:44] Nunca tinha visto isso.
[1:37:46] Vocês não iam fazer mais nada.
[1:37:48] Não me escreveu roteiro.
[1:37:50] O meu intuito é deixar vocês bons.
[1:37:52] Eu quero que vocês sejam bons.
[1:37:54] Não que vês vendam me reca.
[1:37:56] Eu não quero que vês vendam nada.
[1:37:58] Eu quero que vocês façam 100 vendas
[1:38:00] e depois fiquem um mês sem vender.
[1:38:02] Eu quero que vês vendam 100 vendas por dia constante.
[1:38:04] Entende?
[1:38:06] Então não é dêntil de só disponibilizar isso aqui
[1:38:08] porque vocês vão em cheio de volume de conteúdo ruim.
[1:38:10] Entendeu?
[1:38:12] Então, eu liberei apenas a aba de meu roteiro
[1:38:14] porque eu quero que vês aprendam a escrever copies.
[1:38:18] Eu fiz psicologia.
[1:38:20] E aí aqui, ó. Começou a gerar já.
[1:38:26] Aqui, eu usou 0% do seu nó do mousse
[1:38:28] e aqui, eu usou 5%.
[1:38:30] Aqui, eu usou 5%.
[1:38:32] E aqui, ele está gerandinho.
[1:38:37] Cop significa copiar.
[1:38:39] Liveram postar isso também? Não.
[1:38:41] Aí, vês quer meu click e é raspado.
[1:38:43] Aqui, não jogou o clipe pra cá ainda.
[1:38:49] Não posso mais falar isso.
[1:39:03] Depois, os caras me xingam.
[1:39:07] Não me perdi.
[1:39:09] Esse final está sendo gravado? Sim.
[1:39:11] Tudo está sendo gravado.
[1:39:17] Vai liberar ainda hoje?
[1:39:19] Deixa eu dormir, né?
[1:39:21] Não, estou dormindo muito pouco.
[1:39:23] Há muito tempo.
[1:39:25] Deixa eu fazer um soninho.
[1:39:27] Não sabia que você dormia, cara.
[1:39:31] Estou exálcio.
[1:39:33] Hoje, eu voltei pra academia, mas não estava duas semanas sem ir na academia.
[1:39:35] Hoje, eu voltei.
[1:39:39] Eu estou com a mãe de 6 horas da manhã pra ir.
[1:39:41] Porque...
[1:39:43] Eu estou comprando uma monte de coisa pra casa, né?
[1:39:45] Aí, chega as entregas.
[1:39:47] Não tem ninguém pra receber.
[1:39:49] Eu tenho que ir na academia antes dos entregadores
[1:39:51] sair pra trabalhar.
[1:39:57] Tomei 5 desse hoje, mano.
[1:39:59] De 355, não?
[1:40:01] Nem de 250.
[1:40:11] O que é esse jazz-bunchin? Segredo.
[1:40:16] Qual é o melhor caldo de cop?
[1:40:18] Todas do Iorra.
[1:40:28] Já falei pra parar de tomar isso. Quem é a Zé da Manga?
[1:40:30] Zé da Manga.
[1:40:32] Zé da Manga, mano.
[1:40:39] Vou mostrar pra vocês
[1:40:43] o que é o jazz-bunchin,
[1:40:45] mas ele não será liberado.
[1:40:47] Por enquanto, jazz-bunchin vai ser liberado.
[1:40:49] Ai, cara, olha que eu vazando até minha próxima.
[1:40:51] O jazz-bunchin vai ser liberado
[1:40:53] para MVP.
[1:40:55] É um emulador, mano.
[1:40:57] Sem vendas, não.
[1:41:01] Sem vendas é muito pouco.
[1:41:03] Olha o celular.
[1:41:06] Truta biruta antes que eu vi um mimeio.
[1:41:08] Cara, vocês são muito saíudos, mano.
[1:41:15] Umca-vendas?
[1:41:19] Na semana?
[1:41:21] Tem aba de aquecimento também?
[1:41:23] Tem, mano.
[1:41:27] Tem aquecimento, tem postagem.
[1:41:29] Desenvolve tudo com o Cloud?
[1:41:31] Infelizmente não, mano.
[1:41:33] Adoraria que fosse.
[1:41:35] Algumas coisas eu tenho que aprender sozinho.
[1:41:39] Cloud não tem todas as respostas.
[1:41:41] Qual é as regras do Story?
[1:41:49] Tirar uma fatinha da Calf.
[1:41:51] Marcar eu,
[1:41:53] NVM e App.
[1:41:55] E postar.
[1:41:57] Aqueço para eu ficar sozinho.
[1:41:59] Faço o acompanhamento das coisas sozinho.
[1:42:01] Qual consegue ser ferramenta?
[1:42:03] Não consegue ainda.
[1:42:05] Não é só vibe code, não.
[1:42:09] Muitas mais coisas. Quem dera fazer só vibe code?
[1:42:11] Está recebendo as DMs?
[1:42:18] Não sei. Espero que sim.
[1:42:20] Depois eu vou conferir.
[1:42:22] Mas tô, tá vindo aqui agora.
[1:42:24] Essa mensagem não está mais disponível
[1:42:26] dela foi cancelada pelo remetente.
[1:42:28] Isso aqui, cara.
[1:42:30] Eu nem estou usando ainda.
[1:42:32] É só uma versão teste.
[1:42:34] É só com as testes aqui.
[1:42:38] Tudo o que eu tinha que eu fiz só para testar.
[1:42:46] Pode sim, Gabriel.
[1:42:50] Como que você vai ser essa porra?
[1:42:52] Muito trampo.
[1:43:03] Mano, como eu pensei que eu estava fazendo muita coisa, vai ficar um pouquinho travado.
[1:43:05] Travadasso.
[1:43:11] E aí você consegue também fazer um acompanhamento aqui.
[1:43:17] Das views, dos vídeos.
[1:43:19] Pode escolher por data.
[1:43:23] Últimos tentadias, total.
[1:43:27] Isso aqui é só para testemun.
[1:43:29] De euro de verdes de gente, eu só.
[1:43:35] É sábado, vem? Não.
[1:43:37] Só estou mostrando para vocês que vocês são curiosinhos.
[1:43:39] E vocês merecem ver.
[1:43:43] Está testada? Não está testada.
[1:43:45] Isso é um buchinho, mano.
[1:43:47] Tem que usar próximos minutos?
[1:43:49] Próximos sim, minutos não.
[1:43:51] O autoeditor ficou para trás?
[1:43:53] Com certeza não.
[1:43:55] É muito bom, muito útil.
[1:44:00] Vai ficar gravada a Cal?
[1:44:02] Cara, como agora são 10 horas da noite?
[1:44:04] Eu acho que eu posso.
[1:44:06] A gente vai estar duas horas de Cal.
[1:44:08] E essa Cal foi mais divertida, porém muito séria.
[1:44:10] Eu acho que eu posso explicar
[1:44:12] que sim, mano.
[1:44:14] Sobre a gravação da Cal.
[1:44:16] Ficará gravado?
[1:44:20] Vamos lá, essa é a pergunta que vocês fazem.
[1:44:22] E é aquela pergunta que eu amo que vocês fazem.
[1:44:24] Se a Cal vai ficar gravada
[1:44:26] e se vai disponibilizar o conteúdo.
[1:44:28] Já sabe que sim, mano.
[1:44:30] Não existe motivo dessa Cal
[1:44:32] não ficar gravada.
[1:44:34] Não tem motivo.
[1:44:36] Não tem qual o motivo dessa Cal
[1:44:38] não ficar gravada.
[1:44:40] Tem motivo, entendeu?
[1:44:42] Vai ficar gravado, vai ter conteúdo,
[1:44:44] vai liberar o conteúdo, vai ter tudo isso aí, pessoal.
[1:44:48] Beleza?
[1:45:01] Vou usar um negócio aqui no grupo da...
[1:45:03] Vai ter pameque.
[1:45:20] Só para o teu que não vai ter, Brandon.
[1:45:22] Só para o teu que não vai ter, mano.
[1:45:24] Qual era a hashtag?
[1:45:26] Que bom porque não tem um Mac
[1:45:35] não vai ter para o teu Windows.
[1:45:43] Vai aparecer ele, Brandon.
[1:45:45] Olha aqui, mano.
[1:45:47] A aula está gravada, está, mano.
[1:45:49] Deixa eu ver como é que está o negócio.
[1:45:51] Cadê o meu Guide Hub?
[1:45:56] Eu fechei. Meu Deus.
[1:45:58] Eu fui fechando coisas, outro TDH.
[1:46:00] Vamos ver aqui a produção ainda bem
[1:46:02] que ele continua fazendo igual.
[1:46:04] Olha aí, tá quase, mano.
[1:46:08] Vai acabar esse vídeo aqui, eu vou embora.
[1:46:10] Legal. Vai liberar o Bunchin? Não.
[1:46:12] O que é music?
[1:46:35] A ferramenta que estamos usando para jurar vídeo usada.
[1:46:41] Exatamente, Leandrão.
[1:46:43] Isso aí.
[1:46:45] Dá para deixar sem legenda e colocar via auto editor?
[1:46:47] Não.
[1:46:49] Não fiz essa opção, não.
[1:46:54] Não fiz.
[1:46:58] Não pensei em deixar com essa opção,
[1:47:00] mas dá para eu fazer depois, depois.
[1:47:02] Bugei minha cabeça, buguei meu cérebro.
[1:47:04] Desculpa.
[1:47:07] Buguei meu cérebro.
[1:47:09] Eu fico fazendo uma de perguntas random.
[1:47:11] Olha os graças aqui do Gabriel, mano.
[1:47:13] Ô, Gabriel, como é que a Carol não te deu
[1:47:15] pê na bluna? Não é das perguntas que você faz, mano?
[1:47:17] Eu tenho cinco avatários, ô, irmão.
[1:47:19] Pelo amor de Deus, mano.
[1:47:21] Dá um jeito nesse cara aí, Carol.
[1:47:36] Olha as perguntas de seis, cara.
[1:47:40] Dá a Padre Kelson.
[1:47:42] Quando acha que terá versão Mac
[1:47:46] junto. Quando eu lançar a versão
[1:47:48] de Wings, eu vou lançar a de Mac junto.
[1:47:50] Porém,
[1:47:52] a de Mac eu não vou testar, mano.
[1:47:54] Eu vou fazer.
[1:47:56] Vocês vão testar e me dá feedback.
[1:47:58] A gente vai melhorar lá juntos, ok?
[1:48:00] Ah.
[1:48:04] O que que eu ia falar?
[1:48:07] Se eu mandar uma foto do meu PC, você chora?
[1:48:09] Olha o meu PC, pai.
[1:48:11] Olha o meu PC antigo aqui.
[1:48:15] Cadê, cadê, cadê?
[1:48:17] Eita, porra, a voz da minha perna, mano.
[1:48:21] Não era para vocês ver isso, não.
[1:48:27] Ó, chamado para o TI, não.
[1:48:32] Esse roda grande, mano. Você já rodava o Cessizinho?
[1:48:34] Olha, olha, olha, olha.
[1:48:38] Aí, a RGCzinha aqui.
[1:48:46] Ai, vai só prender o novo, mano. Merda.
[1:48:48] Olha o meu na metálogica.
[1:48:50] Tudo tem um começo.
[1:48:52] Olha o meu carro capotado.
[1:48:55] Olha, Edu.
[1:48:57] Caraca, você viu o RuneScape ali, viado.
[1:48:59] Aqui, né?
[1:49:04] RuneScapezinho também.
[1:49:07] Capotado até o carro.
[1:49:12] Eu tinha na depressão.
[1:49:14] Me pinte na barata, não tenho.
[1:49:16] Metálogica trauma? Aham.
[1:49:18] Tem um vídeo de seu plano na praça?
[1:49:22] Onde você viu esse moleque?
[1:49:24] Onde você viu esse moleque?
[1:49:26] Onde você viu isso, moleque?
[1:49:28] Eu mostrei na caça?
[1:49:30] Eu não tenho ele no PC, mano.
[1:49:33] Eu mostrei?
[1:49:37] Caralho, eu não tenho ele no PC, velho.
[1:49:40] Tenho.
[1:49:42] Não, mano, não tenho ele no PC, não.
[1:49:51] Acho que eu fui catar.
[1:49:57] Depois que marcar e postar, tem que fazer o quê?
[1:49:59] Mano, só...
[1:50:01] mandar o teu arroba do Discord.
[1:50:03] Fogão, sete bocas.
[1:50:05] Mano, eu nem sei mais o que vocês estão falando, velho.
[1:50:07] Estão me deixando maluco.
[1:50:09] Quem é a Ivê Caldo, Edu?
[1:50:11] Rapaziada, quem é a Ivê Caldo, Edu?
[1:50:18] Sabe esse print e manda nas caldo dele?
[1:50:21] Não faz que fui eu, mano.
[1:50:23] Que falei.
[1:50:30] Caramba, mano. Olha aqui, como eu falei,
[1:50:36] é preciso demora, tá ligado?
[1:50:38] É preciso botar, fazer e dormir, fazer outra coisa.
[1:50:40] E aqui ele mostra também o total de uso,
[1:50:42] 24% da semana.
[1:50:44] É um negócio...
[1:50:46] que é muito completo, em questão de
[1:50:48] traqueamento de...
[1:50:50] de tokens, ados, coisas usadas, tá ligado?
[1:50:52] Quais perfis marcando na postagem?
[1:50:59] Esses aqui, ó.
[1:51:05] E, rapaziada, obviamente, não preciso nem dizer
[1:51:07] que eu não vou abrir todas as DMs hoje.
[1:51:09] Tá ligado? Porque, mano, teve muita coisa.
[1:51:11] Tá vindo marcação e DM até agora.
[1:51:13] Obviamente que eu vou demorar pra caralho
[1:51:15] pra acosseguir pra todo mundo.
[1:51:17] Mas, tenho paciência.
[1:51:19] Ok?
[1:51:22] Google é apenas um ser humano também, igual a vocês.
[1:51:24] Tem paciência que quando der, eu vou
[1:51:26] tacando todo mundo.
[1:51:28] Olha aqui.
[1:51:30] Caralho, meu Deus. Dá hora?
[1:51:32] Acho que eu não sou ser humano.
[1:51:38] Olha aqui.
[1:51:40] Posso ocultar os arrombos do perfil?
[1:51:42] Não. Se eu ocultar, não vou dar.
[1:51:44] Dá pra ver? Arrai.
[1:51:55] Gostei, mano. Acabou.
[1:52:05] Um, dois, três...
[1:52:14] Estorteio? Vou certear o que, mano?
[1:52:16] Se eu dou tudo pra vocês, de graça.
[1:52:18] Não tem nem nada pra eu certear.
[1:52:22] Não faço ideia.
[1:52:26] Sorteio a aba de modelagem.
[1:52:31] Não, mano.
[1:52:33] Não vou certiar a aba de modelagem.
[1:52:35] A ferramenta vai pra vocês, assim.
[1:52:44] E a de postagem?
[1:52:50] Também não. Se liberar de postagem,
[1:52:52] tem que liberar todo o resto.
[1:52:54] Você pode tentar gerar um prompt de voz, Marcelo.
[1:53:02] Ou tentar deixar igual.
[1:53:04] Como você não se apresentar a gente
[1:53:08] com o sumo de tokens? Olha aqui.
[1:53:10] O MUSE.
[1:53:12] Ele tem um limite semanal.
[1:53:14] No plano Gratis.
[1:53:16] Beleza?
[1:53:18] Olha aqui.
[1:53:22] Ai.
[1:53:24] Tem aqui o limite semanal, 0% usado.
[1:53:26] E aí, conforme você vai gerando coisa,
[1:53:28] vai usando ele, ele vai comendo
[1:53:30] esse limite.
[1:53:32] E aí, eles têm os tokens também.
[1:53:34] Cara, eu não cheguei
[1:53:36] a bater o limite total de uma conta,
[1:53:38] mas eu ouvi falar
[1:53:40] que pouco. Depois que ele acaba o limite,
[1:53:42] ele usa tokens. Não tenho certeza
[1:53:44] dessa informação, ok?
[1:53:46] Se alguém que já usa aí, há bastante tempo
[1:53:48] e bateu o limite semanal, souber
[1:53:50] é assim? Beleza.
[1:53:52] Então, acabou o limite semanal.
[1:53:54] Ele usa tokens. Que maravilha.
[1:53:56] Perfeito.
[1:54:01] Vai repostar a gente no story? Vou repostar, mano.
[1:54:05] Beleza. Ele não para. Caralho, moleque.
[1:54:07] Amei. Então, agora, mano,
[1:54:09] 10 contas de MUSE tá ótimo.
[1:54:11] Não sabia dessa insolentinha certeza dela.
[1:54:13] Então, vai, 10 contas de MUSE
[1:54:15] com um B, 2B, 5B.
[1:54:17] Porra, perfeito, velho.
[1:54:19] Já vai dar pra vocês fazer vídeo para um caramba.
[1:54:21] Muito delícia, mano.
[1:54:23] Tá pronto. Eu nem precisava ter
[1:54:25] comprado 72 contas de MUSE.
[1:54:27] Mano, eu mandei 300 S&T
[1:54:29] pro indiano viado.
[1:54:31] No outro dia, o indiano tava postando
[1:54:33] um story cheio de docinho no telegramano.
[1:54:35] Essa conta com 31 bilhão,
[1:54:39] com 72 contas com 31 bilhão, velho.
[1:54:43] Eu comprei do indiano lá do Instagram.
[1:54:45] O moleque tava feliz.
[1:54:47] Postando um story cheio de docinho,
[1:54:49] eu falei, caralho. E o dólar
[1:54:53] tava 6 reais, mano.
[1:54:55] Andei quadro 2K pro maluco.
[1:54:58] Sorteia. Que sorteio.
[1:55:00] Que, mano?
[1:55:02] Olha tudo que eu tô dando pra vocês.
[1:55:04] Vocês querem que sorteio, bagulho, né?
[1:55:06] Mano, vou sortear a pessoa pra
[1:55:08] me enfastinar minha casa, velho.
[1:55:10] Já faz uma semana que eu enfastinei.
[1:55:12] Quem vem?
[1:55:14] Estamos juntadas.
[1:55:19] Até mais pra isso.
[1:55:21] Caralho, com a madupa.
[1:55:23] Não vou trazer a madupa pra minha casa pra fazer
[1:55:25] faxina, cara.
[1:55:33] Não tem medo de morrer, mano.
[1:55:35] Mostra a aba de modelagem.
[1:55:37] É aqui, ó. Você joga um vídeo.
[1:55:44] Ele modela. Vocês querem uma avatar.
[1:55:46] Bota a gerar.
[1:55:48] Ele vai gerar basicamente igual
[1:55:50] o vídeo, tá ligado?
[1:55:52] Tá gostando de BH?
[1:55:54] Ainda não sai na rua em BH.
[1:55:56] Só sai pra comprar coisa.
[1:55:58] Já a adeira. Um fogão.
[1:56:00] Chegou hoje, fogão.
[1:56:02] Literalmente comprar coisa pra casa.
[1:56:04] Aí a BH é proibida de cortar o cabelo.
[1:56:06] Cara, não tive tempo de cortar o cabelo.
[1:56:08] Então, um mês e meio, quase dois.
[1:56:10] Sai pra academia. Hoje.
[1:56:12] E pro mercado, mano.
[1:56:14] Só pra comprar coisa pra casa e...
[1:56:16] O básico, tá ligado? Não conheço a cidade ainda.
[1:56:18] Caraca.
[1:56:23] Já foi no script art da apião?
[1:56:25] Ainda não.
[1:56:27] Eu tô no Santo da Lúcia, mano.
[1:56:29] Olha, eu vou mostrar pra vocês a situação, tá?
[1:56:31] Não podem contar pra ninguém.
[1:56:33] É a segredo nossa.
[1:56:35] Olha a situação do escritório.
[1:56:37] Segredo nossa, tá?
[1:56:39] Enquanto umas e gera aqui, a gente pode dar uma resenhada.
[1:56:41] Hoje tá tudo liberado.
[1:56:43] Olha o chão.
[1:56:48] Tudo jogado no chão, mano.
[1:56:50] A mesa aqui.
[1:56:52] E...
[1:56:54] Tudo jogado no chão, por enquanto.
[1:56:59] Vamos ter o nosso próprio discord ainda, não.
[1:57:01] Tá morando bem?
[1:57:03] Santo da Lúcia, bom?
[1:57:07] Moleque, vai ter...
[1:57:09] Vai ter umas plaquinhas...
[1:57:11] Muito legal aqui, que tá chegando, tá?
[1:57:13] Não vou contar ainda.
[1:57:15] Vai ser bom? Amém.
[1:57:17] Estou postando meus vídeos pelo Multiloguinho,
[1:57:19] postando Story pelo Guilherme, tudo com o mesmo proxy.
[1:57:21] Se é a mesma conta, tá tudo de boa.
[1:57:23] Vai morar aqui agora? Estou morando?
[1:57:25] As placas de Alamão.
[1:57:27] São as mesmas placas do MVM, aqui, ó.
[1:57:29] A gente vai ver o que é o MVM.
[1:57:31] A gente vai ver o MVM.
[1:57:35] São as mesmas placas do MVM, aqui, ó.
[1:57:37] Bateu 100K na app, você recebe
[1:57:52] esta plaquinha da MVM de 100 mil.
[1:57:54] Muito braba.
[1:57:56] Pláquinha pra quem fez a primeira venda?
[1:57:58] Não, mano.
[1:58:00] Começa na plaquinha de 100K.
[1:58:02] Aí você ganha a plaquinha de 100, 250,
[1:58:04] 50, 1 milhão.
[1:58:06] 5 milhões
[1:58:08] e 10 milhões.
[1:58:10] Como faz pra receber a minha, já batir?
[1:58:12] Você recebe ela, indo no evento.
[1:58:14] E aí, antes do evento, a gente salta
[1:58:16] um farmzinho.
[1:58:18] Essa senhora ainda vai esperar muito?
[1:58:20] Vai esperar, mano. E a de 50M
[1:58:22] ainda não temos. Edu teria mais de 100, hein.
[1:58:24] Eduardo Cardoso já vendeu mais de 100 milhões, mano.
[1:58:26] Esse aqui, ó.
[1:58:47] Esse aqui tem peso, tá?
[1:58:49] Mais peso que qualquer plaquinha.
[1:58:51] Coloca outra tela? Porquê?
[1:58:53] Isso aqui é insano.
[1:58:55] Isso aqui dá vontade de chorar, quando olha.
[1:59:01] E também tem os troféusinhos, né?
[1:59:03] Acima de 10 milhões, você recebe troféusinho.
[1:59:05] O Nick tem de 35 milhões.
[1:59:07] E o Edu tem de 100 e poucos, eu acho.
[1:59:09] Você já escreveu isso aqui?
[1:59:12] Gerente do ano?
[1:59:14] Dá pra ler não? É, eu vi depois, o Keik.
[1:59:24] Seus safados, fazendo...
[1:59:26] Fazendo quase chorar, mano.
[1:59:28] Você já escreveu, tá obrigado, Madu.
[1:59:37] Amém. Obrigado, Madu.
[1:59:41] Nick de 35M? É.
[1:59:43] Nick tem de 35... O Edu não sei se é de 50 ou de 100.
[1:59:45] Eu acho que é de 100, mano.
[1:59:47] O troféu.
[1:59:49] Eita porra.
[1:59:51] Batir um teclado.
[1:59:57] Meu Deus, era 80 contas na época.
[1:59:59] Quando você começou, o janeiro do ano passado.
[2:00:01] Mas...
[2:00:03] O... Ativou o Jundis Cájido.
[2:00:05] Eita.
[2:00:07] Valeu.
[2:00:09] Eu bati na Hotkey. Foi mal.
[2:00:11] Ape é um repraziado.
[2:00:13] A gente começou em...
[2:00:15] Maio desse ano.
[2:00:17] Mostraba de postagens, abre a postagem só pra...
[2:00:19] Você vê o desempenho das contas, tá?
[2:00:21] Tira daqui.
[2:00:23] Você vê as visualizações.
[2:00:25] Por mais vistos, por mais novos, postados, tá ligado?
[2:00:27] Isso aqui são contas testes, mano.
[2:00:29] Contas que eu... Aqueci mal,
[2:00:31] só tava testando se funcionava as coisas mesmo.
[2:00:33] Edu iniqução da Apion? Não.
[2:00:35] Edu iniqução de TikTok Shop.
[2:00:37] Isso, 5 do...
[2:00:44] Não, foi dia 5, acho, de Maio, não.
[2:00:46] 4 de Maio.
[2:00:48] Alguma dica pra realizar a primeira venda?
[2:00:50] Fazer o que a gente orienta nas caos.
[2:00:52] Se você ainda não fez a primeira venda
[2:00:54] e não assistiu o sprint que teve semana passada,
[2:00:56] recomendo muito que assista,
[2:00:58] porque...
[2:01:00] O sprint foi...
[2:01:02] Bom, game change era absurdo, né?
[2:01:04] Muita rapaziada, depois do sprint
[2:01:06] destravou, fez a primeira venda.
[2:01:08] Galera que tá com duas semanas de
[2:01:10] MVM, que entrou na black,
[2:01:12] já fez a primeira venda, teve o BH, mano.
[2:01:14] Olha aqui, BH Scale,
[2:01:16] ele entrou... Deixa eu...
[2:01:18] Eu fiz um post aqui sobre ele.
[2:01:20] Ele entrou na black friday, duas semanas atrás.
[2:01:22] Cadê? Cadê? Cadê?
[2:01:25] Ah, onde que eu fiz?
[2:01:27] Aqui, olha. E ele já fez R$700 no dia, mano.
[2:01:29] Pós sprint, tá ligado?
[2:01:32] Então, mano,
[2:01:34] vejam o sprint aí, apliquem.
[2:01:36] Mas não só assistam.
[2:01:38] Assistam, pô, querendo entender mesmo, assistam com foco.
[2:01:40] Não assiste, tipo, cheio de...
[2:01:42] Familiar na sala, familiar gritando,
[2:01:44] cachorro pulando teu colo...
[2:01:48] Em janeiro do ano passado, Benedita,
[2:01:50] eu comecei do zero com o TikTok
[2:01:52] monetização nos Estados Unidos.
[2:01:54] E aí eu fiz monetização
[2:01:56] até...
[2:01:58] Quando foi? Até março.
[2:02:00] Ah, março para abril, mais ou menos.
[2:02:02] Do... desse ano.
[2:02:04] E aí, vieram com o projeto da Appian.
[2:02:06] Aí, tipo, o Marci abriu, eu ainda estava
[2:02:08] fazendo monetização ali, mas abriu foi
[2:02:10] quando eu já comecei a...
[2:02:12] alargar da monetização.
[2:02:14] Porque eu estava entrando na Appian, eu estava tentando
[2:02:16] vai-me dar a Appian.
[2:02:18] Aí, tipo, o Marci abriu,
[2:02:20] foi mais fazendo o Appian do que monetização.
[2:02:22] Mais procurando coisas,
[2:02:24] e abriu mais executando.
[2:02:28] Então, de Appian, o tamanho dele de março,
[2:02:30] basicamente, metade de março,
[2:02:32] consegue, Rob.
[2:02:36] Vamos antes de você fazer uma monetização nos Estados Unidos.
[2:02:38] Não pense em voltar com uma monetização,
[2:02:46] nem fudendo!
[2:02:48] Ah, moleque, nós temos Appian, filho.
[2:02:50] Ah, não. Eu quero que...
[2:02:52] Pô, não quero que monetização se foda.
[2:02:54] Eu não faço TikTok Shop, não quero que se foda,
[2:02:56] porque é um negócio muito bom, e nossos amigos fazem.
[2:02:58] Então, não vou falarmos de TikTok Shop.
[2:03:00] Não vou falar de TikTok Shop.
[2:03:02] Mas eu quero que monetização se foda, mano.
[2:03:04] Você acha que eu vou lá me fudei com TikTok?
[2:03:06] Me dando violação, mano.
[2:03:08] Em fevereiro, eu perdi...
[2:03:10] Contas... Eu perdi quantos...
[2:03:12] Sei lá quantos contas eu fui, mano.
[2:03:14] Perdi 9, 10 contas ali, mano.
[2:03:16] Somando elas, dava 34 mil reais
[2:03:18] de saldo, tá ligado?
[2:03:20] Que tinha para receber.
[2:03:22] Eu perdi no dia 14, e pagava no dia 15.
[2:03:24] Fora o valor de contas, mano.
[2:03:26] Deu mais de 40 mil reais perdido por causa de conta, mano.
[2:03:28] Do TikTok.
[2:03:30] Essa porra de TikTok, mano. É fácil fazer dinheiro, mas eles tiram tudo de tu.
[2:03:32] Eu tenho uns 200 e poucos mil reais no TikTok, mano.
[2:03:36] Tipo que me tiraram, tá ligado?
[2:03:38] De violação, quanto é caindo, quanto é banindo.
[2:03:42] E aqui, mano, tô fazendo Apple.
[2:03:44] Porra, o melhor lugar do mundo, velho.
[2:03:46] O nosso dinheiro não perde.
[2:03:49] Conta é muito mais difícil de cair.
[2:03:51] Se você fizer isolamento direitinho, tudo certinho,
[2:03:53] tá quanto não vai cair.
[2:03:55] Sabe que vai ficar pronta?
[2:03:57] Só 11h da noite, velho.
[2:04:01] Mas eu tô gostando de ficar aqui falando com vocês.
[2:04:03] Porque você não tá no ranking, porque eu estaria.
[2:04:13] Sou mentor.
[2:04:17] Quando o Cloud Code não resolve, você recorre aqui.
[2:04:19] É, mano, o escartava só...
[2:04:30] Só foco, né?
[2:04:32] Toma a invância, cara. Já tentei estar lá, mas não fez efeito em mim.
[2:04:38] Sabe dizer como está vendo o Ryzele?
[2:04:40] Boas. Não tenho, tipo, tanta métrica ainda,
[2:04:42] mas tá indo, mano.
[2:04:44] O que que vai falar?
[2:04:46] Aqui, ó, qual o primeiro passo para a Iniciente?
[2:04:48] Primeiro passo para a Iniciente,
[2:04:50] você vai ver as aulas gravadas da área de membros.
[2:04:54] Aqui, ó, membros.mvmcrepes.com.
[2:04:56] Você vai começar por essas aulas aqui.
[2:04:58] MVM Legacy, mais rápido.
[2:05:00] Vai assistir todas.
[2:05:04] Ok? Assisteu tudo.
[2:05:06] Você vai entrar na central MVM.
[2:05:08] Deixa eu ver se estou como...
[2:05:10] Não posso fazer essas coisas aqui, não.
[2:05:12] Demanda aluno.
[2:05:14] Vai entrar aqui.
[2:05:16] Na central MVM, entrou na central MVM,
[2:05:18] você vai clicar em Appian Materiais.
[2:05:20] Clicando aqui.
[2:05:22] Você terá todo o material do Sprint
[2:05:25] realizado semana passada.
[2:05:27] Então você vai clicar aqui em Sprint
[2:05:29] e vai assistir essas aulas.
[2:05:31] Os slides estão aqui, se você quiser acompanhar.
[2:05:33] E o link da aula,
[2:05:35] é só clicar em assista aula aqui.
[2:05:37] Vai direto para o link da aula.
[2:05:41] Pesquisa do mapa mental.
[2:05:43] Você vem aqui no mapa mental, aulas ao vivo.
[2:05:45] Deixa tirar essa esquina da tela.
[2:05:47] Eita porra,
[2:05:49] o que eu fiz abrir um rendinho, um dream face do nada?
[2:05:53] Sai.
[2:05:55] Você vai clicar aqui no mapa mental,
[2:05:57] vai clicar aqui em Summário.
[2:06:01] Aqui no Summário você pode pesquisar os termos que você quiser.
[2:06:03] Beleza?
[2:06:05] Onde está o slide?
[2:06:07] O que é o app?
[2:06:09] Aqui no central app, Sprint.
[2:06:11] Clicou aqui.
[2:06:13] Abril slide.
[2:06:17] Perdeu a recomendação alguma página sua?
[2:06:24] O que eu não perdi?
[2:06:29] 20 de cada rede.
[2:06:31] Não rodando, rodando 100%.
[2:06:33] Algumas não estão com a consistência total
[2:06:35] porque tem que faltar do tempo.
[2:06:37] Mas há 20 por aí.
[2:06:39] Qual o tempo mais de um verfor de Facebook?
[2:06:41] Não existe isso.
[2:06:43] Game changer.
[2:06:56] Posso começar já aplicando tudo como se fosse rise?
[2:06:58] Pode.
[2:07:00] Qual o gasto mensal com ferramenta em média?
[2:07:02] Depende muito da ferramenta que você vai usar.
[2:07:04] Se você for seguir a estratégia que eu mostrei hoje na calva
[2:07:06] você vai gastar 100 reais de cloud.
[2:07:10] Game changer.
[2:07:12] Mano, eu vou fazer um destaque ainda lá no Instagram
[2:07:16] com todos os repostes dessa calma.
[2:07:18] Que mais temos de dúvidas?
[2:07:38] Assinei cloud hoje com a união de tokens dele.
[2:07:43] Mano, se eu usei ele gastando.
[2:07:45] Vou te dar um minitutorial de cloud aqui.
[2:07:47] Minitutorials de cloud, rapaziada.
[2:07:49] Caramba, esse bagulho não sai da tela?
[2:07:51] Vou estar para cá.
[2:07:55] Vou no code.
[2:07:57] Você vai instalar o app do cloud no teu PC.
[2:08:01] Isso é o cloud chat.
[2:08:03] E junto com ele tem o cloud...
[2:08:05] Cara, eu esqueci o nome do bagulho.
[2:08:07] Co-work, que pode mexer no teu PC também.
[2:08:09] E aqui tem o cloud code.
[2:08:11] Você pode mexer no seu PC também.
[2:08:13] E aqui tem o cloud code.
[2:08:15] Você pode mexer no seu PC também.
[2:08:17] E aqui tem o cloud code.
[2:08:19] Vou deixar isso aqui.
[2:08:21] Abre um bagulho novo.
[2:08:25] Beleza. Aqui você tem alguns modelos.
[2:08:27] Opus, Fable, Sonet, High-Q.
[2:08:29] Vocês nunca vão usar o Fable.
[2:08:31] Nunca.
[2:08:33] Não tem necessidade para usar o Fable.
[2:08:35] O que vocês vão usar?
[2:08:37] Sonet 5.5.
[2:08:39] Pode usar o esforço no médio ou no alto.
[2:08:41] Geralmente eu uso no médio.
[2:08:43] Mas vocês não vão existir motivos para usar o Fable.
[2:08:45] Não vai existir motivos para usar o extra e o max.
[2:08:47] No que a gente faz.
[2:08:49] Caso você queira alguma coisa mais detalhadinha.
[2:08:51] Você vai usar o opus 5.5
[2:08:53] no máximo no alto.
[2:08:55] Beleza?
[2:08:57] Cara, porque a gente faz aqui
[2:08:59] de avatar GA e tudo mais?
[2:09:01] Não está criando programa.
[2:09:03] Não está criando nada.
[2:09:05] Você vai usar no máximo o opus no extra.
[2:09:07] E aí você vai economizar tokens.
[2:09:09] Por que você não vai usar o Fable?
[2:09:11] Porque se você usar o Fable, mano...
[2:09:13] 5 horas usando o Fable
[2:09:15] ele já vai consumir...
[2:09:17] Cadê...
[2:09:19] Todo o limite da semana de Fable
[2:09:21] e vai também
[2:09:23] consumir metade da semana.
[2:09:25] E o reset é todo domingo.
[2:09:27] Inclusive,
[2:09:29] como eu estou usando pouco, eu consegui fazer o downgrade
[2:09:31] do Ultra para o max.
[2:09:33] Mas logo, logo eu vou ter que voltar para o Ultra.
[2:09:35] Esse mês aqui eu economizei 5.
[2:09:37] Contingência.
[2:09:41] Quando dá check point, o que é check point?
[2:09:43] O Iva.
[2:09:45] Sim, vai estar na gravação também.
[2:09:47] Tem problema da acessa localização do Insta?
[2:09:49] Não, você está rodando tudo certinho, tudo desalado direitinho.
[2:09:51] Aí aqui o safado pegou um gerão take no flow.
[2:09:57] Sapeca.
[2:09:59] Eita, que aveta demorada.
[2:10:01] É muito take, né mano?
[2:10:07] Tinha que ter...
[2:10:09] Caralho!
[2:10:11] Tinha que ter cortado na metade.
[2:10:17] É porque já são 3 horas de calma.
[2:10:19] Tem 400, opa.
[2:10:21] Que já são 3 horas e 20 de calma.
[2:10:24] Não, 2 horas e 20, desculpa.
[2:10:26] Fiz.
[2:10:35] Dá para colocar o downgrade do Cloud?
[2:10:37] Não.
[2:10:39] Quando esse vídeo dessa velha está gerando 26?
[2:10:41] Por isso que eu falei, mano.
[2:10:43] Isso aqui é para vocês deixarem...
[2:10:45] Em segundo plano.
[2:10:47] Para vocês deixarem em segundo plano,
[2:10:49] enquanto vocês fazem outra coisa, entendeu?
[2:10:51] É, e olha, ele está gerando várias vezes aqui.
[2:10:53] Deu erro, o editor gera de novo, entendeu?
[2:10:55] Por enquanto não dá para fazer essas alterações de legenda?
[2:10:59] Não, mano.
[2:11:01] Não tem errado que essa geração de celular?
[2:11:03] Não.
[2:11:05] Ela está se gravando.
[2:11:07] A lá em fluência.
[2:11:09] Exatamente, ou quando vai dormir.
[2:11:11] Mano, olha.
[2:11:13] Um take de 9, um take de 10,
[2:11:15] um take de 100, um take de 7,
[2:11:17] um de 7, um de 8.
[2:11:19] Mas lá.
[2:11:21] Eu acho que já dá para liberar vocês.
[2:11:23] O meu arroba do MVM e o Dapp.
[2:11:27] Já dá para liberar vocês, rapaziada.
[2:11:29] Não precisa instalar o Chrome,
[2:11:31] não precisa. Ele faz tudo.
[2:11:33] Já dá para liberar vocês porque, mano,
[2:11:35] já mostrei os vídeos que gera, tá ligado?
[2:11:37] Vocês já entenderam tudo.
[2:11:39] Faz um resumo aí.
[2:11:41] Cara, basicamente, você vai instalar essa ferramenta,
[2:11:43] vai clicar em começar,
[2:11:45] e aqui estarão todos os passos que você precisa.
[2:11:47] Você vai entrar no Cloud,
[2:11:49] ou no anti-gravity, e se quiser usar os dois, pode também.
[2:11:51] Mas geralmente melhor o Cloud.
[2:11:53] Vai colocar as chaves API da assembly.ai,
[2:11:55] que eu mostrei no início da aula.
[2:11:57] Vai conectar quantas contas do Googleflow você tiver,
[2:11:59] para gerar imagens.
[2:12:01] Vai conectar quantas contas do Muzil você tiver,
[2:12:03] para gerar vídeos.
[2:12:05] E depois vai botar o Blueprint ou o teu avatar,
[2:12:07] e vai na aba de meu roteiro.
[2:12:09] Vai jogar um roteiro e vai gerar com o avatar
[2:12:11] que você quiser.
[2:12:13] Beleza? Fechou.
[2:12:18] E agora, W.
[2:12:20] Muito W, muito W, muito W.
[2:12:22] Mais da mais W aí, tá pouco?
[2:12:24] Tá pouco, tá pouco, tá pouco. Quero mais.
[2:12:26] Quero mais, quero mais, quero mais.
[2:12:28] Tá travando os W aí.
[2:12:34] Mais, mais, mais, cadê?
[2:12:36] Aí sim fica bom.
[2:12:38] Assim fica bom.
[2:12:40] Valeu rapaziada, em breve,
[2:12:42] o ferramento estará na mão de vocês.
[2:12:44] Beleza?
[2:12:46] Vamos, tipo,
[2:12:48] buildando ela junto,
[2:12:50] construindo ela juntos, porque
[2:12:52] bugs vão aparecer, e aí vocês vão reportando bugs,
[2:12:54] e a gente vai arrumando. Fechou?
[2:12:56] Boa noite, rapaziada, um prazer estar com vocês.
[2:12:58] Sempre muito bom.
[2:13:00] E é nois. Amanhã,
[2:13:02] 7 da noite?
[2:13:04] 7 da noite ou 8 da noite?
[2:13:06] Deixa eu conferir.
[2:13:08] Amanhã, amanhã, amanhã,
[2:13:12] 19 horas, 7 da noite,
[2:13:14] calzinha com Alan Nicolas. Fechou?
[2:13:16] O bicho é brabo. Valeu, rapaziada.
[2:13:18] Boa noite, estamos juntos.
[2:13:20] Sempre um prazer estar aqui.
[2:13:22] E depois, quarta-feira, tem que alcançar comigo de novo.
[2:13:24] Valeu, é nois.
