# Painéis do dia 29/11/2026 (domingo): nora86 (17h), nora87 (20h30) e nora88 (0h00 de 30/11, o TESTE), Insta e Face.
# O plano aprovado pelo aluno em 29/11 ~11h45 ("aprovado"), depois da mineração de 29/11 (`referencias-virais/2026-11-29-mineracao/LEIA.md`):
# - nora86 (17h): a base (o corpo do pacote do nora81, que fez 1.401 e 611), aberta pela canela no copo d'água (a abertura do m14 do
#   @soymercedes.rodriguez, 116 mil, e do nosso nora75, 695), no hall de entrada com a parede de tijolo, de dia, camisa chambray lisa sobre regata preta;
# - nora87 (20h30): a base, aberta pela loteria no carro (o m15 da @claire_mayaus, 459 mil): ~3 s de ação sem fala na porta da picape
#   (o H01, com o riser, regra 12.4) e a fala no banco do motorista, blusa de tricô cinza-clara transpassada;
# - nora88 (0h00): o TESTE (o ângulo A7 do mapa): a cópia do m18 do @soyalma_navarro (1,5 mi) = o m06 do @itsadrian.reed de 26/11:
#   as letras + o corpo da sorte + a virada da frequência + o "frequency activator… limited time" e o "portal is about to close"
#   (liberados pelo aluno: "tudo que o pessoal ta usando, a gente vai usar"); à mesa, blusa de cetim champanhe, a carta (o Mundo, sem texto),
#   a estátua de São Miguel e a vela.
# A decisão 8 (a abertura que repete no Insta) foi para a recomendação (a): cada post abre diferente; as letras só no nora88.
# Usa os helpers do build_dia_2711.py. Uso (raiz do repositório): python3 -I arquivo/paineis/scripts/dia-2911/build_dia_2911.py
import json, copy, re, pathlib, importlib.util

R = pathlib.Path(__file__).resolve().parents[4]
s = importlib.util.spec_from_file_location('b2711', R / 'arquivo/paineis/scripts/dia-2711/build_dia_2711.py')
B27 = importlib.util.module_from_spec(s); s.loader.exec_module(B27)
B23, B24 = B27.B23, B27.B24
FB, FIM, FP = B27.FB, B27.FIM, B27.FLAG_PAREDE
# 29/11 ~12h20 (o aluno: "JA VOU USAR ELA NO NORA86 EM DIANTE"): a avatar nova, a folha `MATERIAIS-NORA-V4/nora-v4-blueprint.png` (do FaceBlend, 4 retratos;
# o texto dos olhos da paleta corrigido para "Hazel brown"). Troca o rosto em tudo: a trava das imagens, a do vídeo e as conferências.
FOLHA = 'nora-v4-blueprint'
B27.ROSTO = ('her face with natural fair skin and light freckles across her nose and cheeks, her warm hazel-brown eyes (exactly the same eye color in every clip, '
             'never blue, gray or green), her long golden blonde wavy hair with natural highlights and slightly darker roots, worn loose, small gold hoop earrings '
             'and a thin gold pendant necklace')
DESC_V4 = ('her face, her warm hazel-brown eyes (never blue, gray or green), her fair complexion with natural light freckles, her long golden blonde wavy hair with '
           'natural highlights worn loose, her small gold hoop earrings and her thin gold pendant necklace')
TRAVA_V4 = ('There is no pet in this project: no animal appears in any scene. MAP OF THE ATTACHED REFERENCE (one character consistency sheet that shows the SAME '
            'woman): a large front portrait; front, 3/4 left, 3/4 right, left profile, right profile, back and looking-left and looking-right views; full-body views '
            '(3/4, side, back and front); close-ups of the eye, the lips, the hair and the accessories; a colour palette. The face in the final image must be the same '
            'person as in the large front portrait and the other face views: same face shape, warm hazel-brown eyes, eyebrows, nose, lips, freckles and golden blonde '
            'wavy hair. Copy the face from the sheet; do not invent a new face. IDENTITY ANCHOR: Use the supplied character consistency reference sheet as the strict '
            'identity reference. Preserve the exact same adult woman shown in it: apparent age early 30s, fair skin with a warm neutral undertone and natural light '
            'freckles across her nose and cheeks, a soft oval face, warm hazel-brown eyes (never blue, gray or green), soft natural light-brown eyebrows, a straight '
            'nose, natural rosy lips and a warm natural smile. Preserve her long golden blonde wavy hair with natural highlights and slightly darker roots, worn loose '
            'past her shoulders. She wears small gold hoop earrings and a thin gold pendant necklace; keep her slim-to-average build and average height; small script '
            'tattoos on her forearms appear only when her forearms are visible. Do not redesign, beautify, de-age, age, recolor, lighten or darken her face, hair, eyes '
            'or skin. The woman must remain recognizably the exact same living person in every image and every video frame. Avoid CGI, 3D render, illustration, '
            'plastic or airbrushed skin, beauty-filter appearance, removing her freckles, a different skin tone, a different eye colour, blue or gray eyes, platinum or '
            'dark hair, straight hair, short or shoulder-length hair, heavy makeup, enlarged lips, de-aged or aged face, sexualized pose, theatrical fortune-teller '
            'costume, heavy jewelry, luxury-editorial polish and cinematic commercial lighting.')
CTA_FACE, G_CTA_FACE = B27.CTA_FACE, B27.GESTO_CTA_FACE
DIA = 'd2911'
B27.EXTRA = B27.EXTRA | {('until', 'the')}   # "until the clip ends" é do texto fixo da movimentação; o nora88 diz "watch until the end"
PROIBIDAS = ('chest', 'skin', 'body', 'breast', 'underwear', 'wine', 'powder', 'shining', 'glowing', 'sparkling')


def pmuse(cena):
    p = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached image is the character sheet of the woman: keep exactly ' + DESC_V4 + ', the same woman as in every panel of the sheet; do not copy the sheet layout, the labels or the white '
         'background. ' + cena + ' ' + FIM)
    _ok(p); return p


def pedit(img_a, mudanca):
    p = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached images are: first, the approved photo of this woman in this scene (' + img_a +
         '); second, her character sheet. Keep exactly ' + DESC_V4 + '. Same woman, same clothes, same place and same light. Change only this: ' + mudanca + ' ' + FIM)
    _ok(p); return p


def _ok(p):
    t = p.lower().replace('no paint', '')
    for w in PROIBIDAS + ('paint',):
        assert w not in t, w


# ---------------- a fala ----------------
CANELA = B23.FALA[0]   # "Put cinnamon in a glass of water before you leave the house. I know it sounds ridiculous, but you'll thank me forever." (o nora75)
G_CANELA = B23.GESTO[0]
LOTERIA = "You are going to win the lottery. There's going to be some kind of celebration, or you'll be getting something big."   # o m15, 21 palavras
G_LOTERIA = 'her eyes widen with an excited, knowing smile and she gives one quick nod'
ESCUTA = "Listen up. If this video showed up for you on November twenty-ninth or thirtieth, keep your mouth shut after you watch it."
G_ESCUTA = 'she leans in slightly toward the lens with a serious look and her voice gets quieter'
DATA = 'Tuesday, December first'   # 2 dias à frente na costa leste (17h a 0h de Brasília em 29/11 = domingo à tarde e à noite em Nova York)


