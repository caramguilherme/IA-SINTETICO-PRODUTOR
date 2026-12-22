# Painéis de VENDA da mineração de 03/12/2026: nora92 a nora97, Insta e Face, nos mesmos links da fase do gancho (regra 11.2).
# A decisão do aluno (03/12 ~16h25): "nos vídeos de venda, a gente vai se basear nos vídeos da mineração… copiar a copy, fazer igual exatamente…
# do Nora 92 pra frente… aquilo que mais se repete… 100% igual"; (~22h10) "pode montar / mas o painel do nora 92 ao nora 97 ja esta pronto,
# teria que apenas atualizar eles".
# - A mineração: `referencias-virais/2026-12-03-mineracao/LEIA.md` (8 vídeos, 5 contas, 5 roteiros; todas vendem Appyon).
# - Os 3 prompts (regra 4b): `copy-ia/2026-12-03-mineracao/`. A fala é a cópia fiel em inglês dos EUA, com o mínimo de palavras trocadas
#   (o aviso de 22/09, regra 2.6), sem cartas (3.5), sem "link" (3.4) e pela regra 10.13 do Muse.
# - O cenário, a roupa, o objeto e a tela de cada um iguais aos do vídeo copiado (a Nora é loira, como a do m03 e do m06); a bandeira pequena (8.3).
# - O Face: o T01 gerado de novo (4.2), sem ameaça, dinheiro, selos, pedidos e prazos (4.1), e o fim no 1º comentário (4.3).
# Usa os helpers do build_fase_gancho.py (a Nora menos perfeita, a 10.13, o SEM_SUSPIRO). Uso (raiz):
#   python3 -I arquivo/paineis/scripts/dia-0312/build_mineracao_0312.py [nora92 ...]
# DESDE 06/12/2026 ~12h30 (o aluno: "PODE"): a FALA é a copy da outra IA (o bloco "A COPY DA OUTRA IA", abaixo), com os hooks de 4 ou 5
# planos da regra 4c; a cópia da mineração de 03/12 ficou só no cenário, na roupa, no objeto e nos sons. O que está escrito acima é o de 03 e 04/12.
import copy, re, sys, pathlib, importlib.util

R = pathlib.Path(__file__).resolve().parents[4]
s = importlib.util.spec_from_file_location('bfg', R / 'arquivo/paineis/scripts/dia-0112/build_fase_gancho.py')
BFG = importlib.util.module_from_spec(s); s.loader.exec_module(BFG)
B29, B27, B23, B24 = BFG.B29, BFG.B27, BFG.B23, BFG.B24
FB = B27.FB
# 06/12: a copy da outra IA passou pelos 4 prompts da regra 4b (`copy-ia/2026-12-06-outra-ia/`); a mineração de 03/12 segue sendo a do cenário e dos sons
COPY_IA = 'copy-ia/2026-12-06-outra-ia'
for _a in ('1-ESTRUTURA-INVISIVEL.md', '2-MODELAGEM.md', '3-VARIACOES.md', '4-POTENCIALIZACAO.md'):
    assert (R / COPY_IA / _a).exists(), _a
MINERACAO_DIR = 'referencias-virais/2026-12-03-mineracao'
MINERACAO = MINERACAO_DIR + '/LEIA.md'
DIA = 'd0312'
CTA_FACE_G = BFG.CTA_FACE_G
G_CTA_FACE = B29.G_CTA_FACE

# os gestos de sempre (sem palavra da fala dentro: a trava de bigramas do B27.conferir)
G = dict(
    calma='she holds a calm, knowing look',
    seria='she holds a calm, serious look and gives one slow nod',
    inclina='she leans in slightly toward the lens with a serious look',
    sobrancelha='her eyebrows lift with a hopeful, bright look and a small smile grows',
    alivio='she holds a serious look in the first half and in the closing half a relieved smile appears',
    confiante='she holds a calm, confident look and nods slowly',
    encoraja='she leans in slightly with an encouraging look',
    dois='she gives two small nods with a warm, encouraging look',
    sorriso='she holds a warm, hopeful smile',
    cuidado='she holds a calm, serious, caring look',
    pequeno='she holds a warm, knowing look and gives one small nod',
    baixo='she glances down toward the lower left corner of the frame with a warm, encouraging smile, then back at the lens',
    olhos='her eyes widen with an excited, knowing smile and she gives one quick nod',
    sussurro='she leans in slightly toward the lens with a serious look and her voice gets quieter',
    cabeca='she tilts her head slightly with a gentle, understanding look',
)

# ---------------- os 6 vídeos de venda ----------------
# 04/12/2026 ~20h10, sem data com prazo na fala (o Caio1094 em DM, 10h00: "quando passa a data não entrega mais"; o aluno: "quem assistir dps, vai ver
# de data e nao vai mais fazer sentido… nao tem outra frase/palavra pra por no lugar?"): o "before December seventh" vira "today" (nora92 e nora95), o
# "on December fourth, fifth or sixth" vira "this week" (nora93; "today" no nora97), o "before December sixth/eighth" sai ("Not everyone will see this
# video." / "…be shown this video.") e a caixa do topo do nora92 vira "IN THE NEXT 7 DAYS". O "best December" do nora94 vale até 31/12 e fica.
V = {
    # R1: a mystikjam (m01 = m04, 292 mil views, 42x os seguidores), já em inglês. A moça de moletom preto, sentada à mesa, com o pêndulo de cristal
    # sobre o tabuleiro do zodíaco e as velas; no topo "SCORPIO: SOMETHING BIG IS ABOUT TO HAPPEN TO YOU BEFORE DECEMBER 7TH" e o 777 no canto.
    'nora92': dict(
        pref='pendulo', hora='21h00 de 04/12 (sexta; 19h em Nova York; o aluno, 04/12 ~19h20)', prazo='até ~20h15 de 04/12',
        roteiro='R1', conta='mystikjam (m01 = m04, 292 mil views, 42x os seguidores)', formato='falado sentada à mesa, com o pêndulo sobre o tabuleiro do zodíaco',
        gancho_tipo='falado desde o 1º quadro, sem hook visual (signo + cena)', corpo='o espelho da dor de Escorpião + a promessa + a condição + os selos',
        persona='Escorpião', cenario='a sala com a estante, à tarde, à mesa com o tabuleiro',
        g_face_gancho='she holds a calm, knowing look, as if she can see the woman she is talking about',
        roupa_pt='moletom preto liso, largo', roupa='her plain black oversized hoodie with no logo and no text',
        lugar_pt='na sala, à tarde, sentada à mesa de madeira, com a estante alta atrás, o tabuleiro do zodíaco, o pêndulo, a vela e a ametista',
        # 03/12 ~22h45 (a folha do m01): de dia, na sala com a estante alta à direita e as plantas; 1 vela no pote âmbar e a ametista à direita
        cena_en=('in the late afternoon in the living room of a real lived-in American home, she sits at a wooden table; behind her a tall wooden bookshelf full '
                 'of books at the right side and a few green plants, in warm afternoon light; in front of her on the table lies a round black zodiac mat with '
                 'the twelve zodiac symbols drawn in thin white lines around its edge (only symbols, no letters, no words and no numbers); at the right side of '
                 'the mat, a lit candle in an amber glass jar and a small amethyst cluster; on a lower shelf behind her, a small real American cloth flag in a '
                 'simple wooden frame with glass, about the size of a sheet of paper, never touching her head'),
        # 04/12 ~13h45 (o aluno, na imagem do aq02: "saiu bugao a mao dela"): a pegada do pêndulo descrita dedo por dedo (LICOES, 04/12)
        mao_img=('with her right hand raised in front of her, at the height of her pendant necklace, she holds a clear quartz crystal pendulum by the very top of its thin silver chain, the chain '
                 'pinched between the tips of her thumb and index finger, the back of her hand turned slightly toward the camera, her middle, ring and little '
                 'fingers gently curled together under the index finger, a natural relaxed grip with normal knuckles and nails; the chain hangs straight down '
                 'and the crystal hangs just above the center of the zodiac mat; her other hand rests flat on the table beside the mat'),
        segura=('her right hand holds the clear quartz crystal pendulum by the top of its thin silver chain, pinched between the tips of her thumb and index '
                'finger, the other three fingers gently curled, the hand keeping the same natural shape the whole clip, the crystal hanging just above the center '
                'of the round zodiac mat, still or swinging slowly in a small circle; her other hand rests flat on the table beside the mat'),
        objeto=('the clear quartz crystal pendulum in her hand, the round black zodiac mat with the white symbols, the lit candle in the amber jar, the small '
                'amethyst cluster and the small framed American flag on the lower shelf'),
        obj_pt='o pêndulo de cristal na mão, o tabuleiro preto do zodíaco, a vela acesa e a ametista',
        enquadre='from the waist up, so the zodiac mat on the table is visible', luz='warm natural afternoon light',
        som='quiet living room sound in the afternoon', bandeira_pt='a bandeira pequena num quadro de madeira, na prateleira de baixo da estante',
        conf_obj=('o pêndulo de cristal transparente na corrente de prata, sobre o meio do tabuleiro; o tabuleiro preto redondo com os 12 símbolos brancos do '
                  'zodíaco e NENHUMA letra ou número; a vela acesa no pote âmbar e a ametista à direita'),
        topo='SCORPIO: SOMETHING BIG IS ABOUT TO HAPPEN TO YOU IN THE NEXT 7 DAYS', numeros=[('777', 79, 18), ('11:11', 17, 22)],
        # 04/12 ~14h, medido no m01 (antes: 777 em 80/11, que batia na caixa, e o vídeo todo): a caixa do topo de 0 a ~7,7 s (9 a 16% da altura),
        # o 777 logo abaixo dela de 0 a ~9,5 s e o 11:11 de ~14 s em diante
        topo_quando='de 0 a ~7,7 s, uma caixa escura pequena (9 a 16% da altura), como no m01 (medido em 04/12)',
        numeros_onde={'777': 'de 0 a ~9,5 s, logo abaixo da caixa do topo (medido no m01)', '11:11': 'de ~14 s até o fim (medido no m01)'},
        musica='um coro angelical, triste e sem batida, bem baixo (~−24 dB, como no m01); no fim, uma subida curta da música (o m01 tem uma em 1:31)',
    ),

    # R2: o "Vas a ganar la lotería" (m03, a loira, e m05, a morena: o mesmo roteiro em 2 contas, o mais repetido). Ajoelhada no chão, as mãos em oração,
    # a estátua de São Miguel no chão no meio de um círculo de velas; o 11:11 e o 222 nas laterais; sem texto no topo. A blusa caramelo é a do m05
    # (a preta do m03 ficaria igual ao moletom preto do nora92: regra 8.2).
    'nora93': dict(
        pref='oracao', hora='0h00 de 05/12 (22h de sexta, 04/12, em Nova York)', prazo='até ~23h15 de 04/12',
        roteiro='R2', conta='a loira do m03 e a morena do m05 (o mesmo roteiro em 2 contas, o mais repetido da mineração)',
        formato='falado ajoelhada no chão, as mãos em oração, com São Miguel no círculo de velas',
        gancho_tipo='falado desde o 1º quadro, sem hook visual (promessa extrema: a loteria)', corpo='o corpo da maioria (a escolhida, o portal, os 3 selos) + o CTA da leitura',
        persona='a escolhida (sem signo)', cenario='a sala de jantar, ajoelhada no chão, com São Miguel no círculo de velas na frente dela',
        g_face_gancho='she leans in slightly toward the lens with a serious look and her voice gets quieter',
        roupa_pt='blusa de botão caramelo, lisa, de manga comprida', roupa='her plain camel-colored long-sleeve button-up blouse with no logo, and dark jeans',
        lugar_pt='na sala de jantar, de dia, ajoelhada no piso de madeira escura, com a estátua de São Miguel no chão, na frente dela, no meio de um círculo de velinhas acesas',
        cena_en=None,
        # 03/12 ~22h40: no m03 e no m05, São Miguel fica NA FRENTE dela, no meio do círculo de velas, e o cômodo é a sala de jantar (o armário de
        # madeira à esquerda, a cadeira preta à direita, a planta, o piso de madeira escura); ela ajoelhada, as mãos em oração logo acima das asas.
        cena_video=('in daylight in a real lived-in American dining area with a light-gray wall and a dark wood floor, she kneels upright on the floor with both '
                    'hands pressed together in prayer; on the floor right in front of her a colorful statue of Saint Michael the Archangel with white wings, '
                    'fully visible, in the middle of a ring of small lit tealight candles; behind her a tall dark wooden hutch at the left, a black wooden '
                    'dining chair at the right and a green potted plant; a small framed American flag on the hutch'),
        prompt_cena=('RAW photo taken in daylight in a real lived-in American dining area with a light-gray wall and a dark wood floor, from about one meter in '
                     'front of her at the height of her face, the camera slightly above the statue (no phone, phone stand or tripod visible): she kneels upright '
                     'on the floor, both hands pressed together in prayer at heart height, just above the wings of the statue, looking straight into the camera '
                     'with a calm, serious look and her lips closed; she wears {roupa}; framed from her waist up, her face in the upper middle of the image; on '
                     'the floor right in front of her, in the lower middle of the image, a colorful statue of Saint Michael the Archangel about 40 centimeters '
                     'tall with white wings and a red cape, fully visible (never cut off and never hidden), standing in the middle of a ring of small lit tealight '
                     'candles on the floor, each with a small real flame, with a few pink rose petals between them; on the floor at her right side, a glass jar '
                     'of coarse pink salt; behind her, a tall dark wooden hutch cabinet at the left side of the image, a black wooden dining chair at the right '
                     'side and a green potted plant hanging near the window light; on the hutch, a small real American cloth flag in a simple wooden frame with '
                     'glass, about the size of a sheet of paper, never touching her head; soft natural daylight;'),
        segura='she stays kneeling upright on the wood floor with both hands pressed together in prayer at heart height the whole time',
        objeto=('the colorful statue of Saint Michael the Archangel standing on the floor in front of her inside the ring of small lit tealight candles, '
                'the glass jar of pink salt, the dark wooden hutch with the small framed American flag on it'),
        obj_pt='a estátua de São Miguel no chão, na frente dela, no meio do círculo de velinhas acesas',
        enquadre='from her waist up, kneeling on the floor behind the statue', luz='soft natural daylight',
        som='quiet dining room sound in the daytime', bandeira_pt='a bandeira pequena num quadro de madeira, em cima do armário de madeira escura',
        conf_obj=('ela ajoelhada no chão, as 2 mãos juntas em oração logo acima das asas da estátua; a estátua de São Miguel inteira no chão, NA FRENTE dela, no '
                  'meio do círculo de velinhas acesas; o pote de sal rosa ao lado'),
        topo=None, numeros=[('11:11', 20, 23), ('222', 80, 21)],
        musica='um coro angelical, calmo e sem batida, bem baixo (~−30 dB, como no m03)',  # o hook (o riser e os outros) está na linha dos sons desde 06/12
    ),
}


