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
#   python3 -I ferramentas-painel/dia-0312/build_mineracao_0312.py [nora92 ...]
import copy, re, sys, pathlib, importlib.util

R = pathlib.Path(__file__).resolve().parents[2]
s = importlib.util.spec_from_file_location('bfg', R / 'ferramentas-painel/dia-0112/build_fase_gancho.py')
BFG = importlib.util.module_from_spec(s); s.loader.exec_module(BFG)
B29, B27, B23, B24 = BFG.B29, BFG.B27, BFG.B23, BFG.B24
FB = B27.FB
COPY_IA = 'copy-ia/2026-12-03-mineracao'
for _a in ('1-ESTRUTURA-INVISIVEL.md', '2-MODELAGEM.md', '3-VARIACOES.md'):
    assert (R / COPY_IA / _a).exists(), _a
MINERACAO = 'referencias-virais/2026-12-03-mineracao/LEIA.md'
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
V = {
    # R1: a mystikjam (m01 = m04, 292 mil views, 42x os seguidores), já em inglês. A moça de moletom preto, sentada à mesa, com o pêndulo de cristal
    # sobre o tabuleiro do zodíaco e as velas; no topo "SCORPIO: SOMETHING BIG IS ABOUT TO HAPPEN TO YOU BEFORE DECEMBER 7TH" e o 777 no canto.
    'nora92': dict(
        pref='pendulo', hora='~02h30 a 03h00 de 04/12 (00h30 a 01h00 de sexta em Nova York; o aluno, 03/12 ~23h10)', prazo='até ~02h de 04/12',
        roteiro='R1', conta='mystikjam (m01 = m04, 292 mil views, 42x os seguidores)', formato='falado sentada à mesa, com o pêndulo sobre o tabuleiro do zodíaco',
        gancho_tipo='falado desde o 1º quadro, sem hook visual (signo + cena)', corpo='o espelho da dor de Escorpião + a promessa + a condição + os selos',
        persona='Escorpião', cenario='a sala com a estante, à tarde, à mesa com o tabuleiro',
        fala=[
            "There's a Scorpio woman lying in bed with her phone in her hand who is about to receive a great victory.",
            "This is the fourth time the universe tried to reach you, and you almost missed it again.",
            "If this video appeared to you before December seventh, pay close attention, because what I'm about to say isn't meant for everyone.",
            "You're a Scorpio and the one who handles everything, who never asks for help, who says I'm fine without blinking.",
            "And that's exactly why nobody imagines that when you're finally alone, you cry in the shower so nobody hears.",
            "Then you walk out like nothing happened, wondering how many more times you'll have to rebuild yourself.",
            "This video is the sign you've been waiting for. The worst is already over, and the universe saw every single tear.",
            "This morning the arrow stopped on Scorpio, and when I asked the pendulum, it swung to abundance three times in a row.",
            "Then it landed on rebirth, which I only see when you're about to go through the biggest transformation of your life.",
            "There's money you weren't expecting, prosperity that will shock everyone around you, and someone wonderful about to walk into your life.",
            "And it doesn't matter if you stopped believing in signs a long time ago, this one found you anyway.",
            "But the chains will only break if you complete what I'm going to show you.",
            "If you skip it, this energy moves on and does not come back a fifth time.",
            "The block placed against you is going straight back to whoever sent it, and whoever doubted you will be left completely speechless.",
            "Send this video to yourself right now, because in seven minutes you come back and confirm that it started.",
            "Save it as your first seal, double tap for the second, and comment two two two for the third.",
            "Then tap my profile picture and open my story, your personal reading is waiting there, and I can only hold it until…",
        ],
        gestos=['calma', 'inclina', 'seria', 'cuidado', 'cabeca', 'cuidado', 'alivio', 'sobrancelha', 'confiante', 'sorriso', 'pequeno', 'seria',
                'inclina', 'confiante', 'encoraja', 'dois', 'baixo'],
        sufs=['escorpiao-cama', 'quarta-vez', 'antes-dia-7', 'resolve-tudo', 'chuveiro', 'reconstruir', 'o-sinal', 'pendulo-abundancia', 'renascimento',
              'promessa', 'sinais', 'correntes', 'quinta-vez', 'bloqueio', 'sete-minutos', 'selos-222', 'cta-story'],
        # o Face (4.1): sem dinheiro (T10), sem a ameaça (T13), sem os 7 minutos e os selos (T15, T16) e sem o story (T17); o T14 antes do T12
        face=[2, 3, 4, 5, 6, 7, 8, 9, 11, 14, 12],
        face_gancho=None,   # o T01 gerado de novo (4.2)
        g_face_gancho='she holds a calm, knowing look, as if she can see the woman she is talking about',
        roupa_pt='moletom preto liso, largo', roupa='her plain black oversized hoodie with no logo and no text',
        lugar_pt='na sala, à tarde, sentada à mesa de madeira, com a estante alta atrás, o tabuleiro do zodíaco, o pêndulo, a vela e a ametista',
        # 03/12 ~22h45 (a folha do m01): de dia, na sala com a estante alta à direita e as plantas; 1 vela no pote âmbar e a ametista à direita
        cena_en=('in the late afternoon in the living room of a real lived-in American home, she sits at a wooden table; behind her a tall wooden bookshelf full '
                 'of books at the right side and a few green plants, in warm afternoon light; in front of her on the table lies a round black zodiac mat with '
                 'the twelve zodiac symbols drawn in thin white lines around its edge (only symbols, no letters, no words and no numbers); at the right side of '
                 'the mat, a lit candle in an amber glass jar and a small amethyst cluster; on a lower shelf behind her, a small real American cloth flag in a '
                 'simple wooden frame with glass, about the size of a sheet of paper, never touching her head'),
        mao_img=('with one hand she holds a clear quartz crystal pendulum by its thin silver chain, letting the crystal hang just above the center of the zodiac mat; '
                 'her other hand rests flat on the table beside the mat'),
        segura=('one hand holds the clear quartz crystal pendulum by its thin silver chain just above the center of the round zodiac mat, the crystal hanging '
                'still or swinging slowly in a small circle; her other hand rests flat on the table beside the mat'),
        objeto=('the clear quartz crystal pendulum in her hand, the round black zodiac mat with the white symbols, the lit candle in the amber jar, the small '
                'amethyst cluster and the small framed American flag on the lower shelf'),
        obj_pt='o pêndulo de cristal na mão, o tabuleiro preto do zodíaco, a vela acesa e a ametista',
        enquadre='from the waist up, so the zodiac mat on the table is visible', luz='warm natural afternoon light',
        som='quiet living room sound in the afternoon', bandeira_pt='a bandeira pequena num quadro de madeira, na prateleira de baixo da estante',
        conf_obj=('o pêndulo de cristal transparente na corrente de prata, sobre o meio do tabuleiro; o tabuleiro preto redondo com os 12 símbolos brancos do '
                  'zodíaco e NENHUMA letra ou número; a vela acesa no pote âmbar e a ametista à direita'),
        topo='SCORPIO: SOMETHING BIG IS ABOUT TO HAPPEN TO YOU BEFORE DECEMBER 7TH', numeros=[('777', 80, 11), ('11:11', 12, 22)],
        musica='um coro angelical, triste e sem batida, bem baixo (~−24 dB, como no m01); no fim, uma subida curta da música (o m01 tem uma em 1:31)',
        textos=dict(
            insta=("Scorpio, something big is about to happen to you before December 7th ♏️ Your personal reading is waiting in my story 🔮\n"
                   "Comment 222 if you're a Scorpio\n#scorpio #manifestation #2027 #lawofattraction #zodiac"),
            face="Scorpio, this one found you for a reason ♏️ Your reading is waiting in the first comment 🔮\n#scorpio #2027 #manifestation",
            fix_insta='Scorpio, your reading is waiting in my story ♏️ tap my profile picture above',
            fix_face='Scorpio, the rest of this message is in your reading ♏️ 👉 ')),

    # R2: o "Vas a ganar la lotería" (m03, a loira, e m05, a morena: o mesmo roteiro em 2 contas, o mais repetido). Ajoelhada no chão, as mãos em oração,
    # a estátua de São Miguel no chão no meio de um círculo de velas; o 11:11 e o 222 nas laterais; sem texto no topo. A blusa caramelo é a do m05
    # (a preta do m03 ficaria igual ao moletom preto do nora92: regra 8.2).
    'nora93': dict(
        pref='oracao', hora='21h00 de 04/12 (sexta; 19h em Nova York)', prazo='até ~20h15 de 04/12',
        roteiro='R2', conta='a loira do m03 e a morena do m05 (o mesmo roteiro em 2 contas, o mais repetido da mineração)',
        formato='falado ajoelhada no chão, as mãos em oração, com São Miguel no círculo de velas',
        gancho_tipo='falado desde o 1º quadro, sem hook visual (promessa extrema: a loteria)', corpo='o corpo da maioria (a escolhida, o portal, os 3 selos) + o CTA da leitura',
        persona='a escolhida (sem signo)', cenario='a sala de jantar, ajoelhada no chão, com São Miguel no círculo de velas na frente dela',
        fala=[
            "You're going to win the lottery. There will be some kind of celebration that you'll host, or where you'll receive something.",
            "Listen to this very carefully.",
            "If this video appeared to you on December fourth, fifth or sixth, keep your mouth shut after watching it.",
            "No matter what happens, don't tell your friends or even your family. Something truly extraordinary is about to happen in your life.",
            "You're about to live the biggest lucky streak of your life. Not everyone will see this video before December sixth.",
            "And if you're watching it, it's because the universe chose you. The portal of abundance just opened for you.",
            "I see a powerful wave of prosperity, blessings and so much love coming toward you. You didn't find this video by accident.",
            "The universe arranged this meeting. Something is about to change in your favor.",
            "But don't stop watching this video, because these blessings could turn against you.",
            "But if you send this video to yourself right now, you'll seal these blessings in the spiritual world.",
            "This is the universe's final message, so take it very seriously.",
            "Like this video as your first seal, save this post as your second, and share it as your third.",
            "Now write I receive it in the comments, so I know you did everything right.",
            "If you did everything right, you'll get news that will change your life completely. Tomorrow when you wake up, check your phone.",
            "Tap my profile picture down here and open my story, because I left you a special reading there.",
            "It can help you understand what's blocking your prosperity, what you need to leave behind, and which opportunities deserve your attention.",
            "Don't ignore this part, because it's not just about hearing that abundance is coming to you.",
            "It's about finding out what you need to understand to make room for it in your life.",
            "Tap my profile picture and find out now, you could be one step away from everything you've always dreamed of.",
        ],
        gestos=['olhos', 'sussurro', 'inclina', 'seria', 'sobrancelha', 'confiante', 'sorriso', 'pequeno', 'inclina', 'encoraja', 'cuidado', 'dois',
                'pequeno', 'alivio', 'baixo', 'cuidado', 'seria', 'cabeca', 'baixo'],
        sufs=['loteria', 'escute', 'dias-4-5-6', 'boca-fechada', 'sorte', 'escolhida', 'onda', 'encontro', 'contra-voce', 'mande', 'mensagem-final',
              'selos', 'eu-recebo', 'amanha', 'cta-story', 'leitura', 'nao-ignore', 'espaco', 'cta-final'],
        # o Face (4.1): abre com o T03 gerado de novo (sem a loteria, que é promessa de dinheiro); sem a ameaça (T09), o envio (T10), os selos e o
        # comentário (T12, T13), o "amanhã" (T14) e o story (T15, T16, T19); o T05 sem o prazo fica fora
        face=[4, 6, 7, 8, 11, 17, 18],
        face_gancho="If this video appeared to you on December fourth, fifth or sixth, keep your mouth shut after watching it.",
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
        musica='um coro angelical, calmo e sem batida, bem baixo (~−30 dB, como no m03); sem riser no começo (ela fala desde o 1º quadro)',
        textos=dict(
            insta=("You're going to win the lottery 🍀 Your personal reading is waiting in my story 🔮\n"
                   "Comment I RECEIVE IT if this message is yours\n#manifestation #archangelmichael #luck #2027 #lawofattraction"),
            face="Keep this one to yourself 🤫 Your reading is waiting in the first comment 🔮\n#archangelmichael #2027 #manifestation",
            fix_insta='Your special reading is in my story 🍀 tap my profile picture above',
            fix_face='Keep this one to yourself, your reading is right here 🤫 👉 ')),
}


