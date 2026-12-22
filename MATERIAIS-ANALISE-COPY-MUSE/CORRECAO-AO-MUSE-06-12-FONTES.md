# As fontes do texto 2 da correção ao Muse (07/12/2026)

O arquivo de conferência da regra 1.9b para o texto entre os marcadores COLAR-2 de `CORRECAO-AO-MUSE-06-12.md`. Cada linha do texto tem aqui a fonte: o trecho copiado igual do arquivo, a linha da planilha (`csv:`), a conta ou a contagem. As citações do documento mandado (o que ele disse de errado) vão marcadas com `citacao: sim`: elas provam só o que o documento disse, nunca o passado.

A conferência:

    python3 -I ferramentas-painel/conferir_fatos.py MATERIAIS-ANALISE-COPY-MUSE/CORRECAO-AO-MUSE-06-12.md --fontes MATERIAIS-ANALISE-COPY-MUSE/CORRECAO-AO-MUSE-06-12-FONTES.md --entre "<!-- COLAR-2: início -->" "<!-- COLAR-2: fim -->"

## regioes
pedido: Correções ao documento que te mandei || 1. O hook do tsunami

## 1. o título
doc: 1. O hook do tsunami NÃO tinha fala por cima. Era mudo.
fonte: REGRAS-DO-AGENTE.md
trecho: É um clipe separado, de um plano, sem fala, só áudio ambiente.
fonte: arquivo/ferramentas-antigas/r0411/patch_nora48_49.py
trecho: Só o som da onda, sem música.
fonte: BIBLIOTECA-DE-TAKES.md
trecho: o riser termina no corte para a fala (7,85 s no nora59)
nota: a P14 é a regra do pré-gancho de 17/10 (já não vale, decisão 15.6), e o tsunami era um pré-gancho; o painel do nora48 e do nora49 diz o som (a onda, sem música), e a biblioteca diz que a fala começa depois do corte.