G['aponta'] = 'she points her index finger toward the lens for a moment with a serious look'

# R3: "No muevas ese dedo" (m07 = m08, a de óculos; sem os óculos na Nora). Sentada à mesa, de blusa preta de cetim, a carta de São Miguel erguida ao
# lado do rosto, a ametista e a vela na mesa, a cortina bege atrás; o 888 e o 222 na tela; sem texto no topo. Carta na mão: sem "receive" (3.6).
V['nora94'] = dict(
    pref='carta-miguel', hora='21h00 de 05/12 (sábado; 19h em Nova York)', prazo='até ~20h15 de 05/12',
    roteiro='R3', conta='a de óculos (m07 = m08; saraah.lewiis ou wandageorgeus)', formato='falado sentada à mesa, com a carta de São Miguel erguida ao lado do rosto',
    gancho_tipo='falado desde o 1º quadro, sem hook visual (a interrupção: "não mexe esse dedo")', corpo='o corpo da maioria (a fé, São Miguel, as correntes, o futuro vivido, os selos)',
    persona='a escolhida (sem signo)', cenario='a mesa de jantar com a cortina bege, à noite, com a ametista e a vela',
    g_face_gancho='she points her index finger toward the lens for a moment with a serious look',
    roupa_pt='blusa preta de cetim, de botão, lisa', roupa='her plain black satin button-up blouse with no logo',
    lugar_pt='à mesa de jantar, à noite, com a cortina bege atrás, a carta de São Miguel erguida ao lado do rosto, a ametista e a vela acesa na mesa',
    cena_en=('at night in the dining nook of a real lived-in American home, she sits at a light wooden table; behind her long beige linen curtains and a warm '
             'floor lamp turned on; on the table in front of her, a large purple amethyst cluster and a lit white candle in a short glass jar; on the wall '
             'beside the curtains, a small real American cloth flag in a simple wooden frame with glass, about the size of a sheet of paper, never touching her head'),
    mao_img=("with one hand she holds one card upright beside her shoulder, a hand's width away from her face, showing its front: the classic colorful "
             'devotional picture of Saint Michael the Archangel with white wings, a red cape and a raised sword, with no text, no letters and no numbers anywhere '
             'on the card; her other hand rests on the table'),
    segura=("one hand holds the devotional picture card upright beside her shoulder, a hand's width in front of her face and never covering it; her other "
            'hand rests on the table or moves gently for emphasis'),
    objeto=('the Saint Michael picture card in her hand, the purple amethyst cluster and the lit white candle on the table, the beige curtains and the small '
            'framed American flag'),
    obj_pt='a carta de São Miguel erguida ao lado do rosto, a ametista e a vela acesa',
    enquadre='from the waist up', luz='warm lamp light at night', som='quiet dining room sound at night',
    bandeira_pt='a bandeira pequena num quadro de madeira, na parede ao lado da cortina',
    conf_obj=('a carta erguida ao lado do ombro com a figura colorida de São Miguel (asas brancas, capa vermelha, espada) e NENHUM texto; a ametista roxa e a '
              'vela branca acesa na mesa'),
    topo=None, numeros=[('888', 22, 24), ('222', 78, 11)],
    musica='um piano emotivo, sem batida, baixo (~−16 dB, como no m07)',
)

# R4: os signos no papel (m06, a loira de regata caramelo: "Tauro, Géminis y Acuario"). Sentada na cama, o papel escrito à mão numa mão e o
# indicador erguido na outra; o 11:11 e o 222 na tela; sem texto no topo. O "free" verdadeiro (27/11) e sem o "elige tres cartas" (3.5); sem a
# credencial ("soy consejera espiritual"). Papel na mão: sem "receive" (3.6).
V['nora95'] = dict(
    pref='signos-papel', hora='0h00 de 06/12 (22h de sábado, 05/12, em Nova York)', prazo='até ~23h15 de 05/12', free=True, papel=True,
    roteiro='R4', conta='a loira do m06 (saraah.lewiis ou wandageorgeus)', formato='falado sentada na cama, com o papel dos 3 signos na mão',
    gancho_tipo='falado desde o 1º quadro, com o papel dos signos (o gancho visual e o falado juntos)', corpo='o corpo da maioria (a fé, o presentimento, São Miguel, os 7 minutos, os selos, a frequência)',
    persona='Touro, Gêmeos e Aquário', cenario='o quarto com a cabeceira escura e o abajur, à tarde',
    g_face_gancho='she points her index finger toward the lens for a moment with a serious look',
    roupa_pt='regata canelada caramelo, lisa', roupa='her plain caramel-brown ribbed tank top with no logo',
    lugar_pt='no quarto, no fim da tarde, sentada na cama, com o papel dos 3 signos numa mão e o indicador erguido na outra',
    cena_en=('in the late afternoon in a real lived-in American bedroom with a warm gray wall, she sits on her bed; behind her a dark gray upholstered '
             'headboard, a bedside lamp with a white shade turned on at her right side and a small framed landscape picture on the wall; on the wall above the '
             'lamp, a small real American cloth flag in a simple wooden frame with glass, about the size of a sheet of paper, never touching her head'),
    mao_img=("with one hand she holds a small white paper card upright beside her shoulder, a hand's width away from her face, with exactly three words "
             'handwritten in black marker on three lines, TAURUS, GEMINI and AQUARIUS, spelled exactly like that, and nothing else written on it; her other '
             'hand is raised beside it with the index finger pointing up'),
    segura=("one hand holds the small white paper with the three handwritten words upright beside her shoulder, a hand's width in front of her face and never "
            'covering it; her other hand stays raised with the index finger pointing up or rests in her lap'),
    objeto='the small white paper with the three handwritten words in her hand, the dark headboard, the lit bedside lamp and the small framed American flag',
    obj_pt='o papel branco com TAURUS, GEMINI e AQUARIUS escritos à mão',
    enquadre='from the waist up', luz='warm late-afternoon light and the bedside lamp', som='quiet bedroom sound in the late afternoon',
    bandeira_pt='a bandeira pequena num quadro de madeira, na parede acima do abajur',
    conf_obj=('o papel branco com TAURUS, GEMINI e AQUARIUS escritos à mão, em 3 linhas, com as letras certas (se vier errado, gere de novo), e nada mais '
              'escrito; o indicador da outra mão erguido'),
    topo=None, numeros=[('11:11', 22, 23), ('222', 78, 21)],
    musica='uma música calma e sem batida, bem baixa (como no m06)',
)

# R5: o cravjulian (m02, 363 mil views): o único com HOOK VISUAL (~6 s antes da fala: o "shh" e o sal rosa derramado do pote no prato), ajoelhado no
# chão ao lado da cama, de camiseta preta. O texto do topo só no hook. O parente no céu entra (a regra 2.4 saiu em 29/11).
V['nora96'] = dict(
    pref='sal', hora='21h00 de 06/12 (domingo; 19h em Nova York)', prazo='até ~20h15 de 06/12',
    roteiro='R5', conta='cravjulian (m02, 363 mil views, 2,5x os seguidores)', formato='hook visual (o sal no prato, ~6 s) + falado ajoelhada no chão ao lado da cama',
    gancho_tipo='COM hook visual: o "shh" e o sal derramado no prato antes da fala (o único da mineração)', corpo='o parente no céu + a virada do dinheiro + os selos + a âncora',
    persona='a que paga tudo (sem signo)', cenario='o quarto à noite, ajoelhada no chão ao lado da cama, com o pote de sal e o prato rosa',
    g_face_gancho='she leans in slightly toward the lens with a serious look and her voice gets quieter',
    roupa_pt='camiseta preta lisa e calça jeans escura', roupa='her plain black crew-neck T-shirt with no logo and dark jeans',
    lugar_pt='no quarto, à noite, ajoelhada no chão de madeira ao lado da cama, com o pote de sal rosa e o prato rosa no chão',
    cena_video=('at night in a real lived-in American bedroom, she kneels on the medium-brown wooden floor right beside her bed, the side of the bed with a '
                'peach-beige duvet at the right; behind her a window with closed white blinds and soft warm lamp light; on the floor in front of her, a pale-pink '
                'plate with a small pile of coarse pink salt and a tall glass jar of pink salt beside it'),
    hook=dict(
        img_a='d0312-sal-IMG-HOOK', clip='d0312-sal-HOOK-sal',
        prompt_a=('RAW photo taken at night in a real lived-in American bedroom, from about one meter in front of her at the height of her face (no phone, '
                  'phone stand or tripod visible): she kneels on the medium-brown wooden floor right beside her bed, the side of the bed with a peach-beige '
                  'duvet hanging down at the right side of the image; behind her a window with closed white blinds and soft warm lamp light; on the floor in '
                  'front of her, an empty round pale-pink ceramic plate and, next to it, a tall clear glass jar full of coarse pink salt; she wears {roupa}; '
                  'framed from her waist up, her face in the upper middle of the image, looking straight into the camera with a calm, secretive look; she '
                  'holds the index finger of one hand against her closed lips in a silent shush gesture and her other hand rests on her thigh; on the '
                  'windowsill, a small real American cloth flag in a simple wooden frame with glass, about the size of a sheet of paper, never touching her head;'),
        prompt_clip=('Generate exactly ONE video clip, only one version, vertical 9:16, about 6 seconds, using the attached image ({img_a}) as the first frame. '
                     'No one speaks and there is no music. Name it {clip}. The camera stays completely still. She keeps her index finger on her closed lips for '
                     'one second, then lowers that hand, picks up the glass jar of pink salt from the floor and slowly pours the coarse pink salt onto the '
                     'pale-pink plate, making a small pile, then sets the jar down beside the plate and looks back at the lens with a calm, knowing look. Her '
                     'lips stay closed the whole time. Sound: the quiet room at night and the soft sound of the salt falling on the plate. Each hand has '
                     'exactly five fingers; no text, no captions.'),
        mudanca_b=('her finger is no longer on her lips: both hands rest on her thighs and she looks into the camera with a calm, serious look; the pale-pink '
                   'plate on the floor now holds a small pile of coarse pink salt, and the glass jar, now a little less full, stands beside the plate.'),
        conf_a=('ela ajoelhada no chão ao lado da cama, o dedo nos lábios (o “shh”), o prato rosa VAZIO e o pote de vidro cheio de sal rosa no chão, na frente dela'),
        conf_clip=('ela tira o dedo dos lábios, pega o pote, derrama o sal no prato, devolve o pote ao chão e olha para a câmera; ninguém fala; 5 dedos em cada mão'),
        conf_b='o prato agora com o montinho de sal rosa, o pote ao lado, as 2 mãos nas coxas'),
    segura=('she stays kneeling on the wooden floor beside the bed, close to the camera; her hands rest on her thighs, and from time to time one hand points '
            'its index finger toward the lens for emphasis'),
    objeto='the pale-pink plate with the small pile of pink salt and the glass jar of pink salt on the floor, the bed with the peach-beige duvet and the window blinds',
    obj_pt='o prato rosa com o sal e o pote de sal no chão, na frente dela',
    enquadre='from her waist up, kneeling on the floor', luz='soft warm lamp light at night', som='quiet bedroom sound at night',
    bandeira_pt='a bandeira pequena num quadro de madeira, no parapeito da janela',
    conf_obj='o prato rosa com o montinho de sal e o pote de vidro de sal rosa no chão, na frente dela',
    topo="DON'T TELL ANYONE WHAT'S ABOUT TO HAPPEN TO YOU...", topo_so_hook=True, numeros=[],
    musica='uma música lo-fi calma e sem batida, baixa (~−9 dB, como no m02); no hook, o sino e o som que sobe antes da fala (eu ponho, regra 12.4)',
)

# R2 de novo: o mais repetido da mineração (2 contas), na versão do m03 (a blusa preta sem manga), no mesmo cenário do nora93, como as 2 contas
# fizeram. Sem data com prazo desde 04/12 ~20h10 (o "today" e o "Not every woman will see this video today." no lugar do "this week" e do "Not everyone will see this video." do nora93; a 4ª etapa da 4b, 04/12 ~20h30).
V['nora97'] = copy.deepcopy(V['nora93'])
V['nora97'].update(
    pref='oracao-preta', hora='0h00 de 07/12 (22h de domingo, 06/12, em Nova York)', prazo='até ~23h15 de 06/12',
    conta='a loira do m03 (a mesma fala e o mesmo cenário do nora93, na versão da blusa preta: o roteiro mais repetido, em 2 contas)',
    roupa_pt='blusa preta lisa, sem manga, de gola redonda', roupa='her plain black sleeveless top with a round neck and no logo, and dark jeans',
)