def pacote(abertura, g_abertura, s_abertura, sem_datas=False):
    """O pacote do nora81 (o controle de 28/11), com outra abertura no lugar das letras."""
    corpo = list(B27.CORPO); g = list(B23.GESTO[1:]); sf = list(B27.SUF[1:])
    if sem_datas:   # o nora87: a data já foi dita na abertura ("If this video showed up for you on November twenty-ninth or thirtieth")
        del corpo[1], g[1], sf[1]
    fala, gestos, sufs = abertura + corpo, g_abertura + g, s_abertura + sf
    k = next(i for i, f in enumerate(fala) if f.startswith('If you did everything right'))
    fala[k] = 'But it gets better: if you did' + fala[k][len('If you did'):].replace("you'll receive", "you'll get")
    k = sufs.index('mulher-deitada') + 1
    fala.insert(k, B27.REINICIO1); gestos.insert(k, B27.G_REINICIO1); sufs.insert(k, 'reinicio')
    if not sem_datas:
        k = next(i for i, f in enumerate(fala) if 'Saturday, November twenty-eighth' in f)
        fala[k] = fala[k].replace('Saturday, November twenty-eighth', DATA)
    k = next(i for i, f in enumerate(fala) if f.startswith("That's why I left a quick reading in my stories"))
    fala[k] = fala[k].replace('a quick reading in my stories', 'a quick, free reading in my stories')
    assert 'receive' not in ' '.join(fala).lower()
    return fala, gestos, sufs


# o nora88: o m06 de 26/11 (= o m18 de 29/11), frase por frase, com a data nova; "receive" vira "get" (a carta na mão, regra 3.6)
FRASES_88 = [
    "If your name starts with the letter A, J, M, K, C, E, S, L, R, T or H, be very careful.",
    "I don't know your name, but if this video found you before December first, it's not a coincidence.",
    "This video found you as a final warning for your life.",
    "Keep your mouth shut after watching this video.",
    "Don't tell anyone what is about to happen in your life before December first.",
    "Get ready.",
    "Everything you've been asking for is coming, and it's coming fast.",
    "You're about to experience the luckiest days of your entire life.",
    "You're going to become so wealthy, so quickly, that people will start thinking you're involved in something illegal.",
    "You will make a huge mistake if you skip this video.",
    "Your life will become stagnant.",
    "But watch until the end and share this video with yourself, and you'll seal these blessings in the spiritual realm.",
    "The worst is finally behind you.",
    "The universe has seen your faith.",
    "It has seen every time you almost gave up, but kept pushing forward.",
    "I'm seeing unexpected money landing in your bank account and someone very special coming into your life shortly afterward.",
    "Now, pay very close attention.",
    "This video isn't meant for just anyone.",
    "The universe has chosen you.",
    "But if you scroll to the next video right now, this rare alignment will be interrupted.",
    "The eleven eleven portal has just opened in your life.",
    "In thirty-three minutes, you will get news that will completely transform your financial and love life.",
    "To show that you're ready, activate the three magnetic seals now to seal all of this in the spiritual realm.",
    "Like this video, that's your first seal.",
    "Save this video, that's your second seal.",
    "Share this video with yourself or someone you trust, that's your third seal.",
    "Now comment two two two so I can see that you've done everything correctly.",
    "If you did everything right, you will get good news in thirty-three minutes.",
    "Now, pay very close attention.",
    "With all three seals activated, you've shown the universe that you're ready.",
    "But there's one detail.",
    "Money is coming your way, yet your frequency is still vibrating at scarcity.",
    "That's why whenever money gets close, it pulls away.",
    "It comes in and disappears.",
    "It almost arrives, then slips away.",
    "You don't need to work harder.",
    "You need to adjust your frequency.",
    "And you don't need to study or try to do this all by yourself either.",
    "All you need is a frequency activator.",
    "Tap my profile picture and check out my stories.",
    "I've made the exact frequency aligner available to you for a limited time.",
    "Your portal is about to close.",
]


def empacotar(frases, maximo=22):
    takes, atual = [], []
    for f in frases:
        if atual and len(' '.join(atual + [f]).split()) > maximo:
            takes.append(' '.join(atual)); atual = []
        atual.append(f)
    takes.append(' '.join(atual))
    return takes


FALA_88 = empacotar(FRASES_88)
GESTOS_88_BASE = [
    'she speaks calmly with a serious look and small natural head movements',
    'she leans in slightly toward the lens with a serious, knowing look',
    'she holds a grave, serious look and gives one slow nod',
    'she holds a calm, discreet look and gives one small nod',
    'her eyebrows lift with a bright, excited look and a small smile grows',
    'her eyes widen a little and a confident smile appears',
    'she shakes her head slowly once with a serious, warning look',
    'she holds a calm, earnest look and gives two small nods',
    'she holds a warm, relieved smile',
    'she holds a gentle, caring look',
    'her face softens into a hopeful smile',
    'she leans in a little closer to the lens with a curious, serious look',
    'she holds a firm, serious look',
    'she raises her eyebrows slightly with a look of wonder',
    'she holds an excited, knowing smile',
    'she gives one firm nod with an encouraging look',
    'she smiles and gives a small nod',
    'she holds a warm, encouraging look',
    'she gives two small nods with a warm smile',
    'she holds a hopeful, bright look',
    'she leans in with a calm, serious look',
    'she holds a gentle, understanding look with a small frown of concern',
    'she shakes her head gently with a soft, caring look',
    'she holds a confident, reassuring smile',
    'she glances down toward the lower left corner of the frame with a warm smile, then back at the lens',
    'she holds a serious, urgent look and gives one slow nod',
]
assert len(FALA_88) == len(GESTOS_88_BASE), (len(FALA_88), FALA_88)
SUF_88 = ['letras', 'data', 'aviso-segredo', 'nao-conte', 'dias-de-sorte', 'rica', 'erro', 'selar', 'fe', 'quase-desistiu', 'dinheiro-amor', 'escolhida',
          'nao-role', 'portal', 'trinta-e-tres', 'tres-selos', 'selos-1-2', 'selo-3', 'comente-222', 'boa-noticia', 'pronta', 'frequencia', 'escapa',
          'ajuste', 'ativador', 'cta-portal']
assert len(SUF_88) == len(FALA_88)
# os 3 só do Face do nora88: as letras de novo (a abertura do Face, 4.2), a virada sem o dinheiro (4.1: "money" vira "every good thing") e o CTA do comentário
FACE88_VIRADA = "Every good thing is coming your way, yet your frequency is still vibrating at scarcity."
G_FACE88_VIRADA = 'she holds a gentle, understanding look with a small frown of concern'
FACE88_CTA = "All you need is a frequency activator, so I left you a quick reading. Check the first comment below to get it."
G_FACE88_CTA = 'she glances down toward the lower left corner of the frame with a warm smile, then back at the lens'

