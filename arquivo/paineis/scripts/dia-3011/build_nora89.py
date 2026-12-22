# Painel do nora89 (30/11/2026): a cópia do v2 da astróloga brasileira (@raissazan), "ACONTECEU EM 1 DIA APENAS!" (2:23, o caderno dos 5 mil),
# mandado pelo aluno em 30/11 ~00h35 (`referencias-virais/2026-11-30-astrologa/LEIA.md`, seção v2). O "pode montar": o aluno, 30/11 ~16h05 ("Pode montar o
# nora89, que aí vai ser o vídeo de ontem"). A roupa e o cômodo iguais aos dela e sem bandeira (decisões de 30/11 00h50 e 01h05, como no nora87 e no nora88).
# Feito a partir do build_nora88.py.
# Uso (raiz): python3 -I arquivo/paineis/scripts/dia-3011/build_nora89.py
import copy, re, pathlib, importlib.util

R = pathlib.Path(__file__).resolve().parents[4]
s = importlib.util.spec_from_file_location('b2911', R / 'arquivo/paineis/scripts/dia-2911/build_dia_2911.py')
B29 = importlib.util.module_from_spec(s); s.loader.exec_module(B29)
B27, B23, B24 = B29.B27, B29.B23, B29.B24
DIA = 'd3011'
FOLHA = B29.FOLHA

# ---------------- a fala do nora89 (os blocos do v2, na mesma ordem) ----------------
# v2, 0 a 8 s: o gancho ("o que eu fiz para materializar 5 mil reais em um dia usando apenas essa técnica" + "ACONTECEU EM 1 DIA APENAS!"); 8 a 21 s: a técnica
# de um autor de quem ela ama os livros (o Joe Dispenza sai: pessoa real), vista no vídeo de uma mulher (a Camila Azambuja sai), "ah, vou ver"; 21 a 30 s:
# "e gente, acontece" + o print do banco e os 5 mil no mesmo dia (SAEM: resultado pessoal e prova inventados na boca da Nora, regra 2.1; fica o "things
# started moving so fast", como no nora87); 30 a 88 s, o close das mãos no caderno: AGORA no meio, o círculo, os 5 raios, o valor de imediato, o marca-texto,
# "Eu ativo essa realidade", os outros valores, o exemplo dos 100 mil, "realidade paralela"; 88 a 114 s: mentalizar o que chega, as emoções elevadas, não as
# de sobrevivência; 114 a 128 s: o ritual coletivo dela (o produto) vira o CTA do story; 128 a 137 s: "essa carta tem me surpreendido", "estou estudando", e
# a próxima (a carta que realizou quase tudo), que já está no perfil (o nora87). Os valores em dólar ficam em takes separados, para o corte do Face sair limpo.
# Sem dois-pontos na fala (o Muse leu ":" como "brief pause" no nora87).
FALA_89 = [
    # 30/11 ~17h00 (o aluno: a caneta tem que cair no chão, ela abaixa, pega e volta a falar, tudo no T01). 30/11 ~23h05 (o aluno: "o painel do nora89 ta igual ao
    # nora88?… duas colagens na central, com dois avisos ao Muse"): a queda montada em 3 pedaços, como no nora88 (o Muse não fez a caneta cair sem querer em 3
    # tentativas): o T21 (ela começa a frase com a caneta na mão; eu uso até "five thousand") + o close da caneta caindo (clipe sem fala) + este T01, que começa
    # com a caneta já no chão: ela vê, diz "oops", abaixa, pega e recomeça.
    "Oops. Okay, how to manifest five thousand dollars in just one day, using only this technique.",
    "It's a simple technique from an author I love, and I'll show you exactly how to do it, step by step.",   # 30/11 16h33: re-gancho (nora87: 35% aos 3 s, 13% aos 8 s)
    "One day, I was digging into more of his stuff, and I came across a woman's video teaching this exact technique.",
    "And I thought, okay, let me try it. And you guys, things started moving so fast.",
    "So, in the middle of the page, write the word now, and draw a circle around it.",
    "Then draw five rays coming out of it, like a little sun. Then write down the amount you need right now.",
    "Grab a highlighter, trace around it, and write, I activate this reality.",
    "Right after that, write down any other amounts you need to come in too. So here, I'm writing one hundred thousand dollars.",
    "Underneath, write parallel reality, because the parallel reality already exists right now.",
    "One more thing, when you're done, picture how it feels when all of it comes in.",
    "See yourself already there, feel it, and think about what you'll do with it.",
    "Because to transform a reality, to have something limitless, we need elevated emotions. Not survival emotions, like anger, guilt or shame.",
    "And to see what's already on its way to you, tap my profile picture and check my story.",
    "There's a quick, free reading there that shows what twenty twenty-seven is already holding for you.",
    "This is a technique I've used, and honestly, it keeps surprising me. And I've been studying this a lot.",
    "I'll bring you more soon, and the letter where almost everything came true is already on my profile.",
]
G_PEGA89 = ('she glances down at the turquoise pen lying on the light wooden floor in front of her feet with a small embarrassed laugh, bends down, picks the pen up '
            'from the floor and sits back up on the low bench, then looks into the lens and finishes her line')
GESTOS_89 = [
    # 30/11 ~16h37, a ideia do aluno (um vídeo de uma tarologa: ela derruba uma piranha de cabelo, abaixa, pega e segue falando); desde 23h05, o pedaço 3
    G_PEGA89,
    'she presses one hand softly over her heart with a fond smile',
    'she gestures to the side with one open hand while recalling, then looks back at the lens',
    'she gives a small shrug with a playful look, then her eyes widen with a delighted smile',
    'she lifts the red notebook from her lap and traces a small round shape in the air above it with one finger',
    'she draws a few short lines outward in the air with one finger, then taps the red notebook twice with a confident look',
    'she holds up one finger with a firm, serious look, then nods once',
    'she opens both hands at collarbone height with a gentle, encouraging look, then raises her eyebrows with a bold, playful smile',
    'she points down at the notebook, then looks up at the lens with a calm, certain look',
    'she raises one finger, then closes her eyes briefly with a soft, peaceful smile',
    'she places one hand over her heart and nods slowly with a dreamy look',
    'she lifts both open hands upward at shoulder height with an inspired look, then shakes her head gently with a caring look',
    'she leans in slightly toward the lens with an inviting look, pointing down toward the lower left corner of the frame for a moment',
    'she gives one warm nod with a hopeful, bright look',
    'she holds up the red notebook beside her face with a happy, amazed smile',
    'she smiles warmly and gives a small, friendly wave toward the lens',
]
assert len(FALA_89) == len(GESTOS_89)
SUF_89 = ['pega-a-caneta', 'a-tecnica', 'o-video-dela', 'deixa-eu-tentar', 'agora-circulo', 'raios-e-valor', 'eu-ativo', 'outros-valores-100-mil',
          'realidade-paralela', 'mentalizar', 'se-ver-la', 'emocoes', 'cta-story', 'leitura-free', 'tem-me-surpreendido', 'a-carta-no-perfil']