## 1.1 o tsunami, como era
doc: Eram ~8 s em 2 clipes: ela corre na praia com a onda gigante atrás e se tranca num bunker; a onda bate na porta. Sem voz: só o som (a onda ou um riser) e o texto na tela desde o 1º quadro (do nora48 ao nora50, os 3 signos, "11:11, the most powerful portal" e "the worst is finally over"). Depois, um corte para outra cena, onde ela começava a falar.
fonte: BIBLIOTECA-DE-TAKES.md
trecho: `nora47-PRE-tsunami-inteiro-A+B.mp4` (A seguido do B, corte seco, 7,85 s: a onda correndo atrás dela até o bunker e ela lá dentro com a onda batendo na porta; para o nora59)
trecho: o riser termina no corte para a fala (7,85 s no nora59)
fonte: arquivo/ferramentas-antigas/r0411/patch_nora48_49.py
trecho: O gancho do nora47 (o tsunami: praia, a onda gigante, ela corre e se tranca no bunker, a onda bate na porta)
trecho: No hook (praia e bunker) não há legenda; a caixa do topo e os números entram desde o 1º quadro do hook.
trecho: Só o som da onda, sem música.
fonte: arquivo/paineis/PAINEL-NORA48.html
trecho: "hook": "CANCER, SCORPIO, PISCES 11:11, the most powerful portal the worst is finally over"
fonte: arquivo/paineis/PAINEL-NORA49.html
trecho: "hook": "ARIES, LEO, SAGITTARIUS 11:11, the most powerful portal the worst is finally over"
fonte: arquivo/paineis/PAINEL-NORA50.html
trecho: "hook": "ARIES, LEO, SAGITTARIUS 11:11, the most powerful portal the worst is finally over"
fonte: REGRAS-DO-AGENTE.md
trecho: É um clipe separado, de um plano, sem fala, só áudio ambiente.
csv: nora48-ig obs ~ Take 1 novo na nora37-IMG (quarto à noite
nota: a fala do nora48 foi num quarto à noite, não na praia: a outra cena.
fonte: BIBLIOTECA-DE-TAKES.md
trecho: o aluno mandou o `nora47-PRE-A` e o `-PRE-B` em 1080×1920, 24 fps, 3,92 s cada
conta: 7,85 / 3,92 = 2
nota: os 2 clipes são o A e o B, de 3,92 s cada; juntos, os 7,85 s.

## 1.2 os 3 falados de mais views
doc: Com ele vieram os 3 vídeos falados de mais views do Insta desde 27/10, de 06 a 10/11: o nora49 (2.043 e 19 seguidores), o nora50 (1.678) e o nora48 (1.638), os 3 com 3 signos, antes do portal 11:11.
csv: faixa ig views 27/10..06/12 sem nora36-ig,nora38-ig,nora41-ig,nora45-ig,nora64-ig,ini1811-ig,nora48-ig,nora49-ig,nora50-ig = 3..1416
csv: nora48-ig obs ~ Gancho do tsunami do nora47 (sem espelhar)
csv: nora49-ig obs ~ Gancho do tsunami do nora47 espelhado
csv: nora50-ig obs ~ Tsunami do nora47 sem espelhar
csv: nora48-ig obs ~ Câncer, Escorpião, Peixes
csv: nora49-ig obs ~ Áries, Leão, Sagitário
csv: nora50-ig obs ~ Aries, Leo or Sagittarius
csv: nora36-ig obs ~ 1 clipe de 8 s sem fala
csv: nora38-ig obs ~ 1 clipe de 8 s sem fala
csv: nora41-ig obs ~ Texto na tela de 8 s, sem fala
csv: nora45-ig obs ~ Texto na tela de 8 s, sem fala
csv: nora64-ig obs ~ O loop de 8 s sem fala
csv: ini1811-ig obs ~ 1º curto sem fala
planilha: as views, os seguidores e as datas do nora48, do nora49 e do nora50
nota: tirados da faixa os sem fala (o texto na tela, o loop e o curto) e os 3 da linha, o maior falado do Insta desde 27/10 é o nora40, com 1.416.
lista: 06/11, 06/11, 10/11 = 06/11..10/11

## 1.3 o tsunami inteiro
doc: O mesmo tsunami inteiro fez 579 no nora47 (04/11, o 1º com ele), 149 no nora59 (12/11) e 25 no nora74 (23/11).
csv: nora47-ig obs ~ Gancho do tsunami (praia, onda, bunker
csv: nora59-ig obs ~ Pré-gancho: nora47-PRE-tsunami-inteiro-A+B (7,85 s)
csv: nora74-ig obs ~ o hook do tsunami original do nora47 (7,85 s) + flash
csv: contagem todas 01/09..03/11 obs~tsunami = 0
planilha: as views e as datas do nora47, do nora59 e do nora74

## 1.4 o tsunami curto
doc: Com o tsunami curto (só o 1º clipe, 3,9 s), os 4 vídeos de 11/11 ficaram entre 120 e 192 no Insta; no Face, um deles (o nora55) fez 4.243.
fonte: BIBLIOTECA-DE-TAKES.md
trecho: `nora47-PRE-A-espelhado.mp4` (só o A, espelhado, 3,9 s;
csv: nora55-ig obs ~ Pré-gancho de volta: só o nora47-PRE-A (~3,9 s)
csv: nora56-ig obs ~ Pré-gancho nora47-PRE-A
csv: nora57-ig obs ~ Pré-gancho nora47-PRE-A
csv: nora58-ig obs ~ Pré-gancho nora47-PRE-A espelhado
csv: nora54-ig obs ~ sem pré-gancho
csv: contagem ig 11/11..11/11 sem nora54-ig = 4
csv: faixa ig views 11/11..11/11 sem nora54-ig = 120..192
planilha: as views do nora55-fb

## 1.5 os 5 de mais views
doc: Os 5 de mais views do Insta foram só de texto na tela, sem fala, de 26 a 30/10: o nora45 (3.742), o nora41 (3.589), o nora36 (3.320), o nora38 (2.895) e o nora35 (2.815).
csv: faixa ig views 01/09..06/12 sem nora35-ig,nora36-ig,nora38-ig,nora41-ig,nora45-ig = 3..2551
csv: nora35-ig obs ~ 1 clipe de 8 s sem fala
csv: nora36-ig obs ~ 1 clipe de 8 s sem fala
csv: nora38-ig obs ~ 1 clipe de 8 s sem fala
csv: nora41-ig obs ~ Texto na tela de 8 s, sem fala
csv: nora45-ig obs ~ Texto na tela de 8 s, sem fala
planilha: as views e as datas dos 5
nota: tirados os 5, o maior do Insta na planilha inteira tem 2.551 (o B3, de 11/10), menos que o 5º (2.815).
lista: 26/10, 27/10, 28/10, 29/10, 30/10 = 26/10..30/10

## 2. o título
doc: 2. Outros hooks mudos antes da fala já foram ao ar, ao contrário do que o documento diz ("Nenhum hook desse estilo foi ao ar ainda").
fonte: REGRAS-DO-AGENTE.md
trecho: É um clipe separado, de um plano, sem fala, só áudio ambiente.
csv: nora66-ig obs ~ Hook de 4,8 s em 3 cortes
csv: nora70-ig obs ~ hook do alçapão com a estátua de São Miguel (2 tomadas do Muse, 6,63 s) + flash branco
nota: os vídeos estão nas linhas abaixo.

## 2. a citação
doc: ("Nenhum hook desse estilo foi ao ar ainda")
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: Nenhum hook desse estilo foi ao ar ainda.

## 2.1 os pré-ganchos de outubro
doc: De 28 a 31/10, 7 falados abriram com um pré-gancho mudo (o geodo que racha, a pedra escura que racha, a fita na boca); no Insta, de 137 a 1.416 views (o maior, o nora40, com o geodo).
csv: contagem ig 28/10..31/10 obs~-pre = 7
csv: faixa ig views 28/10..31/10 obs~-pre = 137..1416
csv: nora37-ig obs ~ pré-gancho do geodo que racha (nora37-PRE, ~3,8 s)
csv: nora40-ig obs ~ hook nora37-PRE (geodo)
csv: nora42-ig obs ~ hook da fita na boca (nora42-PRE
csv: nora43-ig obs ~ hook da pedra escura que racha (nora34-PRE
fonte: REGRAS-DO-AGENTE.md
trecho: É um clipe separado, de um plano, sem fala, só áudio ambiente.
nota: os 7 com "-PRE" na obs, todos falados: o nora37, o nora39, o nora40, o nora42, o nora43, o nora44 e o nora46.

## 2.2 os rituais de 13 a 16/11
doc: De 13 a 16/11: rituais com objeto comum (o bicarbonato, a canela, o sal, o café), de 3,7 a 4,8 s, com riser e impacto (o sal e o café em 3 cortes); em 3 deles aparece uma moeda.
csv: nora62-fb obs ~ Hook novo do bicarbonato (d1311-PRE-bic-HOOK, 3,8 s, a Nora em ação: a colher, o vinagre e a espuma explodindo, a moeda
csv: nora62-fb obs ~ sons riser-lento + impact
csv: nora63-ig obs ~ Hook da canela (d1311-PRE-canela-HOOK, 3,8 s
csv: nora63-ig obs ~ sons riser + impact
csv: nora66-ig obs ~ Hook de 4,8 s em 3 cortes (R51: o sal caindo com o rótulo → a moeda no monte → ela aponta), riser-lento + impact
csv: nora67-ig obs ~ hook de 3,67 s em 3 tomadas (R60: o café caindo → a moeda cortada no ar → ela aponta), riser + impact
csv: nora62-fb postado = 13/11 13h03
csv: nora66-ig postado = 16/11 00h24
nota: a moeda está no bicarbonato, no sal e no café; a obs da canela (o nora63) não tem moeda (lido em 07/12). O 3,7 é o 3,67 do café arredondado.
csv: nora63-ig postado = 14/11 00h40
csv: nora67-fb postado = 16/11 19h43
lista: 13/11, 14/11, 16/11, 16/11 = 13/11..16/11
lista: 3,8, 3,8, 4,8, 3,67 = 3,7..4,8

## 2.3 os hooks de 17 a 20/11
doc: De 17 a 20/11: o tsunami no rochedo (3 tomadas, 3,6 s), a canela no carro (6 tomadas de 3 clipes, 6,8 s; em 3 vídeos) e o alçapão com a estátua de São Miguel (2 tomadas, 6,6 s; em 2 vídeos), estes 2 últimos com um flash branco antes da fala.
csv: nora68-ig obs ~ hook de 3,6 s em 3 tomadas: a mulher diante do tsunami → a onda quebrando no rochedo → ela aponta
csv: nora69-ig obs ~ hook da canela no carro (6 tomadas, 6,8 s) + flash branco + a fala dela dirigindo
csv: nora72-ig obs ~ remontado sem texto a partir dos 3 clipes originais (6,8 s)
csv: nora73-ig obs ~ O nora72 inteiro (a canela no carro
csv: nora70-ig obs ~ hook do alçapão com a estátua de São Miguel (2 tomadas do Muse, 6,63 s) + flash branco
csv: nora71-ig obs ~ com o hook do alçapão do nora70
fonte: BIBLIOTECA-DE-TAKES.md
trecho: o hook da canela sem texto + flash branco + o take novo `d2011-carro-T00-letras`
csv: nora68-ig postado = 17/11 01h19
csv: nora73-ig postado = 20/11 18h15
nota: a canela no carro no nora69, no nora72 e no nora73; o alçapão no nora70 e no nora71. O 6,6 é o 6,63 arredondado.
csv: nora69-fb postado = 17/11 22h02
csv: nora70-ig postado = 19/11 01h50
csv: nora71-ig postado = 19/11 20h00
csv: nora72-ig postado = 20/11 01h20
lista: 17/11, 17/11, 19/11, 19/11, 20/11, 20/11 = 17/11..20/11

## 2.4 as views desses
doc: Esses vídeos de 13 a 20/11 ficaram entre 122 e 246 views no Insta e entre 22 e 339 no Face.
csv: contagem ig 13/11..20/11 sem nora64-ig,nora65-ig,ini1811-ig = 9
csv: faixa ig views 13/11..20/11 sem nora64-ig,nora65-ig,ini1811-ig = 122..246
csv: faixa fb views 13/11..20/11 sem nora61-fb,nora64-fb,nora65-fb,tsu1611-fb,nora61var-fb,nora65var1711-fb,ini1811-fb = 22..339
csv: nora65-fb obs ~ sem pré-gancho
csv: nora61-fb obs ~ 1º POV narrado da Nora
csv: nora64-ig obs ~ O loop de 8 s sem fala
csv: ini1811-ig obs ~ 1º curto sem fala
csv: tsu1611-fb obs ~ o hook do nora55
nota: fora da faixa, os que não abrem com esses hooks: o nora61 (o POV), o nora64 (o loop), o nora65 (sem pré-gancho), o ini1811 (o curto) e as 3 variações do Face (o tsu1611, com o tsunami curto do item 1; o nora61-VAR e o nora65-VAR). No Insta, os 9 são o nora63 e o nora66 ao nora73.

## 2.5 o que nunca foi ao ar
doc: O que nunca foi ao ar é o estilo dos novos: 4 ou 5 clipes que terminam num resultado escondido (o cofre, o dinheiro).
ocorrencias: METRICAS-NORA.csv || cofre = 0
ocorrencias: METRICAS-NORA.csv || \b(4|5|quatro|cinco) (clipes|planos|tomadas|cortes) = 0
fonte: arquivo/paineis/scripts/dia-0312/build_mineracao_0312.py
trecho: hook visual de 5 planos (a cama que se abre até o cofre; no Face A, a capela)
trecho: hook visual de 4 planos (a árvore de notas com o topo em chamas; só no Insta)
trecho: hook visual de 5 planos (o vaso que gira e vira cofre; no Face A, a capela)
nota: o que foi ao ar está na planilha: nenhuma obs fala de cofre nem de hook com 4 ou 5 clipes (o maior foi o de 3 clipes, a canela no carro).

## 3. o título
doc: 3. O pacote do nora81 saiu da faixa 3 vezes, e o Insta travou de 29/11 a 03/12.
csv: faixa ig views 29/11..03/12 sem nora88-ig = 93..186
fonte: CLAUDE.md
trecho: os falados ficam em ~120 a 200 desde 11/11
csv: nora83-ig views = 615
csv: nora84-ig views = 497
nota: as 3 vezes: o nora81 (1.410), o nora83 (615) e o nora84 (497), na linha de baixo.

## 3.1 os 6 do pacote
doc: Ele rodou em 6 vídeos no Insta, de 27 a 29/11, nesta ordem: o nora81 (1.410), o nora82 (146; postado às 17h50, com só 12% de EUA), o nora83 (615), o nora84 (497), o nora85 (114, com o teste da 2ª frase) e o nora86 (186).
fonte: CLAUDE.md
trecho: O nora82 (17h), o nora83 (20h30) e o nora84 (0h00) vão com o mesmo pacote do nora81
trecho: os painéis do nora85 (20h30) e do nora86 (0h00) saíram com o pacote e o
trecho: o nora85 passa a levar o teste da 2ª frase como pico
csv: nora82-ig pais2 = United States 12.0%
planilha: as views e as datas do nora81 ao nora86
lista: 27/11, 27/11, 28/11, 28/11, 29/11, 29/11 = 27/11..29/11

## 3.2 de 29/11 a 03/12
doc: De 29/11 a 03/12, todos os do Insta ficaram entre 93 e 186 views, fora o nora88, que travou no envio e ficou com 3. A frase "28/11 a 03/12: tudo travou de novo" está errada: em 28/11 saíram o nora83 e o nora84.
csv: faixa ig views 29/11..03/12 sem nora88-ig = 93..186
fonte: CLAUDE.md
trecho: o nora88 com 3 views foi o envio
planilha: as datas do nora83 e do nora84 (28/11)

## 3.2 a citação
doc: "28/11 a 03/12: tudo travou de novo"
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: 28/11 a 03/12: tudo travou de novo.

## 3.3 a última exceção
doc: Onde o documento diz "a última foi o nora81", a última exceção de venda à faixa foi o nora84 (28/11); depois dele, só os aquecimentos de 04/12 (622 e 577).
csv: faixa ig views 29/11..06/12 sem noraaq01-ig,noraaq02-ig = 3..186
csv: noraaq01-ig views = 622
csv: noraaq02-ig views = 577
planilha: a data do nora84 (28/11)

## 3.3 a citação
doc: "a última foi o nora81"
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: a última foi o nora81, 1.410 views, em 27/11

## 3.4 o F1, o A1 e o A2
doc: Na seção 6, o F1, o A1 e o A2 também rodaram do nora82 ao nora86.
fonte: CLAUDE.md
trecho: O nora82 (17h), o nora83 (20h30) e o nora84 (0h00) vão com o mesmo pacote do nora81
trecho: os painéis do nora85 (20h30) e do nora86 (0h00) saíram com o pacote e o
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: F1 + A1 + A2 + P1 = o pacote do nora81

## 4. os compartilhamentos e os salvos
doc: 4. A frase "o que tira um vídeo da faixa de ~125 no Insta são os compartilhamentos e os salvos, não o skip (4 de 4 desde 18/11)" não vale mais: o aq02 saiu da faixa (577) com 0 compartilhamento e 1 salvo; o nora90 ficou nela (168) com 2 compartilhamentos e 2 salvos.
csv: noraaq02-ig views = 577
csv: noraaq02-ig compart = 0
csv: noraaq02-ig salvos = 1
csv: nora90-ig views = 168
csv: nora90-ig compart = 2
csv: nora90-ig salvos = 2

## 4. a citação
doc: "o que tira um vídeo da faixa de ~125 no Insta são os compartilhamentos e os salvos, não o skip (4 de 4 desde 18/11)"
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: O que tira um vídeo da faixa de ~125 no Insta são os compartilhamentos e os salvos, não o skip (4 de 4 desde 18/11)

## 5. o título
doc: 5. Nas minerações, a loteria e os 7 minutos não estão em todos os vídeos; a ameaça está em quase todos.
contar: TRANSCRICOES/2026-12-03-mineracao-8-videos.md || ^## m\d+ || loter|lotter|lotto = 2 de 8
contar: TRANSCRICOES/2026-12-05-mineracao-hooks-26-videos.md || ^## m\d+ || \b(7|siete|seven) minut = 14 de 26
contar: TRANSCRICOES/2026-12-05-mineracao-hooks-26-videos.md || ^## m\d+ || ignor|skip|pasas este|pasas de largo|saltas|espalda|turn your back|en tu contra|mala suerte = 21 de 26
fonte: referencias-virais/2026-12-03-mineracao/LEIA.md
trecho: os 7 minutos

## 5.1 a mineração de 03/12
doc: Na de 03/12 (8 vídeos de 5 roteiros): a loteria em 2 vídeos, do mesmo roteiro; os 7 minutos em 5; a ameaça (se ela pular o vídeo, ignorar ou der as costas à mensagem, a bênção vai embora ou se volta contra ela), nos 8.
fonte: referencias-virais/2026-12-03-mineracao/LEIA.md
trecho: # Mineração de 03/12/2026 (8 vídeos de 5 contas
trecho: 5 roteiros diferentes em 8 vídeos.
trecho: (o mesmo roteiro do m03, em outra conta)
contar: TRANSCRICOES/2026-12-03-mineracao-8-videos.md || ^## m\d+ || loter|lotter|lotto = 2 de 8
contar: TRANSCRICOES/2026-12-03-mineracao-8-videos.md || ^## m\d+ || \b(7|siete|seven) minut = 5 de 8
contar: TRANSCRICOES/2026-12-03-mineracao-8-videos.md || ^## m\d+ || skip it|pasas este|dejes de ver este|espalda a este mensaje = 8 de 8
fonte: TRANSCRICOES/2026-12-03-mineracao-8-videos.md
trecho: If you skip it, this energy moves on and does not come back a fifth time.
trecho: Si pasas este vídeo las bendiciones se voltean en tu contra
trecho: no dejes de ver este vídeo, porque estas bendiciones podrían volverse en tu contra.
trecho: si le das la espalda a este mensaje, las bendiciones también te darán la espalda a ti.
nota: a loteria no m03 e no m05 (o mesmo roteiro); a ameaça no m01 e no m04 (pular: a energia vai embora), no m02 (pular: as bênçãos se voltam contra ela), no m03 e no m05 (deixar de ver: as bênçãos se voltam contra ela) e do m06 ao m08 (dar as costas à mensagem). Lido vídeo por vídeo em 07/12.
fonte: referencias-virais/2026-12-03-mineracao/LEIA.md
trecho: os 7 minutos

## 5.2 a mineração de 05/12
doc: Na de 05/12 (26 vídeos): a loteria em nenhum; os 7 minutos em 14; a mesma ameaça, em 21.
fonte: referencias-virais/2026-12-05-mineracao/LEIA.md
trecho: # Mineração de 05/12/2026: os hooks visuais do nicho (26 vídeos de 9 contas)
contar: TRANSCRICOES/2026-12-05-mineracao-hooks-26-videos.md || ^## m\d+ || loter|lotter|lotto = 0 de 26
contar: TRANSCRICOES/2026-12-05-mineracao-hooks-26-videos.md || ^## m\d+ || \b(7|siete|seven) minut = 14 de 26
contar: TRANSCRICOES/2026-12-05-mineracao-hooks-26-videos.md || ^## m\d+ || ignor|skip|pasas este|pasas de largo|saltas|espalda|turn your back|en tu contra|mala suerte = 21 de 26
nota: o "ignor" também pega o "não ignore este sinal" do m09, do m25 e do m26, mas os 3 têm o "dar as costas à mensagem" mais adiante. Sem ameaça: o m05, o m08, o m11, o m16 e o m18. Lido vídeo por vídeo em 07/12; as contagens são as mesmas sem as marcas de tempo.
fonte: TRANSCRICOES/2026-12-05-mineracao-hooks-26-videos.md
trecho: En los próximos 7 minutos

## 5.3 o nora81
doc: O nora81 tinha a ameaça e os 7 minutos, mas não a loteria.
fonte: arquivo/paineis/PAINEL-NORA81.html
trecho: But if you turn your back on this message, the blessings will turn their backs on you
trecho: In seven minutes, an energy of abundance will surround you
ocorrencias: arquivo/paineis/PAINEL-NORA81.html || loter|lotter|lotto = 0

## 6. os hooks dos 6 novos
doc: 6. Os hooks dos 6 novos: o hook mostra dinheiro em 5 dos 6 (só o do sal, o nora96, não mostra), e cada um tem 4 ou 5 clipes (o nora96, 2), não 3. No Face, o nora92 e o nora97 terminam numa capela escondida, sem dinheiro.
fonte: arquivo/paineis/scripts/dia-0312/build_mineracao_0312.py
trecho: hook visual de 5 planos (a cama que se abre até o cofre; no Face A, a capela)
trecho: hook visual de 5 planos (o ar-condicionado chovendo notas sobre São Miguel; só no Insta)
trecho: hook visual de 4 planos (a árvore de notas com o topo em chamas; só no Insta)
trecho: hook visual de 4 planos (o rodapé arrancado com o pé de cabra; só no Insta)
trecho: hook visual de 5 planos (o vaso que gira e vira cofre; no Face A, a capela)
trecho: hook visual (o sal no prato, empurrado para debaixo da cama)
trecho: img_a='d0312-sal-IMG-HOOK', clip1='d0312-sal-HOOK-sal', img_b='d0312-sal-HOOK2-IMG', clip2='d0312-sal-HOOK2'
trecho: a porta do cofre aberta e, dentro, as prateleiras e os paletes com maços de notas de 100; ela na porta, meio virada para a câmera
trecho: ela tira um maço grosso de notas de 100 do buraco
trecho: a tampa aberta e, embaixo, o compartimento cheio de maços de notas de 100; ela ajoelhada na beira
trecho: a porta do cofre aberta e, dentro, a capela escondida com São Miguel no altar e as velas acesas (chama de verdade); NENHUM dinheiro
trecho: a tampa aberta e, embaixo, a escada de pedra até a capela escondida com São Miguel e as velas acesas; NENHUM dinheiro
fonte: CLAUDE.md
trecho: o nora93, o nora94 e o nora95 só a versão sem hook (o dinheiro na tela; 06/12 ~11h25)
trecho: o nora92 e o nora97, com o final na capela escondida, e o nora96, com o sal
nota: cada plano do gerador é 1 clipe gerado; o nora96 tem 2 (o clip1 e o clip2).
fonte: CLAUDE.md
trecho: Os 6 de venda (a mineração de 03/12)
contar: arquivo/paineis/scripts/dia-0312/build_mineracao_0312.py || ^    'nora9\d': dict\(\s+ia= || dinheiro=true = 5 de 6
nota: o contar divide o HOOK3 do gerador por vídeo (do nora92 ao nora97) e acha os planos marcados com dinheiro.

## 6. a citação
doc: não 3
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: Os hooks visuais de 3 clipes do nora92 em diante são a 1ª tentativa disso.

## 7. o título
doc: 7. O Face.
sem-fato: o título do item

## 7.1 o Face desde 28/11
doc: Desde 28/11, todos os posts do Face ficaram entre 52 e 292 views. O "~50 a 340 desde 27/11" está errado: em 27/11, uma variação do nora76-FACE fez 655.
csv: faixa fb views 28/11..06/12 = 52..292
csv: nora76var2711-fb views = 655

## 7.1 a citação
doc: O "~50 a 340 desde 27/11" está errado
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: no Face, ~50 a 340 desde 27/11.

## 7.2 a variação de 27/11
doc: Essa variação não era a mesma edição: saiu sem a ameaça e sem a data vencida, espelhada, com outra cor, um pouco mais perto e a 1,1x.
fonte: BIBLIOTECA-DE-TAKES.md
trecho: ## nora76-VAR2711-FACE (27/11/2026, editado às ~12h35, para as ~12h30 do Face): a variação só de edição do nora76-FACE (4.520), pedido do aluno
trecho: Mais 2 cortes: a ameaça do T05, que tinha ficado no nora76-FACE (regra de 24/11 17h50), e a data que já passou
trecho: espelhada;
trecho: matiz +5,6°;
trecho: aproximada 2,1% e recortada fora do centro;
trecho: a 1,1x;

## 7.3 a 9c
doc: Na 9c: depois do nora77-FACE, o mesmo corpo ficou entre 52 (o nora90-FACE) e 339 (o nora79-FACE) no Face, fora essa variação, e não entre 185 e 340.
csv: faixa fb views 25/11..03/12 sem nora78-fb,noracurto2611-fb,nora76var2711-fb,nora87-fb,nora88-fb,nora89-fb = 52..339
planilha: as views do nora90-fb e do nora79-fb
nota: fora da faixa: o nora78-FACE (o corpo leve), a linha do noracurto2611 no Face, a variação de 27/11 e as 3 cópias da astróloga (outro corpo).

## 7.3 a citação
doc: e não entre 185 e 340
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: ficou entre 185 e 340 no Face.

## 7.4 as peças só de edição
doc: As peças só de edição (espelho, cor, 1,1x, recorte ou corte, sem nada gerado de novo): até 21/11, 4 de 6 travaram (de 10 a 42 views); depois, as 3 de 27 a 29/11 fizeram 655, 292 e 206. As 2 de 25 e 26/11 tinham takes gerados de novo e fizeram 270 e 233.
fonte: METRICAS-NORA-LEIA.md
trecho: ## 21/11/2026 12h15: a variação do nora69-FACE travou
trecho: O histórico das peças do Face feitas só de edição (espelho, cor, 1,1x, recorte ou corte, sem nada gerado de novo): 4 de 6 travaram.
trecho: Travaram: o nora36-VEL (28/10, 26 views), o tsu1611 (16/11, 10), o nora61-VAR2 (16/11, 15) e este (4).
trecho: Passaram: o nora39-VAR (29/10, 252) e a variação do nora65 (17/11, 218)
csv: nora36vel-fb views = 26
csv: tsu1611-fb views = 10
csv: nora61var-fb views = 15
csv: nora69var2111-fb views = 42
csv: contagem fb 22/11..06/12 id~var = 5
csv: nora76var2711-fb views = 655
csv: nora77var2811-fb views = 292
csv: nora79var2911-fb views = 206
csv: nora75var2511-fb views = 270
csv: nora77var2511-fb views = 233
fonte: BIBLIOTECA-DE-TAKES.md
trecho: a variação só de edição do nora76-FACE (4.520)
trecho: a variação só de edição do nora77-FACE (3.642)
trecho: ## nora79-VAR2911-FACE (29/11/2026, editado às ~12h25; o Face das 12h, pedido do aluno
trecho: Os 3 takes novos (Muse, na conversa do nora75
trecho: o T01 novo (a pergunta) e o T03 novo ("before Saturday, November twenty-eighth"), gerados no Muse em 26/11
nota: as 4 que travaram estão hoje na planilha com 26, 10, 15 e 42 (o nora69-VAR2111-FACE tinha 4 na leitura de 21/11).
lista: 26, 10, 15, 42 = 10..42
csv: contagem fb 27/11..29/11 id~var = 3

## 8. o título
doc: 8. Os aquecimentos.
sem-fato: o título do item

## 8.1 a duração
doc: Têm 24 e 25 s no Insta, não ~28 s.
fonte: BIBLIOTECA-DE-TAKES.md
trecho: `noraaq01-final` (Insta, T01 ao T04, 0:24)
trecho: `noraaq02-final` (Insta, T01 ao T04, 0:25)

## 8.1 a citação
doc: não ~28 s
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: aq01 (622; ~28 s)

## 8.2 o pedido
doc: O pedido de seguir e comentar começa aos 18 s no aq01 (com 19% ainda assistindo) e aos 19 s no aq02 (15%, na leitura de 577 views).
fonte: METRICAS-NORA-LEIA.md
trecho: | aq01-ig (0:24) | ~34h40 | 622 | 54% | 32% | 26% | 19% (18 s) |
csv: noraaq02-ig obs ~ 19 s 15 (o "Follow me" começa aos 19,4 s)
csv: noraaq02-ig views = 577
nota: a entrada leva só a leitura de hoje (o aq01 na tabela de 06/12 e o aq02 na planilha); a leitura antiga do aq02 fica na 8.2c.

## 8.2b o fim do vídeo
doc: Os 10% e 7% da tabela são o fim do vídeo.
csv: noraaq02-ig obs ~ 25 s 7
csv: noraaq01-ig obs ~ 24 s 10

## 8.2c os 12% a 19%
doc: Onde o documento diz "12% a 19%", são 15% a 19% (o 12% era de uma leitura mais antiga do aq02, com 375 views).
fonte: METRICAS-NORA-LEIA.md
trecho: | vídeo | idade | views | 3 s | 8 s | metade | no pedido | forma | conserto |
trecho: | aq01-ig (0:24) | ~34h40 | 622 | 54% | 32% | 26% | 19% (18 s) |
trecho: | aq02-ig (0:25) | ~20h10 | 375 | 56% | 28% | 19% | 12% (19 s) |
csv: noraaq02-ig obs ~ 19 s 15 (o "Follow me" começa aos 19,4 s)
lista: 19%, 15% = 15%..19%

## 8.2 as citações
doc: Os 10% e 7% da tabela
doc: Onde o documento diz "12% a 19%"
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: o pedido de seguir e comentar no fim (aos 24 s, 10%)
trecho: o pedido no fim (aos 25 s, 7%)
trecho: o começo do pedido de seguir e comentar, no fim, foi ouvido por só 12% a 19%

## 8.3 quantas vezes
doc: Eles (622 e 577) tiveram 4,5 e 4,2 vezes as views do nora91 (139), não "3 a 4 vezes".
conta: 622 / 139 = 4,5
conta: 577 / 139 = 4,2
csv: noraaq01-ig views = 622
csv: noraaq02-ig views = 577
planilha: as views do nora91-ig

## 8.3 a citação
doc: não "3 a 4 vezes"
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: distribuíram 3 a 4 vezes mais que o último de venda (o nora91, 139)

## 8.4 o maior desde 28/11
doc: O aq01 (622) é o maior do Insta desde 28/11, e o aq02 (577) fica atrás do nora83 (615, de 28/11). Onde o documento diz que eles são "o que mais andou desde 27/11", o nora81 (1.410) é de 27/11.
csv: faixa ig views 28/11..06/12 sem noraaq01-ig = 3..615
planilha: as views e as datas do aq01, do aq02, do nora83 e do nora81

## 8.4 a citação
doc: "o que mais andou desde 27/11"
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: É o que mais andou desde 27/11.

## 9. o título
doc: 9. Os números menores.
sem-fato: o título do item

## 9.1 a venda
doc: A venda veio provavelmente do nora76-FACE; não dá para ter certeza: o painel de cliques mostra a rede, não o post, e o clique pode ter vindo do nora75-FACE, do nora77-FACE ou do story do Face.
fonte: CLAUDE.md
trecho: o post mais provável é o nora76-FACE
trecho: De onde veio, falta o Tracker (o link STORYIG ou FACE e o horário do clique).
trecho: foi um post do Face de antes (nora75-FACE, nora76-FACE ou nora77-FACE) ou o story do Face de 24/11 01h15

## 9.2 os cliques de 27/11
doc: Em 27/11 houve 2 cliques (1 do Face, 1 do Insta); a tabela pulou esse dia.
fonte: METRICAS-NORA-LEIA.md
trecho: Tracker de 27/11 (fechado, atualizado em 28/11 10h29): 2 cliques (1 do Face, 1 do Insta)

## 9.2 a citação
doc: a tabela pulou esse dia
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: | 26/11 | 1 | | 28/11 | 5 (4 do Face) |

## 9.3 o nora90
doc: O nora90 foi ao ar como 1 reel normal (a versão sem texto no topo), não como 3 reels de teste.
fonte: CLAUDE.md
trecho: Insta só a V1, como reel normal, porque o reel de teste não existe na conta
fonte: BIBLIOTECA-DE-TAKES.md
trecho: `nora90-final-V1` (sem texto)

## 9.3 a citação
doc: não como 3 reels de teste
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: nora90 · Insta (3 reels de teste)

## 9.4 acima de mil
doc: Desde 11/11, o nora81 é o único vídeo falado acima de mil no Insta. Os 2 curtos sem fala (o nora64, 2.204, e o ini1811, 1.705) também passaram, com muita Índia.
csv: faixa ig views 11/11..06/12 sem nora81-ig,nora64-ig,ini1811-ig = 3..695
csv: nora64-ig obs ~ O loop de 8 s sem fala
csv: ini1811-ig obs ~ 1º curto sem fala
csv: nora64-ig pais1 ~ India
csv: ini1811-ig pais1 ~ India
planilha: as views do nora64 e do ini1811

## 9.5 as durações
doc: As durações: do nora80 ao nora91, os de venda tinham de 1:25 a 1:36 no Insta e de 0:46 a 1:00 no Face, fora as 3 cópias da astróloga (o nora87, o nora88 e o nora89: 2:58, 2:07 e 1:31 no Insta; 2:58, 1:48 e 1:18 no Face), e não "1:25 a 2:25".
fonte: BIBLIOTECA-DE-TAKES.md
trecho: Insta (`nora80-final`, 1:33)
trecho: Face (`nora80-final-FACE`, 0:55)
trecho: Insta (`nora81-final`, 1:30)
trecho: Face (`nora81-final-FACE`, 0:59)
trecho: Insta (`nora82-final`, 1:32)
trecho: Face (`nora82-final-FACE`, 0:59)
trecho: Insta (`nora83-final`, 1:33)
trecho: Face (`nora83-final-FACE`, 0:59)
trecho: Insta (`nora84-final`, 1:34)
trecho: Face (`nora84-final-FACE`, 1:00)
trecho: Insta (`nora85-final`, 1:36)
trecho: Face (`nora85-final-FACE`, 0:57)
trecho: `nora86-final` 1:34 e `nora86-final-FACE` 0:56
trecho: `nora87-final` 2:58 (abaixo dos 3 min da regra 12.6) e `nora87-final-FACE` 2:58
trecho: `nora88-final` 2:07 e `nora88-final-FACE` 1:48
trecho: `nora89-final` (Insta) com 1:31 e `nora89-final-FACE` com 1:18
trecho: Insta (T01 ao T14, 1:31), 3 arquivos iguais que só mudam o texto no topo
trecho: Face (`nora90-final-FACE`, 0:55)
trecho: `nora91-final` (Insta, T01 ao T14, 1:25
trecho: `nora91-final-FACE` (0:46
fonte: CLAUDE.md
trecho: nora87 = o v1 (postado ~03h de 30/11); nora88 = o v3
trecho: nora89 = o v2
nota: o nora90 é a seção "## nora90" da biblioteca; os de venda do nora80 ao nora91, fora as cópias: o Insta de 1:25 (o nora91) a 1:36 (o nora85), o Face de 0:46 (o nora91) a 1:00 (o nora84).
lista: 1:33, 1:30, 1:32, 1:33, 1:34, 1:36, 1:34, 1:31, 1:25 = 1:25..1:36
lista: 0:55, 0:59, 0:59, 0:59, 1:00, 0:57, 0:56, 0:55, 0:46 = 0:46..1:00

## 9.5 a citação
doc: e não "1:25 a 2:25"
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: os anteriores tinham 1:25 a 2:25.

## 9.6 os 6 novos
doc: Os 6 novos têm, pelas contas da seção 9, de ~42 a ~48 s de fala no Insta (mais ~6 s de hook) e de ~47 a ~53 s no Face, e não "~45 a 55 s".
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: (118 palavras, ~47 s de fala + ~6 s de hook)
trecho: (132 palavras, ~53 s)
trecho: (110 palavras, ~44 s de fala + ~6 s de hook)
trecho: (120 palavras, ~48 s)
trecho: (105 palavras, ~42 s de fala + ~6 s de hook)
trecho: (117 palavras, ~47 s)
trecho: (120 palavras, ~48 s de fala + ~6 s de hook)
trecho: (115 palavras, ~46 s de fala + ~6 s de hook)
trecho: (127 palavras, ~51 s)
trecho: (112 palavras, ~45 s de fala + ~6 s de hook)
trecho: (129 palavras, ~52 s)
trecho: Os 6 novos de venda têm ~45 a 55 s de fala + ~6 s de hook
conta: 105 / 2,5 = 42
conta: 120 / 2,5 = 48
conta: 117 / 2,5 = 47
conta: 132 / 2,5 = 53
nota: a seção 9 do documento sai do gerador dos painéis (as palavras dos takes de cada rede ÷ 2,5 por segundo); a linha diz o que as contas dela dão: no Insta, de 42 (o nora94) a 48 (o nora95); no Face, de 47 (o nora94) a 53 (o nora92 e o nora95).
lista: 47, 44, 42, 48, 46, 45 = 42..48
lista: 53, 48, 47, 51, 52 = 47..53

## 9.7 a seção 6
doc: Na seção 6: falando no carro foram 4 vídeos (o nora69, o nora72, o nora73 e o nora80), com o Insta de 123 a 246 e o Face de 312 a 332; nos hooks de ritual (o F4), o Face foi de 22 a 339; no multi-ângulo (o F5, o nora79), o Face fez 339, não 334; o nora81 teve 1.410 views e 18 compartilhamentos; o desafio de pausar, 156; as cópias da astróloga, de 186 a 215 no Face.
csv: nora69-ig obs ~ a fala dela dirigindo
fonte: BIBLIOTECA-DE-TAKES.md
trecho: os 6 takes do Muse (`d1911-carro-T01` a `T06`) na imagem `d1711-PRE-carro-IMG-C`
trecho: o take novo `d2011-carro-T00-letras` (Muse, 10,1 s, na d1711-PRE-carro-IMG-C
trecho: ## nora80 (26/11/2026, editado às ~18h45): as letras + o corpo da maioria, no carro, blusa preta, a ametista
csv: nora63-fb views = 22
csv: noracurto2611-ig views = 156
csv: faixa fb views 30/11..01/12 = 186..215
csv: contagem fb 30/11..01/12 = 3
fonte: CLAUDE.md
trecho: nora87 = o v1 (postado ~03h de 30/11); nora88 = o v3
planilha: as views do nora69, do nora72, do nora73, do nora80, do nora79 e do nora81
nota: o F4 do documento é o nora62, o nora63, o nora66, o nora67, o nora69, o nora70 e o nora79: no Face, 231, 22, 27, 124, 326, 219 e 339. As 3 linhas do Face de 30/11 e 01/12 são o nora87, o nora88 e o nora89.
csv: nora62-fb views = 231
csv: nora66-fb views = 27
csv: nora67-fb views = 124
csv: nora70-fb views = 219
lista: 123, 142, 246, 157 = 123..246
lista: 326, 332, 312, 328 = 312..332
lista: 231, 22, 27, 124, 326, 219, 339 = 22..339

## 9.7 as citações
doc: nos hooks de ritual (o F4)
doc: não 334
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: | nora62, nora63, nora66, nora67, nora69, nora70, nora79 | Insta 122 a 159; Face 124 a 334 | sem ganho |
trecho: | F5 | Multi-ângulo (a câmera muda a cada take) | nora79 | Insta 135; Face 334 | sem ganho |

## 9.8 a hora do nora77-FACE
doc: O nora77-FACE foi ao ar às 19h27 de 24/11, não às 19h25.
planilha: o postado do nora77-fb (24/11 19h27)

## 9.8 a citação
doc: não às 19h25
fonte: MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md
citacao: sim
trecho: O nora77-FACE (3.650; 24/11 19h25)