# ---------------- as cenas ----------------
# 29/11 ~12h35 (o aluno, sobre a imagem A do nora86: "nao ia mudar o cenario? a parede, a luz, o quadro, é tudo o mesmo dos videos anteriores…
# eles mudam o cenario todo"; "faltou a marca no pote de canela"): cada vídeo num lugar que a Nora nunca usou, com outra parede, outra luz e
# outro jeito de mostrar a bandeira; a parede bege ou creme e a bandeira no quadro saem. O pote da canela é o da McCormick, pela foto do produto.
FP86 = ('on the red brick wall behind her, on the left, a real full-size American cloth flag hanging vertically from two small hooks, in natural folds, '
        'never touching her head')
FP88 = ('in the corner behind her, on the right, a real full-size American cloth flag on a wooden indoor flagpole with a gold top, standing in a floor stand '
        'and hanging down in natural folds, never touching her head')
MCC = 'mccormick-ground-cinnamon-frente.jpg'
SEG86_A = ('one hand holds a clear stemmed glass of water at collarbone height, a hand\'s width in front of her face, and her other hand holds the red-capped '
           'cinnamon jar tilted above the glass, its real red-and-white McCormick label facing the camera')
SEG86_B = ('one hand holds the clear stemmed glass of cloudy light-brown cinnamon water at collarbone height the whole time, a hand\'s width in front of her face; '
           'her other hand rests on her lap, except for small gestures')
SEG87 = 'one hand rests on the steering wheel and her other hand rests on her lap, with small natural gestures'
SEG88 = ('one hand holds the tarot card upright beside her shoulder, showing its front picture (a dancing figure wrapped in a flowing purple sash inside a green '
         'laurel wreath, with no text), a hand\'s width in front of her face and never touching or covering it; her other hand rests on the table')

IMG = {
    'nora86': {'A': f'{DIA}-entrada-IMG-A', 'B': f'{DIA}-entrada-IMG-B'},
    'nora87': {'A': f'{DIA}-carro-IMG-A', 'B': f'{DIA}-carro-IMG-B'},
    'nora88': {'A': f'{DIA}-escritorio-IMG'},
}

V = {
    'nora86': dict(
        hora='17h00 de 29/11 (domingo)', prazo='até ~16h30', pref='entrada',
        roupa_pt='camisa chambray lisa (azul-acinzentada) aberta sobre uma regata preta', obj_pt='o copo de pé com água e o pote de canela',
        lugar_pt='no hall de entrada, de dia, sentada no banco de madeira ao lado da porta, com a parede de tijolo aparente, os ganchos de casaco e a bandeira pendurada na vertical no tijolo',
        roupa='her plain blue-gray chambray button-up shirt worn open over a plain black tank top, with no logo',
        cena=('Casual real video in the afternoon in natural daylight in the front entryway of a real lived-in American house, she sits on a simple wooden '
              'entry bench next to the front door; behind her an exposed red brick wall with black metal coat hooks holding a tan coat and a canvas tote bag; '
              + FP86 + '; soft daylight comes in through the glass panel of the front door at her side; filmed from a static camera about one meter in front '
              'of her at collarbone height, looking exactly like a real phone video. '),
        cam='the camera stays static about one meter in front of her at collarbone height with an unchanged framing',
        segura=('in the first take one hand holds a clear stemmed glass of water and her other hand tilts the red-capped cinnamon jar above it; in every other take '
                'one hand holds the clear stemmed glass of cloudy light-brown cinnamon water at collarbone height and her other hand rests on her lap; always '
                'exactly as in the reference image of each take'),
        objeto='the clear stemmed glass (and, only in the first take, the red-capped McCormick cinnamon jar), the wooden entry bench, the red brick wall with the coat hooks and the hanging flag',
        som='quiet house entryway sound in the afternoon', lugar_en='on the wooden bench in her front entryway', luz='soft natural daylight through the glass panel of the front door',
        free=True, fix_muse=True,
        copia=('a abertura do m14 do @soymercedes.rodriguez (116 mil) e do nosso nora75 (695): a canela despejada no copo d’água, falando desde o 1º quadro; '
               'depois, o copo de água de canela na mão o vídeo todo'),
    ),
    'nora87': dict(
        hora='20h30 de 29/11 (domingo)', prazo='até ~20h00', pref='carro',
        roupa_pt='blusa de tricô cinza-clara transpassada, calça preta e tênis branco, com o broche da bandeira', obj_pt='o pote de vidro de canela (só no gancho)',
        lugar_pt='na picape cinza-escura de cabine dupla (a do m15), de dia, na entrada da garagem de uma casa do subúrbio: no gancho, agachada na porta aberta; nas falas, no banco do motorista, com o interior preto',
        roupa='her plain light-gray knit wrap top with no logo, with a small enamel American flag pin on it',
        cena=('Casual real video in the afternoon in daylight, she sits in the driver\'s seat of a dark gray pickup truck with the seat belt on, filmed from a static camera on '
              'the passenger side at her collarbone height, looking exactly like a real phone video. '),
        cam='the camera stays static on the passenger side at her collarbone height with an unchanged framing',
        segura=SEG87,
        objeto='the driver\'s seat with the seat belt on, the steering wheel and the small American flag pin on her top',
        som='quiet car interior sound', lugar_en='in the driver\'s seat of her car', luz='soft daylight through the car windows',
        free=True, fix_muse=True,
        copia=('a abertura do m15 da @claire_mayaus (459 mil): agachada na porta aberta do carro com o pote de canela, o texto “When the money arrives, don’t '
               'tell anyone what you’ve done 😬”, e depois a fala no banco do motorista'),
    ),
    'nora88': dict(
        hora='0h00 de 30/11 (domingo à noite nos EUA)', prazo='até ~23h30 de 29/11', pref='escritorio',
        roupa_pt='blusa de cetim champanhe de botão', obj_pt='a carta (a figura do Mundo, sem texto) na mão, a estátua de São Miguel e a vela',
        lugar_pt='à mesinha redonda de madeira escura, à noite, no escritório de casa com a parede azul-marinho, a estante branca cheia de livros, o abajur de pé de latão aceso e a bandeira no mastro de madeira no canto',
        roupa='her plain champagne-colored satin button-up blouse with no logo',
        cena=('Casual real video at night in a cozy home study with a dark navy-blue wall and a white built-in bookshelf full of books behind her, a '
              'brass floor lamp turned on, she sits at a small round dark-wood table; on the table at her left side a colorful statue of Saint Michael the '
              'Archangel, fully visible, and a lit candle in a clear glass jar; ' + FP88 + ', filmed '
              'from a static camera about one meter in front of her at collarbone height, looking exactly like a real phone video, warm table lamp light. '),
        cam='the camera stays static about one meter in front of her at collarbone height with an unchanged framing',
        segura=SEG88,
        objeto=('the tarot card with its front picture in her hand, the table with the colorful statue of Saint Michael the Archangel and the lit candle in a '
                'clear glass jar, the white bookshelf and the flag on the wooden flagpole'),
        som='quiet home study sound at night', lugar_en='at the small round table in her study', luz='warm brass floor lamp light at night',
        fix_muse=True,
        copia=('o m18 do @soyalma_navarro (1,5 mi) = o m06 do @itsadrian.reed de 26/11, item por item: a carta, a estátua de São Miguel, a vela, a blusa de cetim '
               'champanhe, a fala desde o 1º quadro (as letras + o corpo da sorte + a virada da frequência + o ativador)'),
    ),
}

