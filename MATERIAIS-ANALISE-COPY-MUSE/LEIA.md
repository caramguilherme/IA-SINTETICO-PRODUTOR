# A análise de copy pelo Muse (06/12/2026)

> **O pedido do aluno (06/12 ~17h12):** "O muse chegou no Brasil, e eu criei uma conta, diferente da conta que eu uso pra gerar videos e imagens da Nora. Dei um breve resumo pra ele do projeto, igual eu fiz com o chat gpt, e agora eu quero que vc gere um documento/resposta pra mandar pra ele, com dados, metricas, as copys que aprovamos e que estao no painel, os hooks, as regras dos hooks, que sao em 4/5 videos, tudo tudo. Me manda tudo que da pra poder enviar pra ele, que quero ver o que ele responde sobre."

## O que tem nesta pasta
- **`CONVERSA-MUSE-06-12.md`:** a conversa inteira do aluno com o Muse, como ele colou (~17h19), sem mudar nada.
- **`RESPOSTA-MUSE-07-12-CONVERSA.md`** (07/12 ~10h52): a conversa inteira de novo, como o aluno colou, até a resposta do Muse ao texto 2: o documento de 06/12 ~17h57, a análise dele, a semana de 07 a 13/12, a 1ª correção (06/12 ~22h37), a conversa sobre os horários e o texto 2 (07/12 ~10h46). Os documentos do Muse chegam depois, em `RESPOSTA-MUSE-07-12-DOCUMENTOS/`; a conferência, só com o "terminei, pode responder".
- **`RESPOSTA-MUSE-07-12-CONVERSA-1b.md`** (07/12 ~14h33): a parte da conversa que fica entre a 1 e a 2, como o aluno colou: os 2 Looms do Iorhan que ele mandou ao Muse (o Muse escreveu "Wendi"; o aluno corrigiu), o login no Loom, o resumo das aulas, as notas AIDA que o Muse deu às próprias copies e as 6 copies de venda reescritas. A ordem da conversa é 1, 1b e 2.
- **`RESPOSTA-MUSE-07-12-CONVERSA-2.md`** (07/12 ~14h31): a parte 2 da conversa, como o aluno colou (só o código do login saiu): de 12h30 de 07/12 em diante, os 5 Reels de alunos que ele mandou ao Muse, o login no Instagram, a análise e as 2 correções dele (o hook de vários clipes e o riser), a copy da maioria contra a copy nova e o Felps. Os documentos chegam depois, em `RESPOSTA-MUSE-07-12-DOCUMENTOS/`.
- **`RESPOSTA-MUSE-07-12-CONVERSA-3.md`** (07/12 ~14h49): a parte 3 da conversa, como o aluno colou: a mensagem do Muse das 14h42, com o roteiro da noite de 07/12 (o nora92 silencioso às 22h × o J-cut à 01h, o Story, a copy nova e o hook de 5 clipes) e a pergunta dos horários do aq03 e do aq06.
- **`CORRECAO-AO-MUSE-06-12.md`** (06/12 ~22h40; o texto 2 em 07/12 ~10h): os erros de fato do documento (erro meu), com a linha e a fonte de cada um, e o texto da correção para colar no Muse. **Vale o texto 2** (entre os marcadores `COLAR-2`): o 1º, de 06/12, também tinha erros (a 2ª conferência, linhas 22 a 36 da tabela).
- **`CORRECAO-AO-MUSE-06-12-FONTES.md`** (07/12): o arquivo de conferência do texto 2 (regra 1.9b): a fonte de cada linha (o trecho copiado igual, a linha da planilha, a conta ou a contagem). A conferência: `python3 -I ferramentas-painel/conferir_fatos.py MATERIAIS-ANALISE-COPY-MUSE/CORRECAO-AO-MUSE-06-12.md --entre "COLAR-2: início" "COLAR-2: fim" --mutar`.
- **`BRIEFING-PARA-O-MUSE-FONTES.md`** (07/12): o arquivo de conferência do documento (regra 1.9b). Por enquanto, só as 4 regiões (as 2 copies e a tabela, geradas; a seção 17, o pedido), sem as entradas: o gerador recusa até a fonte de cada linha entrar.
- **`BRIEFING-PARA-O-MUSE-06-12.md`** (~170 KB, 33 mil palavras): o documento que o aluno mandou ao Muse em 06/12, com erros de fato (o aviso no topo); fica como foi mandado e nunca é reescrito.
- **`BRIEFING-PARA-O-MUSE-06-12-PARTE-1-DE-3.md` a `-PARTE-3-DE-3.md`:** o mesmo documento em 3 partes (~65, ~54 e ~51 KB). São a reserva, se o Muse cortar ou não aceitar o arquivo inteiro. A 1ª vai até a seção 8, a 2ª é a seção 9 e a 3ª vai da 10 ao fim. Cada parte diz no topo se é para esperar ou para responder.
- **O gerador:** `ferramentas-painel/dia-0312/build_briefing_muse.py`, com o texto fixo em `ferramentas-painel/dia-0312/briefing_muse_modelo.md`.
  - As copies, os hooks, as legendas e o story saem dos geradores dos painéis (`build_mineracao_0312.py` e `build_aquecimento_0312.py`). O que está no documento é o que está no painel; se um painel mudar, rodar o gerador de novo.
  - As seções que não mudaram desde 05/12 (o funil, os testes, a mineração de 03/12, a pesquisa oficial, as aulas) vinham do `MATERIAIS-ANALISE-COPY-OUTRA-IA/PROMPT-ANALISE-COPY-05-12.md`, um texto meu para outra IA, que não vale como fonte (regra 1.9b, b). **Desde 07/12 ~10h05, elas estão no próprio `briefing_muse_modelo.md`**, e o gerador não lê mais o texto de 05/12.
  - **A trava (desde 07/12):** o gerador só grava o `BRIEFING-PARA-O-MUSE.md` (e as 3 partes) se o `conferir_fatos.conferir()` passar com o `BRIEFING-PARA-O-MUSE-FONTES.md` (com o `--mutar`). Sem passar, sai só o `RASCUNHO-NAO-MANDAR-BRIEFING-PARA-O-MUSE.md`, que está no `.gitignore` e não vai para o Muse. O `BRIEFING-PARA-O-MUSE-06-12.md` (o que foi mandado) nunca é reescrito.
  - A tabela de todos os posts (seção 5.4, 135 linhas) sai do `METRICAS-NORA.csv`.

