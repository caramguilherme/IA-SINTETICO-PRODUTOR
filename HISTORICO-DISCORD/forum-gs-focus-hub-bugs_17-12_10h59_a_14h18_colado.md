# Fórum "GS FOCUS HUB" (bugs), 17/12/2026, de ~10h59 a 14h18: o trecho colado pelo aluno em 17/12 ~14h35, sem palavras dele

Texto igual ao colado (a 1ª linha veio sem o autor e sem a hora).

1. O meu não é MAC e tb deu esse erro. O que notei é que os videos estão no Muse , mas não veio para o Focus. Não estão com erros para serem descartados.  Aparece no focus que tem 3 / 12 videos gerados, mas quando entra no muse estão todos lá. Fui perceber isso depois de colocar mais contas do Muse para continuar e mesmo assim os videos não aparecerem e dar erro
2. Tatíani Vicente — 10:59
@Gustavo Alves ⛩ esse aqui é meu notebook a ferramenta fica rodando e não gera video, mas acredito agora ser por capacidade da maquina mesmo, o que fazer, só comprando outro? :sweat_smile: 
3. Mukai.MvM [MVM],  — 11:01
To instalando agora o Fucus Hub no meu Macbook! @Gustavo Alves ⛩ ; se eu quiser instalar ele em um outro notebook Windows com Ryzen 5 que tenho parado aqui em casa! Da pra usar os 2 juntos? Claro criando contas diferentes e pra trabalhar com ambos ao mesmo tempo pra potencializar a criação dos vídeos????
4. Pedro Franchin [MVM],  — 11:05
Sim kkk
5. Camila Oliveira — 11:18
Aqui eu notei que ele está pedindo para vários chats ao mesmo tempo gerar o mesmo vídeo, principalmente se for uma cena que dá erro na primeira vez, aí ele coloca todas as contas Muse disponíveis para gerar a mesma cena repetida e quando ela fica pronta ele não consegue ler e adicionar
6.  [MVM], 
Leidi — 11:20
Mudou quanto? deu para rodar mais de 15 vídeos no dia?
7. Cassia Y — 11:28
Gus, dá uma olhada, isso está acontecendo em inúmeras contas minhas. O Muse se recusa a fazer o vídeo, mesmo a conta não tendo usado nada do limite.
8. Abri outra guia e consegui convencer ele a fazer
9. Lorena Nunes — 12:22
Galera, com essa nova atualização, 9 contas do muse da pra fazer uns 6 vídeos por dia?
10. Alexandre Rocha — 12:25
@Gustavo Alves ⛩ foi atualizado o GS FOCUS HUB para o MAC? Quando tem atualização tenho que reinstalar?
11. Alexandre Rocha — 12:28
@Lorena Nunes Como instalou a atualização? Onde baixa ?
12. Lorena Nunes — 12:34
Tem um canal aqui no Discord com o link e tem uma aula ao vivo ensinando o passo a passo
13. Alexandre Rocha — 12:38
Eita podria informar qual chat ? @Lorena Nunes  procurei aqui e não achei
14. Pedro⚡ — 12:46
boa tarde, pessoal! 

Como está saindo o vídeo de vocês, falo em relação a consistência do avatar... Ainda com muitas alterações?
15. Lorena Nunes — 12:47
⁠🔥︱gs-focus-hub
16. Guilherme [MVM],  — 12:51
cada conta muse é 12 takes na semana kkkk
17. eu fiz umas conta aqui, vai conta do muse pra caramba
18. pra bancar uns 10/15 videos por dia
19. papo de 80/100 contas
20. depende mto da sua copy tb, quantos takes seus videos tem, etc
21. Lorena Nunes — 12:52
Eita, muita conta hein 
22. Caraca
23. Lorena Nunes — 12:59
Será que se assinar o plano o limite aumenta? Vou pergunta no chat do muse
24. Gustavo Alves ⛩ [MVM], AP — 13:10
ele atualiza automaticamente
25. Gustavo Alves ⛩ [MVM], AP — 13:11
s
26.  [MVM], 
Gustavo Alves ⛩ [MVM], AP — 13:11
pode
27. Murilo Miranda - PaidoNaran — 13:38
depende do tamanho do video eu acho, aqui testei no muse com apenas uma conta fora do hub, gerou 13 cenas de 10s, copy de 1min+, por regra interna ele gera até 6 blocos por mensagem, então aqui ele gerou 13 takes e deu a mensagem de limite semanal "You’ve reached your weekly video generation limit. Upgrade now to create more videos."
28. Murilo Miranda - PaidoNaran — 13:39
aparentemente sim
29. Lorena Nunes — 13:45
Pouco né? Eu consegui criar 9 contas, não vai dá pra brincar muito não rs
30. Murilo Miranda - PaidoNaran — 13:49
já era o esperado, tio zuck ativou dopamina máxima e ainda lançou o 2 praticamente obrigando a assinar o plano agora, dependendo do limite de videos até vale, problema q nem diz isso
31. Lorena Nunes — 13:50
Pois é, assinamos meio que no escuro, eu até perguntei no chat deles mesmo, mais não informaram o limite do plano pago não
32. Murilo Miranda - PaidoNaran — 13:56
nem o Muse sabe explicar isso direito, a facada foi semanal
33. Gustavo Alves ⛩ [MVM], AP — 14:05
@Camila Oliveira (1 cena gastando 3 contas do Muse e demorando horas; o mesmo vídeo pedido em vários chats) Achei a causa no seu log. O Muse respondia "estou fazendo o vídeo, mando assim que ficar pronto" e parava. O vídeo só aparecia na conversa quando chegava outra mensagem, às vezes 30 a 50 minutos depois. O app desistia antes, pedia a mesma cena em outra conta e pagava de novo. Arrumei