PROMPT_IMG = {
    'nora86': {
        'A': pmuse('RAW photo taken in the afternoon in natural daylight from about one meter in front of her at collarbone height (no phone, phone stand or '
                   'tripod visible): she sits on a simple wooden entry bench in the front entryway of a real lived-in American house, next to the front door; behind '
                   'her an exposed red brick wall with black metal coat hooks holding a tan coat and a canvas tote bag; ' + FP86 + '; soft daylight comes in through '
                   'the glass panel of the front door at her side, and there is no ceiling lamp in the frame; she wears a plain blue-gray chambray button-up shirt worn open over a plain black tank top, with no logo; framed from '
                   'the waist up, her face in the upper middle of the image, looking straight into the camera with a calm, knowing look and her lips closed; in one '
                   'hand she holds a clear stemmed glass of water at collarbone height, a hand\'s width in front of her face; in her other hand she holds a small jar '
                   'of ground cinnamon: the exact McCormick Ground Cinnamon jar from the attached product photo (the red cap flipped open, the clear jar with the cinnamon '
                   'visible inside and the real McCormick label facing the camera and clearly legible, exactly as in that photo), tilted right above the glass;'),
        'B': pedit(IMG['nora86']['A'], 'the cinnamon jar is gone; with one hand she holds the same clear stemmed glass at collarbone height, a hand\'s width away '
                   'from her face, now filled with cloudy light-brown cinnamon water; her other hand rests on her lap; she looks straight into the camera '
                   'with a calm, knowing look and her lips closed.'),
    },
    'nora87': {
        'A': pmuse('RAW photo taken in the afternoon in daylight (no phone, phone stand or tripod visible): she crouches at the open driver\'s door of a dark gray pickup truck '
                   'parked in the driveway of a real American suburban house, the car floor mat visible next to her; she holds a clear glass jar with a metal clip '
                   'lid, filled with ground cinnamon, in both hands at the height of her knees; she wears a plain light-gray knit wrap top with no logo, plain black '
                   'pants and white sneakers, and a small enamel American flag pin on her top; in the background, on the front porch of the house, a real American '
                   'flag on a short pole; her whole crouching figure, the open car door and the floor mat are in the frame; she looks down at the jar with a calm, '
                   'focused look;'),
        'B': pedit(IMG['nora87']['A'], 'she now sits in the driver\'s seat of the same dark gray pickup truck, with its black cloth interior, with the seat belt on, filmed from the passenger side at her '
                   'collarbone height, framed from the waist up, her face in the upper middle of the image, looking straight into the camera with a calm, serious '
                   'look and her lips closed; one hand rests on the steering wheel and her other hand on her lap; the glass jar is gone; the small enamel American '
                   'flag pin stays on her top; soft daylight through the car windows.'),
    },
    'nora88': {
        'A': pmuse('RAW photo taken at night from about one meter in front of her at collarbone height (no phone, phone stand or tripod visible): she sits at a '
                   'small round dark-wood table in a cozy home study with a dark navy-blue wall and a white built-in bookshelf full of books behind her, a brass '
                   'floor lamp turned on; ' + FP88 + '; she wears a '
                   'plain champagne-colored satin button-up blouse with no logo; framed from the waist up, her face in the upper middle of the image, looking '
                   'straight into the camera with a calm, serious look and her lips closed; with one hand she holds one tarot card upright beside her shoulder, a '
                   'hand\'s width away from her face, showing its front: a classic illustrated picture of a dancing figure wrapped in a flowing purple sash inside a '
                   'green laurel wreath, with no text, no letters and no numbers anywhere on the card; on the table at her left side, a colorful statue of Saint '
                   'Michael the Archangel about 30 centimeters tall, fully visible in the frame (never cut off and never hidden behind her), and a lit candle in a '
                   'clear glass jar with a small real flame; her other hand rests on the table;'),
    },
}

H01_NOME = f'{DIA}-carro-H01-gancho-sem-fala'
H01_PROMPT = ('Generate exactly ONE video clip, only one version, about 6 seconds long, using the attached image as the first frame. She does not speak in this '
              'clip. ACTION: crouching at the open driver\'s door of the dark gray pickup truck, she opens the glass jar, takes a small pinch of ground cinnamon with two fingers and '
              'sprinkles it on the car floor mat, then looks up at the camera with a small knowing smile. AUDIO: only the quiet outdoor sound of a suburban street and '
              'the soft click of the jar lid; no music, no voice. CAMERA: static, no zoom, no cuts. Each hand has exactly five fingers; no text anywhere; no glow and no '
              f'sparkles. Name this clip exactly {H01_NOME}.')

TEXTOS = {
    'nora86': dict(
        insta=("Put cinnamon in a glass of water before you leave the house 🌿 Your private reading is waiting in my story 🔮\n"
               "Comment 🌿 if you'll try this tonight\n#manifestation #cinnamon #abundance #2027 #lawofattraction"),
        face=('Put cinnamon in a glass of water before you leave the house ✨ Your reading is waiting in the first comment 🔮\n#manifestation #2027 #cinnamon'),
        fix_insta='Cinnamon in the water first 🌿 then tap my profile picture above, your reading is in my story',
        fix_face='Your reading is waiting for you right here 🌿 👉 '),
    'nora87': dict(
        insta=("When the money arrives, don't tell anyone what you've done 😬 Your private reading is waiting in my story 🔮\n"
               "Comment 777 if you're ready for your win 🍀\n#manifestation #luck #abundance #2027 #lawofattraction"),
        face=('When the good news arrives, keep it to yourself 🤫 Your reading is waiting in the first comment 🔮\n#manifestation #2027 #luck'),
        fix_insta='Something big is about to be celebrated in your home 🍀 tap my profile picture above and check my story',
        fix_face='Before the new week starts, open this 🍀 👉 '),
    'nora88': dict(
        insta=("If your letter is on this list, read this before December 1st 🍀 Your private reading is waiting in my story 🔮\n"
               'Comment 222 when your 3 seals are done ✨\n#manifestation #luckydays #1111 #2027 #lawofattraction'),
        face=('If your letter is on this list, this found you for a reason 🍀 Your reading is waiting in the first comment 🔮\n#manifestation #2027 #frequency'),
        fix_insta='Your portal is open 🍀 tap my profile picture above, the frequency reading is in my story',
        fix_face='Your frequency reading is right here ✨ 👉 '),
}

STORY = ('O story novo, com a foto da avatar nova, foi postado na tarde de 29/11: vence na tarde de 30/11. Reposte antes de vencer, no Insta e no Face, '
         'com o adesivo de link de sempre (STORYIG no Insta, FACE no Face). Antes de abrir o Insta, confira o IP e os EUA no mylocation.org.')