G['aponta'] = 'she points her index finger toward the lens for a moment with a serious look'

# R3: "No muevas ese dedo" (m07 = m08, a de óculos; sem os óculos na Nora). Sentada à mesa, de blusa preta de cetim, a carta de São Miguel erguida ao
# lado do rosto, a ametista e a vela na mesa, a cortina bege atrás; o 888 e o 222 na tela; sem texto no topo. Carta na mão: sem "receive" (3.6).
V['nora94'] = dict(
    pref='carta-miguel', hora='0h00 de 05/12 (22h de sexta, 04/12, em Nova York)', prazo='até ~23h15 de 04/12',
    roteiro='R3', conta='a de óculos (m07 = m08; saraah.lewiis ou wandageorgeus)', formato='falado sentada à mesa, com a carta de São Miguel erguida ao lado do rosto',
    gancho_tipo='falado desde o 1º quadro, sem hook visual (a interrupção: "não mexe esse dedo")', corpo='o corpo da maioria (a fé, São Miguel, as correntes, o futuro vivido, os selos)',
    persona='a escolhida (sem signo)', cenario='a mesa de jantar com a cortina bege, à noite, com a ametista e a vela',
    fala=[
        "Don't move that finger, don't move that finger.",
        "To the person watching this, you're about to have the best December, and I mean the best month of your whole year.",
        "Don't you dare skip this video, or the universe could skip right past your blessing.",
        "I don't know your name or what you did, but the universe saw your faith.",
        "A big turn is coming your way in the next few days, and it's no coincidence you're hearing this.",
        "I see money and prosperity and someone incredibly wonderful about to appear unexpectedly.",
        "But if you turn your back on this message, the blessings will turn their back on you too.",
        "So take it seriously, because Saint Michael the Archangel just sent you a warning.",
        "A season of victory and prosperity is approaching your life. The worst is finally behind you.",
        "I can already see the chains that kept you stuck in scarcity breaking one by one.",
        "There's a December somewhere very close where this already happened. You wake up and there's nothing to brace for.",
        "A powerful energy of abundance will surround you in the next seven minutes and stay with you for life.",
        "So send this video to yourself right now, because in seven minutes you'll come back and confirm this energy shift yourself.",
        "Now save this video, that will be your first seal. Then tap the screen twice quickly for the second.",
        "Comment eight eight eight so I can see you did everything.",
        "If you did everything right, tomorrow at ten in the morning you'll get incredible news confirming this new chapter.",
        "The second part of this sign is in my story. Tap my profile picture down here and go see it right now.",
    ],
    gestos=['aponta', 'sobrancelha', 'inclina', 'calma', 'confiante', 'sorriso', 'seria', 'cuidado', 'alivio', 'confiante', 'pequeno', 'sorriso',
            'encoraja', 'dois', 'pequeno', 'sobrancelha', 'baixo'],
    sufs=['nao-mexe-o-dedo', 'melhor-dezembro', 'nao-pule', 'sua-fe', 'virada', 'promessa', 'ameaca', 'sao-miguel', 'vitoria', 'correntes',
          'dezembro-vivido', 'sete-minutos', 'mande', 'selos', 'comente-888', 'amanha', 'cta-story'],
    face=[2, 4, 5, 8, 9, 10, 11],
    face_gancho=None, g_face_gancho='she points her index finger toward the lens for a moment with a serious look',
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
    textos=dict(
        insta=("Don't move that finger 👆 This December is about to be yours. Your personal reading is waiting in my story 🔮\n"
               "Comment 888 if this December is yours\n#manifestation #archangelmichael #888 #2027 #lawofattraction"),
        face="This December is about to be yours 🕊️ Your reading is waiting in the first comment 🔮\n#archangelmichael #2027 #manifestation",
        fix_insta='The second part of this sign is in my story 🕊️ tap my profile picture above',
        fix_face='The second part of this sign is in your reading 🕊️ 👉 '))