# ---------------------------------------------------------------------------------------------------------------------------------------------------------
# 04/12/2026 ~13h40, as decisões do aluno sobre a resposta da outra IA (`MATERIAIS-HOOKS-VISUAIS/LEIA.md`):
#  - o caminho A ("a partir do nora92, e do aq02, que nenhum deles foi produzido ainda. so atualizar os paineis"): a Nora com ~40 anos, a nora-v5-blueprint
#    (`MATERIAIS-NORA-V5/PROMPTS.md`); o aq01 já foi ao ar com a v4b e não se gera de novo;
#  - os hooks visuais ("desde o nora92, e começando pelos que ela sugeriu… hooks visuais a gente gera umas 3 ou 4 imagens, uns 3 ou 4 videos, se necessario,
#    pra ter os cortes certinhos do hook, e juntar em um hook só… e abusar do riser, e demais sons, no hook visual"): os 5 primeiros do ranking dela que
#    cabem no cenário de cada vídeo (07 no nora92, 02 no nora93, 25 no nora94, 24 no nora95, 13 no nora97); o nora96 segue com o sal da mineração;
#  - as cartas ("pode liberar cartas sim"): a regra 3.5 saiu; o nora94 abre com as 2 cartas, 1 e 2;
#  - a 4ª etapa da 4b nos outros painéis (a trava pede): 1 take por vídeo, fora do Face (`copy-ia/2026-12-03-mineracao/4-POTENCIALIZACAO.md`).
FOLHA = BFG.FOLHA_V5
B29.DESC_V4 = BFG.DESC_V5
AVATAR_TXT = ('A Nora com ~40 anos (a nora-v5-blueprint, de 04/12; antes de tudo, a foto e a folha nova pelos 2 prompts de `MATERIAIS-NORA-V5/PROMPTS.md`, '
              'e me mande as 2 para eu conferir).')

# ---------------------------------------------------------------------------------------------------------------------------------------------------------
# 06/12/2026 ~12h30, A COPY DA OUTRA IA NOS 6 DE VENDA (o aluno, ~02h05: "vamos testar nesses videos de venda igual a outra ia sugeriu, com a copy dela, sem
# essas iscas de engajamento… nao é pra mudar palavra e frase"; ~10h50, as 8 cenas do desejo, o "Go there now." e o signo no nora92; ~11h10, o CTA dela com a
# seta e o nora93 com a copy dela e a chuva; ~11h25, o hook no Face como está; ~12h, "PODE" às trocas da 7ª resposta dela):
#  - a fala é a dela, palavra por palavra (`MATERIAIS-ANALISE-COPY-OUTRA-IA/RESPOSTA-6-OUTRA-IA-06-12.md`, com as trocas da 7ª resposta), menos o T02 do nora95,
#    que fica a frase aprovada às ~10h50 (a regra 10.13 conta só as palavras de conteúdo: o "a" não conta); os 2 dois-pontos dela viraram vírgula (o Muse lê
#    "brief pause"; LICOES 30/11) e o "I'M READY" do aq05 virou "I'm ready";
#  - os takes são os da Central (as frases inteiras juntas até 22 palavras), NA ORDEM DA COLAGEM, escolhida para a Central não juntar 2 partes num take:
#    o T01 (I1) e o CTA do story (I7) só no Insta; o direcionamento ao 1º comentário (Fd), o pedido de comentário (Fc) e o T01 gerado de novo (F1) só no Face;
#    o corpo (S) nos 2. Na edição: Insta = I1 + S + I7; Face = F1 + S + Fc + Fd (o comentário antes do direcionamento: a 7ª resposta dela);
#  - os 5 hooks escolhidos (05/12 ~21h05), em 4 ou 5 planos (regra 4c), com os 4 ajustes de cena dela (a 5ª rodada) e os meus consertos de 05/12 (o LEIA.md da
#    pasta, "A 4ª resposta"); o conserto 10 (o T01 do Insta com a nota na mão, numa colagem à parte) saiu: a voz do T01 entra ainda no último plano do hook
#    (corte em J) e o T01 fica um só, que serve com e sem o hook (a 7ª resposta dela: "não queremos mudar a copy entre A e B");
#  - o nora93, o nora94 e o nora95 com o hook só no Insta (o dinheiro na tela; ~11h25); o nora92, o nora96 e o nora97 com o teste A/B do Face (4.9), o 92 e o 97
#    com o final da capela escondida no lugar do dinheiro (4.1).
COPY_OUTRA_IA = 'MATERIAIS-ANALISE-COPY-OUTRA-IA/RESPOSTA-6-OUTRA-IA-06-12.md'
CTA_LONGO = 'The second part of this message is waiting in my Stories. Go before it disappears.'
CTA_CURTO = 'Your first card already knows. Pick three in my Stories.'
HORA = 'horário a combinar (você me avisa antes de postar)'
PRAZO = 'uns 45 min antes do horário que você me avisar'
CORPO_CSV = 'a copy da outra IA (as 3 cartas de 2027, os 4 desejos, os números, a dúvida, a cena do desejo) + o CTA dela'
G['ergue'] = 'she raises her index finger beside her face with a serious look'

# (categoria, fala, gesto, sufixo do arquivo), na ordem da colagem; F1 = o T01 de novo (fala None); o gesto 'face_gancho' é o g_face_gancho do vídeo e
# o 'cta_face', o G_CTA_FACE (o olhar para baixo, onde fica o 1º comentário)
TK = {
    'nora92': [
        ('I1', "There's a Scorpio woman lying in bed with her phone in hand, wondering what her next chapter might hold.", 'calma', 'escorpiao-cama'),
        ('S', 'The pendulum stopped on Scorpio. Three cards hold a message about twenty twenty-seven. Love, abundance, peace, purpose.', 'seria', 'pendulo-tres-cartas'),
        ('S', 'Which one has been quietly asking for your attention? Scorpio caught your eye.', 'cabeca', 'qual-deles'),
        ('S', 'Eleven eleven on a clock, two two two on a receipt, or déjà vu may make you pause.', 'sobrancelha', 'numeros'),
        ('S', 'A decision you keep avoiding, a relationship without clarity, or an opportunity you hoped would arrive by now.', 'cuidado', 'duvida'),
        ('S', 'Three cards and a few honest questions, then picture putting your phone down finally knowing what you want.', 'sorriso', 'desejo-celular'),
        ('I7', CTA_LONGO, 'baixo', 'cta-story'),
        ('Fd', 'The next part of this message is in the first comment. Go there now.', 'cta_face', 'FACE-1o-comentario'),
        ('Fc', 'Comment two two two below if you believe this message found you for a reason.', 'dois', 'FACE-comente-222'),
        ('F1', None, 'face_gancho', 'FACE-gancho'),
    ],
    'nora93': [
        ('I1', 'As I kneel before Saint Michael, ask yourself what abundance would mean in your life.', 'calma', 'ajoelhada-abundancia'),
        ('S', 'Three cards hold a message about twenty twenty-seven, shaped by the question your heart keeps returning to. Love, abundance, peace, purpose.', 'seria', 'tres-cartas'),
        ('S', 'Which one would change how you experience the year ahead?', 'cabeca', 'qual-deles'),
        ('S', 'Eleven eleven on the clock, two two two on a receipt, or déjà vu can make you pause.', 'sobrancelha', 'numeros'),
        ('S', "Maybe it's a decision you can't settle, love that feels unclear, or an opportunity that hasn't arrived.", 'cuidado', 'duvida'),
        ('S', 'Stay with that question, and imagine waking up without that knot in your stomach.', 'sorriso', 'desejo-acordar'),
        ('I7', CTA_LONGO, 'baixo', 'cta-story'),
        ('Fd', 'The next part is waiting in the first comment. Go there now.', 'cta_face', 'FACE-1o-comentario'),
        ('Fc', 'Comment amen below if this message speaks to your hopes for twenty twenty-seven.', 'dois', 'FACE-comente-amen'),
        ('F1', None, 'pequeno', 'FACE-gancho'),
    ],
    'nora94': [
        ('I1', "Don't move that finger. The next chapter deserves a closer look.", 'aponta', 'nao-mexe-o-dedo'),
        ('S', 'Three cards hold a message for twenty twenty-seven, but your own question gives that year meaning. Love, abundance, peace, purpose.', 'seria', 'tres-cartas'),
        ('S', 'Which one do you want to welcome into your life?', 'cabeca', 'qual-deles'),
        ('S', 'Eleven eleven catches your eye, two two two appears on a receipt, or déjà vu feels familiar.', 'sobrancelha', 'numeros'),
        ('S', "It could be a decision you're avoiding, a relationship needing clarity, or an opportunity you don't want to miss.", 'cuidado', 'duvida'),
        ('F1', None, 'ergue', 'FACE-gancho'),
        ('S', 'Picture ending this year proud of yourself, already sure of your next step.', 'sorriso', 'desejo-orgulho'),
        ('I7', CTA_LONGO, 'baixo', 'cta-story'),
        ('Fd', 'The next part of this message is in the first comment. Go there now.', 'cta_face', 'FACE-1o-comentario'),
        ('Fc', "Comment eight eight eight below if you're ready to welcome a new chapter.", 'dois', 'FACE-comente-888'),
    ],
    'nora95': [
        ('I1', 'Taurus Gemini and Aquarius, the names on this page may catch your eye, but your question matters just as much.', 'calma', 'tres-signos'),
        ('S', 'Three cards hold a message for twenty twenty-seven. Picture a year where you stop second-guessing every decision you make.', 'sobrancelha', 'desejo-decisoes'),
        ('S', "Love, abundance, peace, purpose. Which one feels most important as you look toward what's next?", 'cabeca', 'qual-deles'),
        ('S', 'Eleven eleven on the clock, two two two on a receipt, or déjà vu may be the sign that makes you pause.', 'seria', 'numeros'),
        ('I7', CTA_CURTO, 'baixo', 'cta-story'),
        ('S', "The decision that won't settle, a relationship without clarity, or an opportunity you've been waiting to notice.", 'cuidado', 'duvida'),
        ('S', 'Your sign may get your attention, but the question you ask is what makes this moment personal.', 'confiante', 'seu-signo'),
        ('Fc', 'Comment blessed below if one of these signs is yours.', 'dois', 'FACE-comente-blessed'),
        ('F1', None, 'face_gancho', 'FACE-gancho'),
        ('Fd', 'The next part is waiting in the first comment. Go there now.', 'cta_face', 'FACE-1o-comentario'),
    ],
    'nora96': [
        ('I1', 'The salt is on the plate, but what are you still trying to put out of sight?', 'cuidado', 'sal-no-prato'),
        ('S', "Three cards hold a message about twenty twenty-seven, especially when you're caught between holding on and letting go. Love, abundance, peace, purpose.", 'seria', 'tres-cartas'),
        ('S', 'Which one would make the biggest difference in your days?', 'cabeca', 'qual-deles'),
        ('S', 'Eleven eleven on the clock, two two two on a receipt, or déjà vu interrupts an ordinary moment.', 'sobrancelha', 'numeros'),
        ('S', 'A decision left hanging, love without clarity, or an opportunity that never seems to arrive can weigh on you.', 'cuidado', 'duvida'),
        ('S', 'Imagine starting the new year lighter, without that weight on your chest every morning.', 'alivio', 'desejo-mais-leve'),
        ('I7', CTA_LONGO, 'baixo', 'cta-story'),
        ('Fd', 'The rest of this message is waiting in the first comment. Go there now.', 'cta_face', 'FACE-1o-comentario'),
        ('Fc', "Comment yes below if you're ready to make room for a new chapter.", 'dois', 'FACE-comente-yes'),
        ('F1', None, 'face_gancho', 'FACE-gancho'),
    ],
    'nora97': [
        ('I1', 'Some secrets stay hidden until you know where to look. What might your next chapter be holding?', 'calma', 'segredos'),
        ('S', 'Three cards hold your message for twenty twenty-seven, and the question is what you want that year to bring.', 'seria', 'tres-cartas'),
        ('S', 'Love, abundance, peace, purpose. Which one has been asking for your attention?', 'cabeca', 'qual-deles'),
        ('S', 'Eleven eleven on the clock, two two two on a receipt, or déjà vu in an ordinary moment may feel familiar.', 'sobrancelha', 'numeros'),
        ('I7', CTA_CURTO, 'baixo', 'cta-story'),
        ('S', "A choice you keep postponing, a relationship without clarity, or an opportunity that hasn't arrived yet.", 'cuidado', 'duvida'),
        ('S', 'Three cards and a few quick questions, then picture falling asleep without that doubt keeping you awake.', 'sorriso', 'desejo-dormir'),
        ('Fc', 'Comment I believe below if this message found you for a reason.', 'dois', 'FACE-comente-i-believe'),
        ('Fd', 'The next part of this message is waiting in the first comment. Go there now.', 'cta_face', 'FACE-1o-comentario'),
        ('F1', None, 'face_gancho', 'FACE-gancho'),
    ],
}
for _nn, _tk in TK.items():   # o F1 é o T01 gerado de novo (4.2), com as mesmas palavras
    _t01 = _tk[0][1]
    TK[_nn] = [(c, (_t01 if c == 'F1' else f), g, s) for c, f, g, s in _tk]
    assert [c for c, *_ in TK[_nn]].count('I1') == 1 and [c for c, *_ in TK[_nn]].count('F1') == 1, _nn

# ---------------- os hooks (regra 4c: 4 ou 5 vídeos, de que eu guardo 1 a 1,5 s de cada) ----------------
FIM_DINHEIRO = B27.FIM.replace('no text and no logo anywhere',
                               'no captions, no signs and no logo anywhere; the only printing is the normal printing on the hundred-dollar bills')
assert FIM_DINHEIRO != B27.FIM