def montar(nn):
    v = V[nn]
    if nn == 'nora86':
        fala, gestos, sufs = pacote([CANELA], [G_CANELA], ['canela-copo'])
        face = [(CANELA, G_CANELA, 'FACE-canela'), (CTA_FACE, G_CTA_FACE, 'FACE-cta-comentario')]
        img_insta = ['A'] + ['B'] * (len(fala) - 1); img_face = ['A', 'B']
        seg = {'A': SEG86_A, 'B': SEG86_B}
    elif nn == 'nora87':
        fala, gestos, sufs = pacote([LOTERIA, ESCUTA], [G_LOTERIA, G_ESCUTA], ['loteria', 'data-segredo'], sem_datas=True)
        face = [(ESCUTA, G_ESCUTA, 'FACE-data-segredo'), (CTA_FACE, G_CTA_FACE, 'FACE-cta-comentario')]
        img_insta = ['B'] * len(fala); img_face = ['B', 'B']
        seg = {'B': SEG87}
    else:
        fala, gestos, sufs = list(FALA_88), list(GESTOS_88_BASE), list(SUF_88)
        face = [(FRASES_88[0], GESTOS_88_BASE[0], 'FACE-letras'), (FACE88_VIRADA, G_FACE88_VIRADA, 'FACE-virada-sem-dinheiro'),
                (FACE88_CTA, G_FACE88_CTA, 'FACE-cta-comentario')]
        img_insta = ['A'] * len(fala); img_face = ['A'] * 3
        seg = {'A': SEG88}
    n, nf = len(fala), len(face)
    todas_falas = fala + [f for f, _, _ in face]
    todos_gestos = gestos + [g for _, g, _ in face]
    todas_imgs = img_insta + img_face
    vmov = {k: dict(v, segura=sg) for k, sg in seg.items()}
    B27.conferir(dict(v, segura='her hands stay as in the reference image'), todas_falas, todos_gestos)
    for i in range(len(todas_falas)):   # cada take com a movimentação da sua imagem
        fw = re.findall(r"[a-z']+", todas_falas[i].lower()); mw = re.findall(r"[a-z']+", B27.mov(vmov[todas_imgs[i]], todos_gestos[i]).lower())
        sobra = (set(zip(fw, fw[1:])) & set(zip(mw, mw[1:]))) - B27.COMUNS - B27.EXTRA
        assert not sobra, (nn, i + 1, sobra)
    nomes = [f'{DIA}-{v["pref"]}-T{i + 1:02d}-{sufs[i]}' for i in range(n)] + [f'{DIA}-{v["pref"]}-T{n + j + 1:02d}-{face[j][2]}' for j in range(nf)]
    movs = [B27.mov(vmov[todas_imgs[i]], todos_gestos[i]) for i in range(n + nf)]
    palavras = sum(len(f.split()) for f in fala)
    imgs = IMG[nn]; letras_img = list(imgs)
    rot_img = {k: f'IMAGEM {letras_img.index(k) + 1} ({imgs[k]})' for k in imgs}
    v_img = dict(v, img=' e a '.join(imgs.values()))
    B23.ROUPA = v['roupa']
    P = B23.base(nn)
    P['trava_referencia'] = TRAVA_V4
    P['figurino'] = v['roupa']
    # ---- as imagens ----
    et = []
    conf = (f'Confira primeiro o rosto (a mesma mulher da folha nova, a nora-v4-blueprint: loira, com sardas, os olhos castanho-esverdeados, o cabelo solto), depois: {v["roupa_pt"]}; '
            '5 dedos em cada mão; nada escrito em lugar nenhum.')
    if nn == 'nora86':
        et.append({'titulo': 'Imagem A (o T01 e o T15 do Face): despejando a canela no copo; no Muse, com o blueprint + a foto do pote da McCormick', 'nome': imgs['A'], 'tipo': 'img',
                   'anexar': f'a {FOLHA} (a folha da avatar nova, em 1K) + a {MCC} (a foto do pote da McCormick, que eu mandei)',
                   'quadros': f'1 imagem por vez. {conf} O hall de entrada com a parede de TIJOLO, de dia (nada de parede bege, luz de teto ou quadro). O copo de pé com água numa mão e o pote da McCormick (tampa vermelha) inclinado sobre ele na outra, com o rótulo de FRENTE, legível, igual à foto. Se o rótulo vier errado ou de costas, gere de novo. Salve como {imgs["A"]}.',
                   'prompt': PROMPT_IMG['nora86']['A']})
        et.append({'titulo': 'Imagem B (o T02 ao T14 e o T16 do Face): o copo de água de canela na mão; no Muse, a A + o blueprint', 'nome': imgs['B'], 'tipo': 'img',
                   'anexar': f'a {imgs["A"]} (a imagem A) + a {FOLHA} (em 1K)',
                   'quadros': f'Confira contra a A: o mesmo rosto, os olhos castanho-esverdeados, a mesma roupa e o mesmo hall de tijolo; o pote sumiu; o copo agora com água de canela (marrom-clara); a outra mão no colo. Salve como {imgs["B"]}.',
                   'prompt': PROMPT_IMG['nora86']['B']})
    elif nn == 'nora87':
        et.append({'titulo': 'Imagem A (só o gancho H01): agachada na porta aberta do carro, com o pote de canela; no Muse, só com o blueprint', 'nome': imgs['A'], 'tipo': 'img',
                   'anexar': f'só a {FOLHA} (a folha da avatar nova, em 1K)',
                   'quadros': f'1 imagem por vez. {conf} Ela inteira agachada na entrada da garagem, a porta da picape cinza-escura aberta, o tapete, o pote de vidro de canela nas mãos, o broche da bandeira e a bandeira na varanda ao fundo. Salve como {imgs["A"]}.',
                   'prompt': PROMPT_IMG['nora87']['A']})
        et.append({'titulo': 'Imagem B (todas as falas, T01 ao T16): no banco do motorista; no Muse, a A + o blueprint', 'nome': imgs['B'], 'tipo': 'img',
                   'anexar': f'a {imgs["A"]} (a imagem A) + a {FOLHA} (em 1K)',
                   'quadros': f'Confira contra a A: o mesmo rosto, os olhos castanho-esverdeados, a mesma blusa cinza com o broche; agora sentada ao volante, de cinto, da cintura para cima; sem o pote. Salve como {imgs["B"]}.',
                   'prompt': PROMPT_IMG['nora87']['B']})
        et.append({'titulo': 'O gancho H01 (sem fala, ~6 s, só no Insta): no Muse, com a imagem A, FORA da Central', 'nome': H01_NOME, 'tipo': 'vid', 'duracao': 6,
                   'anexar': f'a {imgs["A"]}',
                   'quadros': ('Sem fala, então ele não passa pela Central (ela divide pela fala) nem pela FusionZ (ela cortaria tudo, porque não tem voz). Mande na conversa '
                               'da Nora, com a imagem A, depois dos takes. Confira: ela abre o pote, pega uma pitada de canela e joga no tapete do carro; 5 dedos em cada mão.'),
                   'prompt': H01_PROMPT})
    else:
        et.append({'titulo': 'A imagem de todos os takes: no escritório azul-marinho, com a carta, a estátua e a vela; no Muse, só com o blueprint', 'nome': imgs['A'], 'tipo': 'img',
                   'anexar': f'só a {FOLHA} (a folha da avatar nova, em 1K)',
                   'quadros': (f'1 imagem por vez. {conf} A carta erguida ao lado do ombro com a figura do Mundo (uma figura dançando com uma faixa roxa, dentro de uma coroa '
                               f'verde) e NENHUM texto na carta; a estátua de São Miguel inteira à esquerda dela; a vela acesa no pote de vidro; a parede azul-marinho com a estante branca; a bandeira no mastro, no canto. '
                               f'Se a carta vier com letras, gere de novo. Salve como {imgs["A"]}.'),
                   'prompt': PROMPT_IMG['nora88']['A']})
    P['pre_gancho'] = {'titulo_secao': 'As imagens (no Muse, antes dos takes)' if len(et) > 1 else 'A imagem (no Muse, antes dos takes)',
                       'conceito': f'A cópia de {v["copia"]}. A avatar nova (a nora-v4-blueprint: loira, sardas, olhos castanho-esverdeados) {v["lugar_pt"]}, de {v["roupa_pt"]}, com a bandeira dos EUA.',
                       'modo': 'Muse, na conversa da Nora, 1 imagem por vez: a 1ª só com a nora-v4-blueprint (a folha nova); a 2ª (se houver) com a 1ª + a folha.',
                       'etapas': et}
    P['imagens_titulo'] = 'As imagens das falas'
    P['refs'] = [f'{imgs[k]}: ' + ', '.join(f'T{i + 1:02d}' for i, x in enumerate(todas_imgs) if x == k) for k in imgs]
    P['imagens'] = [{'rotulo': f'IMAGEM {j + 1} · {imgs[k]}', 'cena': 'gerada no Muse (seção das imagens)', 'anexar': f'a {imgs[k]}'} for j, k in enumerate(letras_img)
                    if k in todas_imgs]
    T = TEXTOS[nn]
    teste = nn == 'nora88'
    P['roteiro'] = {
        'id': f'{nn}-{v["pref"].upper()}-{DIA[1:]}',
        'titulo': (f'{nn} · Insta e Face {v["hora"]} · ' + ('O TESTE DO DIA: o corpo da sorte + a virada da frequência (a cópia do vídeo de 1,5 mi)'
                                                         if teste else f'a base (o corpo do pacote) com a abertura nova') + f' · {v["lugar_pt"]}, de {v["roupa_pt"]}'),
        'duracao_total': 160 if teste else 98,
        'descricao_instagram': T['insta'], 'descricao_face': T['face'],
    }
    P['videos'] = [{'rotulo': (f'T{i + 1:02d}' if i < n else f'T{i + 1:02d} (só Face)'), 'cena': (sufs[i] if i < n else face[i - n][2]), 'duracao': 10,
                    'primeiro_quadro': rot_img[todas_imgs[i]], 'acao': '', 'b_roll': '', 'fala': todas_falas[i], 'movimentacao': movs[i], 'arquivo': nomes[i]}
                   for i in range(n + nf)]
    if not P['videos'][0]['primeiro_quadro'].startswith('IMAGEM 1'):
        # o PAINEL-MODELO exige a IMAGEM 1 no T01 (no nora87 a A é só do gancho, fora da Central)
        for vd in P['videos']:
            vd['primeiro_quadro'] = vd['primeiro_quadro'].replace('IMAGEM 2', 'IMAGEM 1')
        P['imagens'] = [{'rotulo': f'IMAGEM 1 · {imgs["B"]}', 'cena': 'gerada no Muse (seção das imagens)', 'anexar': f'a {imgs["B"]}'}]
    P['texto_tela'] = {'hook': ("When the money arrives, don't tell anyone what you've done 😬" if nn == 'nora87' else ''),
                       'hook_comeca': ('0,0 s (o gancho H01)' if nn == 'nora87' else '—'), 'hook_termina': ('fim do gancho' if nn == 'nora87' else '—'),
                       'hook_alt': '', 'extras': []}
    B24.mapa(P)
    P['comentario_fixado'] = {'insta': T['fix_insta'], 'face': T['fix_face'] + FB}
    ct = P['central']
    ct['config'] = B27.config(v_img, n + nf)
    for sc in ct['config']:
        for campo in sc['campos']:
            if campo['campo'].startswith('LIVRE'):
                campo['valor'] = (f'colar o texto abaixo (as imagens: {", ".join(imgs.values())}; a Nora {v["lugar_pt"]}, de {v["roupa_pt"]})')
    ct['colagens'] = [{'titulo': f'{nn}: a colagem do T01 ao T{n + nf:02d} (os {nf} últimos são só do Face)', 'fala': ' '.join(todas_falas),
                       'movimentacao': movs, 'takes': list(range(n + nf))}]
    ct['conferir'] = (f'Conferir em cada take: o rosto da folha nova (loira, sardas), os olhos castanho-esverdeados, de {v["roupa_pt"]}, {v["lugar_pt"]}; ela fala uma vez só e diz '
                      'as datas e os números por extenso.')
    ag = copy.deepcopy(ct['agente'])
    ag['imagem'] = ' / '.join(imgs.values())
    velho = 'Name each clip with its prompt number (01, 02, 03 and so on).'
    assert velho in ag['aviso']
    ag['aviso'] = ag['aviso'].replace(velho, 'Name each clip with exactly this file name, so the downloaded file already has it: '
                                      + ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(n + nf)) + '.')
    ag['aviso'] += (' Each clip says only the words of its own Prompt, once: never words from the previous or the next Prompt, never a sentence twice; '
                    'if the words end before the clip ends, she stays silent.')
    lista = ' · '.join(f'T{i + 1:02d} começa em “{" ".join(f.split()[:5])}…” → {nomes[i]}' for i, f in enumerate(todas_falas))

    def resto(a, b, img):
        quais = ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(a, b))
        return (f'“Now generate Prompts {a + 1} to {b} from my first message, exactly as written, in the same order, using the attached image as the first frame '
                f'of every clip; each clip says only the words of its own Prompt, once. Name each clip with exactly this file name: {quais}. Then stop and wait.”')
    passo_central = (f'Na Central: preencha como na seção da Central (o LIVRE, a voz, o prompt de consistência de voz e as {n + nf} linhas de movimentação do {nn}) e '
                     f'cole a fala inteira, do T01 ao T{n + nf:02d}. Confira: {n + nf} takes (o T{n + 1:02d} começa em “{" ".join(face[0][0].split()[:4])}…”).')
    if nn == 'nora86':
        v1 = 'using the attached image as the first frame of every clip (never a frame from another clip).'
        assert v1 in ag['aviso']
        ag['aviso'] = ag['aviso'].replace('in order, without asking for my approval between them, ', 'in order, ').replace(
            v1, 'with the attached image of each message as the first frame (never a frame from another clip). Generate NOW ONLY Prompt 1 and Prompt '
                f'{n + 1} ({nomes[0]} and {nomes[n]}), using the attached image as the first frame of both; then stop and wait: I will send another image for '
                'the other prompts.')
        passos = [passo_central,
                  f'Mensagem 1: no Muse, anexe a {imgs["A"]} (a imagem A) + o aviso do Muse + o “COPIAR TUDO JUNTO” da Central. O aviso pede só o T01 e o T{n + 1:02d} (os 2 com o pote de canela).',
                  f'Mensagem 2: anexe a {imgs["B"]} (a imagem B) e mande: ' + resto(1, 7, imgs['B']),
                  'PARE AQUI e me mande o T01 e o T02 (pelo Drive ou aqui no chat): são 2 imagens, então eu meço os olhos e o tom da voz em ~3 min antes do resto (a lição do nora79).',
                  f'Mensagem 3: anexe a {imgs["B"]} e mande: ' + resto(7, 13, imgs['B']),
                  f'Mensagem 4: anexe a {imgs["B"]} e mande: “Now generate Prompt {n} and Prompt {n + 2} from my first message, exactly as written, using the attached '
                  f'image as the first frame of both; each clip says only the words of its own Prompt, once. Name them exactly: Prompt {n} = {nomes[n - 1]}, '
                  f'Prompt {n + 2} = {nomes[n + 1]}.”']
        intro = (f'No Muse, na mesma conversa da Nora (a voz). São {n + nf} clipes em 2 imagens: a A (com o pote) só no T01 e no T{n + 1:02d}; a B (o copo de '
                 f'canela) em todos os outros. Os 2 últimos (T{n + 1:02d} e T{n + 2:02d}) são só do Face.')
    else:
        msg = ('“Now generate the remaining prompts from my previous message, exactly as written, in the same order, using the attached image as the first '
               'frame of every clip, and name each clip with exactly this file name: ' + ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(6, n + nf)) + '.”')
        img_fala = imgs['B'] if nn == 'nora87' else imgs['A']
        passos = [passo_central,
                  f'O vídeo inteiro (T01 a T{n + nf:02d}, {n + nf} clipes): no Muse, anexe a {img_fala} + o aviso do Muse + o “COPIAR TUDO JUNTO”. O Muse gera 5 ou 6 '
                  f'por vez: depois dos primeiros, mande na mesma conversa, com a mesma imagem: {msg} Repita a mesma mensagem até sair o T{n + nf:02d}.']
        if nn == 'nora87':
            passos.append(f'Por último, o gancho H01 (sem fala): anexe a {imgs["A"]} e cole o prompt do H01 (seção das imagens). Ele NÃO passa pela Central nem pela FusionZ.')
            passos.append('Antes do resto, me mande o T01 e o H01 (pelo Drive ou aqui no chat): são 2 imagens, então eu confiro os olhos e o rosto em ~3 min.')
        intro = (f'No Muse, na mesma conversa da Nora (a voz). São {n + nf} clipes de fala, todos com a {img_fala}, pela Central, numa colagem só: os {n} do Insta '
                 f'e, no fim, os {nf} só do Face.' + (' E o gancho H01, sem fala, com a imagem A, à parte.' if nn == 'nora87' else ''))
    passos += [f'Confira os nomes ao baixar (o site põe “media-generation-” na frente e um código no fim; pode deixar). Se algum vier com nome aleatório, ouça o começo e renomeie: {lista}.',
               f'Confira cada take: o rosto da folha nova (loira, sardas); os olhos castanho-esverdeados (iguais em todos); {v["roupa_pt"]}; ela fala uma vez só e fecha a boca no fim. '
               'Se o Muse recusar: “Generate prompt X again, exactly as written.”',
               'Se a voz de algum take sair diferente das outras, gere aquele de novo na mesma conversa, pedindo “exactly the same voice as the other clips of this video”. '
               'Se aparecer o erro de limite do dia, me avise com quantos saíram.']
    ag['passos'] = passos; ag['intro'] = intro
    ct['agente'] = ag
    P['silencio'] = {
        'intro': (f'Arraste na “M2M FusionZ” os {n + nf} takes de fala de uma vez (T01 a T{n + nf:02d}), sem separar nada. Ela junta pela ordem do nome, então os '
                  f'{nf} só do Face ficam no fim. Sai 1 arquivo só. “Zoom nos cortes” = DESLIGADO.' + (' O gancho H01 NÃO entra aqui.' if nn == 'nora87' else '')),
        'nome': f'{nn}-cortado', 'juntar': 'LIGADO', 'transicao': 'Corte seco', 'ordem': f'T01 a T{n + nf:02d} (os {nf} últimos são os do Face)',
        'depois': [f'Suba os {n + nf} takes e espere a Prévia.', f'Confira a primeira palavra do T01 e a última do T{n + nf:02d}.',
                   'Se um corte comeu o fim de uma palavra, arraste a borda dele ou suba a margem de respiro.', f'Clique em Cortar e baixar e salve como {nn}-cortado.'],
    }
    # o que vai em cada vídeo
    def tk(i):
        return f'T{i + 1:02d}'
    if nn in ('nora86', 'nora87'):
        idx = {s: i for i, s in enumerate(sufs)}
        face_corpo = [idx['mulher-deitada'], idx['reinicio']] + ([idx['datas']] if 'datas' in idx else []) + [idx['fe'], idx['arcanjo'], idx['correntes'], idx['alinhada']]
        fora = {'aviso': 'a ameaça', 'sete-minutos': 'os 7 minutos e o “send to yourself”', 'selos-amen': 'os selos e o amen', 'amanha': '“amanhã às 10”',
                'leitura': 'o CTA do story', 'cta-story': 'o CTA do story'}
        como = (f'INSTA ({nn}-final): ' + ('o gancho H01 + ' if nn == 'nora87' else '') + f'T01 ao T{n:02d}, na ordem. FACE ({nn}-final-FACE): {tk(n)} ('
                + ('a canela de novo' if nn == 'nora86' else 'a data e o segredo de novo') + ') + ' + ', '.join(tk(i) for i in face_corpo)
                + f' (eu tiro o “money” do {tk(idx["fe"])}) + {tk(n + 1)} (o comentário). Ficam fora do Face: o T01 (o Face abre com o {tk(n)}), '
                + ('o T02 (a data, que o Face já diz no começo), ' if nn == 'nora87' else '')
                + ', '.join(f'o {tk(idx[s])} ({d})' for s, d in fora.items()) + ('; e o gancho H01.' if nn == 'nora87' else '.'))
    else:
        i_of = {s: i for i, s in enumerate(sufs)}
        face_seq = ([n] + [i_of[s] for s in ('data', 'aviso-segredo', 'nao-conte', 'dias-de-sorte', 'fe', 'quase-desistiu', 'escolhida')] + [n + 1]
                    + [i_of['escapa'], i_of['ajuste']] + [n + 2])
        como = (f'INSTA ({nn}-final): T01 ao T{n:02d}, na ordem. FACE ({nn}-final-FACE): ' + ' + '.join(tk(i) for i in face_seq)
                + f' (o {tk(n)} são as letras de novo, o {tk(n + 1)} é a virada sem o dinheiro e o {tk(n + 2)}, o comentário). Ficam fora do Face: a promessa de '
                'dinheiro (rica, “ilegal”, o dinheiro na conta, o “money” da virada), as ameaças (o erro, a estagnação, “se rolar, o alinhamento se interrompe”), '
                'o “mandar para si”, o portal e os 33 minutos, os 3 selos e o 222, e o CTA do story.')
    P['edicao_linha'] = [
        {'quando': 'O que vai em cada vídeo', 'texto': f'Você monta 1 arquivo só, com os {n + nf} takes de fala' + (' e, na frente, o gancho H01' if nn == 'nora87' else '')
         + '. Os 2 vídeos (Insta e Face) eu separo aqui.', 'como': como},
        {'quando': 'A. Antes de tudo', 'texto': f'Projeto novo no CapCut com o {nn}-cortado',
         'como': ('Ponha o H01 (o gancho sem fala, sem passar pela FusionZ) no começo, antes do T01. Os takes só do Face ficam no fim, como vieram da FusionZ.'
                  if nn == 'nora87' else 'Começa direto no T01, sem gancho. Os takes só do Face ficam no fim, como vieram da FusionZ.')},
        {'quando': '1. Do começo ao fim', 'texto': 'Música de sempre (“Ambient Mystical Drone”), −18 dB, o vídeo todo', 'como': 'Começa no 1º quadro.'
         + (' O riser do gancho sou eu que ponho (regra 12.4).' if nn == 'nora87' else '')},
        {'quando': f'2. Exportar e me mandar {v["prazo"]}', 'texto': 'Exporte SEM nenhum texto e mande aqui no chat do Code',
         'como': f'1080×1920, nome {nn}-montado (acima de 30 MB, link do Drive). Eu devolvo em ~20 min os 2 prontos: o {nn}-final (Insta) e o {nn}-final-FACE.'},
    ]
    P['story'] = {'ja_postado': True, 'nota': STORY}
    if teste:
        t1 = ('O QUE ESTE VÍDEO TESTA (o ângulo A7 do mapa, o teste do dia): o corpo da sorte + a virada da frequência, a cópia do maior vídeo da mineração de 29/11 '
              '(o m18 do @soyalma_navarro, 1,5 mi), que é palavra por palavra o m06 do @itsadrian.reed de 26/11 (3 contas em 2 minerações). Muda o corpo; o visual é o do '
              'pacote (a carta, a estátua, a vela, as letras). Entram o “frequency activator… for a limited time” e o “your portal is about to close” (liberados por você '
              'em 29/11; o “por tempo limitado” é verdade porque o story some em 24 h). A medida: a % aos 8, 15 e 30 s, as views, as visitas ao perfil e o clique, '
              'contra o nora81 a nora85 (o corpo do pacote).')
    else:
        t1 = ('Este vídeo NÃO testa nada: é a base (o corpo do pacote do nora81, que fez 1.401 e 611 no Insta), com o “free” no CTA do Insta (o teste do “free” '
              'segue). Muda só a abertura, a cena e a roupa (a recomendação (a) da decisão 8: cada post do Insta abre diferente). O teste do dia é o nora88 (0h00).')
    P['pecas'] = {
        'titulo_decisao': 'Resumo',
        'lista': ([{'nome': imgs[k], 'tipo': 'imagem das falas', 'status': 'gerar', 'onde': 'No Muse (seção das imagens).', 'descricao': k} for k in letras_img]
                  + ([{'nome': H01_NOME, 'tipo': 'gancho sem fala', 'status': 'gerar', 'descricao': 'agachada na porta do carro, a pitada de canela no tapete'}] if nn == 'nora87' else [])
                  + [{'nome': nomes[i], 'tipo': ('take' if i < n else 'take do Face'), 'status': 'gerar', 'descricao': f'“{todas_falas[i]}”'} for i in range(n + nf)]),
        'decisao': [
            t1,
            (f'{n} takes no Insta ({palavras} palavras, ~{"2:40" if teste else "1:35"}) + {nf} só do Face = {n + nf} clipes no Muse'
             + (' + o gancho H01 sem fala.' if nn == 'nora87' else '.') + f' A cópia de {v["copia"]}.'),
            (f'Insta e Face às {v["hora"]}. No Face: abre com o T{n + 1:02d} (outro arquivo) e termina mandando para o 1º comentário; sem dinheiro, selos, ameaça e prazos '
             '(regra 4.1). Legenda simples; 222 e 11:11 nos cantos; seta grande no fim.' + (' O texto do gancho: “When the money arrives, don’t tell anyone what you’ve done 😬”, em branco solto (como no m15).' if nn == 'nora87' else '')),
            ('A CHECAGEM DO TAKE 1: '
             + {'nora86': 'gancho visual e falado juntos (a canela caindo no copo enquanto ela diz o ritual, desde o 1º quadro); a pergunta fica na cabeça de quem vê (“por que canela na água?”); formato que já viralizou: a canela no copo (o m14, 116 mil; o m30 = m61 de 23/11; o nosso nora75, 695). Sem texto no topo, como no vídeo copiado.',
                'nora87': 'gancho visual, escrito e falado: a ação com o pote na porta do carro (~3 s), o texto “When the money arrives…” e “You are going to win the lottery”; a pergunta na cabeça (“o que ela fez?”); formato que já viralizou: o m15 da claire (459 mil).',
                'nora88': 'gancho falado e visual juntos: as letras do nome com a carta, a estátua e a vela desde o 1º quadro; formato que já viralizou: o m18 (1,5 mi), o m06 e o m11 de 26/11. As letras voltam só neste vídeo hoje (o rodízio da decisão 8).'}[nn]),
        ],
    }
    P['ordem'] = ['pecas', 'prehook', 'central', 'cenas', 'agente', 'silencio', 'textotela', 'story', 'descricao', 'comentario', 'respostasface']
    return P, n, palavras