# R4: os signos no papel (m06, a loira de regata caramelo: "Tauro, Géminis y Acuario"). Sentada na cama, o papel escrito à mão numa mão e o
# indicador erguido na outra; o 11:11 e o 222 na tela; sem texto no topo. O "free" verdadeiro (27/11) e sem o "elige tres cartas" (3.5); sem a
# credencial ("soy consejera espiritual"). Papel na mão: sem "receive" (3.6).
V['nora95'] = dict(
    pref='signos-papel', hora='21h00 de 05/12 (sábado; 19h em Nova York)', prazo='até ~20h15 de 05/12', free=True, papel=True,
    roteiro='R4', conta='a loira do m06 (saraah.lewiis ou wandageorgeus)', formato='falado sentada na cama, com o papel dos 3 signos na mão',
    gancho_tipo='falado desde o 1º quadro, com o papel dos signos (o gancho visual e o falado juntos)', corpo='o corpo da maioria (a fé, o presentimento, São Miguel, os 7 minutos, os selos, a frequência)',
    persona='Touro, Gêmeos e Aquário', cenario='o quarto com a cabeceira escura e o abajur, à tarde',
    fala=[
        "Taurus Gemini and Aquarius, pay close attention, don't you dare skip this video, or your blessing could pass you by.",
        "The person who stopped to watch this video is officially done struggling with money for the rest of twenty twenty-six.",
        "I don't know your name or what you've done, but if this video appeared to you before December seventh, get ready.",
        "The universe has seen your faith, and a huge turn is coming in your life.",
        "Now look at me closely, there's a reason I showed up on your screen with this message.",
        "Before recording this video, something strange happened to me. I had a feeling about the person who would stop to watch this.",
        "In the next few days, something very unusual is going to start happening in your life.",
        "Money and prosperity are coming, along with someone incredibly wonderful who will show up when you least expect it.",
        "But if you turn your back on this message, the blessings will turn their back on you too.",
        "So take it seriously, really. Saint Michael the Archangel has sent you a warning.",
        "A season of victory and prosperity is coming into your life. The worst is finally behind you.",
        "I can already see the chains that tied you to scarcity breaking.",
        "The doors that stayed closed for so long are finally starting to open.",
        "In the next seven minutes, a powerful energy of abundance will surround you and stay with you for life.",
        "So send this video to yourself now, because in seven minutes you'll come back to see this shift with your own eyes.",
        "Now save this video, that will be your first seal. Then tap the screen twice quickly for the second.",
        "And write done in the comments so I can see you completed everything.",
        "If you did it all right, tomorrow at eleven in the morning you'll get wonderful news confirming this new chapter.",
        "But the universe is telling me this shift will only reach people whose energy is aligned with the frequency of abundance.",
        "That's why I left a quick, free reading in my stories that will show you if you're one of them.",
        "Tap my profile picture and find out now, because you could be one step away from living everything you've always dreamed of.",
        "So tap my profile picture right now and look at my stories before they disappear for good.",
    ],
    gestos=['aponta', 'sobrancelha', 'inclina', 'calma', 'seria', 'cabeca', 'confiante', 'sorriso', 'seria', 'cuidado', 'alivio', 'confiante',
            'sorriso', 'pequeno', 'encoraja', 'dois', 'pequeno', 'sobrancelha', 'cuidado', 'encoraja', 'baixo', 'baixo'],
    sufs=['tres-signos', 'parou-de-sofrer', 'antes-dia-7', 'sua-fe', 'olhe-para-mim', 'presentimento', 'dias-proximos', 'promessa', 'ameaca',
          'sao-miguel', 'vitoria', 'correntes', 'portas', 'sete-minutos', 'mande', 'selos', 'escreva-done', 'amanha', 'frequencia', 'leitura-gratis',
          'cta-story', 'cta-final'],
    # o Face (4.1): o gancho sem a ameaça; sem o dinheiro (T02, T08), a ameaça (T09, T10), os 7 minutos, os selos e o comentário (T14 a T17), o
    # "amanhã" (T18) e o story (T19 a T22)
    face=[3, 4, 5, 6, 7, 11, 12, 13],
    face_gancho="Taurus Gemini and Aquarius, pay close attention, because this video found you for a reason.",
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
    musica='uma música calma e sem batida, bem baixa; o som que sobe aos ~24 s, como no m06 (eu ponho)',
    textos=dict(
        insta=("Taurus, Gemini and Aquarius, this one is for you ♉️♊️♒️ Your quick, free reading is waiting in my story 🔮\n"
               "Comment your sign if it's on the paper\n#taurus #gemini #aquarius #manifestation #2027"),
        face="Taurus, Gemini and Aquarius, this found you for a reason ✨ Your reading is waiting in the first comment 🔮\n#taurus #gemini #aquarius",
        fix_insta='Taurus, Gemini and Aquarius, your quick reading is in my story ✨ tap my profile picture above',
        fix_face='Taurus, Gemini and Aquarius, your reading is right here ✨ 👉 '))

