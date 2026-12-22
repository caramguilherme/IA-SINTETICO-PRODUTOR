# As fontes da 5ª resposta sugerida ao Muse (08/12/2026)

O arquivo de conferência da regra 1.9b para o texto entre os marcadores COLAR de `RESPOSTA-AO-MUSE-5-08-12.md`. O que o Muse disse vem do que ele mandou, guardado como veio (`RESPOSTA-MUSE-08-12-AUDITORIA-E-PLANILHA.md`); o controle vem do gerador dos 14 painéis (`arquivo/paineis/scripts/dia-0812/build_muse_0812.py`) e da contagem das minerações; os números, da planilha.

A conferência:

    python3 -I ferramentas-painel/conferir_fatos.py MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-AO-MUSE-5-08-12.md --fontes MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-AO-MUSE-5-08-12-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## regioes
pedido: Não precisa me mandar os documentos de novo || FIM

## abertura
doc: Recebi a auditoria e a planilha refeita. As correções que você fez nos seus arquivos estão certas. Faltam os acertos abaixo e as decisões que você pediu.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-AUDITORIA-E-PLANILHA.md
trecho: Faltam só duas decisões suas
nota: os 2 acertos são o item 1 (o controle) e o item 2 (os prints); as correções dele mexeram só nos arquivos dele (a conferência, a abertura).

## 1. o controle, o erro dele
doc: 1. O controle do Dia 2 não é o nora97 e não é o pacote do nora81. O controle é o nora98, um vídeo separado.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-AUDITORIA-E-PLANILHA.md
trecho: | Dia 2 | | 01h (dia seguinte) | Instagram | nora97 | venda · CONTROLE do corpo da maioria | corpo como no nora81: ameaça + 7 minutos, sem loteria — só no Dia 2, para medir |
fonte: arquivo/paineis/scripts/dia-0812/build_muse_0812.py
trecho: 'nora98': 'Dia 2, 01h (logo depois do nora93)'
trecho: M.V['nora98'] = v

## 1. o corpo A
doc: A fala dele é o corpo que mais se repete nas minerações: 23 vídeos com 80% ou mais do corpo igual, e 13 deles abrem com "Keep your mouth shut". O nora81 abria com as letras do nome.
fonte: copy-ia/2026-12-08-maioria-corpo-a/0-A-COPY-QUE-MAIS-SE-REPETE.md
trecho: **É o maior grupo: 23 vídeos com 80% ou mais do corpo igual.**
trecho: 13 abrem com "Keep your mouth shut"
trecho: a abertura do nora81 não é a da maioria
trecho: o pacote do nora81 era "as letras + o corpo da maioria + as 2 frases de reinício"
nota: o 23 e o 13 são os da contagem do 0-A (lidos contra o arquivo: "23 vídeos" e "13 abrem").