assert len(SUF_89) == len(FALA_89)
# os 4 só do Face (regras 4.1 a 4.3): a abertura sem os dólares (gerada de novo), os raios + o que ela quer (sem o valor), os outros pedidos (sem os
# valores e sem os 100 mil) e o fim no 1º comentário
FACE89 = [
    # o pedaço 3 do Face: "Oops, okay," com vírgula (1 frase só), para a Central não juntar o "Oops." no fim do T01 (os 2 vão na mesma colagem)
    ("Oops, okay, how to make what you ask for start moving in just one day.", G_PEGA89, 'FACE-pega-a-caneta'),
    ("Then draw five rays coming out of it, like a little sun. Then write down what you want right now.", GESTOS_89[5], 'FACE-raios-o-que-quer'),
    ("Right after that, write down anything else you need to come in too.",
     'she opens both hands at collarbone height with a gentle, encouraging look', 'FACE-outras-coisas'),
    ("And to see what's already on its way to you, check the first comment below. I left you a quick reading there.",
     'she glances down toward the bottom of the frame with a warm, encouraging smile, then back at the lens', 'FACE-cta-comentario'),
]
# o pedaço 1 da abertura (o T21 no Insta e o T22 no Face): ela começa a frase com a caneta na mão, na imagem de sempre; eu uso só o começo ("How to manifest
# five thousand" e "How to make"), depois o close da caneta caindo e o pedaço 3 (o T01 e o T17). Vão na colagem 1, com a mesma imagem do corpo.
G_COMECO89 = 'she holds the red notebook up beside her face with an excited, eager look, gesturing lightly with her free hand at collarbone height'
COMECO89 = [
    ("How to manifest five thousand dollars in just one day, using only this technique.", G_COMECO89, 'comeco-caneta-na-mao'),
    ("How to make what you ask for start moving in just one day.", G_COMECO89, 'FACE-comeco-caneta-na-mao'),
]

# ---------------- a cena: o cômodo e a roupa do v2, com a bandeira pequena (30/11 ~16h30: "pode voltar a bandeira, mas pequena") ----------------
# 30/11 ~16h30, o texto passado para o inglês dos EUA ("digging into", "come across", "write down", "one more thing", "honestly").
SEG89 = ('she holds a closed red notebook and a turquoise ballpoint pen in one hand at collarbone height or rests them on her lap; her hands move freely in small natural talking gestures at collarbone or shoulder height, '
         'never covering her face; the notebook never shows readable writing')
IMG89 = f'{DIA}-janela-mar-IMG'
IMG_MAOS = f'{DIA}-maos-caderno-IMG'
IMG_SOL = f'{DIA}-maos-sol-IMG'
# 01/12 ~02h10 (o aluno, com os 3 B1 que o Muse gerou: "os traços do desenho aparecem sozinhos, sem ela ter desenhado… ela precisa realmente desenhar o sol
# inteiro, sem parecer AI"): o B1 virou 2 clipes, 1 ação de desenho por clipe (LICOES, 01/12 ~02h05). O B1 desenha só o círculo; o B1R começa do último
# quadro do B1 (eu tiro do arquivo e devolvo ao aluno, IMG_CIRC_FIM) e desenha os 5 raios, 1 por vez. O B2 ficou só com o marca-texto (os risquinhos de caneta saíram).
B1, B1R, B2, B3 = f'{DIA}-maos-B1-circulo', f'{DIA}-maos-B1-raios', f'{DIA}-maos-B2-marca-texto', f'{DIA}-maos-B3-embaixo'
IMG_CIRC_FIM = f'{DIA}-maos-B1-circulo-fim'
# 01/12 ~02h30: a IMG_SOL (gerada à parte) saiu com o sol pequeno e no alto da página, diferente do círculo grande e no meio do B1: o B2 e o B3 com ela
# pulariam de sol no corte. Daqui em diante cada clipe das mãos começa do último quadro do anterior (eu tiro do arquivo e devolvo): o B2 do fim dos raios
# e o B3 do fim do B2. A IMG_SOL ficou sem uso.
IMG_B2_INI, IMG_B3_INI = f'{DIA}-maos-B2-inicio', f'{DIA}-maos-B3-inicio'
V89 = dict(
    hora='em 01/12 às ~02h30, pelo menos 2h30 depois do nora88 (postado às 23h54 de 30/11; decisão do aluno, 30/11 ~23h58)', prazo='até ~01h45 de 01/12', pref='janela',
    roupa_pt='cardigã preto de crochê com quadrados de florzinhas brancas, blusa preta por baixo e saia creme de crochê, argolas douradas pequenas e a pulseira de fio vermelho',
    obj_pt='o caderno vermelho no colo ou na mão',
    lugar_pt='sentada na sala clara, com a janela grande atrás à direita (morros verdes e uma faixa de mar), a cortina cinza fina, o mensageiro de conchas na parede da esquerda e o teto de madeira, de dia, com uma bandeira dos EUA pequena num quadro, discreta, na parede da esquerda',
    roupa=('her loose black crochet cardigan made of granny squares with small white flowers, over a plain black top, and a cream crochet skirt, with no logo, '
           'small gold hoop earrings and a thin red string bracelet on one wrist'),
    cena=('Casual real video in natural daylight: she sits on a low cushioned bench in a bright living room; behind her, on the right, a big glass window looking '
          'out at green tropical hills and a strip of blue sea under a clear sky, with a sheer gray curtain at its edge; a long wind chime made of small seashells '
          'and white beads hangs on the light beige wall at the left, with a small framed American flag, about the size of a sheet of paper, hanging low on the same wall; a warm wooden slatted ceiling at the top; filmed from a static camera about an '
          "arm's length in front of her at eye level, slightly above, looking exactly like a real phone video. "),
    cam="the camera stays static about an arm's length in front of her at eye level, slightly above, with an unchanged framing",
    segura=SEG89,
    objeto='the red notebook and the turquoise pen',
    som='quiet living room sound in the daytime', lugar_en='on the low bench in her bright living room by the big window', luz='soft natural daylight from the big window',
    free=True, fix_muse=True,
    copia=('o v2 da @raissazan: a selfie na sala, na frente da janela grande com o mar, de cardigã preto de crochê, com o caderno vermelho, o passo a passo do '
           'sol no caderno com o close das mãos, na ordem dos blocos dela'),
)
PROMPT_IMG89 = B29.pmuse(
    "RAW photo taken in natural daylight from about an arm's length in front of her at eye level, slightly above (no phone, phone stand or tripod visible): "
    'she sits on a low cushioned bench in a bright living room; behind her, on the right, a big glass window looking out at green tropical hills and a strip of '
    'blue sea under a clear sky, with a sheer gray curtain at its edge; a long wind chime made of small seashells and white beads hangs on the light beige wall at '
    'the left, with a small framed American flag, about the size of a sheet of paper, hanging low on the same wall, never behind her head; a warm wooden slatted ceiling at the top of the frame; she wears a loose black crochet cardigan made of granny squares with small white '
    'flowers, over a plain black top, and a cream crochet skirt, with no logo, small gold hoop earrings and a thin red string bracelet on one wrist; she holds a '
    'closed red notebook and a turquoise ballpoint pen in one hand at collarbone height, never covering her face; framed from the waist up, her face in the upper middle of the image, looking straight into the camera with a warm, excited look and '
    'her lips closed; her other hand raised at collarbone height in a natural talking gesture, palm slightly open;')

# As mãos (o close de 0:30 a 1:25 do v2): imagem SEM a Nora, sem a folha e sem a trava (LICOES-ATIVAS 13), sem nenhuma letra na página (o texto feito por
# IA sai torto e denuncia: o sol vai desenhado, e a palavra, o valor e as frases ficam na fala e na legenda).
PROIB = B29.PROIBIDAS + ('paint',)
PROMPT_MAOS = ('Generate exactly ONE photorealistic vertical 9:16 image. RAW photo taken in natural daylight from just above a wooden table, looking down at it: '
               'an open spiral notebook with a red cover lies on a round white crochet lace doily; the open page is plain white with faint blue lines and nothing '
               "written on it; a woman's slim right hand with short natural nails rests on the page holding a turquoise ballpoint pen, ready to write; the sleeve of a "
               'black crochet cardigan with small white flower squares shows at her wrist, with a thin red string bracelet on that wrist; a yellow highlighter lies '
               'next to the notebook; no face in the image; soft daylight from a window at the side; no text, no letters, no numbers and no logo anywhere; it looks '
               'exactly like a real phone photo.')
PROMPT_SOL = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached image is the approved photo of this notebook and this hand. Keep everything '
              'exactly the same: the same hand, the same sleeve and bracelet, the same notebook, doily, pen, highlighter and light. Change only this: in the middle '
              'of the page there is now a small hand-drawn circle in turquoise ink with five short straight lines coming out of it, like a little sun, with nothing '
              'written inside or around it. No text, no letters and no numbers anywhere.')