def pcena(ref, cena, roupa, dinheiro=False, ela=True, prev=None):
    """Um plano novo do hook: a mesma Nora e a mesma roupa (a imagem aprovada anterior + a folha), noutro enquadramento ou noutro lugar (9.2).
    Sem ela no quadro (o close de um objeto), só a imagem anterior, para o lugar e os objetos seguirem iguais."""
    fim = FIM_DINHEIRO if dinheiro else B27.FIM
    if ela and prev:   # 09/12: o plano continua o clipe anterior (o lugar sai do último quadro dele, para não nascer um 2º buraco, uma 2ª escada…)
        p = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached images are: first, the last frame of the previous clip (' + prev + '), which '
             'shows the place exactly as it must stay: keep this same room, this same furniture and this same opening exactly as they are, in the same position, '
             'and add nothing new to the floor; second, the approved image of this woman (' + ref + '); third, her character sheet. Keep exactly ' + B29.DESC_V4 +
             '. Same woman, same face, same hair and same clothes (' + roupa + '), now in this new shot of that same place: ' + cena + ' ' + fim)
    elif ela:
        p = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached images are: first, the approved image of this woman (' + ref + '); second, her '
             'character sheet. Keep exactly ' + B29.DESC_V4 + '. Same woman, same face, same hair and same clothes (' + roupa + '), now in this new shot: ' + cena + ' '
             + fim)
    else:
        p = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached image is the approved image of this scene (' + ref + '). Keep exactly the same '
             'place, the same objects and the same light; no person appears in this shot. New shot: ' + cena + ' ' + fim)
    B29._ok(p)
    return p


def _pl(cena, acao, som, conf, conf_clip, dinheiro=False, dur=4, ela=True, prev=False):
    return dict(cena=cena, acao=acao, som=som, conf=conf, conf_clip=conf_clip, dinheiro=dinheiro, dur=dur, ela=ela, prev=prev)


SONS_HOOK = ('o riser do 1º quadro até a fala, um whoosh em cada corte, o som da ação de cada clipe (o do próprio Muse), o som que sobe do m02 no último segundo '
             'antes da fala (db −3) e o impacto no 1º quadro da fala')
# 09/12 (o aluno: "sim" à troca): o hook do nora92 copia o m13 da mineração de 05/12 (a cama, a escada, o cofre), e leva os sons dele, nos mesmos tempos
SONS_HOOK_NN = {'nora92': ('os sons do m13 da mineração de 05/12, o hook que ele copia, nos mesmos tempos ajustados aos 5 planos: o impacto no 1º quadro (db −2), '
                           'a música subindo de ~0,4 a ~1,7 s (db −11), a batida de coração aos ~2 s (db −11), o riser de ~3,8 a ~4,8 s (db −3), 2 impactos '
                           'aos ~4,4 e ~5,4 s (db −4 e −8) e o whoosh até a 1ª palavra (db −8), mais o som da ação de cada clipe (o do próprio Muse); '
                           'você só põe a música no CapCut')}
HOOK3 = {
    'nora92': dict(
        ia='a cama que se abre até o cofre (o hook 1 da 4ª resposta da outra IA; o mecanismo do m13 e do m24)',
        texto='WHEN THE MONEY COMES, STAY QUIET.',
        planos=[
            _pl('RAW photo at night in a real lived-in American bedroom, seen from the side at a three-quarter angle, from about one and a half meters away: the bed '
                'is on the left side of the frame, and she kneels on the wooden floor to the right of it, next to the side of the bed, with all of her in the '
                'open floor space beside the bed, fully outside it; nothing of the bed passes in front of her, and the bed and she never overlap; she leans '
                'forward and slides both hands under the lower edge of the wooden bed frame, at the height of her thighs, looking at the frame with a focused, '
                'secretive look and her lips closed; a plain low bed with a gray duvet and a nightstand with a lamp turned on behind it; she is fully visible, '
                'from head to knees, with the floor between her knees and the bed; warm lamp light;',
                'She lifts the whole bed up on hidden hinges, like a storage bed, and a dark square opening with concrete steps going down appears in the floor '
                'underneath it.', 'the creak of the hinges and a soft thud of the bed frame',
                'de lado (3/4): a cama à esquerda e ela ajoelhada no chão à direita, ao lado da cama, o corpo inteiro fora dela (nada da cama passa na frente dela); as 2 mãos por baixo da beirada de madeira, na altura das coxas', 'ela levanta a cama inteira e aparece a abertura escura com a escada'),
            _pl('RAW photo at night, seen from behind her and a little above: the same bed stands raised on its hinges, and right under it the same single square '
                'opening with concrete steps going down into the dark, the only opening in the floor; the steps start right under the raised bed; she stands on the '
                'top step inside this opening, looking down the stairs; there is no second hole, no second stairwell and no other opening anywhere in the floor;',
                'She walks down the concrete steps, one step at a time, and goes below the floor line.', 'her footsteps on the concrete steps',
                'a cama erguida e UMA abertura só, debaixo dela, com a escada de concreto (nenhum 2º buraco no chão); ela no 1º degrau, dentro dessa abertura, de costas', 'ela desce a escada de concreto e some no chão', prev=True),
            _pl('RAW photo of a long, narrow underground concrete corridor with bare light bulbs on the ceiling, already turned on, warm light; at the far end, a '
                'large round steel vault door; she walks away from the camera toward the door, seen from behind;',
                'She walks along the corridor toward the round steel vault door at the end.', 'her footsteps echoing in the concrete corridor',
                'o corredor de concreto com as lâmpadas acesas e a porta redonda de aço do cofre no fim; ela de costas', 'ela anda pelo corredor até a porta do cofre'),
            _pl('RAW photo, close-up of the large round steel vault door: a big spoked steel wheel in its middle and her two hands gripping two spokes of the wheel;',
                'She turns the spoked wheel with both hands, it turns a full circle, and the heavy bolts slide back.', 'a deep metallic clunk of the bolts',
                'o close da porta redonda de aço, a roda de raios no meio e as 2 mãos dela nos raios', 'ela gira a roda e as trancas correm'),
            _pl('RAW photo: the round steel vault door stands wide open; inside, a small concrete vault with metal shelves and wooden pallets stacked with banded '
                'bundles of hundred-dollar bills; she stands in the doorway, half turned toward the camera, with a calm, knowing look;',
                'She steps inside the vault, then turns to the camera with a calm, knowing look.', 'her footsteps on concrete and the low hum of the vault',
                'a porta do cofre aberta e, dentro, as prateleiras e os paletes com maços de notas de 100; ela na porta, meio virada para a câmera',
                'ela entra no cofre e se vira para a câmera', dinheiro=True)],
        face=_pl('RAW photo: the round steel vault door stands wide open; inside, a small hidden underground chapel: a large statue of Saint Michael the Archangel '
                 'with white wings on a stone altar, many white candles each with a small real flame, and a wooden kneeler; she stands in the doorway, half turned '
                 'toward the camera, with a calm, knowing look;',
                 'She steps inside the chapel, then turns to the camera with a calm, knowing look.', 'her footsteps on stone and the soft crackle of the candles',
                 'a porta do cofre aberta e, dentro, a capela escondida com São Miguel no altar e as velas acesas (chama de verdade); NENHUM dinheiro',
                 'ela entra na capela e se vira para a câmera; nenhum dinheiro')),
    'nora93': dict(
        ia='o ar-condicionado cheio de notas que chovem sobre São Miguel (o hook 4 da 4ª resposta da outra IA; o mecanismo do m21)',
        texto='MONEY IS ABOUT TO FALL. STAY QUIET.',
        planos=[
            _pl('RAW photo in daylight in the same dining area: she stands upright with both bare feet flat on the flat wooden seat of the black wooden dining chair (the part where a person sits, never on the rungs or crossbars below the seat), her legs straight, reaching up with both hands to a white wall-mounted split '
                'air conditioner high on the light-gray wall; on the floor below, the statue of Saint Michael inside the ring of small lit tealight candles, each '
                'with a small real flame; seen from a little below, framed from her knees up;',
                'She lifts the front cover of the air conditioner up with both hands.', 'the plastic click of the cover',
                'ela em pé na cadeira preta, as 2 mãos no ar-condicionado branco na parede; São Miguel no chão, no círculo de velas, lá embaixo',
                'ela levanta a tampa da frente do ar-condicionado'),
            _pl('RAW photo, in the same dining area of her own home as the previous image (the same light-gray wall, the same dark wood floor, the tall dark wooden hutch and the black wooden dining chair; an ordinary house, never a church, chapel or museum), close-up from below of the open white air conditioner on her light-gray wall: instead of a filter, it is packed tight with folded hundred-dollar bills; her two '
                'hands grip the edge of the filter frame;',
                'She pulls the filter frame out and folded bills start slipping out and falling.', 'the rustle of paper bills',
                'o close do ar-condicionado aberto, cheio de notas de 100 dobradas; as 2 mãos dela na grade do filtro', 'ela puxa a grade e as notas começam a cair',
                dinheiro=True),
            _pl('RAW photo, in the same dining area of her own home as the previous image (the same light-gray wall, the same dark wood floor, the tall dark wooden hutch and the black wooden dining chair; an ordinary house, never a church, chapel or museum), low angle from the floor next to the same small colorful Saint Michael statue as in the previous image (about 30 cm tall, white wings, red cape), inside the ring of small lit tealight candles: hundred-dollar bills flutter down through the air from the air conditioner '
                'high on the wall; she stands upright with both feet flat on the seat of the black chair (never on the rungs below the seat), looking up at them;',
                'More bills flutter down slowly through the air.', 'the soft rustle of falling bills',
                'de baixo, do chão ao lado de São Miguel: as notas de 100 caindo do ar-condicionado; ela na cadeira, olhando para cima',
                'mais notas caindo devagar', dinheiro=True),
            _pl('RAW photo, in the same dining area of her own home as the previous image (the same light-gray wall, the same dark wood floor, the tall dark wooden hutch and the black wooden dining chair; an ordinary house, never a church, chapel or museum), close-up of the same small colorful Saint Michael statue as in the previous image (about 30 cm tall, white wings, red cape), on the dark wood floor inside the ring of small lit tealight candles, each with a small real flame; '
                'hundred-dollar bills land on the floor around the ring and in front of it, never covering the statue and never touching the flames;',
                'Bills keep landing softly on the floor around the ring of candles; the flames stay small and steady.', 'the soft rustle of bills landing',
                'o close de São Miguel no círculo de velas, sem a Nora; as notas caem em volta e na frente, SEM cobrir a estátua e SEM tocar as chamas',
                'as notas caem em volta das velas; as chamas ficam pequenas e paradas', dinheiro=True, ela=False),
            _pl('RAW photo, in the same dining area of her own home as the previous image (the same light-gray wall, the same dark wood floor, the tall dark wooden hutch and the black wooden dining chair; an ordinary house, never a church, chapel or museum), wide shot from a little higher: the white air conditioner high on her light-gray wall still lets bills fall; she kneels on the floor, centered, behind '
                'the statue and the candles, both hands pressed together in prayer, her eyes closed and her head slightly bowed; hundred-dollar bills lie on the '
                'floor around her;',
                'She slowly raises her face toward the falling bills and opens her eyes.', 'the soft rustle of falling bills',
                'aberto, de um pouco mais alto: ela ajoelhada no meio, atrás de São Miguel e das velas, as mãos em oração, os olhos fechados; as notas no chão',
                'ela ergue o rosto para as notas e abre os olhos', dinheiro=True)],
        face=None),
    'nora94': dict(
        ia='a árvore de notas com o topo em chamas (o hook 5 da 4ª resposta da outra IA, com o fogo do m05 no lugar das luzes, regra 9.4)',
        texto='YOUR BEST DECEMBER. KEEP IT SECRET.',
        planos=[
            _pl('RAW photo at night in the same dining nook, beside the long beige linen curtains: a tall natural Christmas tree with no lights and no ornaments '
                'stands in the corner; she stands upright with both feet flat on the second step of a small step ladder next to it (never on the rungs between the steps or on the frame), holding a lit lighter with a small real flame up toward the very top of the '
                'tree; framed from her knees up; warm lamp light;',
                'She brings the small flame of the lighter to the very top of the tree.', 'the flick of the lighter',
                'a árvore alta, sem luzes e sem enfeites, no canto da sala com a cortina bege; ela na escadinha, com o isqueiro aceso perto do topo',
                'ela leva a chama do isqueiro até o topo da árvore'),
            _pl('RAW photo, close-up of the top of the tall tree: the tip is burning with small real flames, at night;',
                'The small real flames at the top grow a little, staying only at the very top of the tree.', 'the crackle of the fire',
                'o close do topo da árvore pegando fogo (chama de verdade, pequena, só no topo), sem a Nora', 'as chamas crescem um pouco, sempre só no topo',
                ela=False),
            _pl('RAW photo, close-up of the branches of the tree: every branch is made of banded bundles of hundred-dollar bills instead of needles; her hand reaches '
                'in among them;',
                'Her hand brushes along the bundles and they rustle.', 'the rustle of paper bills',
                'o close dos galhos: cada galho é feito de maços de notas de 100; a mão dela entre eles', 'a mão dela passa nos maços', dinheiro=True),
            _pl('RAW photo, wide shot at night in the dining nook: the whole tall tree is made of bundles of hundred-dollar bills, its top burning with small real '
                'flames; she stands beside it on the floor, the step ladder moved aside, half turned toward the tree;',
                'She turns to the camera and raises her index finger beside her face with a serious look.', 'the crackle of the fire',
                'aberto: a árvore inteira de maços de notas, o topo em chamas; ela em pé ao lado', 'ela se vira para a câmera e ergue o indicador (a ponte para “Don\'t move that finger”)',
                dinheiro=True)],
        face=None),
    'nora95': dict(
        ia='o rodapé arrancado com o pé de cabra (o hook 7 da 4ª resposta da outra IA, começando pelo pé de cabra, como no m26)',
        texto='THREE SIGNS. BIG MONEY. SAY NOTHING.',
        planos=[
            _pl('RAW photo in a walk-in closet of the same home, in the late afternoon: she kneels on the floor in front of the wall, holding a steel crowbar wedged '
                'behind the white wooden baseboard; clothes hanging above her; framed from her head to her knees;',
                'She pries the baseboard off the wall with the crowbar and it pops loose.', 'the crack of the wood and the scrape of the crowbar',
                'ela ajoelhada no closet, o pé de cabra enfiado atrás do rodapé branco', 'ela arranca o rodapé com o pé de cabra'),
            _pl('RAW photo, close-up at floor level: a dark hole at the bottom of the wall where the baseboard was, her arm inside it up to the elbow;',
                'She pulls a thick banded bundle of hundred-dollar bills out of the hole.', 'the rustle of paper bills',
                'o close, rente ao chão: o buraco escuro no pé da parede e o braço dela dentro', 'ela tira um maço grosso de notas de 100 do buraco', dinheiro=True),
            _pl('RAW photo: the lower part of the closet wall stands half open like a small door, with rows of banded bundles of hundred-dollar bills stacked inside; '
                'she kneels beside it holding one bundle;',
                'She pushes the panel fully open, showing all the rows of bundles.', 'the creak of the panel',
                'o pé da parede meio aberto como uma portinha, com fileiras de maços de notas dentro; ela ajoelhada ao lado, com 1 maço', 'ela abre a portinha toda',
                dinheiro=True),
            _pl(None, 'She holds the small white paper still beside her shoulder, keeps the index finger of her other hand pointing up and gives one slow, serious nod.',
                'the quiet bedroom in the late afternoon', '', 'ela parada com o papel e o indicador erguido, e acena 1 vez (a ponte para a fala)', dur=3)],
        face=None),
    'nora96': dict(
        ia='o sal no prato, empurrado para debaixo da cama (o hook do m02, como na mineração, com o empurrão do m04, do m16 e do m23; o ok do aluno de 05/12)',
        texto="DON'T TELL ANYONE WHAT'S ABOUT TO HAPPEN TO YOU...",
        planos=None,   # o nora96 tem o caminho dele (abaixo, no montar): a imagem do "shh", o sal, a imagem com o sal no prato, o empurrão e a imagem das falas
        face=None),
    'nora97': dict(
        ia='o vaso que gira e vira cofre (o hook 3 da 4ª resposta da outra IA; o vaso de cerâmica dela em primeiro plano, a Nora de três quartos e São Miguel ao fundo)',
        texto='THE BIG WIN IS NEAR. TELL NO ONE.',
        planos=[
            _pl('RAW photo in daylight in the same dining area: a large cream ceramic floor vase, about 60 centimeters tall, stands in the foreground; she stands '
                'beside it at three-quarters to the camera, holding a small handful of coarse pink salt above its opening; in the background, the statue of Saint '
                'Michael inside the ring of small lit tealight candles, each with a small real flame;',
                'She lets the pink salt fall into the vase.', 'the soft hiss of the salt falling inside the vase',
                'o vaso grande de cerâmica creme em primeiro plano; ela de três quartos, com um punhado de sal rosa sobre a boca do vaso; São Miguel ao fundo',
                'ela solta o sal dentro do vaso'),
            _pl('RAW photo, closer on the cream ceramic vase in the foreground; she has just pulled her hand away from its opening and watches it;',
                'The vase starts turning slowly by itself on the floor.', 'a low grinding sound of ceramic on wood',
                'mais perto do vaso; ela olhando para ele, a mão já fora da boca do vaso', 'o vaso começa a girar sozinho'),
            _pl('RAW photo: the cream vase has risen about 40 centimeters on a steel column coming out of the wooden floor, and under it the floor shows a round '
                'steel hatch with a small wheel; she looks down at it;',
                'The vase keeps rising slowly on its steel column.', 'a low mechanical whir',
                'o vaso subiu ~40 cm numa coluna de aço; embaixo, no piso, a tampa redonda de aço com uma rodinha', 'o vaso continua subindo devagar'),
            _pl('RAW photo, close-up of the round steel hatch in the wooden floor, her two hands on its small wheel;',
                'She turns the wheel and the hatch unlocks.', 'a metallic clunk',
                'o close da tampa redonda de aço no piso, as 2 mãos dela na rodinha', 'ela gira a rodinha e a tampa destrava'),
            _pl('RAW photo: the round hatch stands open; under the floor, a compartment packed with banded bundles of hundred-dollar bills; she kneels at its edge;',
                'She lifts one bundle out and looks into the camera with a calm, knowing look.', 'the rustle of paper bills',
                'a tampa aberta e, embaixo, o compartimento cheio de maços de notas de 100; ela ajoelhada na beira', 'ela pega 1 maço e olha para a câmera',
                dinheiro=True)],
        face=_pl('RAW photo: the round hatch stands open; stone steps go down into a small hidden chapel below, with a statue of Saint Michael the Archangel and many '
                 'white candles, each with a small real flame; she kneels at its edge;',
                 'She leans forward to look down the steps, then looks into the camera with a calm, knowing look.', 'a soft echo from below',
                 'a tampa aberta e, embaixo, a escada de pedra até a capela escondida com São Miguel e as velas acesas; NENHUM dinheiro',
                 'ela se inclina para olhar a escada e olha para a câmera; nenhum dinheiro')),
}
HOOK3['nora96'].update(
    img_a='d0312-sal-IMG-HOOK', clip1='d0312-sal-HOOK-sal', img_b='d0312-sal-HOOK2-IMG', clip2='d0312-sal-HOOK2',
    prompt_a=V['nora96']['hook']['prompt_a'], prompt_clip1=V['nora96']['hook']['prompt_clip'], mudanca_b=V['nora96']['hook']['mudanca_b'],
    conf_a=V['nora96']['hook']['conf_a'], conf_clip1=V['nora96']['hook']['conf_clip'], conf_b=V['nora96']['hook']['conf_b'],
    acao2=('She slowly pushes the pale-pink plate with the salt half under the bed with one hand, then rests that hand on her thigh and looks into the camera '
           'with a calm, serious look.'),
    som2='the soft scrape of the plate on the wooden floor',
    conf_clip2='ela empurra o prato com o sal até a metade para debaixo da cama e olha para a câmera; ninguém fala; 5 dedos em cada mão',
    mudanca_fala=('the pale-pink plate with the small pile of coarse pink salt now sits half under the bed, its front edge and the salt still visible; the glass '
                  'jar stands on the floor in front of her; both hands rest on her thighs and she looks into the camera with a calm, serious look.'),
    conf_fala='o prato rosa com o sal até a metade debaixo da cama, a beirada e o sal ainda à vista; o pote de sal no chão; as 2 mãos nas coxas',
)