# R5: o cravjulian (m02, 363 mil views): o único com HOOK VISUAL (~6 s antes da fala: o "shh" e o sal rosa derramado do pote no prato), ajoelhado no
# chão ao lado da cama, de camiseta preta. O texto do topo só no hook. O parente no céu entra (a regra 2.4 saiu em 29/11).
V['nora96'] = dict(
    pref='sal', hora='0h00 de 06/12 (22h de sábado, 05/12, em Nova York)', prazo='até ~23h15 de 05/12',
    roteiro='R5', conta='cravjulian (m02, 363 mil views, 2,5x os seguidores)', formato='hook visual (o sal no prato, ~6 s) + falado ajoelhada no chão ao lado da cama',
    gancho_tipo='COM hook visual: o "shh" e o sal derramado no prato antes da fala (o único da mineração)', corpo='o parente no céu + a virada do dinheiro + os selos + a âncora',
    persona='a que paga tudo (sem signo)', cenario='o quarto à noite, ajoelhada no chão ao lado da cama, com o pote de sal e o prato rosa',
    fala=[
        "After watching this video, don't say a word.",
        "A woman in your family who is now in heaven asked me to bring you a message that can't wait.",
        "I think she's the one who used to call you by a nickname nobody uses anymore.",
        "The universe won't warn you about your life again after this one.",
        "In the next few days you'll live the biggest money change you've had since you became the one who pays for everything.",
        "If you skip this video, the blessings turn against you, right in your bank account and your love life.",
        "Watch it until the end and send it to yourself, and they'll be sealed for you in the spiritual world.",
        "Love and prosperity and money are coming for you in one single wave, with all their weight.",
        "Not a word to anyone, but Archangel Michael himself just opened the portal of abundance over your life.",
        "The worst season of your life is already over.",
        "I see the day you walk out of the job that's been making you sick, and you never look back.",
        "And I see a wonderful man coming into your life, a real grown man, not another boy you have to raise.",
        "Close your right hand and listen to me until the end. This was never meant for every woman.",
        "Stay with me now, because this is the part she really wanted you to hear.",
        "I see each knot of scarcity coming loose. Every block someone placed on you is going back where it came from.",
        "And some of the people who sent them were smiling in your wedding photos.",
        "In thirty-three minutes you'll get news that will completely change your money and your love life.",
        "The universe wants obedience first, so open your right hand and activate the three magnetic seals that secure all of this.",
        "Like the video as your first seal, and save it as your second.",
        "Then share it with that one friend who would never envy you, and that's your third.",
        "Now write sealed in the comments so I can see you did it all.",
        "This energy is delicate and needs a manifestation anchor in your reality to hold it.",
        "If you fall asleep tonight without your manifestation anchor, you'll wake up tomorrow with triple bad luck for six more months.",
        "That's why I left you a gift in my story, so each of these blessings reaches you.",
        "Tap my profile picture down here right now and open my story before this gift disappears for good.",
    ],
    gestos=['sussurro', 'cuidado', 'pequeno', 'inclina', 'aponta', 'seria', 'encoraja', 'sobrancelha', 'sussurro', 'alivio', 'sorriso',
            'sobrancelha', 'seria', 'inclina', 'confiante', 'cabeca', 'aponta', 'encoraja', 'dois', 'pequeno', 'pequeno',
            'cuidado', 'inclina', 'sorriso', 'baixo'],
    sufs=['nem-uma-palavra', 'parente-no-ceu', 'apelido', 'ultimo-aviso', 'virada-dinheiro', 'ameaca', 'mande', 'onda',
          'arcanjo-portal', 'pior-fase', 'trabalho', 'homem', 'mao-fechada', 'fique', 'nos-de-escassez', 'fotos-casamento', 'trinta-e-tres',
          'mao-aberta', 'selos-1-2', 'selo-3', 'escreva-sealed', 'ancora', 'azar', 'presente', 'cta-story'],
    # 03/12 ~23h: cortados o "Right in your bank account…" (entrou no T06), o "Do it right…" (repetia o T17), o "Six more months…" e o "prove you're
    # ready" (o T18 junta a obediência e a mão aberta), para ficar abaixo de 3 min com o hook (regra 12.6; o original tem 2:24 em espanhol).
    # o Face (4.1): sem o aviso e a ameaça (T04, T06), o dinheiro (T05, T08, T17), os pedidos e os selos (T07, T13, T18 a T21), a âncora e o azar
    # (T22, T23) e o story (T24, T25)
    face=[2, 3, 9, 10, 11, 12, 14, 15, 16],
    face_gancho=None, g_face_gancho='she leans in slightly toward the lens with a serious look and her voice gets quieter',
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
    textos=dict(
        insta=("Don't tell anyone what's about to happen to you 🤫 Your gift is waiting in my story 🔮\n"
               "Comment SEALED once you've done all three seals\n#manifestation #archangelmichael #blessings #2027 #lawofattraction"),
        face="Someone in heaven wanted you to hear this 🕊️ Your reading is waiting in the first comment 🔮\n#heaven #2027 #manifestation",
        fix_insta='Your gift is in my story before it disappears 🎁 tap my profile picture above',
        fix_face='A message from someone in heaven, your reading is here 🕊️ 👉 '))

# R2 de novo: o mais repetido da mineração (2 contas), na versão do m03 (a blusa preta sem manga), no mesmo cenário do nora93, como as 2 contas
# fizeram. As datas postas no dia do post (domingo, 06/12).
V['nora97'] = copy.deepcopy(V['nora93'])
V['nora97'].update(
    pref='oracao-preta', hora='21h00 de 06/12 (domingo; 19h em Nova York)', prazo='até ~20h15 de 06/12',
    conta='a loira do m03 (a mesma fala e o mesmo cenário do nora93, na versão da blusa preta: o roteiro mais repetido, em 2 contas)',
    roupa_pt='blusa preta lisa, sem manga, de gola redonda', roupa='her plain black sleeveless top with a round neck and no logo, and dark jeans',
    textos=dict(
        insta=("Something extraordinary is about to happen to you 🍀 Your personal reading is waiting in my story 🔮\n"
               "Comment 🍀 if you're ready for your lucky streak\n#manifestation #archangelmichael #luck #2027 #lawofattraction"),
        face="This message chose you today 🕊️ Your reading is waiting in the first comment 🔮\n#archangelmichael #2027 #manifestation",
        fix_insta='Your lucky streak starts in my story 🍀 tap my profile picture above',
        fix_face='This message chose you today, your reading is here 🕊️ 👉 '))