TRAVA_TRACO = ('Real-time, filmed on a phone on a tripod: the camera is locked, with no zoom, no pan and no cut. Her hand stays fully inside the frame the whole time. '
               'The ink appears only exactly under the moving tip, as it moves, like real handwriting; no line ever appears anywhere the tip has not touched, nothing '
               'appears while the tip is in the air, and nothing already on the page changes. ')
SOM_PENA = ' No one speaks; no music. Sound: quiet room in the daytime and the soft scratch of the pen on paper.'
VID_B = {
    B1: ('Close-up from above. ' + TRAVA_TRACO + 'She presses the tip of the turquoise pen on the blank page and, in one slow continuous motion that takes about four '
         'seconds, draws one small round circle in the middle of the page, the pen tip never leaving the paper, until the line meets its own starting point and the '
         'circle is closed. Then she lifts the pen a few millimeters, holds it still just to the right of the circle and draws nothing else for the rest of the clip. '
         'Only one circle on the page: no rays, no letters, no numbers.' + SOM_PENA),
    B1R: ('Close-up from above. ' + TRAVA_TRACO + 'Her hand never leaves the frame and between rays it moves only a few centimeters around the circle. One at a time, '
          'she draws five short straight rays around the circle, like a little sun: for each ray she puts the pen tip on the paper touching the outer edge of the '
          'circle and pulls one short straight line outward, about as long as half the width of the circle, taking about one second per ray, then lifts the pen and '
          'moves to the next one. Nothing is drawn inside the circle. The order is: top, upper right, lower right, lower left, upper left. After the fifth ray she lifts the pen and holds her hand still; nothing '
          'else is drawn. Exactly five rays, no letters, no numbers.' + SOM_PENA),
    B2: ('Close-up from above. ' + TRAVA_TRACO + 'The sun already drawn on the page stays exactly as it is, and no dots or marks appear by themselves. She puts the '
         'pen down next to the notebook, picks up the yellow highlighter, presses its tip on the paper right at the outer end of the top ray of the sun and, in one '
         'slow continuous motion of about three seconds, traces one small closed yellow loop, about the size of a coin, around that end of the ray, the tip never leaving '
         'the paper. Then she lifts the highlighter and holds her hand still for the rest of the clip; nothing else is drawn. No letters, no numbers. No one speaks; '
         'no music. Sound: quiet room in the daytime and the soft squeak of the highlighter.'),
    B3: ('Close-up from above. ' + TRAVA_TRACO + 'The sun and the yellow loop already on the page stay exactly as they are. She presses the tip of the turquoise pen on the paper a little below the little sun and, in one slow continuous motion '
         'of about two seconds, draws one short wavy line from left to right, the tip never leaving the paper. Then she lifts the pen, rests it on the page and holds '
         'her hand still for the rest of the clip; nothing else is drawn. No letters, no numbers.' + SOM_PENA),
}
DESC_B = {B1: 'ela desenha só o círculo, de uma vez, e para', B1R: 'ela desenha os 5 raios, 1 por vez, e para',
          B2: 'ela contorna com o marca-texto amarelo a ponta do raio de cima, e para', B3: 'ela faz 1 risco ondulado embaixo do sol e descansa a caneta'}
for t in [PROMPT_MAOS, PROMPT_SOL] + list(VID_B.values()):
    for w in PROIB:
        assert w not in t.lower(), w


def muse_clip(nome, img, texto):
    return ('Generate exactly ONE video clip, only one version, vertical 9:16, about 10 seconds, using the attached image (' + img + ') as the first frame. '
            'No one speaks in this clip and there is no music. Name it ' + nome + '. Follow the prompt exactly as written. Prompt: ' + texto)


# 30/11 ~17h00: a imagem do T01 e do T17 (a caneta caindo no chão): a mesma foto, mais aberta, com o chão de madeira aparecendo na frente do banco.
IMG89_T01 = f'{DIA}-janela-IMG-T01-chao'
EDIT_T01_89 = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached images are: first, the approved photo of this woman in this scene; second, '
               'her character sheet. Keep exactly ' + B29.DESC_V4 + '. Keep the same woman, the same clothes (the black crochet cardigan with small white flowers, the '
               'black top, the cream crochet skirt, the gold hoops and the thin red string bracelet), the same red notebook and turquoise pen, and the same living room: '
               'the big window with the green hills and the sea, the sheer gray curtain, the shell wind chime, the small framed flag, the wooden ceiling and the same '
               'daylight. Change only this: the camera is a little farther back and a little lower, so she is framed from the top of her head down to her feet, sitting '
               'on the low bench with her feet flat on a light wooden floor, and the floor in front of the bench is clearly visible in the bottom part of the image; she '
               'holds the notebook beside her face with one hand and the pen in the other hand, looking straight into the camera with a warm, excited look and her lips closed. ' + B29.FIM)
B29._ok(EDIT_T01_89)
# 30/11 ~23h05: as peças da queda, como no nora88: a foto aberta com a caneta já no chão (o pedaço 3), o chão de perto e o clipe da caneta caindo (o pedaço 2)
IMG89_PEGA = f'{DIA}-janela-IMG-caneta-no-chao'
EDIT_PEGA_89 = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached images are: first, the approved wide photo of this woman sitting on the low '
                'bench; second, her character sheet. Keep exactly ' + B29.DESC_V4 + '. Keep everything else exactly the same: the same woman, clothes, red notebook, '
                'room, framing and light. Change only this: she still holds the red notebook in one hand, her other hand is now empty and resting on her knee, and '
                'the turquoise pen lies on the light wooden floor just in front of her feet, clearly visible; she glances down at the pen with a small surprised smile '
                'and her lips closed. ' + B29.FIM)
B29._ok(EDIT_PEGA_89)
IMG89_CHAO = f'{DIA}-janela-IMG-chao-close'
PROMPT_CHAO_89 = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached image is the approved wide photo of this living room. Show only a close-up, '
                  'seen from slightly above, of the light wooden floor right in front of the low bench: the lower edge of the bench at the top of the frame and the '
                  'tips of her feet in one bottom corner, nothing on the floor, the same soft daylight; no face; no text, no letters and no logo.')
B29._ok(PROMPT_CHAO_89)
CLIP_CAI_89 = f'{DIA}-janela-CANETA-cai'
VID_CAI_89 = ('Generate exactly ONE video clip, only one version, vertical 9:16, about 4 seconds, using the attached image (' + IMG89_CHAO + ') as the first frame. '
              'No one speaks and there is no music. Name it ' + CLIP_CAI_89 + '. Close-up, the camera completely still: a turquoise ballpoint pen falls into the frame '
              'from above, hits the light wooden floor, bounces once and rolls to a stop near her feet. No hand appears. Sound: the quiet room and the click of the '
              'pen on the wooden floor.')
B29._ok(VID_CAI_89)

# A legenda do post: a do v2 não veio. O pedido de comentário muda a cada post (nora87 ✍️, nora88 💌): aqui, ☀️. No Face, sem pedido e sem dinheiro.
TEXTOS89 = dict(
    insta=("The 1-day technique ☀️ Write NOW in the middle of the page, draw a circle around it, and pull out five rays, like a little sun.\n\n"
           "Write down the amount you need right now, highlight it, and write “I activate this reality.” Add the other amounts you need. "
           "Underneath, write “parallel reality.” Then feel it coming in.\n\n"
           "Comment ☀️ when your sun is drawn. Your private reading is waiting in my story 🔮\n\n"
           "#manifestation #scripting #lawofattraction #moneymanifestation #2027"),
    face=("The 1-day technique ☀️ Write NOW in the middle of the page, draw a circle around it, and pull out five rays, like a little sun. "
          "Write down what you want right now and “I activate this reality.” Underneath, “parallel reality.”\n\n"
          "Your reading is waiting in the first comment 🔮\n#manifestation #2027 #scripting"),
    fix_insta='Draw your little sun today ☀️ and tap my profile picture above, your 2027 reading is in my story',
    fix_face='Your sun is drawn? Now see what 2027 is bringing you ☀️ 👉 ',
)
HOOK89 = 'IT CAN HAPPEN IN JUST 1 DAY!'
STORY_0112 = ('Antes de postar: o story no ar no Insta e no Face (se o último tiver mais de ~22 h, reposte antes), com o adesivo de link de sempre '
              '(STORYIG no Insta, FACE no Face). Antes de abrir o Insta, confira o IP e os EUA no mylocation.org.')