## O que a conversa trouxe (o que o Muse já sabe)
- **O que o aluno contou:** 1 venda "em noventa vídeos"; 40% a 50% aos 3 s e 3% a 4% no fim; menos de mil views ("o meu máximo no Instagram foi tipo mil e poucas"); os hooks de 5 a 6 s montados de 4 ou 5 vídeos, com 1 a 1,5 s de cada; o riser no hook e os sons no meio; R$ 80 por venda e a meta de 40 vendas, ~R$ 3.200 por mês; os países Tier 1 e as mulheres de 45+; "Eu não quero nada genérico".
- **O que o Muse respondeu:** pediu tudo (o briefing, as regras, as aulas de AIDA, os prompts de copy, as métricas e as copies), "como arquivo ou colado no chat". Vai diagnosticar os 3 s e a queda e reescrever cada copy em AIDA. A leitura dele do hook: "uma ação incompleta", e o ponto crítico é a 1ª frase não quebrar a tensão.

## O que o documento tem
- **0 e 0b:** quem ele é, o problema e os 5 pedidos; e os números exatos do que o aluno disse no chat (seção abaixo).
- **1 a 4:** o projeto, o funil, as regras de 06/12 (onde a copy tem que caber) e os números do funil (cliques, checkouts, a venda).
- **5:** os recordes, as curvas de retenção, a leitura pelo método da aula 5 do sprint e a tabela dos 135 posts.
- **6 e 7:** o mapa do que já foi testado e as 2 minerações de dezembro (a de 03/12, das cenas, e a dos 26 hooks de 05/12, com os sons).
- **8:** as regras do hook visual (as 2 perguntas do aluno, os 4 ou 5 clipes, o corte em J) e dos sons; o texto do topo em aberto.
- **9:** os 13 painéis de 06/12, palavra por palavra: os 6 de venda (o hook plano a plano, o texto do topo, os sons, a fala do Insta e do Face, a montagem, as legendas, o comentário e o story) e os 7 aquecimentos; e o corpo da maioria do nora81, do nora76-FACE e do nora77-FACE, para comparar.
- **10:** os 4 últimos postados (o nora90, o nora91, o aq01 e o aq02), com os números e a fala.
- **11 a 15:** as 7 rodadas da outra IA, a pesquisa oficial, as 5 aulas do sprint, as 12 aulas de copy e a aula do copywriter com os 4 prompts e o swipe file.
- **16:** as 9 tensões que eu quero que ele pese (a copy nova × o mercado, o texto do topo com dinheiro, o engajamento sem pedido, o hook antes da fala, a duração, o Face, o story, o público e os aquecimentos).
- **17:** o formato da resposta (as partes A a H: o diagnóstico, os 6 de venda com nota e reescrita, os aquecimentos, o Face, o story, 10 hooks novos, o plano de 7 dias, o manter, ajustar e parar).