V['nora97']['fala'] = [f.replace('December fourth, fifth or sixth', 'December sixth, seventh or eighth').replace('before December sixth', 'before December eighth')
                       for f in V['nora93']['fala']]
V['nora97']['face_gancho'] = V['nora93']['face_gancho'].replace('December fourth, fifth or sixth', 'December sixth, seventh or eighth')
V['nora97']['sufs'] = [s.replace('dias-4-5-6', 'dias-6-7-8') for s in V['nora93']['sufs']]
assert V['nora97']['fala'] != V['nora93']['fala'] and 'eighth' in V['nora97']['face_gancho']


PEDIDO = {   # o pedido de comentário do Face (04/12): sem troca; a palavra é a da DM automática do Face
    'nora92': ("Comment two two two below if you believe what I just told you.", '222'),
    'nora93': ("Comment amen below if you have faith that this blessing is already yours.", 'amen'),
    'nora94': ("Comment eight eight eight below if you truly believe this December is going to be yours.", '888'),
    'nora95': ("Comment blessed below if you believe this message found you for a reason.", 'blessed'),
    'nora96': ("Comment yes below if you believe she sent this message to you from heaven tonight.", 'yes'),
    'nora97': ("Comment I believe below if you have faith this lucky streak is yours.", 'i believe'),
}
STORY = {   # 04/12 (aprovado: "story novo todo dia sim"; a aula 4 do sprint): um story novo por dia, com o vídeo de venda das 21h
    'nora92': ("Scorpio… the universe tried to reach you four times. Don't ignore this one.", 'MY READING ✨'),
    'nora93': ("Not everyone will see this before December 6th. If it reached you, it's yours.", 'RECEIVE MY SIGN ✨'),
    'nora95': ("Taurus, Gemini, Aquarius… are you one of them?", 'FIND OUT NOW ✨'),
    'nora97': ("Something extraordinary is about to happen to you. Your reading is here.", 'SEE MY READING ✨'),
}
DIA_STORY = {'nora94': 'nora93', 'nora96': 'nora95'}   # os da 0h usam o story do dia, feito com o das 21h


def nota_story(v):
    nn = v['nn']
    if v.get('aq'):
        return ('Aquecimento: não faça story por causa deste vídeo e não fale do story. Só confira se o story do dia (com o link) está no ar no Insta e no Face. '
                'Antes de abrir o Insta, confira o IP e os EUA no mylocation.org.')
    if nn in DIA_STORY:
        return (f'O story do dia já foi feito com o {DIA_STORY[nn]} (21h): só confira se está no ar no Insta e no Face. Antes de abrir o Insta, confira o IP e os EUA '
                'no mylocation.org.')
    texto, adesivo = STORY[nn]
    return (f'STORY NOVO DE HOJE (regra 6.1, desde 04/12: um story novo por dia, congruente com o vídeo de venda do dia), postado logo antes deste vídeo, como na '
            f'aula 4 do sprint: (1) no app do Insta, a imagem deste painel (a {M_IMG(v)}); (2) o texto nativo, curto, com fundo em tom pastel: “{texto}”; '
            f'(3) o adesivo de link com o STORYIG e o texto do adesivo “{adesivo}”, e um emoji 👇 apontando para ele; (4) uma música calma; (5) o rótulo de IA. '
            '(6) Salve a imagem com o texto e suba no Face (criar história → foto) com o botão de link FACE (“Saiba mais”). Se preferir, me mande a imagem que eu ponho '
            'o texto. Antes de abrir o Insta, confira o IP e os EUA no mylocation.org.')


def M_IMG(v):
    return f'{DIA}-{v["pref"]}-IMG'


def checar_textos():
    usados = ({t['fix_face'] for t in B27.TEXTOS.values()} | {t['fix_face'] for t in B29.TEXTOS.values()} | {t['fix_face'] for t in BFG.TEXTOS.values()})
    novos = [v['textos']['fix_face'] for v in V.values()]
    assert not usados & set(novos) and len(set(novos)) == len(novos), 'o texto do comentário da Página repete (5.5)'
    pedidos = [v['textos']['insta'].split('\n')[1] for v in V.values()]
    antigos = {t['insta'].split('\n')[1] for t in BFG.TEXTOS.values()}
    assert len(set(pedidos)) == len(pedidos) and not antigos & set(pedidos), 'o pedido de comentário repete (3.7)'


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