@Thais Rocha  (vídeos prontos no Muse que não vinham para o Focus, 3/12) Era isso também: os vídeos ficavam prontos no Muse depois que o app já tinha desistido deles. A atualização nova espera mais e pergunta ao Muse pelo vídeo antes de pedir outro. Os que ficaram só no Muse o app não traz de volta: em Produção, no vídeo, clica em Produzir até o fim e ele faz as cenas que faltam.

@Lucas Ramos  ("o vídeo não apareceu em 4 min", a noite toda em 24%) Mesma causa da Camila. A 1.0.38 espera o Muse (até 10 minutos quando ele está gerando), pergunta pelo vídeo quando o Muse para no meio e não fica pedindo a mesma cena em outra conta.

@Cassia Y  (o Muse recusa mesmo sem ter usado o limite) Esse aviso ("Video generation isn't available for this account right now") não é o limite da semana. É o sistema do Muse travando vídeo naquela conta por um tempo, antes de gerar: o próprio Muse diz isso no seu print. Nas contas que vi, a trava durou de alguns minutos a mais de meia hora, e depois o vídeo saiu normal na mesma conta. Na atualização nova o app deixa essa conta descansar 30 minutos e segue nas outras; se ela travar de novo logo depois, descansa mais. Em Ajustes → Contas do Muse aparece "travada pelo Muse até" e a hora.

@Felipe e Camilla  (pasta rejeitados) Sim, é normal. Ali ficam os takes que a conferência do app reprovou ou trocou por um melhor, e prints de erro. Pode apagar quando o vídeo estiver pronto, se quiser espaço.

@Tatíani Vicente (notebook com 3,7 GB, "fica rodando e não gera") Com 3,7 GB não dá para rodar bem: o Windows sozinho usa uns 3 GB e cada Chrome do Flow e do Muse precisa de uns 0,8 GB. Por isso ele fica rodando e o vídeo não sai. O recomendado é 8 GB de memória ou mais. Enquanto isso, feche tudo que não for o app enquanto ele trabalha. Na 1.0.38, em Ajustes → Este computador, o app avisa quando a memória é pouca.
@Cristiane Mesquita  (quanto de memória, HD e processador) Memória: 8 GB ou mais. O seu tem 7,9 GB, mas no print só 0,7 GB estavam livres: feche os outros programas enquanto o app trabalha. Disco: o app instalado ocupa uns 2 GB e cada vídeo uns 150 MB de arquivos de trabalho, então deixe pelo menos 10 GB livres. Em Ajustes → Este computador o app mede o seu PC e diz quantas contas aguenta ao mesmo tempo. Sobre "Imagens no Flow: faltaram 5 de 5": a versão nova mostra o motivo na tela. Se parar de novo, me manda o print e o log.
34. Cristiane Mesquita — 14:05
Gustavo me ajuda com o meu BO
35. Cassia Y — 14:18
Cristiane, posso estar enganada, mas acho que talvez seja seu computador. Aí no seu print mostra o quanto ele tem de memória e processador e talvez ele esteja sofrendo um pouquinho para tentar rodar o app.... Talvez eu esteja enganada, mas acho difícil vc conseguir rodar nele. Acho que um de 16GB de memória e talvez outro processador já ajudaria