## Os números do chat, conferidos (vão na seção 0b)
- **"Uma venda em noventa vídeos":** 1 venda (25/11 00h35, US$ 13,70 = R$ 80,78, do Face). O perfil tem 95 posts; vídeos de venda deste funil no Insta, desde 27/10, são 58, mais os 2 aquecimentos.
- **"Mil e poucas":** o falado de mais views no Insta é o nora49 (2.043); o maior de todos é o nora45 (3.742, só texto, com 20% de Índia); desde 11/11, só o nora81 passou de mil (1.410). No Face: o nora76-FACE (4.531), o nora55 (4.243) e o nora77-FACE (3.650).
- **"Vídeos bem curtos, mais de aquecimento":** os curtos de mais de mil foram os de texto, o nora64 (2.204) e o ini1811 (1.705), quase todos com muita Índia. Os 2 aquecimentos de dezembro ficaram abaixo de mil (622 e 577), mas distribuíram 3 a 4 vezes mais que o nora91 (139).
- **"40, 50% aos 3 s; 3, 4% no fim":** nos 5 de dezembro com leitura, 30% a 58% aos 3 s e 13% a 32% aos 8 s; nos de venda, 1% a 3% aos 60 s.
- **"R$ 3.200":** 40 × R$ 80,78 = ~R$ 3.230; pela régua oficial (~330 cliques por venda), ~13.200 cliques; pelo aviso de 11/11 (0,8% a 1,2%), ~3.300 a 5.000. De 27/10 a 25/11, a Nora teve ~75 cliques.

## O que ficou fora, e por quê
**O Muse é da Meta** (`FATOS-DO-ALUNO.md`, 18/11; regra 2.8 do `REGRAS-DA-NORA.md`: a conta do Muse isolada de tudo o que é da Nora e do aluno na Meta). A conta nova é de outro e-mail, mas é a mesma empresa que tem o Insta e a Página da Nora. Por isso o documento não leva:
- o @ e o nome completo da Nora, o nome da Página, o celular na nuvem e a proxy;
- a outra conta do Muse (a da produção) e os tokens dela;
- os links do funil, os nomes da rede de afiliados, do app e do curso, os nomes dos professores, o do aluno e os de outros alunos e contas;
- nenhum sinal de que os vídeos saem do Muse: no documento, "a ferramenta de vídeo". "Muse" aparece só no cabeçalho, que fala com ele.

A trava está no gerador (a lista `PROIBIDO` e as palavras com maiúscula): o documento não sai se um desses aparecer. O que ficou é o que serve para a análise: os números, as copies, os hooks, as regras e as aulas (pelo conteúdo, sem o nome de quem deu).

## O que não deu para fazer
- **Os números de cada vídeo da mineração de 05/12** (views, data) não vieram, só os arquivos: o documento diz isso na seção 7.2.
- **A copy nova não tem nenhum número:** nenhum dos 13 painéis foi ao ar. O documento diz isso nas seções 6, 9 e 16.

## Erro meu: o documento foi mandado com erros de fato (06/12 ~22h40)
- **Como apareceu:** o aluno perguntou "o hook visual do tsunami tinha fala durante ele?". Não tinha: era mudo (~8 s em 2 clipes, só com o som e o texto na tela; a fala vinha depois do corte). O documento dizia "um evento visual com a fala por cima".
- **A conferência:** linha por linha, contra a planilha, a biblioteca de takes e as transcrições, nas seções 0 a 8, 10 a 12, 16 e 17. São 21 pontos, com a linha e a fonte de cada um, em `CORRECAO-AO-MUSE-06-12.md`. Os que mais pesam na análise dele:
  - o tsunami era mudo;
  - os hooks mudos antes da fala já foram ao ar de 13 a 20/11;
  - o pacote do nora81 saiu da faixa 3 vezes, e o Insta travou a partir de 29/11;
  - a regra dos compartilhamentos e salvos caiu;
  - a loteria não está "nas 2 minerações inteiras" nem no nora81;
  - o hook mostra dinheiro em 5 dos 6, com 4 ou 5 clipes;
  - o Face está entre 52 e 292 desde 28/11;
  - o pedido dos aquecimentos começa aos 18 e 19 s.