## 1. o Instagram e o Facebook do controle
doc: No Instagram, o nora98 vai com a ameaça, o dinheiro, os 7 minutos, os selos e o "amanhã às onze". No Facebook, vai sem nada disso, como no nora77-FACE.
fonte: arquivo/paineis/scripts/dia-0812/build_muse_0812.py
trecho: I2 = do corpo da maioria, só no Insta (a ameaça, o dinheiro, os 7 minutos, os selos, o "amanhã às onze")
trecho: No Face (4.1: sem ameaça, dinheiro, selos, “mande para você”, 7 minutos e “amanhã às '

## 1. o story do controle
doc: O Story dele: "Is this shift meant for you? A quick reading will tell you.", com o botão "SEE IF IT'S YOU".
fonte: arquivo/paineis/scripts/dia-0812/build_muse_0812.py
trecho: M.STORY['nora98'] = ('Is this shift meant for you? A quick reading will tell you.', "SEE IF IT'S YOU")

## 1. o nora97 no Dia 6
doc: O nora97 só vai ao ar no Dia 6, com a copy nova. Acerta isso no plano, na planilha e na régua da auditoria.
fonte: arquivo/paineis/scripts/dia-0812/build_muse_0812.py
trecho: 'nora97': 'Dia 6, 01h'
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-AUDITORIA-E-PLANILHA.md
trecho: **Decisões de 08/12 usadas como régua:**

## 2. os prints
doc: 2. Não abra o Instagram nem o Facebook da conta. Cancela a tarefa agendada de buscar os prints do Insights do aq09. Eu tiro os prints e te passo os números.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-AUDITORIA-E-PLANILHA.md
trecho: eu busco os prints do Insights do aq09 no Insta e no Face e te mando aqui, com os números.
fonte: FATOS-DO-ALUNO.md
trecho: nunca conectar o Insta ou o Face da Nora ao Muse (agendar pela API do Meta deu aviso de "conta possivelmente hackeada", Joao Paulo, 14ª leitura)

## as 2 decisões, o título
doc: As decisões que você pediu:
sem-fato: o título da lista.

## a planilha
doc: - A planilha fica só como agenda da semana, sem os números. Os números saem da minha planilha, e eu te passo o que você precisar.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-AUDITORIA-E-PLANILHA.md
trecho: usa essa planilha refeita ou mantém a leitura só no arquivo de resultados?
nota: a decisão é a recomendação da conferência (seção 3), que o aluno mandou escrever ("sim, escreve a resposta pra ele").

## o teste extra no Facebook
doc: - O teste extra no Facebook sai. As 3 variações só de edição fizeram 655, 292 e 206 views, e só a primeira passou da faixa. O teste do Facebook desta semana é o A, B e C do nora92.
csv: nora76var2711-fb views = 655
csv: nora77var2811-fb views = 292
csv: nora79var2911-fb views = 206
csv: faixa fb views 28/11..03/12 = 52..292
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/21-plano-datas-andando-08-12.md
trecho: Facebook: teste A/B do nora92. A = hook silencioso, B = hook em J-cut, C = sem hook.
nota: as 3 variações só de edição são o nora76-VAR2711-FACE (27/11), o nora77-VAR2811-FACE (28/11) e o nora79-VAR2911-FACE (29/11); do 28/11 ao 03/12, todo o Face ficou entre 52 e 292, e o 655 do 27/11 passa disso.

## as 3 respostas, o título
doc: Três respostas da sua lista:
sem-fato: o título da lista.

## os cliques por vídeo
doc: - Os cliques por vídeo: não dá para separar. O painel de cliques conta por link e por dia, não por vídeo. Por vídeo, o que existe são as visitas ao perfil e os toques no Story.
fonte: CLAUDE.md
trecho: **Tracker:** em 25/11, 16 cliques, todos do Face, e a venda.
fonte: METRICAS-NORA.csv
trecho: 10 visitas ao perfil, 2 follows
nota: o Tracker da Appyon mostra os cliques por link (STORYIG e FACE) e por dia; a visita ao perfil e o toque no story vêm do Insights de cada Reel.

## o funil em espanhol
doc: - O funil em espanhol: só libera depois de 100 vendas no inglês. Fica fora.
fonte: FATOS-DO-ALUNO.md
trecho: o funil em espanhol só libera para quem já fez mais de 100 vendas no inglês

## o teto de views
doc: - O teto de views: os aquecimentos fizeram 622 e 577. Os curtos acima de mil (2.204 e 1.705) eram vídeos sem fala, com a Índia em 1º lugar, e não aquecimentos.
csv: noraaq01-ig views = 622
csv: noraaq02-ig views = 577
csv: nora64-ig views = 2204
csv: ini1811-ig views = 1705
csv: nora64-ig pais1 ~ India
csv: ini1811-ig pais1 ~ India
csv: nora64-ig video ~ sem fala
csv: ini1811-ig video ~ sem fala

## o aq09 e o Dia 1
doc: O aq09 só conta no Dia 1 se o nora92 for ao ar no mesmo dia.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/21-plano-datas-andando-08-12.md
trecho: Dia 1 é o dia em que o nora92 for ao ar.
fonte: MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-AUDITORIA-E-PLANILHA.md
trecho: | Dia 1 | 08/12 (aq09) | 18h08 | Instagram + Facebook | aq09 | aquecimento |