def config_colagens(ct, img1, img2, n1, n2):
    # 30/11 ~23h10: com 2 colagens, os campos da Central não podem dizer "1 colagem só, com N takes" (estava assim no nora88 e no nora89)
    for sc in ct['config']:
        for campo in sc['campos']:
            if campo['campo'] == 'COLE SUA COPY AQUI':
                campo['valor'] = (f'a fala da colagem que você está fazendo (seção “A fala e a movimentação”): a colagem 1 tem {n1} takes ({img1}); '
                                  f'a colagem 2, {n2} ({img2}). Uma colagem por vez.')
            elif campo['campo'] == 'Movimentação':
                campo['valor'] = f'as linhas da mesma colagem, uma por take: {n1} na colagem 1, {n2} na colagem 2'
            elif campo['campo'] == 'Conferir':
                campo['valor'] = f'colagem 1: {n1} takes; colagem 2: {n2} (8 ou 10 s cada)'


def montar89():
    nn, v = 'nora89', V89
    fala, gestos, sufs = list(FALA_89), list(GESTOS_89), list(SUF_89)
    face = FACE89
    n, nf, nc = len(fala), len(FACE89), len(COMECO89)
    total = n + nf + nc
    todas_falas = fala + [f for f, _, _ in face] + [f for f, _, _ in COMECO89]
    todos_gestos = gestos + [g for _, g, _ in face] + [g for _, g, _ in COMECO89]
    col_a = list(range(1, n)) + [n + 1, n + 2, n + 3] + [n + nf, n + nf + 1]   # o corpo + os 2 do começo (T21 e T22), na imagem de sempre
    col_b = [0, n]                                                              # o pedaço 3 (pega a caneta): o T01 e o T17, na imagem da caneta no chão
    for col in (col_a, col_b):
        B27.conferir(v, [todas_falas[i] for i in col], [todos_gestos[i] for i in col])
    for i in range(total):
        assert ':' not in todas_falas[i], (i + 1, 'dois-pontos na fala')
        fw = re.findall(r"[a-z']+", todas_falas[i].lower()); mw = re.findall(r"[a-z']+", B27.mov(v, todos_gestos[i]).lower())
        sobra = (set(zip(fw, fw[1:])) & set(zip(mw, mw[1:]))) - B27.COMUNS - B27.EXTRA
        assert not sobra, (i + 1, sobra)
    nomes = ([f'{DIA}-{v["pref"]}-T{i + 1:02d}-{sufs[i]}' for i in range(n)]
             + [f'{DIA}-{v["pref"]}-T{n + j + 1:02d}-{face[j][2]}' for j in range(nf)]
             + [f'{DIA}-{v["pref"]}-T{n + nf + k + 1:02d}-{COMECO89[k][2]}' for k in range(nc)])
    movs = [B27.mov(v, g) for g in todos_gestos]
    # no pedaço 3 a caneta já está no chão: a linha não pode dizer que ela segura a caneta
    velho_seg = 'a closed red notebook and a turquoise ballpoint pen in one hand at collarbone height or rests them on her lap'
    assert velho_seg in v['segura']
    v_sem_caneta = dict(v, segura=v['segura'].replace(velho_seg, 'a closed red notebook in one hand at collarbone height or rests it on her lap'))
    for i in col_b:
        movs[i] = B27.mov(v_sem_caneta, todos_gestos[i])
    palavras = sum(len(f.split()) for f in fala)
    v_img = dict(v, img=IMG89)
    B23.ROUPA = v['roupa']
    P = B23.base(nn)
    P['trava_referencia'] = B29.TRAVA_V4
    P['figurino'] = v['roupa']
    conf = (f'Confira primeiro o rosto (a mesma mulher da folha nova, a nora-v4-blueprint: loira, com sardas, os olhos castanho-esverdeados, o cabelo solto), depois: {v["roupa_pt"]}; '
            '5 dedos em cada mão; nada escrito em lugar nenhum.')

    def tk(i):
        return f'T{i + 1:02d}'

    def onde(frase):
        return next(i for i, t in enumerate(fala) if frase in t)
    i_circ = onde('in the middle of the page'); i_raios = onde('five rays'); i_valor = onde('the amount you need'); i_ativo = onde('I activate')
    i_outros = onde('other amounts'); i_par = onde('parallel reality'); i_cta = onde('tap my profile picture')
    i_perfil = onde('already on my profile')
    t_fab, t_fval, t_fout, t_fcta = tk(n), tk(n + 1), tk(n + 2), tk(n + 3)
    t_ci, t_cf = tk(n + nf), tk(n + nf + 1)
    CONF_TRACO = ('Confira de 0,1 em 0,1 s: todo traço sai da ponta da caneta enquanto ela anda (nada aparece sozinho, nada aparece com a mão fora do quadro), '
                  'a câmera parada, sem zoom, nenhuma letra, ninguém fala. Se errar, gere de novo do zero com a mesma imagem e o mesmo bloco; '
                  'NUNCA peça ao Muse para “arrumar” (piorou as 2 vezes no 1º B1). No máximo 2 tentativas.')
    et = [
        {'titulo': 'A imagem das falas: sentada na sala, na frente da janela com o mar, de cardigã preto de crochê, com o caderno vermelho; no Muse, só com o blueprint',
         'nome': IMG89, 'tipo': 'img', 'anexar': f'só a {FOLHA} (a folha da avatar nova, em 1K)',
         'quadros': (f'1 imagem por vez. {conf} Como no v2 da astróloga: a janela grande atrás com os morros verdes e o mar, a cortina cinza fina, o mensageiro de conchas '
                     'na parede, o teto de madeira, a luz do dia, o caderno vermelho fechado e a caneta azul-turquesa na mão, na altura do colo; a bandeira dos EUA pequena num quadro, na parede da esquerda, sem chamar atenção (o aluno, 30/11 ~16h30). '
                     f'Se o caderno vier com texto na capa, gere de novo. Salve como {IMG89}.'),
         'prompt': PROMPT_IMG89},
        {'titulo': 'A foto aberta (a base das 2 imagens seguintes; nenhum take começa nela): a mesma foto, mais aberta, com o chão de madeira na frente do banco', 'nome': IMG89_T01, 'tipo': 'img',
         'anexar': f'1º a {IMG89} (a aprovada); 2º a {FOLHA}',
         'quadros': ('Confira: a mesma mulher, a mesma roupa, o caderno e a caneta, a mesma sala; ela inteira, da cabeça aos pés, sentada no banco, e o chão de madeira '
                     f'aparecendo embaixo. Salve como {IMG89_T01}.'),
         'prompt': EDIT_T01_89},
        {'titulo': f'A imagem do T01 e do {t_fab} (ela pega a caneta): a foto aberta, com a caneta já caída no chão e a mão vazia', 'nome': IMG89_PEGA, 'tipo': 'img',
         'anexar': f'1º a {IMG89_T01} (a aberta, que você acabou de gerar); 2º a {FOLHA}',
         'quadros': ('Confira: tudo igual à aberta; o caderno vermelho numa mão, a outra mão vazia no joelho e a caneta azul-turquesa no chão de madeira, na frente dos pés, '
                     f'aparecendo bem. Salve como {IMG89_PEGA}.'),
         'prompt': EDIT_PEGA_89},
        {'titulo': 'A imagem do close da caneta caindo: só o chão de madeira na frente do banco, de perto, SEM caneta (ela cai no clipe seguinte)', 'nome': IMG89_CHAO, 'tipo': 'img',
         'anexar': f'só a {IMG89_T01} (a aberta); SEM a folha (não tem rosto)',
         'quadros': f'Confira: só o chão de madeira, a beirada do banco em cima e a ponta dos pés num canto; nada no chão; nenhum rosto. Salve como {IMG89_CHAO}.',
         'prompt': PROMPT_CHAO_89},
        {'titulo': 'O clipe da caneta caindo (sem fala, uns 4 s): a caneta cai do alto, quica no chão e para', 'nome': CLIP_CAI_89, 'tipo': 'vid', 'duracao': 4,
         'anexar': f'a {IMG89_CHAO}',
         'quadros': ('No Muse, na mesma conversa: anexe a imagem e cole o bloco. Confira de 0,1 em 0,1 s: a caneta CAI de cima, bate no chão e quica; nenhuma mão aparece; '
                     f'ninguém fala. Se sair errado, gere de novo. Salve como {CLIP_CAI_89}.'),
         'prompt': VID_CAI_89},
        {'titulo': 'As mãos (o close do passo a passo, como no v2 de 0:30 a 1:25): o caderno vermelho aberto na mesa, a mão com a caneta; SEM a folha da Nora',
         'nome': IMG_MAOS, 'tipo': 'img', 'anexar': 'NADA (é só a mão; sem a folha e sem as outras imagens)',
         'quadros': ('1 imagem. Confira: a página em branco, só com as linhas (nenhuma letra), a manga preta de crochê com as florzinhas e a pulseira vermelha no pulso, '
                     f'o marca-texto amarelo ao lado, 5 dedos, nenhum rosto. Salve como {IMG_MAOS}.'),
         'prompt': PROMPT_MAOS},
        {'titulo': 'NÃO USE MAIS (01/12 ~02h30): o sol dela saiu pequeno e no alto da página, diferente do círculo do B1; o B2 e o B3 agora começam da imagem que eu devolvo',
         'nome': IMG_SOL, 'tipo': 'img', 'anexar': f'só a {IMG_MAOS}',
         'quadros': (f'1 imagem. Confira: igual à {IMG_MAOS}, só com o solzinho azul no meio da página, sem nenhuma letra dentro nem em volta. Salve como {IMG_SOL}.'),
         'prompt': PROMPT_SOL},
        {'titulo': f'Clipe B1 das mãos (sem fala): ela desenha SÓ o círculo; fica por cima do {tk(i_circ)}',
         'nome': B1, 'tipo': 'vid', 'duracao': 10, 'anexar': f'a {IMG_MAOS}',
         'quadros': ('No Muse, na mesma conversa: anexe a imagem e cole o bloco. ' + CONF_TRACO + f' Salve como {B1} e MANDE PARA MIM no chat do Code: eu confiro quadro a quadro '
                     f'e devolvo a {IMG_CIRC_FIM} (o último quadro dele), a imagem da etapa seguinte.'),
         'prompt': muse_clip(B1, IMG_MAOS, VID_B[B1])},
        {'titulo': f'Clipe dos raios (sem fala): ela desenha os 5 raios, 1 por vez, a partir do fim do B1; fica por cima do {tk(i_raios)}',
         'nome': B1R, 'tipo': 'vid', 'duracao': 10, 'anexar': f'a {IMG_CIRC_FIM} (a imagem que eu devolvo depois do B1; ela é o último quadro do B1)',
         'quadros': ('No Muse, na mesma conversa: anexe a imagem que eu devolvi e cole o bloco. ' + CONF_TRACO + f' Salve como {B1R}. Se errar 2 vezes, pule esta etapa: '
                     'eu corto do círculo direto para o B2, que já começa com o sol pronto (um corte normal de tutorial).'),
         'prompt': muse_clip(B1R, IMG_CIRC_FIM, VID_B[B1R])},
        {'titulo': f'Clipe B2 das mãos (sem fala): o marca-texto em volta da ponta do raio de cima; por cima do {tk(i_ativo)} e do {tk(i_outros)}',
         'nome': B2, 'tipo': 'vid', 'duracao': 10, 'anexar': f'a {IMG_B2_INI} (a imagem que eu devolvo depois dos raios: o último quadro deles)',
         'quadros': (f'Anexe a {IMG_B2_INI} (eu devolvo) e cole o bloco. ' + CONF_TRACO + f' O sol igual ao da imagem do começo ao fim. Salve como {B2} e MANDE PARA MIM: '
                     f'eu devolvo a {IMG_B3_INI} (o último quadro dele), a imagem do B3.'),
         'prompt': muse_clip(B2, IMG_B2_INI, VID_B[B2])},
        {'titulo': f'Clipe B3 das mãos (sem fala): o risco embaixo do sol; por cima do {tk(i_par)}',
         'nome': B3, 'tipo': 'vid', 'duracao': 10, 'anexar': f'a {IMG_B3_INI} (a imagem que eu devolvo depois do B2: o último quadro dele)',
         'quadros': f'Anexe a {IMG_B3_INI} (eu devolvo) e cole o bloco. ' + CONF_TRACO + f' O sol e o contorno amarelo iguais do começo ao fim. Salve como {B3}.',
         'prompt': muse_clip(B3, IMG_B3_INI, VID_B[B3])},
    ]
    P['pre_gancho'] = {'titulo_secao': 'As imagens e os clipes sem fala (no Muse)',
                       'conceito': (f'A cópia de {v["copia"]}. A avatar nova (a nora-v4-blueprint: loira, sardas, olhos castanho-esverdeados) {v["lugar_pt"]}, de {v["roupa_pt"]}. '
                                    f'A abertura é montada como no nora88: ela começa a frase com a caneta na mão ({t_ci}), corta para a caneta caindo no chão (etapa 5) e volta nela '
                                    f'pegando a caneta e recomeçando (T01). O passo a passo ({tk(i_circ)} ao {tk(i_par)}) aparece como no dela: o close das mãos no caderno, com a voz da Nora por cima (eu monto).'),
                       'modo': ('Muse, na conversa da Nora, 1 por vez, na ordem do passo a passo da seção do Muse (mais abaixo). A etapa 1 só com a nora-v4-blueprint; '
                                'as etapas 2 e 3 com a imagem que elas dizem + a folha; a 4 e a 5 sem a folha (não têm rosto); as mãos (6 a 11) sem a folha.'),
                       'etapas': et}
    P['imagens_titulo'] = 'As imagens das falas'
    P['refs'] = [f'{IMG89_PEGA}: o T01 e o {t_fab} (ela pega a caneta)', f'{IMG89}: os outros takes de fala (T02 a T{n:02d}, {t_fval} a {t_fcta}, {t_ci} e {t_cf})',
                 f'{IMG89_CHAO}: o clipe da caneta caindo', f'{IMG_MAOS}: o clipe B1 (o círculo)', f'{IMG_CIRC_FIM} (eu devolvo): o clipe dos raios', f'{IMG_B2_INI} (eu devolvo): o B2', f'{IMG_B3_INI} (eu devolvo): o B3']
    # o PAINEL-MODELO exige que o T01 use a IMAGEM 1: a da caneta no chão é a 1, a de sempre é a 2
    P['imagens'] = [{'rotulo': f'IMAGEM 1 · {IMG89_PEGA}', 'cena': 'a foto aberta com a caneta no chão (etapa 3)', 'anexar': f'a {IMG89_PEGA}'},
                    {'rotulo': f'IMAGEM 2 · {IMG89}', 'cena': 'a de sempre (etapa 1)', 'anexar': f'a {IMG89}'}]
    T = TEXTOS89
    P['roteiro'] = {
        'id': f'{nn}-{v["pref"].upper()}-{DIA[1:]}',
        'titulo': f'{nn} · Insta e Face {v["hora"]} · a 3ª rodada do formato da astróloga, o sol no caderno (o v2, os 5 mil em 1 dia) · {v["lugar_pt"]}, de {v["roupa_pt"]}',
        'duracao_total': 112,
        'descricao_instagram': T['insta'], 'descricao_face': T['face'],
    }

    def rot(i):
        if i < n:
            return tk(i)
        if i < n + nf:
            return f'{tk(i)} (só Face)'
        return f'{tk(i)} (o começo da abertura, {"Insta" if i == n + nf else "só Face"})'
    cenas = list(sufs) + [f[2] for f in face] + [c[2] for c in COMECO89]
    P['videos'] = [{'rotulo': rot(i), 'cena': cenas[i], 'duracao': 10,
                    'primeiro_quadro': ('IMAGEM 1 (' + IMG89_PEGA + ')' if i in col_b else 'IMAGEM 2 (' + IMG89 + ')'), 'acao': '', 'b_roll': '', 'fala': todas_falas[i], 'movimentacao': movs[i], 'arquivo': nomes[i]}
                   for i in range(total)]
    P['texto_tela'] = {'hook': HOOK89, 'hook_comeca': '0,0 s', 'hook_termina': '~4,5 s', 'hook_alt': '', 'extras': []}
    B24.mapa(P)
    m = P['mapa_tela']
    # a tela do v2 (medida no vídeo dela, 30/11 ~16h): o título em 1 linha, branco em negrito com sombra preta e brilho amarelo, no alto, de 0 a ~4,5 s; a legenda
    # amarela (#E3F332) com contorno preto, na altura do peito, o vídeo todo; sem o 222 e o 11:11; sem música (as pausas dela só têm o ruído grave da sala)
    m['estilos'][0] = {'nome': 'Texto no topo (eu ponho)', 'fonte': 'Poppins Bold, em maiúsculas', 'cor': 'branco com sombra preta e brilho amarelo #E9D513 em volta (medidos no vídeo dela)',
                       'tamanho': '1 linha: “IT CAN HAPPEN IN JUST 1 DAY!”', 'contorno': 'sombra preta + brilho amarelo',
                       'obs': 'No alto, de 0 a ~4,5 s, como no v2 (“ACONTECEU EM 1 DIA APENAS!”). O “aconteceu” vira “pode acontecer”: a Nora não conta resultado (regra 2.1).'}
    m['estilos'][1] = {'nome': 'Legenda (eu ponho)', 'fonte': 'Instrument Sans Medium', 'cor': 'amarela #E3F332 (medida no vídeo dela), em minúsculas', 'tamanho': '1 a 3 linhas', 'contorno': 'preto fino',
                       'obs': 'Na altura do peito (~77% da altura), o vídeo todo, também sobre o close das mãos, como no v2.'}
    m['numeros'] = []
    m['regras'][0] = ('A tela igual à do v2: o título branco com brilho amarelo só nos primeiros ~4,5 s, a legenda amarela com contorno preto o vídeo todo, sem o 222 e o 11:11; '
                      f'do {tk(i_circ)} ao {tk(i_par)}, o close das mãos (os clipes B1 a B3) com a voz por baixo; a seta grande só no CTA do story (o nosso acréscimo).')
    P['comentario_fixado'] = {'insta': T['fix_insta'], 'face': T['fix_face'] + B29.FB}
    ct = P['central']
    ct['config'] = B27.config(v_img, total)
    for sc in ct['config']:
        for campo in sc['campos']:
            if campo['campo'].startswith('LIVRE'):
                campo['valor'] = f'colar o texto abaixo (a Nora {v["lugar_pt"]}, de {v["roupa_pt"]}); o mesmo nas 2 colagens'
            elif campo['campo'] == 'Atmosfera / mood':
                campo['valor'] = 'Caloroso e acolhedor'
    config_colagens(ct, IMG89, IMG89_PEGA, len(col_a), len(col_b))
    ct['colagens'] = [{'titulo': (f'{nn}: colagem 1, o corpo e o começo da abertura ({len(col_a)} takes: T02 a T{n:02d}, os 3 só do Face, {t_fval} a {t_fcta}, e o {t_ci} e o {t_cf}, '
                                  f'em que ela começa a frase com a caneta na mão), na {IMG89}'),
                       'fala': ' '.join(todas_falas[i] for i in col_a), 'movimentacao': [movs[i] for i in col_a], 'takes': col_a},
                      {'titulo': f'{nn}: colagem 2, ela pega a caneta e recomeça (2 takes: o T01 no Insta e o {t_fab} no Face), na {IMG89_PEGA}',
                       'fala': ' '.join(todas_falas[i] for i in col_b), 'movimentacao': [movs[i] for i in col_b], 'takes': col_b}]
    ct['conferir'] = (f'Conferir em cada take: o rosto da folha nova (loira, sardas), os olhos castanho-esverdeados, de {v["roupa_pt"]}, {v["lugar_pt"]}; ela fala uma vez só, '
                      'com o caderno vermelho, e diz os números por extenso.')
    ag = copy.deepcopy(ct['agente'])
    ag['imagem'] = IMG89
    velho = 'Name each clip with its prompt number (01, 02, 03 and so on).'
    assert velho in ag['aviso']
    base = ag['aviso']
    fim_regra = (' Each clip says only the words of its own Prompt, once: never words from the previous or the next Prompt, never a sentence twice; '
                 'if the words end before the clip ends, she stays silent.')
    # 30/11 ~23h05 (o aluno: "duas colagens na central, com dois avisos ao Muse"), como no nora88: um aviso por colagem, cada um com os nomes dos arquivos dela
    aviso_1 = base.replace(velho, 'Name each clip with exactly this file name, so the downloaded file already has it: '
                           + ', '.join(f'Prompt {k + 1} = {nomes[i]}' for k, i in enumerate(col_a)) + '.') + fim_regra
    aviso_2 = base.replace(velho, 'This batch has only 2 prompts: generate each one ONCE, as two separate clips, and name them exactly: '
                           + ', '.join(f'Prompt {k + 1} = {nomes[i]}' for k, i in enumerate(col_b)) + '.') + fim_regra + (
        ' In these 2 clips the pen is already lying on the floor at the start: she does not drop or throw anything. Keep the wide framing of the attached '
        'image (her whole body and the wooden floor visible) and ignore the words "from the waist up" in the text; no zoom and no cut. '
        'She says "Oops" while she bends down and picks up the pen, and says the rest of her line only after she sits back up.')
    ag['aviso'] = aviso_1
    ag['avisos'] = [
        {'titulo': f'AVISO DA COLAGEM 1 (o corpo e o começo: T02 a T{n:02d}, {t_fval} a {t_fcta}, {t_ci} e {t_cf})', 'tag': 'cole antes do bloco da Central da colagem 1', 'imagem': IMG89, 'texto': aviso_1},
        {'titulo': f'AVISO DA COLAGEM 2 (a caneta: o T01 e o {t_fab})', 'tag': 'cole antes do bloco da Central da colagem 2', 'imagem': IMG89_PEGA, 'texto': aviso_2},
    ]
    lista = ' · '.join(f'{tk(i)} começa em “{" ".join(f.split()[:5])}…” → {nomes[i]}' for i, f in enumerate(todas_falas))
    msg = ('“Now generate the remaining prompts from my previous message, exactly as written, in the same order, using the attached image as the first '
           'frame of every clip, and name each clip with exactly this file name: ' + ', '.join(f'Prompt {k + 1} = {nomes[i]}' for k, i in enumerate(col_a) if k >= 6) + '.”')
    ag['passos'] = [
        (f'A IMAGEM DAS FALAS: na seção “As imagens e os clipes sem fala”, lá em cima, a etapa 1 → salve como {IMG89}.'),
        (f'COLAGEM 1 ({len(col_a)} takes: o corpo, do T02 ao T{n:02d}, os 3 só do Face, {t_fval} a {t_fcta}, e o {t_ci} e o {t_cf}, em que ela começa a frase com a caneta na mão). '
         f'Na Central: preencha os campos como na seção da Central e cole a fala e a movimentação da “Colagem 1 de 2”. Confira: {len(col_a)} takes. '
         f'No Muse: anexe a {IMG89} + o AVISO DA COLAGEM 1 + o “COPIAR TUDO JUNTO” da colagem 1. O Muse gera 5 ou 6 por vez; depois dos primeiros, mande na mesma conversa, '
         f'com a mesma imagem: {msg} Repita até sair o {t_cf}.'),
        (f'A QUEDA (sem a Central), na seção “As imagens e os clipes sem fala”, lá em cima, nas etapas 2 a 5, cada uma com o prompt dela e o que anexar: '
         f'(2) a foto aberta → salve como {IMG89_T01}; (3) a caneta no chão → {IMG89_PEGA}; (4) o chão de perto, sem caneta → {IMG89_CHAO}; (5) o clipe da caneta caindo → {CLIP_CAI_89}.'),
        (f'COLAGEM 2 (2 takes: ela vê a caneta no chão, pega e recomeça; o T01 é do Insta e o {t_fab}, do Face, sem os dólares). Na Central: os mesmos campos; cole a fala e as 2 linhas '
         f'de movimentação da “Colagem 2 de 2”. Confira: 2 takes. No Muse: anexe a {IMG89_PEGA} (a da caneta no chão) + o AVISO DA COLAGEM 2 + o “COPIAR TUDO JUNTO” da colagem 2. '
         f'Saem {nomes[0]} e {nomes[n]}.'),
        (f'Confira de 0,1 em 0,1 s o clipe da caneta caindo (a caneta cai de cima e quica, sem mão) e os 2 takes da colagem 2 (ela vê a caneta no chão, diz “oops”, '
         'abaixa, pega, senta e só então fala a frase, sem pulo de enquadramento). Se errar, gere de novo; se errar 2 vezes, me avise.'),
        (f'AS MÃOS (por último, sem a Central), na seção das imagens e dos clipes, nas etapas 6 a 11, uma por vez, cada uma com a imagem que ela diz: '
         f'(6) {IMG_MAOS}; (7) não use mais; (8) {B1}, só o círculo: mande para mim e espere a {IMG_CIRC_FIM}; (9) {B1R}, com a imagem que eu devolvi: mande para mim '
         f'e espere a {IMG_B2_INI}; (10) {B2}, com ela: mande para mim e espere a {IMG_B3_INI}; (11) {B3}, com ela. Cada um começa do último quadro do anterior, '
         'para o sol não mudar entre um corte e outro. Em todos: todo traço tem de sair da ponta da caneta; '
         'se algum aparecer sozinho, gere de novo do zero (nunca peça para “arrumar”).'),
        f'Confira os nomes ao baixar (o site põe “media-generation-” na frente e um código no fim; pode deixar). Se algum vier com nome aleatório, ouça o começo e renomeie: {lista}.',
        (f'Confira cada take: o rosto da folha nova (loira, sardas); os olhos castanho-esverdeados (iguais em todos); {v["roupa_pt"]}; o caderno vermelho; '
         'ela fala uma vez só e fecha a boca no fim. Se o Muse recusar: “Generate prompt X again, exactly as written.” Se a voz de algum take sair diferente, '
         'gere aquele de novo pedindo “exactly the same voice as the other clips of this video”. Se aparecer o erro de limite do dia, me avise com quantos saíram.'),
    ]
    ag['titulo'] = 'No Muse: 2 colagens, cada uma com o seu aviso'
    ag['intro'] = (f'No Muse, na mesma conversa da Nora (a voz). 2 colagens da Central, cada uma com o seu aviso: a colagem 1, o corpo e o começo da abertura, com a {IMG89} '
                   f'({len(col_a)} clipes); a colagem 2, ela pegando a caneta e recomeçando, com a {IMG89_PEGA} (2 clipes). A queda (3 imagens e 1 clipe sem fala) e as mãos '
                   '(2 imagens e 3 clipes sem fala) ficam na seção das imagens, lá em cima.')
    ct['agente'] = ag
    fora = f'o T01, o {t_fab}, o {t_ci} e o {t_cf}'
    P['silencio'] = {
        'intro': (f'Arraste na “M2M FusionZ” todos os takes de fala MENOS os 4 da abertura ({fora}: a FusionZ cortaria o pegar a caneta, porque é silêncio). Ela junta pela ordem do nome, '
                  f'então os 3 só do Face ({t_fval} a {t_fcta}) ficam no fim. Sai 1 arquivo só. “Zoom nos cortes” = DESLIGADO. Os 4 da abertura, o clipe da caneta caindo e os 3 clipes das mãos '
                  'NÃO entram na FusionZ: você me manda como saíram do Muse, junto com o montado.'),
        'nome': f'{nn}-cortado', 'juntar': 'LIGADO', 'transicao': 'Corte seco', 'ordem': f'T02 a {t_fcta}, sem o {t_fab} (os 3 últimos são os do Face)',
        'depois': [f'Suba os {total - 4} takes (todos menos {fora}) e espere a Prévia.', f'Confira a primeira palavra do T02 e a última do {t_fcta}.',
                   'Se um corte comeu o fim de uma palavra, arraste a borda dele ou suba a margem de respiro.', f'Clique em Cortar e baixar e salve como {nn}-cortado.'],
    }
    como = (f'INSTA ({nn}-final): a abertura montada aqui (o começo do {t_ci} até “How to manifest five thousand”, o close da caneta caindo e o T01, em que ela pega a caneta e '
            f'recomeça) + T02 ao T{n:02d}, na ordem. FACE ({nn}-final-FACE): a abertura montada do mesmo jeito, sem os dólares (o começo do {t_cf} até “How to make”, a caneta caindo '
            f'e o {t_fab}) + {tk(1)} ao {tk(i_circ)} + {t_fval} (os raios e o que ela quer, sem o valor) + {tk(i_ativo)} + {t_fout} (os outros pedidos, sem os valores) + '
            f'{tk(i_par)} ao {tk(i_cta - 1)} + {tk(i_perfil - 1)} + {t_fcta} (o comentário). Ficam fora do Face: o T01, o {t_ci}, o {tk(i_valor)} e o {tk(i_outros)} (os dólares; regra 4.1), '
            f'o CTA do story ({tk(i_cta)} e {tk(i_cta + 1)}) e o {tk(i_perfil)} (“on my profile”). Nos 2: do {tk(i_circ)} ao {tk(i_par)}, eu ponho o close das mãos (o círculo, os raios, o marca-texto e o risco) por cima, '
            'com a voz dos takes por baixo, e acelero o vídeo para ~1,15x sem mudar o tom da voz (no nora87 a Nora falou ~150 palavras por minuto; a astróloga fala ~190 a 216).')
    P['edicao_linha'] = [
        {'quando': 'O que vai em cada vídeo', 'texto': f'Você monta 1 arquivo só, com os {total - 4} takes de fala. A abertura, os 2 vídeos (Insta e Face) e o close das mãos eu faço aqui.', 'como': como},
        {'quando': 'A. Antes de tudo', 'texto': f'Projeto novo no CapCut com o {nn}-cortado',
         'como': 'Começa no T02 (a abertura com a caneta caindo eu monto e ponho na frente), sem gancho. Os takes só do Face ficam no fim, como vieram da FusionZ.'},
        {'quando': '1. Do começo ao fim', 'texto': 'SEM música (como no v2)', 'como': 'Medi o áudio do vídeo dela: nas pausas só tem o ruído grave da sala, sem música. Deixe só o som dos takes. Sem riser (regra 12.4).'},
        {'quando': f'2. Exportar e me mandar {v["prazo"]}', 'texto': (f'Exporte SEM nenhum texto e mande aqui no chat do Code, junto com os 4 da abertura ({fora}), o clipe da caneta caindo '
                                                                     f'({CLIP_CAI_89}) e os 4 clipes das mãos ({B1}, {B1R}, {B2} e {B3}), como saíram do Muse'),
         'como': f'1080×1920, nome {nn}-montado (acima de 30 MB, link do Drive; os outros 9 arquivos na mesma pasta). Eu devolvo em ~20 min os 2 prontos: o {nn}-final (Insta) e o {nn}-final-FACE.'},
    ]
    P['story'] = {'ja_postado': True, 'nota': STORY_0112}
    P['pecas'] = {
        'titulo_decisao': 'Resumo',
        'lista': ([{'nome': IMG89, 'tipo': 'imagem das falas', 'status': 'gerar', 'onde': 'No Muse (etapa 1).', 'descricao': 'a sala com a janela e o mar, o cardigã preto de crochê, o caderno vermelho'},
                   {'nome': IMG89_T01, 'tipo': 'imagem da queda', 'status': 'gerar', 'onde': 'No Muse (etapa 2).', 'descricao': 'a mesma, mais aberta, com o chão de madeira'},
                   {'nome': IMG89_PEGA, 'tipo': 'imagem da queda', 'status': 'gerar', 'onde': 'No Muse (etapa 3).', 'descricao': 'a aberta, com a caneta no chão'},
                   {'nome': IMG89_CHAO, 'tipo': 'imagem da queda', 'status': 'gerar', 'onde': 'No Muse (etapa 4).', 'descricao': 'o chão de perto, sem caneta'},
                   {'nome': IMG_MAOS, 'tipo': 'imagem das mãos', 'status': 'gerar', 'onde': 'No Muse (etapa 6), sem a folha.', 'descricao': 'o caderno vermelho aberto na toalhinha de renda, a mão com a caneta'},
                   {'nome': IMG_SOL, 'tipo': 'imagem das mãos', 'status': 'gerar', 'onde': 'Não use mais (etapa 7).', 'descricao': 'saiu com o sol diferente do círculo do B1'}]
                  + [{'nome': nomes[i], 'tipo': ('take' if i < n else 'take do Face' if i < n + nf else 'take do começo'), 'status': 'gerar', 'descricao': f'“{todas_falas[i]}”'} for i in range(total)]
                  + [{'nome': CLIP_CAI_89, 'tipo': 'clipe sem fala', 'status': 'gerar', 'descricao': 'a caneta cai do alto, quica no chão e para'}]
                  + [{'nome': b, 'tipo': 'clipe sem fala', 'status': 'gerar', 'descricao': DESC_B[b]} for b in (B1, B1R, B2, B3)]),
        'decisao': [
            ('O QUE ESTE VÍDEO TESTA: a 3ª rodada do formato da astróloga (o nora87 foi a 1ª, o nora88 a 2ª), agora com a cópia do v2: o close das mãos fazendo o passo a '
             f'passo ({tk(i_circ)} ao {tk(i_par)}, ~30 s), que o nora87 e o nora88 não têm, e um vídeo mais curto (~1:50; o dela tem 2:23). A medida: os salvos e os '
             'compartilhamentos, a % aos 30 e aos 60 s (o trecho das mãos), as visitas ao perfil e os cliques, contra o nora87 e o nora88.'),
            (f'{n} takes no Insta ({palavras} palavras, ~1:50, ~1:36 depois de acelerar para ~1,15x) + {nf} só do Face + {nc} do começo da abertura = {total} clipes de fala no Muse, '
             '6 imagens e 4 clipes sem fala (a caneta caindo e as 3 mãos). '
             'Saem: o resultado dela e o print do banco (os 5 mil no mesmo dia; regra 2.1: na boca da Nora vira prova inventada), o Joe Dispenza e a Camila Azambuja (pessoas reais) '
             'e o ritual coletivo dela (vira o CTA do story). O título “ACONTECEU EM 1 DIA APENAS!” vira “IT CAN HAPPEN IN JUST 1 DAY!”. O fim dela (a próxima carta) aponta para o nora87, '
             'que já está no perfil. Nenhuma letra na página do caderno (o texto feito por IA sai torto): a palavra, os valores e as frases ficam na fala e na legenda.'),
            (f'Insta e Face {v["hora"]}. No Face: abre com o {t_cf} e o {t_fab} (sem os dólares) e termina no 1º comentário; sem os valores e sem o CTA do story (regra 4.1). '
             'A TELA E O SOM IGUAIS AOS DO V2: o título branco com brilho amarelo nos primeiros ~4,5 s, a legenda amarela com contorno preto o vídeo todo, sem o 222 e o 11:11, '
             'sem música; a seta grande só no CTA do story.'),
            ('O QUE MUDOU PELO NORA87 (Insta: 68,3% pularam no começo, a maior taxa dos falados desde o nora78; Face: 2,5% aos 20 s): a Nora abre já segurando o caderno vermelho junto do rosto (no nora87 ela não tinha nada nas mãos), a 1ª frase começa direto no assunto (“How to manifest…”), o título aparece inteiro no 1º quadro e eu acelero para ~1,15x. '
             'E A IDEIA SUA (de uma tarologa que derruba a piranha do cabelo, abaixa, pega e segue falando), montada como no nora88, porque o Muse não fez a caneta cair sem querer em 3 tentativas '
             f'(ela pôs no chão, ela jogou): ela começa “How to manifest five thousand…” com a caneta na mão (o {t_ci}), corta para o close da caneta caindo e quicando no chão, e volta nela vendo a caneta, '
             'dizendo “oops”, abaixando, pegando e recomeçando a frase (o T01). Se o nora88 mostrar que a montagem não funciona, eu mudo os 2. A CHECAGEM DO TAKE 1: a pergunta fica na cabeça de quem vê (“que técnica é essa?”), como no dela; o gancho visual, escrito e falado juntos (o caderno vermelho, '
             'o título “IT CAN HAPPEN IN JUST 1 DAY!” e a fala); formato que já viralizou: o v2 da @raissazan (mais de 400 mil views), do mesmo tutorial do v1 (431 mil).'),
        ],
    }
    P['ordem'] = ['pecas', 'prehook', 'central', 'cenas', 'agente', 'silencio', 'textotela', 'story', 'descricao', 'comentario', 'respostasface']
    return P, n, palavras