# ---------------- o que muda em cada vídeo ----------------
_TEXTOS = {
    'nora92': dict(
        insta=("There's a Scorpio woman lying in bed, wondering what her next chapter might hold ♏️ The second part of this message is waiting in my Stories 🔮\n"
               'Picture putting your phone down, finally knowing what you want ✨\n#scorpio #manifestation #2027 #lawofattraction #zodiac'),
        face=("There's a Scorpio woman lying in bed, wondering what her next chapter might hold ♏️ The next part is waiting in the first comment 🔮\n"
              '#scorpio #2027 #manifestation'),
        fix_insta='Scorpio, the second part of this message is in my Stories ♏️ tap my profile picture above',
        fix_face='Scorpio, the next part of this message is right here ♏️ 👉 '),
    'nora93': dict(
        insta=('As I kneel before Saint Michael, what would abundance mean in your life? 🕊️ The second part of this message is waiting in my Stories 🔮\n'
               'Imagine waking up without that knot in your stomach\n#manifestation #archangelmichael #2027 #lawofattraction #abundance'),
        face=('As I kneel before Saint Michael, what would abundance mean in your life? 🕊️ The next part is waiting in the first comment 🔮\n'
              '#archangelmichael #2027 #manifestation'),
        fix_insta='What would abundance mean in your life? 🕊️ the second part is in my Stories, tap my profile picture above',
        fix_face='What would abundance mean in your life? The next part is right here 🕊️ 👉 '),
    'nora94': dict(
        insta=("Don't move that finger 👆 The next chapter deserves a closer look. The second part of this message is waiting in my Stories 🔮\n"
               'Picture ending this year proud of yourself\n#manifestation #archangelmichael #2027 #lawofattraction #newchapter'),
        face=("Don't move that finger 👆 The next chapter deserves a closer look. The next part is waiting in the first comment 🔮\n"
              '#archangelmichael #2027 #newchapter'),
        fix_insta='The next chapter deserves a closer look 🕊️ tap my profile picture above, the second part is in my Stories',
        fix_face='Your next chapter deserves a closer look, the next part is right here 🕊️ 👉 '),
    'nora95': dict(
        insta=('Taurus, Gemini and Aquarius ♉️♊️♒️ Your sign may catch your eye, but your question matters just as much. Your first card already knows, pick '
               'three in my Stories 🔮\nPicture a year where you stop second-guessing every decision\n#taurus #gemini #aquarius #manifestation #2027'),
        face=('Taurus, Gemini and Aquarius ♉️♊️♒️ Your question matters just as much as your sign. The next part is waiting in the first comment 🔮\n'
              '#zodiac #2027 #manifestation'),
        fix_insta='Taurus, Gemini and Aquarius, your first card already knows ✨ tap my profile picture above',
        fix_face='Taurus, Gemini and Aquarius, the next part of this message is right here ✨ 👉 '),
    'nora96': dict(
        insta=('The salt is on the plate, but what are you still trying to put out of sight? 🧂 The second part of this message is waiting in my Stories 🔮\n'
               'Imagine starting the new year lighter\n#manifestation #2027 #lawofattraction #newyear #lettinggo'),
        face=('The salt is on the plate, but what are you still trying to put out of sight? 🧂 The rest of this message is waiting in the first comment 🔮\n'
              '#2027 #manifestation #lettinggo'),
        fix_insta='What are you still trying to put out of sight? 🧂 the second part is in my Stories, tap my profile picture above',
        fix_face='Make room for a new chapter, the rest of this message is right here 🕊️ 👉 '),
    'nora97': dict(
        insta=('Some secrets stay hidden until you know where to look 🤫 Your first card already knows, pick three in my Stories 🔮\n'
               'Picture falling asleep without that doubt keeping you awake\n#manifestation #archangelmichael #2027 #lawofattraction #newchapter'),
        face=('Some secrets stay hidden until you know where to look 🤫 The next part is waiting in the first comment 🔮\n'
              '#archangelmichael #2027 #manifestation'),
        fix_insta='Your first card already knows 🤫 tap my profile picture above and pick three in my Stories',
        fix_face='Some secrets stay hidden until you know where to look, the next part is right here 🤫 👉 '),
}
_MARCA = {   # a marca no CSV (13.3b): o gancho e a persona; o corpo é o CORPO_CSV nos 6
    'nora92': ('hook visual de 5 planos (a cama que se abre até o cofre; no Face A, a capela) + o T01 dela (a escorpiana na cama)', 'Escorpião'),
    'nora93': ('hook visual de 5 planos (o ar-condicionado chovendo notas sobre São Miguel; só no Insta) + o T01 dela (ajoelhada, a abundância)',
               'a que pede abundância (sem signo)'),
    'nora94': ('hook visual de 4 planos (a árvore de notas com o topo em chamas; só no Insta) + o T01 dela (“Don\'t move that finger”)',
               'a do próximo capítulo (sem signo)'),
    'nora95': ('hook visual de 4 planos (o rodapé arrancado com o pé de cabra; só no Insta) + o T01 dela (os 3 signos no papel)', 'Touro, Gêmeos e Aquário'),
    'nora96': ('hook visual (o sal no prato, empurrado para debaixo da cama) + o T01 dela (o sal no prato)', 'a que quer largar um peso (sem signo)'),
    'nora97': ('hook visual de 5 planos (o vaso que gira e vira cofre; no Face A, a capela) + o T01 dela (os segredos escondidos)',
               'a que tem uma dúvida que tira o sono (sem signo)'),
}
_KW = {'nora92': '222', 'nora93': 'amen', 'nora94': '888', 'nora95': 'blessed', 'nora96': 'yes', 'nora97': 'i believe'}
for _nn in TK:
    _fc = next(f for c, f, *_ in TK[_nn] if c == 'Fc')
    V[_nn].update(hora=HORA, prazo=PRAZO, takes=TK[_nn], hook3=HOOK3[_nn], textos=_TEXTOS[_nn], gancho_tipo=_MARCA[_nn][0], persona=_MARCA[_nn][1],
                  corpo=CORPO_CSV, kw=_KW[_nn], face_pedido=_fc, ab=_nn in ('nora92', 'nora96', 'nora97'), topo=None, free=False,
                  formato=V[_nn]['formato'] if V[_nn]['formato'].startswith('hook visual') else 'hook visual + ' + V[_nn]['formato'])
    for _k in ('topo_quando', 'topo_so_hook', 'hook'):
        V[_nn].pop(_k, None)
# o nora92 sem a caixa do topo do m01 ("SOMETHING BIG… IN THE NEXT 7 DAYS": a promessa com prazo que a copy dela tirou); os números no mesmo lugar
V['nora92']['numeros_onde'] = {'777': 'no alto à direita, nos primeiros ~9 s da fala (como no m01)', '11:11': 'de ~14 s da fala até o fim (como no m01)'}
# o nora96: o prato agora fica até a metade debaixo da cama, na imagem das falas (o fim do hook)
V['nora96'].update(
    formato='hook visual (o sal no prato, empurrado até a metade para debaixo da cama, 6 a 8 s) + falado ajoelhada no chão ao lado da cama',
    # a cena dos clipes de fala (a Central e o Muse) igual à imagem das falas: o prato até a metade debaixo da cama, o pote na frente dela
    cena_video=('at night in a real lived-in American bedroom, she kneels on the medium-brown wooden floor right beside her bed, the side of the bed '
                'with a peach-beige duvet at the right; behind her a window with closed white blinds and soft warm lamp light; on the floor, a pale-pink '
                'plate with a small pile of coarse pink salt sits half under the bed, its front edge and the salt still visible, and a tall glass jar of '
                'pink salt stands in front of her'),
    objeto=('the pale-pink plate with the small pile of pink salt pushed half under the bed, the glass jar of pink salt on the floor, the bed with the '
            'peach-beige duvet and the window blinds'),
    obj_pt='o prato rosa com o sal até a metade debaixo da cama e o pote de sal no chão, na frente dela',
    conf_obj='o prato rosa com o montinho de sal até a metade debaixo da cama (a beirada e o sal à vista) e o pote de vidro de sal rosa no chão')