if __name__ == '__main__':
    # 11/12 (o pente fino; o aluno: "Fazer as 2 travas"): os vídeos deste gerador já foram ao ar, e os painéis estão em arquivo/paineis/.
    # Rodado, ele gravaria painéis antigos na raiz. Ele segue só como biblioteca dos geradores novos.
    raise SystemExit('11/12: gerador antigo, travado; os painéis de hoje saem do arquivo/paineis/scripts/dia-0812/build_muse_0812.py')
    # os textos do comentário da Página não repetem os de antes (regra 16.1: um texto só volta depois de 2 semanas)
    usados = {t['fix_face'] for t in B27.TEXTOS.values()}
    assert not usados & {t['fix_face'] for t in TEXTOS.values()}
    for nn, rot in (('nora86', 'Painel nora86 · a canela no copo d’água + o corpo do pacote, no hall de tijolo · 29/11 17h'),
                    ('nora87', 'Painel nora87 · a loteria no carro + o corpo do pacote · 29/11 20h30'),
                    ('nora88', 'Painel nora88 · o TESTE: o corpo da sorte + a frequência (a cópia do vídeo de 1,5 mi) · 30/11 0h00')):
        P, n, pal = montar(nn)
        print(nn, n, 'takes,', pal, 'palavras')
        B27.salvar(P, nn, rot)