if __name__ == '__main__':
    # 11/12 (o pente fino; o aluno: "Fazer as 2 travas"): os vídeos deste gerador já foram ao ar, e os painéis estão em arquivo/paineis/.
    # Rodado, ele gravaria painéis antigos na raiz. Ele segue só como biblioteca dos geradores novos.
    raise SystemExit('11/12: gerador antigo, travado; os painéis de hoje saem do arquivo/paineis/scripts/dia-0812/build_muse_0812.py')
    s3 = importlib.util.spec_from_file_location('b3011', R / 'arquivo/paineis/scripts/dia-3011/build_dia_3011.py')
    B30 = importlib.util.module_from_spec(s3); s3.loader.exec_module(B30)
    s4 = importlib.util.spec_from_file_location('b88', R / 'arquivo/paineis/scripts/dia-3011/build_nora88.py')
    B88 = importlib.util.module_from_spec(s4); s4.loader.exec_module(B88)
    usados = ({t['fix_face'] for t in B27.TEXTOS.values()} | {t['fix_face'] for t in B29.TEXTOS.values()} | {B30.TEXTOS87['fix_face'], B88.TEXTOS88['fix_face']})
    assert TEXTOS89['fix_face'] not in usados
    P, n, pal = montar89()
    print('nora89', n, 'takes,', pal, 'palavras')
    for i, f in enumerate(FALA_89):
        print(f'  T{i + 1:02d} ({len(f.split())}) {f}')
    for j, (f, _, s_) in enumerate(FACE89 + COMECO89):
        print(f'  T{n + j + 1:02d} {s_} ({len(f.split())}) {f}')
    B27.salvar(P, 'nora89', 'Painel nora89 · o sol no caderno (a cópia do v2 da astróloga) · 30/11')