def prompt_clip_hook(img, clip, acao, som, dur, ela=True):
    p = (f'Generate exactly ONE video clip, only one version, vertical 9:16, about {dur} seconds, using the attached image ({img}) as the first frame. '
         f'No one speaks and there is no music. Name it {clip}. The camera stays completely still. {acao} '
         + ('Her lips stay closed the whole time. ' if ela else 'No person appears in this clip. ')
         + f'Sound: {som}. ' + ('Each hand has exactly five fingers; no text, no captions.' if ela else 'No text, no captions.'))
    B29._ok(p)
    return p


STORY = {   # 06/12: o story novo do dia (regra 6.1) sai da copy dela de cada vídeo, sem dinheiro nem ameaça (serve no Face); vai com o 1º vídeo de venda do dia
    'nora92': ('Three cards hold a message about 2027. Pick yours 🔮', 'MY 3 CARDS ✨'),
    'nora93': ('What would abundance mean in your life? Your three cards are waiting.', 'PICK 3 CARDS ✨'),
    'nora94': ('Love, abundance, peace or purpose? Your three cards know.', 'YOUR CARDS ✨'),
    'nora95': ('Your first card already knows. Pick three.', 'PICK THREE ✨'),
    'nora96': ('Imagine starting the new year lighter. Pick your three cards.', 'MY READING ✨'),
    'nora97': ('Some secrets stay hidden until you know where to look. Pick three cards.', 'PICK 3 ✨'),
}


def nota_story(v):
    nn = v['nn']
    if v.get('aq'):
        return ('Aquecimento: não faça story por causa deste vídeo e não fale do story. Só confira se o story do dia (com o link) está no ar no Insta e no Face. '
                'Antes de abrir o Insta, confira o IP e os EUA no mylocation.org.')
    texto, adesivo = STORY[nn]
    return ('SE ESTE FOR O 1º VÍDEO DE VENDA DO DIA, faça o STORY NOVO (regra 6.1: um story novo por dia, congruente com o vídeo de venda do dia), postado logo antes '
            f'do vídeo, como na aula 4 do sprint: (1) no app do Insta, a imagem deste painel (a {M_IMG(v)}); (2) o texto nativo, curto, com fundo em tom pastel: '
            f'“{texto}”; (3) o adesivo de link com o STORYIG e o texto do adesivo “{adesivo}”, e um emoji 👇 apontando para ele; (4) uma música calma; (5) o rótulo '
            'de IA. (6) Salve a imagem com o texto e suba no Face (criar história → foto) com o botão de link FACE (“Saiba mais”). Se preferir, me mande a imagem que '
            'eu ponho o texto. SE JÁ SAIU OUTRO VÍDEO DE VENDA HOJE, não faça outro story: só confira se o do dia está no ar no Insta e no Face. Antes de abrir o '
            'Insta, confira o IP e os EUA no mylocation.org.')


def M_IMG(v):
    return f'{DIA}-{v["pref"]}-IMG'


def checar_textos():
    usados = ({t['fix_face'] for t in B27.TEXTOS.values()} | {t['fix_face'] for t in B29.TEXTOS.values()} | {t['fix_face'] for t in BFG.TEXTOS.values()})
    novos = [v['textos']['fix_face'] for v in V.values()]
    assert not usados & set(novos) and len(set(novos)) == len(novos), 'o texto do comentário da Página repete (5.5)'
    pedidos = [v['textos']['insta'].split('\n')[1] for v in V.values()]
    antigos = {t['insta'].split('\n')[1] for t in BFG.TEXTOS.values()}
    assert len(set(pedidos)) == len(pedidos) and not antigos & set(pedidos), 'a 2ª linha da legenda do Insta repete (3.7)'


def prompt_img(v):
    if v.get('prompt_cena'):
        p = v['prompt_cena'].format(roupa=v['roupa'])
    else:
        hora = v['cena_en'].split(', she sits')[0]
        p = (f'RAW photo taken {hora}, from about one meter in front of her at collarbone height (no phone, phone stand or tripod visible): she sits '
             + v['cena_en'].split(', she sits ', 1)[1] + f'; she wears {v["roupa"]}; framed {v["enquadre"]}, her face in the upper middle of the image, looking '
             f'straight into the camera with a calm, serious look and her lips closed; {v["mao_img"]};')
    p = B29.pmuse(p)
    if v.get('papel'):   # o nora95 e os aquecimentos dos signos: o papel escrito à mão é o gancho (o m06); o resto da imagem segue sem texto
        assert 'no text and no logo anywhere' in p
        p = p.replace('no text and no logo anywhere', 'no other text and no logo anywhere: the only writing in the image is the three handwritten words on the paper')
    return p


SO_INSTA, SO_FACE = ('I1', 'I7'), ('F1', 'Fc', 'Fd')
NOME_CAT = {'I1': 'o T01, só Insta', 'I7': 'o CTA do story, só Insta', 'F1': 'o T01 gerado de novo, só Face', 'Fc': 'o pedido de comentário, só Face',
            'Fd': 'o 1º comentário, só Face', 'S': 'o corpo, nos 2'}