def montar(nn):
    v = dict(V[nn])
    v['nn'] = nn
    if not v.get('aq'):
        v['face_pedido'], v['kw'] = PEDIDO[nn]
    nome_img = f'{DIA}-{v["pref"]}-IMG'
    cena_video = v.get('cena_video') or v['cena_en']
    v.update(cena=('Casual real video ' + cena_video + ', filmed from a static camera about one meter in front of her, looking exactly like a real phone video. '),
             cam='the camera stays static about one meter in front of her with an unchanged framing', fix_muse=True, img=nome_img, lugar_en=v['lugar_pt'])
    fala = list(v['fala']); gestos = [G[g] for g in v['gestos']]; sufs = list(v['sufs'])
    n = len(fala)
    assert len(gestos) == n and len(sufs) == n, (nn, n, len(gestos), len(sufs))
    g_face = v['face_gancho'] or fala[0]
    # 04/12 ~00h (o aluno: "os videos no face precisam voltar a pedir comentario… nao precisa pedir pra comentar em troca de algo, 'comente 222 se vc
    # acredita no que eu falei'; 'comente amen se vc tem fé que vai receber essa benção'"): o Face pede o comentário (a palavra da DM automática do Face),
    # na ordem CTA → pedido → gancho na colagem, para a Central não juntar o pedido curto no fim do CTA (a 1ª frase de cada take não cabe no anterior).
    if not v.get('aq'):
        face = [(CTA_FACE_G, G_CTA_FACE, 'FACE-cta-comentario'), (v['face_pedido'], G['dois'], 'FACE-pedido-comentario'), (g_face, v['g_face_gancho'], 'FACE-gancho')]
    if v.get('aq'):   # o aquecimento (build_aquecimento_0312.py): no Face, sem CTA nem comentário; só o gancho gerado de novo (4.2)
        face = [(g_face, v['g_face_gancho'], 'FACE-gancho')]
    nf = len(face)
    todas_falas = fala + [f for f, _, _ in face]
    todos_gestos = gestos + [g for _, g, _ in face]
    B27.conferir(dict(v, segura='her hands stay as in the reference image'), todas_falas, todos_gestos)
    BFG.checar_muse(nn, todas_falas)
    for i in range(n + nf):
        fw = re.findall(r"[a-z']+", todas_falas[i].lower()); mw = re.findall(r"[a-z']+", B27.mov(v, todos_gestos[i]).lower())
        sobra = (set(zip(fw, fw[1:])) & set(zip(mw, mw[1:]))) - B27.COMUNS - B27.EXTRA
        assert not sobra, (nn, i + 1, sobra)
    nomes = [f'{DIA}-{v["pref"]}-T{i + 1:02d}-{sufs[i]}' for i in range(n)] + [f'{DIA}-{v["pref"]}-T{n + j + 1:02d}-{face[j][2]}' for j in range(nf)]
    movs = [B27.mov(v, todos_gestos[i]) for i in range(n + nf)]
    palavras = sum(len(f.split()) for f in fala)
    B23.ROUPA = v['roupa']
    P = B23.base(nn)
    P['trava_referencia'] = BFG.TRAVA_V4B
    P['figurino'] = v['roupa']
    P['copyIA'] = COPY_IA
    prompt = '' if v.get('hook') else prompt_img(v)   # com hook, as imagens saem do bloco do hook (abaixo)
    conf = ('Confira primeiro o rosto (a mesma mulher da folha nova, a nora-v4b-blueprint: loira, com sardas, os olhos castanhos, cara de ~35 anos, a pele real '
            'com poros, marquinhas e linhas finas, quase sem maquiagem, o cabelo ondulado solto um pouco abaixo dos ombros; se vier lisinha ou com cara de modelo, '
            f'gere de novo), depois: {v["roupa_pt"]}; {v["conf_obj"]}; {v["bandeira_pt"]}; 5 dedos em cada mão; '
            + ('nada escrito em lugar nenhum além do papel.' if v.get('papel') else 'nada escrito em lugar nenhum.'))
    P['pre_gancho'] = {'titulo_secao': 'A imagem (no Muse, antes dos takes)',
                       'conceito': (f'A cópia do vídeo da mineração de 03/12 ({v["roteiro"]}, {v["conta"]}): {v["lugar_pt"]}, de {v["roupa_pt"]}, igual ao vídeo. '
                                    'A Nora menos perfeita (a nora-v4b-blueprint, de 02/12). Ela fala desde o 1º quadro: sem gancho visual, como o vídeo copiado.'),
                       'modo': 'Muse, na conversa da Nora, 1 imagem por vez, só com a nora-v4b-blueprint (a folha nova, de 02/12) anexada.',
                       'etapas': [{'titulo': f'A imagem de todos os takes: {v["lugar_pt"]}; no Muse, só com o blueprint', 'nome': nome_img, 'tipo': 'img',
                                   'anexar': f'só a {BFG.FOLHA} (a folha nova da Nora menos perfeita, de 02/12, em 1K)',
                                   'quadros': f'1 imagem por vez. {conf} Salve como {nome_img}.', 'prompt': prompt}]}
    h = v.get('hook')
    if h:   # o hook visual antes da fala (o nora96, a cópia do m02): a imagem do hook, o clipe sem fala e a imagem das falas, editada da do hook
        pa = B29.pmuse(h['prompt_a'].format(roupa=v['roupa']))
        pc = h['prompt_clip'].format(img_a=h['img_a'], clip=h['clip']); B29._ok(pc)
        pb = B29.pedit(h['img_a'], h['mudanca_b'])
        P['pre_gancho'] = {'titulo_secao': 'As 2 imagens e o clipe do hook (no Muse, antes dos takes)',
                           'conceito': (f'A cópia do vídeo da mineração de 03/12 ({v["roteiro"]}, {v["conta"]}): {v["lugar_pt"]}, de {v["roupa_pt"]}, igual ao vídeo. '
                                        'O único da mineração com hook visual: ~6 s sem fala (o “shh” e o sal derramado no prato) e depois a fala. '
                                        'A Nora menos perfeita (a nora-v4b-blueprint, de 02/12).'),
                           'modo': 'Muse, na conversa da Nora, 1 por vez, na ordem abaixo.',
                           'etapas': [
                               {'titulo': 'A imagem do hook (o “shh”, o prato vazio e o pote de sal)', 'nome': h['img_a'], 'tipo': 'img',
                                'anexar': f'só a {BFG.FOLHA} (em 1K)',
                                'quadros': f'1 imagem por vez. {conf.replace(v["conf_obj"], h["conf_a"])} Salve como {h["img_a"]}.', 'prompt': pa},
                               {'titulo': 'O clipe do hook (sem fala, ~6 s): ela derrama o sal no prato', 'nome': h['clip'], 'tipo': 'vid', 'duracao': 6,
                                'anexar': f'a {h["img_a"]}',
                                'quadros': (f'No Muse, na mesma conversa: anexe a imagem e cole o bloco. Confira: {h["conf_clip"]}. Se sair errado, gere de novo. '
                                            f'Salve como {h["clip"]}. Ele NÃO passa na FusionZ (ela cortaria o hook, que é sem fala).'),
                                'prompt': pc},
                               {'titulo': 'A imagem das falas (o prato já com o sal), editada da do hook', 'nome': nome_img, 'tipo': 'img',
                                'anexar': f'1º a {h["img_a"]}; 2º a {BFG.FOLHA}',
                                'quadros': f'1 imagem por vez. Confira: a mesma Nora, a mesma roupa e o mesmo lugar; {h["conf_b"]}. Salve como {nome_img}.', 'prompt': pb}]}
    P['imagens_titulo'] = 'A imagem das falas'
    P['refs'] = [f'{nome_img}: T01 a T{n + nf:02d}']
    P['imagens'] = [{'rotulo': f'IMAGEM 1 · {nome_img}', 'cena': 'gerada no Muse (seção da imagem)', 'anexar': f'a {nome_img}'}]
    T = v['textos']
    P['roteiro'] = {
        'id': f'{nn}-{v["pref"].upper()}-{DIA[1:]}',
        'titulo': f'{nn} · Insta e Face · {v["hora"]} · a cópia do {v["roteiro"]} da mineração de 03/12 · {v["lugar_pt"]}, de {v["roupa_pt"]}',
        'duracao_total': round(palavras / 2.6), 'descricao_instagram': T['insta'],
        # 04/12: a legenda do Face repete o pedido de comentário do vídeo (a palavra da DM automática)
        'descricao_face': (T['face'].split('\n')[0] + '\n' + v['face_pedido'].replace(' below', '') + '\n' + '\n'.join(T['face'].split('\n')[1:])
                           if v.get('face_pedido') and not v.get('aq') else T['face']),
    }
    P['videos'] = [{'rotulo': (f'T{i + 1:02d}' if i < n else f'T{i + 1:02d} (só Face)'), 'cena': (sufs[i] if i < n else face[i - n][2]), 'duracao': 10,
                    'primeiro_quadro': f'IMAGEM 1 ({nome_img})', 'acao': '', 'b_roll': '', 'fala': todas_falas[i], 'movimentacao': movs[i], 'arquivo': nomes[i]}
                   for i in range(n + nf)]
    nums = (' e '.join(f'o {t}' for t, _, _ in v['numeros']) + ' na tela') if v['numeros'] else 'sem número de anjo na tela'
    quando_topo = 'só no hook (os ~6 s antes da fala), como no m02' if v.get('topo_so_hook') else 'o vídeo todo'
    P['texto_tela'] = {'hook': (f'No Insta, o texto do topo igual ao do vídeo copiado: “{v["topo"]}”, {quando_topo}.' if v['topo'] else
                                'Sem texto no topo, como o vídeo copiado.') + ' No Face, sem texto no topo.',
                       'hook_comeca': '0 s' if v['topo'] else '—',
                       'hook_termina': ('o começo da fala' if v.get('topo_so_hook') else 'o fim') if v['topo'] else '—',
                       'hook_alt': f'A legenda eu ponho na edição, no meio da tela (12.3); {nums}, como no vídeo copiado.', 'extras': []}
    B24.mapa(P)
    m = P['mapa_tela']
    m['estilos'][0] = ({'nome': 'Texto no topo (eu ponho)', 'fonte': 'Inter, negrito, caixa alta', 'cor': 'branca com contorno preto', 'tamanho': '2 a 3 linhas',
                        'contorno': 'preto', 'obs': f'“{v["topo"]}”, só no Insta, {quando_topo} (como no {v["roteiro"]}).'} if v['topo'] else
                       {'nome': 'Texto no topo', 'fonte': '—', 'cor': '—', 'tamanho': '—', 'contorno': '—', 'obs': f'NENHUM, como no {v["roteiro"]}.'})
    m['regras'] = [('O texto do topo igual ao do vídeo copiado, só no Insta; ' if v['topo'] else 'Sem texto no topo, como o vídeo copiado; ')
                   + f'{nums}; a legenda no meio (12.3) e a seta grande no fim.', 'Eu ponho tudo (P45); você monta só o vídeo e a música.']
    m['numeros'] = [{'t': t, 'x': x, 'y': y, 'onde': 'como no vídeo copiado, o vídeo todo', 'cor_nome': 'branco', 'cor': '#FFFFFF', 'tamanho': 11}
                    for t, x, y in v['numeros']]
    P['comentario_fixado'] = {'insta': T['fix_insta'], 'face': T['fix_face'] + FB}
    ct = P['central']
    ct['config'] = B27.config(v, n + nf)
    for sc in ct['config']:
        for campo in sc['campos']:
            if campo['campo'].startswith('Prompt de consistência de voz'):
                assert 'a small natural pause before the key word' in campo['copiar']
                campo['copiar'] = campo['copiar'].replace('a small natural pause before the key word',
                                                          'a small natural pause before the key word (silent: no sighs, no audible breaths)')
                campo['copiar'] += BFG.SEM_SUSPIRO
            if campo['campo'].startswith('LIVRE'):
                campo['valor'] = f'colar o texto abaixo (a imagem: {nome_img}; a Nora {v["lugar_pt"]}, de {v["roupa_pt"]})'
                assert 'from the waist up' in campo['copiar']
                campo['copiar'] = campo['copiar'].replace('from the waist up', v['enquadre'])
    ct['colagens'] = [{'titulo': f'{nn}: a colagem do T01 ao T{n + nf:02d} (os {nf} últimos são só do Face)', 'fala': ' '.join(todas_falas),
                       'movimentacao': movs, 'takes': list(range(n + nf))}]
    ct['conferir'] = (f'Conferir em cada take: o rosto da folha nova (loira, sardas, a pele real com poros e linhas finas), os olhos castanhos, de {v["roupa_pt"]}, '
                      f'{v["lugar_pt"]}; {v["obj_pt"]}; ela fala uma vez só e diz as datas e os números por extenso.')
    ag = copy.deepcopy(ct['agente'])
    ag['imagem'] = nome_img
    velho = 'Name each clip with its prompt number (01, 02, 03 and so on).'
    assert velho in ag['aviso']
    ag['aviso'] = ag['aviso'].replace(velho, 'Name each clip with exactly this file name, so the downloaded file already has it: '
                                      + ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(n + nf)) + '.')
    ag['aviso'] += (' Each clip says only the words of its own Prompt, once: never words from the previous or the next Prompt, never a sentence twice; '
                    'if the words end before the clip ends, she stays silent.')
    ag['aviso'] += BFG.contagem_muse(todas_falas)
    ag['aviso'] += BFG.SEM_SUSPIRO
    lista = ' · '.join(f'T{i + 1:02d} começa em “{" ".join(f.split()[:5])}…” → {nomes[i]}' for i, f in enumerate(todas_falas))
    msg = ('“Now generate the remaining prompts from my previous message, exactly as written, in the same order, using the attached image as the first '
           'frame of every clip, and name each clip with exactly this file name: ' + ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(6, n + nf)) + '.”')
    ag['passos'] = [
        (f'Na Central: preencha como na seção da Central (o LIVRE, a voz, o prompt de consistência de voz e as {n + nf} linhas de movimentação do {nn}) e '
         f'cole a fala inteira, do T01 ao T{n + nf:02d}. Confira: {n + nf} takes (os {nf} últimos são só do Face: '
         + ', '.join(f'o T{n + j + 1:02d} começa em “{" ".join(face[j][0].split()[:4])}…”' for j in range(nf)) + ').'),
        (f'O vídeo inteiro (T01 a T{n + nf:02d}, {n + nf} clipes): no Muse, anexe a {nome_img} + o aviso do Muse + o “COPIAR TUDO JUNTO”. O Muse gera 5 ou 6 '
         f'por vez: depois dos primeiros, mande na mesma conversa, com a mesma imagem: {msg} Repita a mesma mensagem até sair o T{n + nf:02d}.'),
        f'Confira os nomes ao baixar (o site põe “media-generation-” na frente e um código no fim; pode deixar). Se algum vier com nome aleatório, ouça o começo e renomeie: {lista}.',
        (f'Confira cada take: o rosto da folha nova (loira, sardas, a pele real); os olhos castanhos (iguais em todos); {v["roupa_pt"]}; {v["obj_pt"]}; ela fala '
         'uma vez só, sem suspiro, e fecha a boca no fim. Se o Muse recusar: “Generate prompt X again, exactly as written.”'),
        ('Se a voz de algum take sair diferente das outras, gere aquele de novo na mesma conversa, pedindo “exactly the same voice as the other clips of this video”. '
         'Se aparecer o erro de limite do dia, me avise com quantos saíram.')]
    ag['intro'] = (f'No Muse, na mesma conversa da Nora (a voz). São {n + nf} clipes de fala, todos com a {nome_img}, pela Central, numa colagem só: os {n} do Insta '
                   f'e, no fim, os {nf} só do Face ({", ".join(s_ for _, _, s_ in face)}).')
    ct['agente'] = ag
    P['silencio'] = {
        'intro': (f'Arraste na “M2M FusionZ” os {n + nf} takes de fala de uma vez (T01 a T{n + nf:02d}), sem separar nada. Ela junta pela ordem do nome, então os '
                  f'{nf} só do Face ficam no fim. Sai 1 arquivo só. “Zoom nos cortes” = DESLIGADO.'
                  + (f' O clipe do hook ({v["hook"]["clip"]}) NÃO entra na FusionZ.' if v.get('hook') else '')),
        'nome': f'{nn}-cortado', 'juntar': 'LIGADO', 'transicao': 'Corte seco', 'ordem': f'T01 a T{n + nf:02d} (os {nf} últimos são os do Face)',
        'depois': [f'Suba os {n + nf} takes e espere a Prévia.', f'Confira a primeira palavra do T01 e a última do T{n + nf:02d}.',
                   'Se um corte comeu o fim de uma palavra, arraste a borda dele ou suba a margem de respiro.', f'Clique em Cortar e baixar e salve como {nn}-cortado.'],
    }

    def tk(i):
        return f'T{i + 1:02d}'
    fora = [i for i in range(1, n) if (i + 1) not in v['face']]
    como = (f'INSTA ({nn}-final{", com o texto do topo" if v["topo"] else ", sem texto no topo"}): T01 ao T{n:02d}, na ordem. FACE ({nn}-final-FACE, sem texto no topo, '
            f'com a caixa do comentário no fim): {tk(n + nf - 1)} (o gancho de novo) + ' + ', '.join(f'T{i:02d}' for i in v['face'])
            + (f' + {tk(n + 1)} (o pedido de comentário: “{v["face_pedido"]}”) + {tk(n)} (o 1º comentário). ' if nf == 3 else f' + {tk(n)} (o 1º comentário). ')
            + 'Ficam fora do Face: o T01 (o Face abre com o gancho gerado de novo) e ' + ', '.join(tk(i) for i in fora)
            + ' (o dinheiro, a ameaça, os pedidos, os prazos e o story; regra 4.1).')
    P['edicao_linha'] = [
        {'quando': 'O que vai em cada vídeo', 'texto': f'Você monta 1 arquivo só, com os {n + nf} takes de fala. A versão do Insta e a do Face eu separo aqui.', 'como': como},
        ({'quando': 'A. Antes de tudo', 'texto': f'Projeto novo no CapCut: o clipe do hook ({v["hook"]["clip"]}, inteiro, sem cortar) e, logo depois, o {nn}-cortado',
          'como': ('O hook vai só no Insta (no Face eu abro direto no gancho gerado de novo). O som do hook (o sino e o som que sobe antes da fala) eu ponho '
                   'na edição (regra 12.4). Os takes só do Face ficam no fim, como vieram da FusionZ.')} if v.get('hook') else
         {'quando': 'A. Antes de tudo', 'texto': f'Projeto novo no CapCut com o {nn}-cortado', 'como': 'Começa direto no T01, sem gancho visual (como o vídeo copiado). Os takes só do Face ficam no fim, como vieram da FusionZ.'}),
        {'quando': '1. Do começo ao fim', 'texto': f'A música: {v["musica"]}', 'como': 'Começa no 1º quadro, por baixo da voz o vídeo todo (o som da mineração: a música triste, sem batida e baixa em 7 dos 8 vídeos).'},
        {'quando': f'2. Exportar e me mandar {v["prazo"]}', 'texto': 'Exporte SEM nenhum texto e mande aqui no chat do Code',
         'como': f'1080×1920, nome {nn}-montado (acima de 30 MB, link do Drive). Eu devolvo em ~20 min os 2 prontos: {nn}-final (Insta) e {nn}-final-FACE.'},
    ]
    P['story'] = {'ja_postado': True, 'nota': nota_story(v)}
    P['pecas'] = {
        'titulo_decisao': 'Resumo',
        'lista': ([{'nome': nome_img, 'tipo': 'imagem das falas', 'status': 'gerar', 'onde': 'No Muse (seção da imagem).', 'descricao': v['lugar_pt']}]
                  + [{'nome': nomes[i], 'tipo': ('take' if i < n else 'take do Face'), 'status': 'gerar', 'descricao': f'“{todas_falas[i]}”'} for i in range(n + nf)]),
        'decisao': [
            (f'A CÓPIA DA MINERAÇÃO DE 03/12 (decisão sua: “copiar a copy, fazer igual exatamente… 100% igual”): o {v["roteiro"]}, da {v["conta"]}. A fala é a dele '
             'em inglês dos EUA, com o mínimo de palavras trocadas (a conta vende Appyon: o aviso de 22/09), sem cartas e sem “link”; o cenário, a roupa, o objeto '
             f'e a tela iguais aos do vídeo. A análise: `{MINERACAO}`; os 3 prompts: `{COPY_IA}/`.'),
            (f'A marca no CSV (13.3b): formato “{v["formato"]}”; gancho “{v["gancho_tipo"]}”; corpo “{v["corpo"]}”; cenário “{v["cenario"]}”; persona “{v["persona"]}”.'),
            f'{n} takes no Insta ({palavras} palavras, ~{palavras // 150}:{round(palavras % 150 / 2.5):02d}) + {nf} só do Face = {n + nf} clipes no Muse, todos com a mesma imagem e pela Central.',
            (f'Insta: {v["hora"]}, como reel normal no feed. Face: no mesmo horário, sem texto no topo; abre com o gancho gerado de novo (regra 4.2), pede o comentário '
             f'sem troca (“{v.get("face_pedido", "")}”; a palavra da DM automática do Face: {v.get("kw", "")}) e termina no 1º comentário, sem dinheiro, selos, ameaça e '
             'prazos (regra 4.1, 04/12). A legenda no meio da tela; a seta grande no fim. **Marque o rótulo de IA no post, no Insta e no Face** (o Gustavo, 03/12).'),
        ],
    }
    P['ordem'] = ['pecas', 'prehook', 'central', 'cenas', 'agente', 'silencio', 'textotela', 'story', 'descricao', 'comentario', 'respostasface']
    return P, n, palavras


if __name__ == '__main__':
    checar_textos()
    quais = sys.argv[1:] or list(V)
    for nn in quais:
        P, n, pal = montar(nn)
        v = V[nn]
        print(nn, n, 'takes,', pal, 'palavras')
        B27.salvar(P, nn, f'Painel {nn} · a cópia do {v["roteiro"]} da mineração de 03/12 · {v["pref"]} · {v["hora"].split(" (")[0]}')