- **Por quê:** a frase do tsunami veio do texto da outra IA de 05/12 ("evento visual + fala"), escrito de memória. No documento, eu conferi só os números do chat e as copies dos painéis; o histórico veio do texto de 05/12 e dos meus resumos, sem a planilha. Quebrei a regra 0 do `CLAUDE.md`. A trava do gerador conferia só as palavras proibidas.
- **O que foi feito:** a correção para colar no Muse está no mesmo arquivo, mandada ao aluno às ~22h40; a trava das palavras proibidas passou nela. O documento e as 3 partes ganharam um aviso no topo (o texto, como foi mandado, ficou igual).
- **A trava (o ok do aluno às ~22h40: "pode, nao quero que tenha erros novamente. o que precisar ser feito pra nao ocorrer isso novamente, pode fazer"):** a regra 1.9b do `REGRAS-DA-NORA.md` e o `ferramentas-painel/conferir_fatos.py`. Todo texto para outra IA sai com o arquivo `-FONTES.md` e só sai se a conferência passar.
- **07/12 ~10h, o texto 2 da correção:** ao montar as fontes do 1º texto da correção, a trava achou 15 erros nele também (erro meu: a 1ª conferência foi feita à mão; a tabela da "2ª conferência", linhas 22 a 36). O texto 2 tem a fonte de cada linha, passou na trava (com as faixas, as partes de um total, os números pequenos e as trocas entre vídeos) e na das palavras proibidas; os 74 pontos fracos do `--mutar` foram lidos contra a planilha e as fontes. No teste com 12 erros plantados, a trava pegou 11. Também corrigido: a ameaça na mineração de 03/12 (`referencias-virais/2026-12-03-mineracao/LEIA.md`: estava "em 4 de 5"; está nos 8).
- **07/12 ~10h40, o gerador corrigido e travado:** o `briefing_muse_modelo.md` com os 36 pontos das 2 tabelas da correção, com as palavras do texto 2 (e o começo do tsunami: de 04/11, o nora47, e não de 06/11). Rodado, o gerador **recusa, como devia**: 660 erros (630 linhas sem fonte; 28 números da seção 17, o pedido, sem prova; e 2 números colados num vídeo que, na planilha, são de outro da mesma linha, que se resolvem com a entrada) e 33 pontos fracos; o `BRIEFING-PARA-O-MUSE-FONTES.md` tem só as 4 regiões, sem nenhuma entrada.
- **07/12 ~10h46, o texto 2 mandado ao Muse** (o aluno: "mandei pro muse, já te colo a resposta"). A resposta vai para `RESPOSTA-MUSE-06-12.md`, com a 1ª, se ele colar.
- **07/12 ~10h50, como a resposta do Muse chega** (o aluno: "primeiro eu te mando a conversa, vc recebe, le e salva. e me da o ok, ai eu vou mandando os documentos, e vc vai só lendo, salvando, recebendo. quando eu falar ''terminei, pode responder'' ai vc responde, da o feedback, fala sobre, sugere uma resposta pra ele"):
  - a conversa inteira, como ele colar, em `RESPOSTA-MUSE-07-12-CONVERSA.md`; eu leio, salvo e dou só o ok;
  - os documentos que o Muse fez e foi atualizando na conversa, cada versão num arquivo, sem mudar nada, em `RESPOSTA-MUSE-07-12-DOCUMENTOS/` (o nome e o número da versão na ordem em que chegarem); eu leio, salvo e não comento;
  - só com o "terminei, pode responder": a conferência (os números, o que ele pulou, o que ele recomendou em cima de um fato errado, o que bate com as regras e o que muda nos painéis) e a resposta sugerida a ele.
- **Falta:** preencher o `BRIEFING-PARA-O-MUSE-FONTES.md` (a fonte de cada linha, ~650; o `--esqueleto` dá o modelo das entradas), só se o documento for mandado de novo. Para a resposta do Muse à correção, basta o texto 2, que já passou.