def montar(nn):
    v = dict(V[nn])
    v['nn'] = nn
    aq = bool(v.get('aq'))
    nome_img = M_IMG(v)
    cena_video = v.get('cena_video') or v['cena_en']
    v.update(cena=('Casual real video ' + cena_video + ', filmed from a static camera about one meter in front of her, looking exactly like a real phone video. '),
             cam='the camera stays static about one meter in front of her with an unchanged framing', fix_muse=True, img=nome_img, lugar_en=v['lugar_pt'])
    # 06/12: os takes na ordem da colagem (a da Central); o Insta e o Face eu separo na edição
    tks = v['takes']
    cats = [c for c, *_ in tks]
    N = len(tks)

    def gesto(g):
        return v['g_face_gancho'] if g == 'face_gancho' else G_CTA_FACE if g == 'cta_face' else G[g]
    todas_falas = [f for _, f, _, _ in tks]
    todos_gestos = [gesto(g) for _, _, g, _ in tks]
    B27.conferir(dict(v, segura='her hands stay as in the reference image'), todas_falas, todos_gestos)
    BFG.checar_muse(nn, todas_falas)
    for i in range(N):
        fw = re.findall(r"[a-z']+", todas_falas[i].lower()); mw = re.findall(r"[a-z']+", B27.mov(v, todos_gestos[i]).lower())
        sobra = (set(zip(fw, fw[1:])) & set(zip(mw, mw[1:]))) - B27.COMUNS - B27.EXTRA
        assert not sobra, (nn, i + 1, sobra)
    nomes = [f'{DIA}-{v["pref"]}-T{i + 1:02d}-{tks[i][3]}' for i in range(N)]
    movs = [B27.mov(v, todos_gestos[i]) for i in range(N)]
    S = [i for i, c in enumerate(cats) if c == 'S']
    # 08/12: o controle do Dia 2 (o corpo da maioria) tem takes só do Insta no meio do corpo; a ordem dele vem pronta (ord_insta e ord_face)
    ord_insta = v.get('ord_insta') or [cats.index('I1')] + S + ([cats.index('I7')] if 'I7' in cats else [])
    ord_face = v.get('ord_face') or [cats.index('F1')] + S + [cats.index(c) for c in ('Fc', 'Fd') if c in cats]
    assert sorted(set(ord_insta) | set(ord_face)) == list(range(N)), nn
    palavras = sum(len(todas_falas[i].split()) for i in ord_insta)

    def tk(i):
        return f'T{i + 1:02d}'

    def rot(i):
        return tk(i) + (' (só Insta)' if cats[i] in SO_INSTA else ' (só Face)' if cats[i] in SO_FACE else '')
    B23.ROUPA = v['roupa']
    P = B23.base(nn)
    P['trava_referencia'] = BFG.TRAVA_V5
    P['figurino'] = v['roupa']
    P['copyIA'] = COPY_IA
    P['mineracao'] = MINERACAO_DIR
    conf = ('Confira primeiro o rosto (a mesma mulher da folha nova, a nora-v5-blueprint: loira, com sardas, os olhos castanhos, cara de ~40 anos, a pele real '
            'com poros, marquinhas e linhas finas, quase sem maquiagem, o cabelo ondulado na altura dos ombros, com menos volume; se vier lisinha, com cara de '
            f'modelo ou mais velha, gere de novo), depois: {v["roupa_pt"]}; {v["conf_obj"]}; {v["bandeira_pt"]}; 5 dedos em cada mão; '
            + ('nada escrito em lugar nenhum além do papel.' if v.get('papel') else 'nada escrito em lugar nenhum.'))
    h = v.get('hook3')
    ab = bool(v.get('ab')) and not aq
    etapa_fala = {'titulo': f'A imagem das falas (todos os takes): {v["lugar_pt"]}', 'nome': nome_img, 'tipo': 'img',
                  'anexar': f'só a {FOLHA} (a folha nova, da Nora com ~40 anos, em 1K)', 'quadros': f'1 imagem por vez. {conf} Salve como {nome_img}.'}
    hook_ins, hook_face, hook_lista = [], [], []   # os clipes do hook no Insta e na versão A do Face; (nome, tipo) para o resumo
    if not h:
        etapa_fala['prompt'] = prompt_img(v)
        P['pre_gancho'] = {'titulo_secao': 'A imagem (no Muse, antes dos takes)',
                           'conceito': (f'{v["lugar_pt"]}, de {v["roupa_pt"]}. ' + AVATAR_TXT + ' Ela fala desde o 1º quadro, sem hook visual.'),
                           'modo': f'Muse, na conversa da Nora, 1 imagem por vez, só com a {FOLHA} (a folha nova, de 04/12) anexada.',
                           'etapas': [etapa_fala]}
    elif h.get('planos') is None:   # o nora96: o "shh" e o sal no prato (o m02), o prato empurrado para debaixo da cama e a fala ali
        pa = B29.pmuse(h['prompt_a'].format(roupa=v['roupa']))
        pc1 = h['prompt_clip1'].format(img_a=h['img_a'], clip=h['clip1']); B29._ok(pc1)
        pb = B29.pedit(h['img_a'], h['mudanca_b'])
        pc2 = prompt_clip_hook(h['img_b'], h['clip2'], h['acao2'], h['som2'], 4)
        etapa_fala.update(titulo=f'5. A imagem das falas (todos os takes), editada da 2ª do hook: o prato até a metade debaixo da cama',
                          anexar=f'1º a {h["img_b"]}; 2º a {FOLHA}',
                          quadros=f'1 imagem por vez. Confira: a mesma Nora, a mesma roupa e o mesmo lugar; {h["conf_fala"]}. Salve como {nome_img}.',
                          prompt=B29.pedit(h['img_b'], h['mudanca_fala']))
        hook_ins = hook_face = [h['clip1'], h['clip2']]
        hook_lista = [(h['img_a'], 'imagem do hook'), (h['clip1'], 'clipe do hook, sem fala'), (h['img_b'], 'imagem do hook'), (h['clip2'], 'clipe do hook, sem fala')]
        P['pre_gancho'] = {
            'titulo_secao': 'As 2 imagens e os 2 clipes do hook, e a imagem das falas (no Muse, antes dos takes)',
            'conceito': (f'{v["lugar_pt"]}, de {v["roupa_pt"]}, como no {v["roteiro"]} ({v["conta"]}). O HOOK VISUAL ({h["ia"]}): o “shh”, o sal derramado no '
                         'prato e o prato empurrado para debaixo da cama, sem fala; a fala começa ali, com o prato até a metade debaixo da cama. ' + AVATAR_TXT),
            'modo': 'Muse, na conversa da Nora, 1 por vez, na ordem abaixo.',
            'etapas': [
                {'titulo': '1. A imagem do hook (o “shh”, o prato vazio e o pote de sal)', 'nome': h['img_a'], 'tipo': 'img', 'anexar': f'só a {FOLHA} (em 1K)',
                 'quadros': f'1 imagem por vez. {conf.replace(v["conf_obj"], h["conf_a"])} Salve como {h["img_a"]}.', 'prompt': pa},
                {'titulo': '2. O 1º clipe do hook (sem fala, ~6 s): ela derrama o sal no prato', 'nome': h['clip1'], 'tipo': 'vid', 'duracao': 6,
                 'anexar': f'a {h["img_a"]}', 'quadros': f'Anexe a imagem e cole o bloco. Confira: {h["conf_clip1"]}. Se sair errado, gere de novo. Salve como {h["clip1"]}.',
                 'prompt': pc1},
                {'titulo': '3. A 2ª imagem do hook (o prato já com o sal), editada da 1ª', 'nome': h['img_b'], 'tipo': 'img', 'anexar': f'1º a {h["img_a"]}; 2º a {FOLHA}',
                 'quadros': f'1 imagem por vez. Confira: a mesma Nora, a mesma roupa e o mesmo lugar; {h["conf_b"]}. Salve como {h["img_b"]}.', 'prompt': pb},
                {'titulo': '4. O 2º clipe do hook (sem fala, ~4 s): ela empurra o prato para debaixo da cama', 'nome': h['clip2'], 'tipo': 'vid', 'duracao': 4,
                 'anexar': f'a {h["img_b"]}', 'quadros': f'Anexe a imagem e cole o bloco. Confira: {h["conf_clip2"]}. Se sair errado, gere de novo. Salve como {h["clip2"]}.',
                 'prompt': pc2},
                etapa_fala]}
    else:   # os hooks de 4 ou 5 planos: a imagem das falas primeiro; cada plano sai da imagem anterior aprovada (a mesma Nora e a mesma roupa, 9.2)
        etapa_fala.update(titulo='1. ' + etapa_fala['titulo'], prompt=prompt_img(v))
        etapas = [etapa_fala]
        pre = f'{DIA}-{v["pref"]}'
        ref_ela, ref_lugar, imgs, num = nome_img, nome_img, [], 2
        for j, pl in enumerate(h['planos'], 1):
            clip = f'{pre}-HOOK{j}'
            if pl['cena'] is None:   # o último plano volta à imagem das falas (o nora95: a cama com o papel e o indicador erguido)
                img = nome_img
            else:
                img = f'{pre}-HOOK{j}-IMG'
                ref = ref_ela if pl['ela'] else ref_lugar
                nada = 'nada escrito' + (' além do que vem impresso nas notas' if pl['dinheiro'] else '')
                prev = f'{pre}-HOOK{j-1}-FIM' if pl.get('prev') else None
                etapas.append({'titulo': f'{num}. A imagem do {j}º plano do hook' + (' (com as notas de 100: só no Insta)' if pl['dinheiro'] else ''), 'nome': img,
                               'tipo': 'img', 'anexar': ((f'1º a {prev} (o último quadro do {pre}-HOOK{j-1}: eu te mando, ou pause no fim do clipe e tire o print); '
                                                         f'2º a {ref}; 3º a {FOLHA}') if prev else
                                                        f'1º a {ref}; 2º a {FOLHA}' if pl['ela'] else f'só a {ref} (sem a folha: a Nora não aparece neste plano)'),
                               'quadros': ((f'1 imagem por vez. Confira: a mesma Nora (o rosto da folha nova) e a mesma roupa ({v["roupa_pt"]}); {pl["conf"]}; 5 dedos em '
                                            f'cada mão; {nada}. Salve como {img}.') if pl['ela'] else
                                           f'1 imagem por vez. Confira: o mesmo lugar e os mesmos objetos; {pl["conf"]}; {nada}. Salve como {img}.'),
                               'prompt': pcena(ref, pl['cena'], v['roupa'], pl['dinheiro'], pl['ela'], prev)})
                num += 1
                ref_lugar = img
                if pl['ela']:
                    ref_ela = img
                hook_lista.append((img, 'imagem do hook'))
            imgs.append(img)
            etapas.append({'titulo': f'{num}. O {j}º clipe do hook (sem fala, ~{pl["dur"]} s)', 'nome': clip, 'tipo': 'vid', 'duracao': pl['dur'], 'anexar': f'a {img}',
                           'quadros': (f'Anexe a imagem e cole o bloco. Confira: {pl["conf_clip"]}; ninguém fala' + ('; 5 dedos em cada mão' if pl['ela'] else '')
                                       + f'. Se sair errado, gere de novo. Salve como {clip}.'),
                           'prompt': prompt_clip_hook(img, clip, pl['acao'], pl['som'], pl['dur'], pl['ela'])})
            num += 1
            hook_lista.append((clip, 'clipe do hook, sem fala'))
            hook_ins.append(clip)
        hook_face = list(hook_ins) if ab else []
        if h.get('face') and ab:   # o final do Face A, sem dinheiro (4.1): só com o teste A/B (a 4.9 nova, 11/12: o Face vai como post normal)
            pl, jf = h['face'], len(h['planos'])
            img, clip = f'{pre}-HOOK{jf}-FACE-IMG', f'{pre}-HOOK{jf}-FACE'
            etapas.append({'titulo': f'{num}. A imagem do final do Face (a versão A do teste A/B), sem dinheiro', 'nome': img, 'tipo': 'img',
                           'anexar': f'1º a {imgs[-2]}; 2º a {FOLHA}',
                           'quadros': (f'1 imagem por vez. Confira: a mesma Nora e a mesma roupa ({v["roupa_pt"]}); {pl["conf"]}; 5 dedos em cada mão; nada escrito. '
                                       f'Salve como {img}.'),
                           'prompt': pcena(imgs[-2], pl['cena'], v['roupa'])})
            etapas.append({'titulo': f'{num + 1}. O clipe do final do Face (sem fala, ~{pl["dur"]} s)', 'nome': clip, 'tipo': 'vid', 'duracao': pl['dur'],
                           'anexar': f'a {img}',
                           'quadros': f'Anexe a imagem e cole o bloco. Confira: {pl["conf_clip"]}; 5 dedos em cada mão. Se sair errado, gere de novo. Salve como {clip}.',
                           'prompt': prompt_clip_hook(img, clip, pl['acao'], pl['som'], pl['dur'])})
            hook_lista += [(img, 'imagem do final do Face'), (clip, 'clipe do final do Face, sem fala')]
            hook_face = hook_ins[:-1] + [clip]
        etapas[-1]['quadros'] += (f' Os {len(hook_lista) - len([x for x in hook_lista if x[1].startswith("imagem")])} clipes do hook NÃO passam na FusionZ nem no CapCut: '
                                  'mande todos como saíram do Muse.')
        P['pre_gancho'] = {
            'titulo_secao': 'A imagem das falas, e as imagens e os clipes do hook (no Muse, antes dos takes)',
            'conceito': (f'{v["lugar_pt"]}, de {v["roupa_pt"]}, como no {v["roteiro"]} ({v["conta"]}). NA FRENTE DA FALA, O HOOK VISUAL ({h["ia"]}; regra 4c): '
                         f'{len(h["planos"])} planos, cada um com 1 ação; eu guardo 1 a 1,5 s de cada e monto o hook de 5 a 7 s, com os sons'
                         + (', no Insta e na versão A do Face, com o final sem dinheiro.' if h.get('face') else ', só no Insta (o dinheiro na tela).') + ' ' + AVATAR_TXT),
            'modo': 'Muse, na conversa da Nora, 1 por vez, na ordem abaixo (a imagem das falas primeiro: as do hook saem dela, com a mesma Nora e a mesma roupa).',
            'etapas': etapas}
    P['imagens_titulo'] = 'A imagem das falas'
    P['refs'] = [f'{nome_img}: T01 a T{N:02d}']
    P['imagens'] = [{'rotulo': f'IMAGEM 1 · {nome_img}', 'cena': 'gerada no Muse (seção da imagem)', 'anexar': f'a {nome_img}'}]
    T = v['textos']
    P['roteiro'] = {
        'id': f'{nn}-{v["pref"].upper()}-{DIA[1:]}',
        'titulo': (f'{nn} · Insta e Face · {v["hora"]} · ' + ('aquecimento' if aq else 'venda') + f' com a copy da outra IA · {v["lugar_pt"]}, de {v["roupa_pt"]}'),
        'duracao_total': round(palavras / 2.6), 'descricao_instagram': T['insta'],
        # a legenda do Face repete o pedido de comentário do vídeo (a palavra da DM automática), sem o "below"
        'descricao_face': (T['face'].split('\n')[0] + '\n' + v['face_pedido'].replace(' Tell me below.', ' Tell me in the comments.').replace(' below', '') + '\n' + '\n'.join(T['face'].split('\n')[1:])
                           if v.get('face_pedido') and not aq else T['face']),
    }
    P['videos'] = [{'rotulo': rot(i), 'cena': tks[i][3], 'duracao': 10, 'primeiro_quadro': f'IMAGEM 1 ({nome_img})', 'acao': '', 'b_roll': '',
                    'fala': todas_falas[i], 'movimentacao': movs[i], 'arquivo': nomes[i]} for i in range(N)]
    nums = (' e '.join(f'o {t}' for t, _, _ in v['numeros']) + ' na tela') if v['numeros'] else 'sem número de anjo na tela'
    tf = v.get('topo_fala')   # a 4c nova (11/12): sem hook visual, o texto do topo vai por cima dos ~3 s da abertura da fala, só no Insta
    P['texto_tela'] = {'hook': ((f'No hook visual (os 5 a 7 s antes da fala), só no Insta: o texto do topo “{h["texto"]}”, do 1º quadro do hook até o começo da fala. '
                                 'Depois, na fala, sem texto no topo. ' if h else
                                 f'Sem hook visual (regra 4c, 11/12): só no Insta, o texto do topo “{tf}” por cima dos primeiros ~3 s da fala, do 1º quadro do T01; '
                                 'depois, sem texto no topo. ' if tf else 'Sem texto no topo. ')
                                + ('No Face, sem texto no topo (a versão A, com o hook, também).' if ab else 'No Face, sem texto no topo.')),
                       'hook_comeca': '0 s' if (h or tf) else '—', 'hook_termina': 'o começo da fala' if h else '~3 s (o fim da 1ª frase)' if tf else '—',
                       'hook_alt': f'A legenda eu ponho na edição, no meio da tela (12.3); {nums}.', 'extras': []}
    B24.mapa(P)
    m = P['mapa_tela']
    m['estilos'][0] = ({'nome': 'Texto no topo (eu ponho)', 'fonte': 'Inter, negrito, caixa alta', 'cor': 'branca com contorno preto', 'tamanho': '2 a 3 linhas',
                        'contorno': 'preto', 'obs': f'“{h["texto"]}”, só no Insta e só no hook (do 1º quadro até o começo da fala).'} if h else
                       {'nome': 'Texto no topo (eu ponho)', 'fonte': 'Inter, negrito, caixa alta', 'cor': 'branca com contorno preto', 'tamanho': '2 a 3 linhas',
                        'contorno': 'preto', 'obs': f'“{tf}”, só no Insta, por cima dos ~3 s da abertura da fala (regra 4c, 11/12).'} if tf else
                       {'nome': 'Texto no topo', 'fonte': '—', 'cor': '—', 'tamanho': '—', 'contorno': '—', 'obs': 'NENHUM.'})
    m['regras'] = [('O texto do topo só no hook e só no Insta; ' if h else 'O texto do topo só nos ~3 s da abertura e só no Insta; ' if tf else 'Sem texto no topo; ') + f'{nums}; a legenda no meio (12.3)'
                   + ('; sem seta (o aquecimento não leva ao story).' if aq else
                      '; a seta grande embaixo à esquerda, apontando para a foto do perfil, do começo do CTA até o fim (5.1 e 12.3), só no Insta.'),
                   'Eu ponho tudo (P45); você monta só o vídeo e a música.']
    m['numeros'] = [{'t': t, 'x': x, 'y': y, 'onde': v.get('numeros_onde', {}).get(t, 'como no vídeo copiado, o vídeo todo'), 'cor_nome': 'branco', 'cor': '#FFFFFF', 'tamanho': 11}
                    for t, x, y in v['numeros']]
    P['comentario_fixado'] = {'insta': T['fix_insta'], 'face': T['fix_face'] + FB}
    ct = P['central']
    ct['config'] = B27.config(v, N)
    for sc in ct['config']:
        for campo in sc['campos']:
            if campo['campo'].startswith('Prompt de consistência de voz'):
                assert 'a small natural pause before the key word' in campo['copiar']
                campo['copiar'] = campo['copiar'].replace('a small natural pause before the key word',
                                                          'a small natural pause before the key word (silent: no sighs, no audible breaths)')
                campo['copiar'] += BFG.SEM_SUSPIRO
            if campo['campo'].startswith('Perfil de voz'):
                BFG.voz_sem_suspiro(campo)
            if campo['campo'].startswith('LIVRE'):
                campo['valor'] = f'colar o texto abaixo (a imagem: {nome_img}; a Nora {v["lugar_pt"]}, de {v["roupa_pt"]})'
                assert 'from the waist up' in campo['copiar']
                campo['copiar'] = campo['copiar'].replace('from the waist up', v['enquadre'])
    ins_txt = ', '.join(tk(i) for i in range(N) if cats[i] in SO_INSTA)
    face_txt = ', '.join(tk(i) for i in range(N) if cats[i] in SO_FACE)
    ct['colagens'] = [{'titulo': f'{nn}: a colagem do T01 ao T{N:02d}, na ordem da Central (só Insta: {ins_txt}; só Face: {face_txt}; o resto vai nos 2)',
                       'fala': ' '.join(todas_falas), 'movimentacao': movs, 'takes': list(range(N))}]
    ct['conferir'] = (f'Conferir em cada take: o rosto da folha nova (loira, sardas, a pele real com poros e linhas finas), os olhos castanhos, de {v["roupa_pt"]}, '
                      f'{v["lugar_pt"]}; {v["obj_pt"]}; ela fala uma vez só e diz as datas e os números por extenso.')
    ag = copy.deepcopy(ct['agente'])
    ag['imagem'] = nome_img
    velho = 'Name each clip with its prompt number (01, 02, 03 and so on).'
    assert velho in ag['aviso']
    ag['aviso'] = ag['aviso'].replace(velho, 'Name each clip with exactly this file name, so the downloaded file already has it: '
                                      + ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(N)) + '.')
    ag['aviso'] += (' Each clip says only the words of its own Prompt, once: never words from the previous or the next Prompt, never a sentence twice; '
                    'if the words end before the clip ends, she stays silent.')
    ag['aviso'] += BFG.contagem_muse(todas_falas)
    ag['aviso'] += BFG.SEM_SUSPIRO
    lista = ' · '.join(f'T{i + 1:02d} começa em “{" ".join(f.split()[:5])}…” → {nomes[i]}' for i, f in enumerate(todas_falas))
    msg = ('“Now generate the remaining prompts from my previous message, exactly as written, in the same order, using the attached image as the first '
           'frame of every clip, and name each clip with exactly this file name: ' + ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(6, N)) + '.”')
    ag['passos'] = [
        (f'Na Central: preencha como na seção da Central (o LIVRE, a voz, o prompt de consistência de voz e as {N} linhas de movimentação do {nn}) e cole a fala '
         f'inteira, do T01 ao T{N:02d}, na ordem do painel (é a ordem em que a Central divide). Confira: {N} takes; os que não são do corpo: '
         + ', '.join(f'o {tk(i)} ({NOME_CAT[cats[i]]}) começa em “{" ".join(todas_falas[i].split()[:4])}…”' for i in range(N) if cats[i] != 'S') + '.'),
        (f'O vídeo inteiro (T01 a T{N:02d}, {N} clipes): no Muse, anexe a {nome_img} + o aviso do Muse + o “COPIAR TUDO JUNTO”. O Muse gera 5 ou 6 '
         f'por vez: depois dos primeiros, mande na mesma conversa, com a mesma imagem: {msg} Repita a mesma mensagem até sair o T{N:02d}.'),
        f'Confira os nomes ao baixar (o site põe “media-generation-” na frente e um código no fim; pode deixar). Se algum vier com nome aleatório, ouça o começo e renomeie: {lista}.',
        (f'Confira cada take: o rosto da folha nova (loira, sardas, a pele real); os olhos castanhos (iguais em todos); {v["roupa_pt"]}; {v["obj_pt"]}; ela fala '
         'uma vez só, sem suspiro, e fecha a boca no fim. Se o Muse recusar: “Generate prompt X again, exactly as written.”'),
        ('Se a voz de algum take sair diferente das outras, gere aquele de novo na mesma conversa, pedindo “exactly the same voice as the other clips of this video”. '
         'Se aparecer o erro de limite do dia, me avise com quantos saíram.')]
    ag['intro'] = (f'No Muse, na mesma conversa da Nora (a voz). São {N} clipes de fala, todos com a {nome_img}, pela Central, numa colagem só, na ordem da Central: '
                   f'os do corpo vão no Insta e no Face; só no Insta: {ins_txt}; só no Face: {face_txt}.')
    ct['agente'] = ag
    hook_todos = list(dict.fromkeys(hook_ins + hook_face))
    P['silencio'] = {
        'intro': (f'Arraste na “M2M FusionZ” os {N} takes de fala de uma vez (T01 a T{N:02d}), sem separar nada. Ela junta pela ordem do nome (a ordem da colagem); '
                  'eu separo o Insta e o Face na edição. Sai 1 arquivo só. “Zoom nos cortes” = DESLIGADO.'
                  + (f' Os clipes do hook ({", ".join(hook_todos)}) NÃO entram na FusionZ.' if hook_todos else '')),
        'nome': f'{nn}-cortado', 'juntar': 'LIGADO', 'transicao': 'Corte seco', 'ordem': f'T01 a T{N:02d} (a ordem da colagem)',
        'depois': [f'Suba os {N} takes e espere a Prévia.', f'Confira a primeira palavra do T01 e a última do T{N:02d}.',
                   'Se um corte comeu o fim de uma palavra, arraste a borda dele ou suba a margem de respiro.', f'Clique em Cortar e baixar e salve como {nn}-cortado.'],
    }
    fc = cats.index('Fc') if 'Fc' in cats else None
    fd = cats.index('Fd') if 'Fd' in cats else None
    como = (f'INSTA ({nn}-final, ' + ('sem texto no topo depois do hook' if h else f'o texto do topo só nos ~3 s da abertura' if tf else 'sem texto no topo')
            + '): ' + ('o hook + ' if h else '') + ', '.join(tk(i) for i in ord_insta) + '. '
            + f'FACE ({nn}-final-FACE' + ('-A e -B' if ab else '') + ', sem texto no topo): ' + ('[o hook, só na A] + ' if ab else '')
            + ', '.join(tk(i) for i in ord_face) + f' ({tk(ord_face[0])} = o T01 gerado de novo, 4.2'
            + (f'; {tk(fc)} = o pedido de comentário' if fc is not None else '') + (f'; {tk(fd)} = o 1º comentário, 4.3' if fd is not None else '') + ').'
            + (' Ficam fora do Face: ' + ', '.join(tk(i) for i in range(N) if cats[i] in SO_INSTA) + ' (o T01 do Insta e o CTA do story).' if not aq else '')
            + (' O hook só vai no Insta: o Face é 1 vídeo só, post normal, sem o hook e sem o teste A/B (a regra 4.9 nova, 11/12: "Post normal no Face").' if h and not ab else '')
            + (f' NO FACE, O TESTE A/B (4.9): {nn}-final-FACE-A (com o hook' + (', com o final sem dinheiro' if h.get('face') else '') + f') e {nn}-final-FACE-B '
               '(sem o hook, abrindo direto no T01 gerado de novo); o resto igual nas 2.' if ab else ''))
    if not h:
        linha_a = {'quando': 'A. Antes de tudo', 'texto': f'Projeto novo no CapCut com o {nn}-cortado',
                   'como': 'Começa direto no T01, sem hook visual (regra 4c, 11/12: ela fala desde o 1º quadro). Os takes ficam na ordem da colagem; eu separo o Insta e o Face aqui.'
                           + (f' O texto do topo “{tf}” vai só no Insta, por cima dos ~3 s da abertura.' if tf else '')}
    else:
        if h.get('planos') is None:
            como_h = ('Eu monto o hook com o sal derramado (do 1º clipe) e o prato empurrado para debaixo da cama (do 2º), de 6 a 8 s, na frente do Insta e da versão A '
                      'do Face, com o sino, o fogo e o som que sobe do m02, o som da ação de cada clipe e o impacto no 1º quadro da fala (regra 4c; a linha do nora96 no '
                      'mapa dos sons).')
        else:
            como_h = ('Eu guardo de 1 a 1,5 s de cada clipe e monto o hook (5 a 7 s) na frente do Insta'
                      + (' e da versão A do Face, com o final sem dinheiro' if h.get('face') else ' e da versão A do Face' if ab else ' (só no Insta: o Face vai sem o hook)')
                      + f', com {SONS_HOOK_NN.get(nn, SONS_HOOK)} (regra 4c).')
        como_h += f' A voz do T01 entra ainda no último plano do hook (corte em J). O texto do topo “{h["texto"]}” só no hook do Insta.'
        linha_a = {'quando': 'A. Antes de tudo',
                   'texto': (f'Os clipes do hook ({", ".join(hook_todos)}) NÃO passam na FusionZ nem no CapCut: mande todos como saíram do Muse, junto com o '
                             f'{nn}-montado. O CapCut começa direto no {nn}-cortado.'),
                   'como': como_h}
    P['edicao_linha'] = [
        {'quando': 'O que vai em cada vídeo', 'texto': f'Você monta 1 arquivo só, com os {N} takes de fala, na ordem da colagem. A versão do Insta e a do Face eu separo aqui.',
         'como': como},
        linha_a,
        {'quando': '1. Do começo ao fim', 'texto': f'A música: {v["musica"]}', 'como': 'Começa no 1º quadro, por baixo da voz o vídeo todo (o som da mineração: a música triste, sem batida e baixa em 7 dos 8 vídeos).'},
        {'quando': f'2. Exportar e me mandar {v["prazo"]}', 'texto': 'Exporte SEM nenhum texto e mande aqui no chat do Code',
         'como': (f'1080×1920, nome {nn}-montado (acima de 30 MB, link do Drive)' + (', junto com os clipes do hook' if h else '') + '. '
                  + (f'Eu devolvo em ~20 min os 3 prontos: {nn}-final (Insta), {nn}-final-FACE-A e {nn}-final-FACE-B (o teste A/B do Face).' if ab else
                     f'Eu devolvo em ~20 min os 2 prontos: {nn}-final (Insta) e {nn}-final-FACE.'))},
    ]
    P['story'] = {'ja_postado': True, 'nota': nota_story(v)}
    n_img = len([x for x in hook_lista if not x[1].startswith('clipe')])
    n_clip = len(hook_lista) - n_img
    P['pecas'] = {
        'titulo_decisao': 'Resumo',
        'lista': ([{'nome': nome_img, 'tipo': 'imagem das falas', 'status': 'gerar', 'onde': 'No Muse (seção da imagem).', 'descricao': v['lugar_pt']}]
                  + [{'nome': x, 'tipo': t, 'status': 'gerar', 'onde': 'No Muse (seção da imagem).', 'descricao': h['ia']} for x, t in hook_lista]
                  + [{'nome': nomes[i], 'tipo': ('take' if cats[i] == 'S' else 'take ' + NOME_CAT[cats[i]].split(', ')[1]), 'status': 'gerar',
                      'descricao': f'“{todas_falas[i]}”'} for i in range(N)]),
        'decisao': ([] if aq else [
            ('A COPY DA OUTRA IA (decisão sua, 06/12: “vamos testar nesses videos de venda igual a outra ia sugeriu, com a copy dela, sem essas iscas de engajamento”; '
             '“PODE” às trocas da 7ª resposta dela): a fala é a dela, palavra por palavra, com o que você aprovou (as cenas do desejo, o “Go there now.”, o CTA dela '
             'com a seta)' + (', e o T02 com a frase que você aprovou às ~10h50' if nn == 'nora95' else '') + '; sem pedido de comentar, salvar, mandar ou seguir no '
             f'Insta (3.7b, suspensa até o nora97). O cenário, a roupa e o objeto seguem os do {v["roteiro"]} da mineração de 03/12 ({v["conta"]}). '
             f'A copy: `{COPY_OUTRA_IA}`; os 4 prompts sobre ela: `{COPY_IA}/`.'),
            (f'A ORDEM DA COLAGEM: a Central junta frases inteiras até 22 palavras; para ela não juntar 2 partes num take, a colagem vai na ordem do painel. '
             f'Só Insta: {ins_txt}; só Face: {face_txt}; o resto vai nos 2. Na edição: o Insta = ' + ', '.join(tk(i) for i in ord_insta)
             + '; o Face = ' + ', '.join(tk(i) for i in ord_face) + ' (o comentário antes do 1º comentário).'),
            *([f'O HOOK VISUAL ({h["ia"]}), com o texto do topo “{h["texto"]}” só no Insta: {n_img} imagens e {n_clip} clipes sem fala no Muse; eu monto o hook '
               'na edição, com os sons (regra 4c). ' + ('No Face: o teste A/B (4.9), a versão A com o hook' + (' e o final sem dinheiro.' if h.get('face') else '.')
                                                       if ab else 'No Face: só a versão sem o hook, como post normal (a regra 4.9 nova, 11/12: "Post normal no Face").')]
              if h else []),
            (f'A marca no CSV (13.3b): formato “{v["formato"]}”; gancho “{v["gancho_tipo"]}”; corpo “{v["corpo"]}”; cenário “{v["cenario"]}”; persona “{v["persona"]}”.'),
            (f'{len(ord_insta)} takes no Insta ({palavras} palavras, ~{palavras // 150}:{round(palavras % 150 / 2.5):02d} de fala) e {len(ord_face)} no Face; '
             f'{N} clipes de fala no Muse, todos com a mesma imagem e pela Central.'),
            (f'Insta: {v["hora"]}, como reel normal no feed; a seta grande embaixo à esquerda, apontando para a foto do perfil, do começo do CTA até o fim (5.1 e 12.3). '
             f'Face: no mesmo horário, sem texto no topo; abre com o T01 gerado de novo (4.2), ' + (f'pede o comentário sem troca (“{v["face_pedido"]}”; a palavra da DM '
             f'automática do Face: {v["kw"]})' if v.get('kw') else f'faz a pergunta de escolha (“{v["face_pedido"]}”), sem palavra imposta (a regra 4.1 nova, 11/12)') + ' e termina no 1º comentário, sem dinheiro (4.1). A legenda no meio da tela. '
             '**Marque o rótulo de IA no post, no Insta e no Face** (o Gustavo, 03/12).'),
            *([f'**O FACE VAI PELO TESTE A/B** (regra 4.9, decisão sua de 05/12; `MATERIAIS-TESTES-AB-FACE/LEIA.md`): Painel de negócios → Todas as ferramentas → '
               f'Testes A/B → Criar teste A/B. Versão A = {nn}-final-FACE-A (com o hook); Versão B = {nn}-final-FACE-B (sem o hook); formato Reel; a mesma legenda e o '
               'mesmo rótulo de IA nas 2 (uma variável só). Duração de 30 min a 1 h; a métrica que a lista der mais perto das views (as views, as de 3 s ou o tempo '
               'médio; nunca as views de 1 min, que nos nossos vídeos ficam entre 0 e 4). Quando o vencedor for postado na Página, o 1º comentário com o link vai nele. '
               'Na 1ª vez, me mande o print da tela das opções (a métrica e a duração) antes de publicar.'] if ab else []),
        ]),
    }
    P['ordem'] = ['pecas', 'prehook', 'central', 'cenas', 'agente', 'silencio', 'textotela', 'story', 'descricao', 'comentario', 'respostasface']
    return P, len(ord_insta), palavras


if __name__ == '__main__':
    # 08/12: os painéis do nora92 ao nora97 e do aq03 ao aq09 saem do arquivo/paineis/scripts/dia-0812/build_muse_0812.py (a copy do Muse);
    # os de 06/12 ficaram em arquivo/paineis/PAINEL-*-0612.html. Este gerador não grava mais na raiz.
    sys.exit('08/12: os painéis do nora92 ao nora97 e do aq03 ao aq09 saem do arquivo/paineis/scripts/dia-0812/build_muse_0812.py; '
             'os de 06/12 estão em arquivo/paineis/PAINEL-*-0612.html')
    checar_textos()
    quais = sys.argv[1:] or list(V)
    for nn in quais:
        P, n, pal = montar(nn)
        v = V[nn]
        print(nn, n, 'takes no Insta,', pal, 'palavras,', len(v['takes']), 'clipes de fala')
        B27.salvar(P, nn, f'Painel {nn} · venda com a copy da outra IA · {v["pref"]} · {v["hora"].split(" (")[0]}')