- **07/12 ~15h15, a resposta do Muse conferida** (o aluno: "terminei, pode responder"). Lidas inteiras as 4 partes da conversa e os documentos 1 a 9, contra o `REGRAS-DA-NORA.md`, a planilha, os 13 painéis e os geradores:
  - **a conferência, para o aluno:** `CONFERENCIA-RESPOSTA-MUSE-07-12.md` (o que está certo, os 10 pontos errados com a fonte, o que muda nos painéis, as 6 decisões dele e a nota de segurança, que não vai ao Muse);
  - **a resposta sugerida ao Muse:** `RESPOSTA-AO-MUSE-07-12.md` (entre os marcadores `COLAR`), com as fontes em `RESPOSTA-AO-MUSE-07-12-FONTES.md` (45 entradas); passou na trava da regra 1.9b (os 13 pontos fracos do `--mutar` lidos contra a fonte) e na das palavras proibidas;
  - **os que mais pesam:** o Dia 1 posta o nora92 2 vezes no Insta (3.2, 3.2b e a diretriz do Insta contra cópia); o silencioso do tsunami não está provado (149 no nora59, 25 no nora74, 126 no nora68 novo); os hooks de novembro tinham caixa no topo (nora66, 67, 68 e 71), e os 6 painéis têm texto do topo; o piso de 50% aos 3 s reprovaria o nora81 (48,7%, 1.410); "1 variável por dia" não vale do Dia 2 ao Dia 6; o brilho dourado quebra a 9.4 e vai contra os Reels que vendem (o dinheiro no fim); o Face é 1 de 3, e não 3 de 3; os aquecimentos caem no cenário da venda do mesmo dia; o documento 9 com o "Stay with me," (10.13 b), o "tonight" de dia no nora93 e 3 copies acima das 130 palavras.
- **07/12 ~15h25, o item 5 da resposta corrigido** (o aluno: "nao é regra usar a copy da maioria no insta, a gente pode sim usar outras copys, e analisar… com base nas retenções"): erro meu, a resposta citava como regra a 3.1 de 23/11, já vencida pela decisão de 06/12. A 3.1 mudou (`REGRAS-DA-NORA.md`; a antiga no `HISTORICO-REGRAS.md`), e a resposta e as fontes foram corrigidas; as 2 travas passaram de novo.

- **07/12 ~15h27, o plano revisado do Muse** (colado sem palavras do aluno): a conversa em `RESPOSTA-MUSE-07-12-CONVERSA-4.md` e o documento 10 (`RESPOSTA-MUSE-07-12-DOCUMENTOS/10-plano-revisado-07-12.md`). Conferido (`CONFERENCIA-PLANO-REVISADO-MUSE-07-12.md`: ele aplicou a nossa resposta; faltam a chama da vela ainda no documento 09, o T03 igual no nora92 e no nora97, o topo com dinheiro do Dia 3 que já está nos painéis, o aq08 fora e o aq06 3 vezes, e o nora96 pela 1ª vez no Dia 5). A 2ª resposta sugerida (`RESPOSTA-AO-MUSE-2-07-12.md`, com o `-FONTES.md`; passou na trava da 1.9b, com os 7 pontos fracos lidos, e na das palavras proibidas) **não foi mandada:** às ~19h30 o aluno disse "Não precisa mandar resposta. Tenho mais coisas pra te mandar"; ela espera o fim do que ele vai mandar. E às ~19h35: "Quando eu autorizar, ai vc me responde e sugere o que mandar pro muse": até lá, só ler, salvar e dar o ok.

- **07/12 ~23h01 a ~23h35, as 13 aulas e o resto da conversa do Muse** (colados sem palavras do aluno): a conversa em `RESPOSTA-MUSE-07-12-CONVERSA-5.md` (partes A a I: o pedido das 13 aulas, os resumos dos 4 lotes, o run-sheet, a variante dos alunos, as correções e a pergunta com 2 botões) e os documentos 11 a 18 (`RESPOSTA-MUSE-07-12-DOCUMENTOS/LEIA.md`). O aluno, ~23h35: "isso tudo foi a conversa com a outra IA, mas ainda nao terminei de mandar o que quero pra voce. enquanto isso, vai lendo, salvando, vendo os pontos que batem, o que nao bate, o que responder pra ela, etc."; e "quando eu autorizar, ai voce me responde com tudo, mas vai preparando as coisas ja, pra nao pensar muito quando eu te dar o comando". A conferência vai para `CONFERENCIA-AULAS-13-E-DIA-1-MUSE-07-12.md`, e a resposta sugerida sai com o comando dele, junto com a 2ª (`RESPOSTA-AO-MUSE-2-07-12.md`), posta em dia.

## A resposta do Muse
Quando vier, entra aqui (o texto inteiro em `RESPOSTA-MUSE-<data>.md`), conferida como as da outra IA: os números, o que ele pulou, o que bate com as regras e o que muda nos painéis. **Ela veio antes da correção:** marcar o que ele recomendou em cima de um fato errado (a tabela de `CORRECAO-AO-MUSE-06-12.md`).
