# Painel do nora88 (30/11/2026): a cópia do v3 da astróloga brasileira (@raissazan), "ÚLTIMA Carta mágica do ano para realizar TUDO" (2:50),
# postado por ela em 30/11 ~11h (`referencias-virais/2026-11-30-astrologa/LEIA.md`, seção v3). O "pode montar" e a roupa e o cômodo iguais aos dela (30/11 ~16h15: a roupa em outra cor e a parede pêssego-clara, para não repetir as cores do nora87):
# o aluno, 30/11 ~13h45 ("1- pode / 2- sim, iguais"). O v3 entra no lugar do v2 (o caderno dos 5 mil). Feito a partir do build_dia_3011.py (o nora87).
# Uso (raiz): python3 -I arquivo/paineis/scripts/dia-3011/build_nora88.py
import json, copy, re, pathlib, importlib.util

R = pathlib.Path(__file__).resolve().parents[4]
s = importlib.util.spec_from_file_location('b2911', R / 'arquivo/paineis/scripts/dia-2911/build_dia_2911.py')
B29 = importlib.util.module_from_spec(s); s.loader.exec_module(B29)
B27, B23, B24 = B29.B27, B29.B23, B29.B24
DIA = 'd3011'
FOLHA = B29.FOLHA

# ---------------- a fala do nora88 (os blocos do v3, na mesma ordem) ----------------
# v3, 0 a 12 s: o gancho ("a última carta mágica de 2026… que realiza"); 12 a 21 s: dezembro ainda começando, para um 2027 melhor; 21 a 30 s: o papel
# ou o caderninho e o título "dezembro de 2026"; 30 a 49 s: agradecer o ano inteiro (as oportunidades, o dinheiro, as conquistas, o quanto evoluiu); 49 a 72 s:
# os exemplos do que escrever como se já tivesse acontecido (a maior venda, os valores, o carro); 72 a 98 s: a emoção junto (o Joe Dispenza sai: pessoa
# real), a mente que materializa o negativo, "100% responsáveis"; 98 a 107 s: do seu jeito; 107 a 124 s: a frase de fechamento; 124 a 137 s: mentalizar e
# o próximo passo; 137 a 146 s: ler no dia 31 (o "eu amo acompanhar… quantos pedidos foram abençoados" sai: soa como resultado de clientes); 146 a 170 s:
# o CTA dela no portal 12/12 vira o CTA do story, com o 12/12. Sem dois-pontos na fala: o Muse leu ":" como "brief pause" no nora87 (LICOES, 30/11).
# Os exemplos de dinheiro ficam em frases separadas, para o corte do Face sair limpo.
FRASES_88 = [
    # 30/11 ~17h00 (o aluno: "quero que a caneta caia… no chão e ela agache e pegue… mostrando, ela baixando, pegando e voltando a falar. Tudo no take 1"):
    # ela começa a frase, a caneta cai, ela diz "oops", abaixa, pega e recomeça; o T01 tem imagem própria, com o chão de madeira aparecendo.
    # 30/11 ~17h40: em 3 tentativas o Muse não fez a caneta cair "sem querer" (ela pôs no chão, ela jogou). A queda vira montagem: o começo do T01 que o
    # aluno já gerou ("Let's write the last…", com a caneta na mão) + um close da caneta caindo no chão (clipe sem fala) + este T01 novo, que começa com
    # a caneta já no chão: ela vê, diz "oops", abaixa, pega e recomeça. O abaixar e pegar o Muse fez bem no T23 de 17h20.
    "Oops. Okay, let's write the last magic letter of twenty twenty-six.",
    "It's the letter that makes so many things come true, and at the end, I'll give you the exact words to use.",   # 30/11 16h33: re-gancho (nora87: 35% aos 3 s, 13% aos 8 s)
    "December just started, so there's still time to put so much into it and start twenty twenty-seven strong.",
    "Grab a piece of paper, or like I always say, your little manifestation notebook.",
    "At the top, write December twenty twenty-six.",
    "And start the letter by thanking the universe for the amazing year you had, not just the month.",
    "Thank it for an incredible year.",
    "Write that the opportunities showed up, that everything fell into place, and how much you grew.",
    "Write that the cash came in, and so did the wins.",
    "Then start writing as if you already manifested so much in December.",
    "So you write, thank you, Universe.",
    "In December, I closed my biggest sale ever, and I hit record numbers.",
    "You can even write the exact amount.",
    "So many opportunities came my way.",
    "I finally got the car I've wanted all year.",
    "Keep going, and get specific.",
    "When we manifest something, we need to put emotion into it.",
    "We have to feel it, like it's already happening.",
    "If we knew how often our minds manifest the negative, we'd be so much gentler with ourselves, and think positive.",
    "Because we're one hundred percent responsible for everything that happens to us.",
    "Write your letter the way you feel it, the way it resonates with you.",
    "The way you want the last month of the year to play out.",
    "And at the end, you write this.",
    "Universe, thank you for all the blessings I received in twenty twenty-six.",
    "I'm closing this chapter with gratitude, prosperity and love, and I'm open to even bigger possibilities.",
    "Love, and then your full name.",
    "When you're done, visualize it, let yourself feel happy, and feel your year wrapping up in the most beautiful way.",
    "Then think about what you can do right now to get closer to the version of you that you've been dreaming of.",
    "And on New Year's Eve, read this letter again.",
    "You'll see how much came true.",
    "And before December twelfth, the last portal of the year, tap my profile picture and check my story.",
    "There's a quick, free reading there that shows what twenty twenty-seven is already holding for you.",
]
# 30/11 ~16h30: o texto passado para o inglês dos EUA (o aluno: "as palavras, são de americanas mesmo?"; a dica do Caio1094 de 16/11: cash,
# bills, rent, paycheck e as datas dos EUA): "cash" no lugar de "money", "New Year's Eve" no lugar de "the thirty-first", "Love," para assinar,
# "closing this chapter", "get specific", "play out", e as frases que soavam traduzidas.
FALA_88 = B29.empacotar(FRASES_88)
GESTOS_88 = [
    # 30/11 ~16h37, a ideia do aluno (um vídeo de uma tarologa: ela derruba uma piranha de cabelo, pega e segue falando): a caneta cai no T01
    'she glances down at the blue pen lying on the light wooden floor in front of her feet with a small embarrassed laugh, bends down, picks the pen up from the floor and sits back up on the edge of the bed, then looks into the lens and finishes her line',
    'she taps the cover of the notebook with the pen and gives a small knowing smile',
    'she lowers the notebook to her lap and gestures with the pen hand at collarbone height with an encouraging look',
    'she opens the notebook on her lap, looks down and writes a short line on the first page, then looks back up at the lens',
    'she looks into the lens with a warm, grateful look, one hand pressed softly over her heart',
    'she nods slowly with a soft smile, then gestures with her open hand at collarbone height, counting softly on her fingers',
    'she smiles widely and gives a small, excited shrug',
    'she looks down and writes on the open page, then looks up at the lens with a soft smile',
    'she points the pen at the page with an eager look, then looks back at the lens',
    'she writes another short line, then raises her eyebrows with a happy look',
    'she places one hand flat over her heart with a sincere, emotional look',
    'she shakes her head gently with a caring look, both hands open at collarbone height',
    'she gives one slow, serious nod',
    'she tilts her head with a gentle smile, the pen hand moving in a small circle at collarbone height',
    'she lifts the notebook slightly toward the lens, the page turned toward her, with a calm look',
    'she looks down at the open notebook and reads from it with a soft, grateful look',
    'she keeps reading from the page with a calm, peaceful smile, then looks up at the lens',
    'she closes her eyes for a moment with a happy, peaceful smile, then opens them',
    'she gestures forward with the pen at collarbone height with an encouraging, serious look',
    'she closes the notebook and holds it close at collarbone height with a confident smile',
    'she leans in slightly toward the lens with an inviting look, pointing down toward the lower left corner of the frame for a moment',
    'she gives one warm nod with a hopeful, bright look, the notebook resting on her lap',
]
assert len(FALA_88) == len(GESTOS_88), (len(FALA_88), FALA_88)
SUF_88 = ['pega-a-caneta', 'a-carta-que-realiza', 'dezembro-comecou', 'papel-titulo', 'agradecer-o-ano', 'ano-incrivel-oportunidades',
          'dinheiro', 'como-se-ja', 'exemplo-venda', 'oportunidades-carro', 'emocao', 'mente-negativo', 'responsavel', 'do-seu-jeito', 'fim-do-ano',
          'gratidao-2026', 'encerro-o-capitulo', 'visualizar', 'proximo-passo', 'vespera-de-ano-novo', 'cta-story', 'leitura-free']
assert len(SUF_88) == len(FALA_88)
# os 2 só do Face (regras 4.1 a 4.3): a abertura gerada de novo (outro arquivo) e o fim no 1º comentário, com o portal 12/12 dela
FACE88_ABRE = FRASES_88[0]   # o Face abre com o mesmo pedaço, gerado 2 vezes (outro arquivo: regra 4.2)
G_FACE88_ABRE = GESTOS_88[0]
FACE88_CTA = "And before December twelfth, the last portal of the year, check the first comment below. I left you a quick reading there."
G_FACE88_CTA = 'she glances down toward the bottom of the frame with a warm, encouraging smile, then back at the lens'

# ---------------- a cena: o cômodo do v3, a roupa dela em outra cor e a bandeira pequena (30/11 ~16h30: "pode voltar a bandeira, mas pequena, sem chamar tanto a atençao") ----------------
SEG88 = ('she holds a dark navy notebook covered with tiny gold stars and moons, with no text and no logo, and a blue pen, at collarbone height or on her lap, '
         'never covering her face; the pages show only faint, blurred handwriting lines, never readable text')
IMG88 = f'{DIA}-manta-florida-IMG'
V88 = dict(
    hora='à 0h00 de 01/12 (ou até a tarde de 01/12; a fala diz “December just started”)', prazo='até ~23h30 de 30/11', pref='florida',
    roupa_pt='regata verde-sálvia canelada e calça creme, com uma pulseira fina de fio vermelho', obj_pt='o caderno azul-escuro com estrelas e luas e uma caneta azul, desde o 1º quadro',
    lugar_pt='sentada de pernas cruzadas sobre uma manta florida rosa, na frente de uma janela com cortina branca fina, com a parede pêssego-clara e um filtro dos sonhos branco nela, de dia, com uma bandeira dos EUA pequena num quadro, discreta, no canto da parede',
    roupa='her plain sage-green ribbed sleeveless tank top and plain cream pants, with no logo, and a thin red string bracelet on one wrist',
    cena=('Casual real video in natural daylight: she sits on a bed covered with a pink floral quilt; behind her a big window with sheer white '
          'curtains and soft daylight coming through; a small white dreamcatcher hangs on the soft light peach wall beside the window; a small framed American flag, about the size of a sheet of paper, hangs low on the same wall at the edge of the frame; a warm wooden slatted ceiling at the '
          "top; filmed from a static camera about an arm's length in front of her at eye level, slightly above, looking exactly like a real phone video. "),
    cam="the camera stays static about an arm's length in front of her at eye level, slightly above, with an unchanged framing",
    segura=SEG88,
    objeto='the starry notebook and the blue pen',
    som='quiet bedroom sound in the daytime', lugar_en='on her bed with the pink floral quilt', luz='soft natural daylight through sheer white curtains',
    free=True, fix_muse=True,
    copia=('o v3 da @raissazan (postado por ela em 30/11): a selfie sentada na manta florida, com a roupa dela em outra cor (para não repetir o nora87), com o caderno de estrelas e a caneta '
           'na mão desde o 1º quadro, o tutorial da última carta do ano, na ordem dos blocos dela'),
)
PROMPT_IMG88 = B29.pmuse(
    "RAW photo taken in natural daylight from about an arm's length in front of her at eye level, slightly above (no phone, phone stand or tripod visible): "
    'she sits cross-legged on a bed covered with a pink floral quilt; behind her a big window with sheer white curtains and soft daylight coming through; '
    'a small white dreamcatcher hangs on the soft light peach wall beside the window; a small framed American flag, about the size of a sheet of paper, hangs low on the same wall at the edge of the frame, never behind her head; a warm wooden slatted ceiling at the top of the frame; she wears a plain sage-green '
    'ribbed sleeveless tank top and plain cream pants, with no logo, and a thin red string bracelet on one wrist; she holds a dark navy notebook covered with tiny '
    'gold stars and moons (no text, no logo) close to her collarbone in one hand and a blue pen in the other; framed from the waist up, her face in the upper middle of '
    'the image, looking straight into the camera with a warm, excited look and her lips closed; never covering her face;')

# 30/11 ~16h45 (o aluno, com a imagem gerada: "nao gostei da combinação de cores da roupa, com o cenario"): a roupa vira verde-sálvia e creme; para quem já
# gerou a imagem, a edição troca só a roupa.
EDIT_ROUPA88 = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached images are: first, the approved photo of this woman in this scene; second, '
                'her character sheet. Keep exactly ' + B29.DESC_V4 + '. Keep everything else exactly the same as in the first image: her face, hair, pose, hands, the '
                'starry notebook, the pen, the bed, the pink floral quilt, the window, the peach wall, the dreamcatcher, the small framed flag and the light. Change only '
                'her clothes: she now wears a plain sage-green ribbed sleeveless tank top and plain cream pants, with no logo; the thin red string bracelet stays on '
                'her wrist. ' + B29.FIM)
B29._ok(EDIT_ROUPA88)

# 30/11 ~17h00: a imagem do T01 e do T23 (a caneta caindo no chão): a mesma foto, mais aberta, ela sentada na beirada da cama, o chão de madeira aparecendo.
IMG88_T01 = f'{DIA}-florida-IMG-T01-chao'
EDIT_T01_88 = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached images are: first, the approved photo of this woman in this scene; second, '
               'her character sheet. Keep exactly ' + B29.DESC_V4 + '. Keep the same woman, the same clothes (the sage-green ribbed tank top, the cream pants and the '
               'thin red string bracelet), the same starry notebook and blue pen, and the same room: the bed with the pink floral quilt, the window with sheer white '
               'curtains, the peach wall, the dreamcatcher, the small framed flag and the same daylight. Change only this: she now sits on the front edge of the bed with '
               'her bare feet flat on a light wooden floor, and the camera is a little farther back and a little lower, so she is framed from the top of her head down to '
               'her feet and the wooden floor in front of the bed is clearly visible in the bottom part of the image; she holds the notebook beside her face with one hand '
               'and the blue pen in the other hand, looking straight into the camera with a warm, excited look and her lips closed. ' + B29.FIM)
B29._ok(EDIT_T01_88)
IMG88_PEGA = f'{DIA}-florida-IMG-caneta-no-chao'
EDIT_PEGA_88 = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached images are: first, the approved wide photo of this woman sitting on the edge '
                'of the bed; second, her character sheet. Keep exactly ' + B29.DESC_V4 + '. Keep everything else exactly the same: the same woman, clothes, notebook, '
                'room, framing and light. Change only this: her right hand is now empty and resting on her knee, and the blue pen lies on the light wooden floor just '
                'in front of her bare feet, clearly visible; she glances down at the pen with a small surprised smile and her lips closed. ' + B29.FIM)
B29._ok(EDIT_PEGA_88)
IMG88_CHAO = f'{DIA}-florida-IMG-chao-close'
PROMPT_CHAO_88 = ('Generate exactly ONE photorealistic vertical 9:16 image. The attached image is the approved wide photo of this bedroom. Show only a close-up, '
                  'seen from slightly above, of the light wooden floor right in front of the bed: the lower edge of the pink floral quilt at the top of the frame '
                  'and the tips of her bare toes in one bottom corner, nothing on the floor, the same warm daylight; no face; no text, no letters and no logo.')
B29._ok(PROMPT_CHAO_88)
CLIP_CAI_88 = f'{DIA}-florida-CANETA-cai'
VID_CAI_88 = ('Generate exactly ONE video clip, only one version, vertical 9:16, about 4 seconds, using the attached image (' + IMG88_CHAO + ') as the first frame. '
              'No one speaks and there is no music. Name it ' + CLIP_CAI_88 + '. Close-up, the camera completely still: a blue ballpoint pen falls into the frame '
              'from above, hits the light wooden floor, bounces once and rolls to a stop near her toes. No hand appears. Sound: the quiet room and the click of the '
              'pen on the wooden floor.')
B29._ok(VID_CAI_88)

# A legenda do post: a do v3 não veio (o post tinha ~2 h); vai no mesmo jeito da do nora87, com o fechamento da carta, que é o motivo para salvar.
# O pedido de comentário muda a cada post (o nora87 pediu ✍️): aqui, 💌. No Face, sem pedido.
TEXTOS88 = dict(
    insta=("The last magic letter of 2026 ✍️ December just started, and there's still time to write yours tonight.\n\n"
           "Start by thanking the universe for the whole year, then write December as if it already happened. Close it with this: "
           "“Universe, thank you for all the blessings I received in 2026. I'm closing this chapter with gratitude, prosperity and love, and I'm open to even bigger possibilities.”\n\n"
           "Read it again on New Year's Eve. You'll see how much came true.\n\n"
           "Comment 💌 when your letter is done. Your private reading is waiting in my story 🔮\n\n"
           "#manifestation #scripting #lawofattraction #2027 #newyear"),
    face=("The last magic letter of 2026 ✍️ Start by thanking the universe for the whole year, then write December as if it already happened. "
          "Read it again on New Year's Eve.\n\nYour reading is waiting in the first comment 🔮\n#manifestation #2027 #scripting"),
    fix_insta='Read it again on New Year’s Eve ✍️ and tap my profile picture above, your 2027 reading is in my story',
    fix_face='Before the last portal of the year, your 2027 reading is right here 🔮 👉 ',
)
HOOK88 = 'The LAST magic letter of the year to make EVERYTHING come true'


def montar88():
    nn, v = 'nora88', V88
    fala, gestos, sufs = list(FALA_88), list(GESTOS_88), list(SUF_88)
    face = [(FACE88_ABRE, G_FACE88_ABRE, 'FACE-pega-a-caneta'), (FACE88_CTA, G_FACE88_CTA, 'FACE-cta-comentario')]
    n, nf = len(fala), len(face)
    todas_falas = fala + [f for f, _, _ in face]
    todos_gestos = gestos + [g for _, g, _ in face]
    col_a = list(range(1, n)) + [n + 1]   # o corpo, na imagem de sempre
    col_b = [0]                           # o pedaço 3 (pega a caneta), na imagem da caneta no chão; gerado 2 vezes (o T01 e o T23)
    for col in (col_a, col_b):
        B27.conferir(v, [todas_falas[i] for i in col], [todos_gestos[i] for i in col])
    for i in range(n + nf):
        fw = re.findall(r"[a-z']+", todas_falas[i].lower()); mw = re.findall(r"[a-z']+", B27.mov(v, todos_gestos[i]).lower())
        sobra = (set(zip(fw, fw[1:])) & set(zip(mw, mw[1:]))) - B27.COMUNS - B27.EXTRA
        assert not sobra, (i + 1, sobra)
    nomes = [f'{DIA}-{v["pref"]}-T{i + 1:02d}-{sufs[i]}' for i in range(n)] + [f'{DIA}-{v["pref"]}-T{n + j + 1:02d}-{face[j][2]}' for j in range(nf)]
    movs = [B27.mov(v, g) for g in todos_gestos]
    # 30/11 ~17h45: no pedaço 3 a caneta já está no chão; a linha não pode dizer que ela segura a caneta
    v_sem_caneta = dict(v, segura=v['segura'].replace(', and a blue pen,', ','))
    assert v_sem_caneta['segura'] != v['segura']
    for i in (0, n):
        movs[i] = B27.mov(v_sem_caneta, todos_gestos[i])
    palavras = sum(len(f.split()) for f in fala)
    v_img = dict(v, img=IMG88)
    B23.ROUPA = v['roupa']
    P = B23.base(nn)
    P['trava_referencia'] = B29.TRAVA_V4
    P['figurino'] = v['roupa']
    conf = (f'Confira primeiro o rosto (a mesma mulher da folha nova, a nora-v4-blueprint: loira, com sardas, os olhos castanho-esverdeados, o cabelo solto), depois: {v["roupa_pt"]}; '
            '5 dedos em cada mão; nada escrito em lugar nenhum.')
    et = [{'titulo': 'A imagem de todos os takes: sentada na manta florida rosa, na frente da janela de cortina branca, de regata verde-sálvia, com o caderno de estrelas; no Muse, só com o blueprint', 'nome': IMG88, 'tipo': 'img',
           'anexar': f'só a {FOLHA} (a folha da avatar nova, em 1K)',
           'quadros': (f'1 imagem por vez. {conf} Como no v3 da astróloga: sentada de pernas cruzadas na manta florida rosa, a janela de cortina branca atrás, a parede pêssego-clara com o filtro dos sonhos, '
                       'a luz do dia, o caderno azul de estrelas e a caneta azul nas mãos; a bandeira dos EUA pequena, num quadro no canto da parede, sem chamar atenção (o aluno, 30/11 ~16h30). '
                       f'Se o caderno vier com texto escrito na capa, gere de novo. Salve como {IMG88}.'),
           'prompt': PROMPT_IMG88},
          {'titulo': 'SÓ SE VOCÊ JÁ GEROU A IMAGEM com a regata azul: troque só a roupa (o resto da foto fica igual)', 'nome': IMG88, 'tipo': 'img',
           'anexar': f'1º a imagem que você gerou; 2º a {FOLHA}',
           'quadros': ('Confira: o rosto, o cabelo, a pose, as mãos, o caderno, a caneta, a manta, a janela, o filtro dos sonhos e a bandeira pequena iguais; só a roupa mudou '
                       f'(regata verde-sálvia e calça creme; a pulseira vermelha continua). Salve como {IMG88}.'),
           'prompt': EDIT_ROUPA88},
          {'titulo': 'A imagem do T01 e do T23 (a caneta caindo no chão): a mesma foto, mais aberta, ela sentada na beirada da cama, com o chão de madeira aparecendo', 'nome': IMG88_T01, 'tipo': 'img',
           'anexar': f'1º a {IMG88} (a aprovada); 2º a {FOLHA}',
           'quadros': ('Confira: a mesma mulher, a mesma roupa, o caderno e a caneta, o mesmo quarto; ela sentada na BEIRADA da cama, com os pés no chão, e o chão de madeira '
                       f'aparecendo embaixo (é ali que a caneta vai cair). Salve como {IMG88_T01}.'),
           'prompt': EDIT_T01_88},
          {'titulo': 'A imagem do pedaço 3 (o T01 novo e o T23): a mesma foto aberta, com a caneta já caída no chão e a mão vazia', 'nome': IMG88_PEGA, 'tipo': 'img',
           'anexar': f'1º a {IMG88_T01} (a aberta, que você já gerou); 2º a {FOLHA}',
           'quadros': ('Confira: tudo igual à aberta; a mão direita vazia no joelho e a caneta azul no chão de madeira, na frente dos pés, aparecendo bem. '
                       f'Salve como {IMG88_PEGA}.'),
           'prompt': EDIT_PEGA_88},
          {'titulo': 'A imagem do close da caneta caindo: só o chão de madeira na frente da cama, de perto', 'nome': IMG88_CHAO, 'tipo': 'img',
           'anexar': f'só a {IMG88_T01} (a aberta); SEM a folha (não tem rosto)',
           'quadros': f'Confira: só o chão de madeira, a beirada da manta em cima e a ponta dos dedos dos pés num canto; nada no chão; nenhum rosto. Salve como {IMG88_CHAO}.',
           'prompt': PROMPT_CHAO_88},
          {'titulo': 'O clipe da caneta caindo (sem fala, uns 4 s): a caneta cai do alto, quica no chão e para', 'nome': CLIP_CAI_88, 'tipo': 'vid', 'duracao': 4,
           'anexar': f'a {IMG88_CHAO}',
           'quadros': ('No Muse, na mesma conversa: anexe a imagem e cole o bloco. Confira de 0,1 em 0,1 s: a caneta CAI de cima, bate no chão e quica; nenhuma mão aparece; '
                       f'ninguém fala. Se sair errado, gere de novo. Salve como {CLIP_CAI_88}.'),
           'prompt': VID_CAI_88}]
    P['pre_gancho'] = {'titulo_secao': 'As imagens e o clipe da caneta (no Muse)',
                       'conceito': f'A cópia de {v["copia"]}. A avatar nova (a nora-v4-blueprint: loira, sardas, olhos castanho-esverdeados) {v["lugar_pt"]}, de {v["roupa_pt"]}.',
                       'modo': 'Muse, na conversa da Nora, 1 imagem por vez, só com a nora-v4-blueprint (a folha nova).',
                       'etapas': et}
    P['imagens_titulo'] = 'A imagem das falas'
    P['refs'] = [f'{IMG88}: T02 a T{n:02d} e T{n + 2:02d}', f'{IMG88_PEGA}: T01 e T{n + 1:02d} (o pedaço 3: pega a caneta)', f'{IMG88_CHAO}: o clipe da caneta caindo']
    # o PAINEL-MODELO exige que o T01 use a IMAGEM 1: a do chão é a 1, a de sempre é a 2
    P['imagens'] = [{'rotulo': f'IMAGEM 1 · {IMG88_PEGA}', 'cena': 'a foto aberta com a caneta no chão (seção da imagem)', 'anexar': f'a {IMG88_PEGA}'},
                    {'rotulo': f'IMAGEM 2 · {IMG88}', 'cena': 'gerada no Muse (seção da imagem)', 'anexar': f'a {IMG88}'}]
    T = TEXTOS88
    P['roteiro'] = {
        'id': f'{nn}-{v["pref"].upper()}-{DIA[1:]}',
        'titulo': f'{nn} · Insta e Face {v["hora"]} · a 2ª rodada do formato da astróloga, a última carta mágica de 2026 (o v3, de 30/11) · {v["lugar_pt"]}, de {v["roupa_pt"]}',
        'duracao_total': 166,
        'descricao_instagram': T['insta'], 'descricao_face': T['face'],
    }
    P['videos'] = [{'rotulo': (f'T{i + 1:02d}' if i < n else f'T{i + 1:02d} (só Face)'), 'cena': (sufs[i] if i < n else face[i - n][2]), 'duracao': 10,
                    'primeiro_quadro': ('IMAGEM 1 (' + IMG88_PEGA + ')' if i in (0, n) else 'IMAGEM 2 (' + IMG88 + ')'), 'acao': '', 'b_roll': '', 'fala': todas_falas[i], 'movimentacao': movs[i], 'arquivo': nomes[i]}
                   for i in range(n + nf)]
    P['texto_tela'] = {'hook': HOOK88, 'hook_comeca': '0,0 s', 'hook_termina': 'fim da 1ª frase', 'hook_alt': '', 'extras': []}
    B24.mapa(P)
    m = P['mapa_tela']
    # a tela igual à do v1 (folha de quadros e print do aluno de 30/11 01h17): o título rosa sobre faixas creme, em 3 linhas, no alto, só nos
    # primeiros segundos; a legenda amarela, em negrito, com contorno preto, na altura do peito, o vídeo todo; sem o 222 e o 11:11 (ela não usa)
    m['estilos'][0] = {'nome': 'Texto no topo (eu ponho)', 'fonte': 'Instrument Sans SemiBold (a mais parecida com a dela entre 9 letras livres; a do Insta, Instagram Sans, não tem download oficial)', 'cor': 'letra rosa #FF78A8 sobre faixas creme #FFF2B1 (medidas no vídeo dela)',
                       'tamanho': '3 linhas: “The LAST magic letter / of the year to make / EVERYTHING come true”', 'contorno': '—',
                       'obs': 'No alto, só nos primeiros segundos, como no v3 (“ÚLTIMA Carta mágica do ano para / realizar TUDO”): aparece inteiro já no 1º quadro (sem digitar letra por letra: no nora87 a digitação deixou o título ilegível nos 2 primeiros segundos, e 68,3% pularam) e some aos ~4 s.'}
    m['estilos'][1] = {'nome': 'Legenda (eu ponho)', 'fonte': 'Instrument Sans Medium', 'cor': 'amarela #F0F02C (medida no vídeo dela), em minúsculas', 'tamanho': '1 a 2 linhas', 'contorno': 'preto fino',
                       'obs': 'Na altura do peito (~77% da altura), o vídeo todo, como no v1 e no v3.'}
    m['numeros'] = []
    m['regras'][0] = ('A tela igual à do v3 (a mesma do v1): o título rosa sobre faixas creme só nos primeiros segundos, a legenda amarela com contorno preto o vídeo todo, '
                      'sem o 222 e o 11:11 (ela não usa); a seta grande só no CTA do story do fim (o nosso acréscimo).')
    P['comentario_fixado'] = {'insta': T['fix_insta'], 'face': T['fix_face'] + B29.FB}
    ct = P['central']
    ct['config'] = B27.config(v_img, n + nf)
    for sc in ct['config']:
        for campo in sc['campos']:
            if campo['campo'].startswith('LIVRE'):
                campo['valor'] = f'colar o texto abaixo (a Nora {v["lugar_pt"]}, de {v["roupa_pt"]}); o mesmo nas 2 colagens'
            elif campo['campo'] == 'Atmosfera / mood':
                campo['valor'] = 'Caloroso e acolhedor'   # LICOES-ATIVAS 4.4: fala de amiga (o v1 é uma conversa animada, não um segredo)
            # 30/11 ~23h10: com 2 colagens, os campos não podem dizer "1 colagem só, com 24 takes"
            elif campo['campo'] == 'COLE SUA COPY AQUI':
                campo['valor'] = (f'a fala da colagem que você está fazendo (seção “A fala e a movimentação”): a colagem 1 tem {len(col_a)} takes ({IMG88}); '
                                  f'a colagem 2, {len(col_b)} ({IMG88_PEGA}). Uma colagem por vez.')
            elif campo['campo'] == 'Movimentação':
                campo['valor'] = f'as linhas da mesma colagem, uma por take: {len(col_a)} na colagem 1, {len(col_b)} na colagem 2'
            elif campo['campo'] == 'Conferir':
                campo['valor'] = f'colagem 1: {len(col_a)} takes; colagem 2: {len(col_b)} (8 ou 10 s cada)'
    ct['colagens'] = [{'titulo': f'{nn}: colagem 1, o corpo (T02 a T{n:02d} e o T{n + 2:02d} só do Face), na {IMG88}', 'fala': ' '.join(todas_falas[i] for i in col_a),
                       'movimentacao': [movs[i] for i in col_a], 'takes': col_a},
                      {'titulo': f'{nn}: colagem 2, ela pega a caneta e recomeça, 1 take só, gerado 2 vezes (o T01 e o T{n + 1:02d}), na {IMG88_PEGA}', 'fala': ' '.join(todas_falas[i] for i in col_b),
                       'movimentacao': [movs[i] for i in col_b], 'takes': col_b}]
    ct['conferir'] = (f'Conferir em cada take: o rosto da folha nova (loira, sardas), os olhos castanho-esverdeados, de {v["roupa_pt"]}, {v["lugar_pt"]}; ela fala uma vez só, '
                      'com o caderno de estrelas e a caneta na mão, e diz os números por extenso.')
    ag = copy.deepcopy(ct['agente'])
    ag['imagem'] = IMG88
    velho = 'Name each clip with its prompt number (01, 02, 03 and so on).'
    assert velho in ag['aviso']
    base = ag['aviso']
    fim_regra = (' Each clip says only the words of its own Prompt, once: never words from the previous or the next Prompt, never a sentence twice; '
                 'if the words end before the clip ends, she stays silent.')
    # 30/11 ~17h45 (o aluno: "se eu vou usar a central duas vezes, eu preciso de dois avisos no Muse. Um para colagem 1 e um para colagem 2… e que os vídeos
    # sejam salvos com os nomes certinhos"): um aviso por colagem, cada um com os nomes dos arquivos dela
    aviso_1 = base.replace(velho, 'Name each clip with exactly this file name, so the downloaded file already has it: '
                           + ', '.join(f'Prompt {k + 1} = {nomes[i]}' for k, i in enumerate(col_a)) + '.') + fim_regra
    aviso_2 = base.replace(velho, 'This batch has only ONE prompt: generate Prompt 1 TWICE, as two separate clips (two different generations), and name them '
                           f'exactly: first clip = {nomes[0]}, second clip = {nomes[n]}.') + fim_regra + (
        ' In these 2 clips the pen is already lying on the floor at the start: she does not drop or throw anything. Keep the wide framing of the attached '
        'image (her whole body and the wooden floor visible) and ignore the words "from the waist up" and "cross-legged" in the text; no zoom and no cut. '
        'She says "Oops" while she bends down and picks up the pen, and says the rest of her line only after she sits back up.')
    ag['aviso'] = aviso_1
    ag['avisos'] = [
        {'titulo': 'AVISO DA COLAGEM 1 (o corpo: T02 a T22 e o T24)', 'tag': 'cole antes do bloco da Central da colagem 1', 'imagem': IMG88, 'texto': aviso_1},
        {'titulo': 'AVISO DA COLAGEM 2 (a caneta: o T01 e o T23)', 'tag': 'cole antes do bloco da Central da colagem 2', 'imagem': IMG88_PEGA, 'texto': aviso_2},
    ]
    lista = ' · '.join(f'T{i + 1:02d} começa em “{" ".join(f.split()[:5])}…” → {nomes[i]}' for i, f in enumerate(todas_falas) if i != n)
    msg = ('“Now generate the remaining prompts from my previous message, exactly as written, in the same order, using the attached image as the first '
           'frame of every clip, and name each clip with exactly this file name: ' + ', '.join(f'Prompt {k + 1} = {nomes[i]}' for k, i in enumerate(col_a) if k >= 6) + '.”')
    ag['passos'] = [
        (f'COLAGEM 1 (o corpo, {len(col_a)} takes: T02 a T22 e o T24). Se você já gerou esses takes, eles valem: pule para o passo 3.'),
        (f'Na Central: preencha os campos como na seção da Central e cole a fala e a movimentação da “Colagem 1 de 2”. Confira: {len(col_a)} takes. '
         f'No Muse: anexe a {IMG88} + o AVISO DA COLAGEM 1 + o “COPIAR TUDO JUNTO”. O Muse gera 5 ou 6 por vez; depois dos primeiros, mande na mesma conversa, '
         f'com a mesma imagem: {msg} Repita até sair o T24.'),
        (f'A QUEDA (sem a Central), na seção “As imagens e o clipe da caneta”, lá em cima, nas etapas 4, 5 e 6, cada uma com o prompt dela e o que anexar: '
         f'(4) a imagem da caneta no chão → salve como {IMG88_PEGA}; (5) a imagem do chão de perto → salve como {IMG88_CHAO}; (6) o clipe da caneta caindo → salve como {CLIP_CAI_88}.'),
        (f'COLAGEM 2 (a caneta, 1 take). Na Central: os mesmos campos; cole a fala e a 1 linha de movimentação da “Colagem 2 de 2”. Confira: 1 take. '
         f'No Muse: anexe a {IMG88_PEGA} (a da caneta no chão) + o AVISO DA COLAGEM 2 + o “COPIAR TUDO JUNTO” da colagem 2. O Muse gera o mesmo take 2 vezes: '
         f'{nomes[0]} (Insta) e {nomes[n]} (Face).'),
        (f'Confira de 0,1 em 0,1 s o clipe da caneta caindo (a caneta cai de cima e quica, sem mão) e os 2 takes da colagem 2 (ela vê a caneta no chão, diz “oops”, '
         'abaixa, pega, senta e só então fala a frase, sem pulo de enquadramento). Se errar, gere de novo; se errar 2 vezes, me avise.'),
        f'Confira os nomes ao baixar (o site põe “media-generation-” na frente e um código no fim; pode deixar). Se algum vier com nome aleatório, ouça o começo e renomeie: {lista}.',
        (f'Confira cada take: o rosto da folha nova (loira, sardas); os olhos castanho-esverdeados (iguais em todos); {v["roupa_pt"]}; o caderno de estrelas; '
         'ela fala uma vez só e fecha a boca no fim. Se o Muse recusar: “Generate prompt X again, exactly as written.” Se a voz de algum take sair diferente, '
         'gere aquele de novo pedindo “exactly the same voice as the other clips of this video”.'),
        (f'Guarde também o T01 e o T23 de 17h20 (os em que a caneta não caiu): eu uso só o começo deles, até “Let’s write the last”.'),
    ]
    ag['titulo'] = 'No Muse: 2 colagens, cada uma com o seu aviso'
    ag['intro'] = (f'No Muse, na mesma conversa da Nora (a voz). 2 colagens da Central, cada uma com o seu aviso: a colagem 1, o corpo, com a {IMG88} ({len(col_a)} clipes); '
                   f'a colagem 2, ela pegando a caneta e recomeçando, com a {IMG88_PEGA} (1 take, gerado 2 vezes). A queda (2 imagens e 1 clipe sem fala) fica na seção das imagens.')
    ct['agente'] = ag
    P['silencio'] = {
        'intro': (f'Arraste na “M2M FusionZ” todos os takes MENOS o T01 e o T{n + 1:02d} (os da caneta: a FusionZ cortaria a queda e o pegar, porque são silêncio). Ela junta pela ordem do nome, então o T{n + 2:02d} (só do Face) '
                  f'fica no fim. Sai 1 arquivo só. “Zoom nos cortes” = DESLIGADO. O T01 e o T{n + 1:02d} (os de 17h20 e os novos) e o clipe da caneta caindo você me manda como saíram do Muse, junto com o montado.'),
        'nome': f'{nn}-cortado', 'juntar': 'LIGADO', 'transicao': 'Corte seco', 'ordem': f'T01 a T{n + nf:02d} (os {nf} últimos são os do Face)',
        'depois': [f'Suba os {n + nf - 2} takes (todos menos o T01 e o T{n + 1:02d}) e espere a Prévia.', f'Confira a primeira palavra do T02 e a última do T{n + nf:02d}.',
                   'Se um corte comeu o fim de uma palavra, arraste a borda dele ou suba a margem de respiro.', f'Clique em Cortar e baixar e salve como {nn}-cortado.'],
    }

    def tk(i):
        return f'T{i + 1:02d}'

    def onde(frase):
        return next(i for i, t in enumerate(fala) if frase in t)
    i_din = onde('Write that the cash came in'); i_venda = onde('In December, I closed my biggest sale'); i_carro = onde('I finally got the car')
    i_cta = onde('tap my profile picture')
    como = (f'INSTA ({nn}-final): T01 ao T{n:02d}, na ordem. FACE ({nn}-final-FACE): {tk(n)} (a abertura de novo, outro arquivo) + {tk(1)} ao {tk(i_cta - 1)} + {tk(n + 1)} '
            f'(o comentário, com o portal 12/12). Eu tiro na edição o dinheiro: o {tk(i_din)} inteiro (“Write that the cash came in, and so did the wins.”), o {tk(i_venda)} '
            f'inteiro (a maior venda, os números e o valor) e, no {tk(i_carro)}, só “I finally got the car I’ve wanted all year.”; e o CTA do story ({tk(i_cta)} e '
            f'{tk(i_cta + 1)}). Fica fora do Face o T01 (o Face abre com o {tk(n)}). Nos 2, eu acelero o vídeo para ~1,15x sem mudar o tom da voz (no nora87 a Nora falou ~150 palavras por minuto; a astróloga fala ~190 a 216), e a abertura (dos 2) é montada aqui: o começo do T01 de 17h20 (no Face, o do T23 de 17h20) até “Let’s write the last”, o close da caneta caindo e o T01 novo (no Face, o {tk(n)} novo), em que ela pega a caneta e recomeça.')
    P['edicao_linha'] = [
        {'quando': 'O que vai em cada vídeo', 'texto': f'Você monta 1 arquivo só, com os {n + nf} takes. Os 2 vídeos (Insta e Face) eu separo aqui.', 'como': como},
        {'quando': 'A. Antes de tudo', 'texto': f'Projeto novo no CapCut com o {nn}-cortado',
         'como': 'Começa no T02 (a abertura com a caneta caindo eu monto e ponho na frente), sem gancho. O take só do Face fica no fim, como veio da FusionZ.'},
        {'quando': '1. Do começo ao fim', 'texto': 'SEM música (como no v1 e no v3)', 'como': 'Eu medi o áudio do vídeo dela: nas pausas só tem o som do quarto, sem música. Deixe só o som dos takes. Sem riser (regra 12.4).'},
        {'quando': f'2. Exportar e me mandar {v["prazo"]}', 'texto': f'Exporte SEM nenhum texto e mande aqui no chat do Code, junto com o T01 e o T{n + 1:02d} (os de 17h20 e os novos) e o clipe da caneta caindo, como saíram do Muse',
         'como': f'1080×1920, nome {nn}-montado (acima de 30 MB, link do Drive; os T01, os T{n + 1:02d} e a caneta caindo na mesma pasta). Eu devolvo em ~20 min os 2 prontos: o {nn}-final (Insta) e o {nn}-final-FACE.'},
    ]
    P['story'] = {'ja_postado': True, 'nota': ('Antes de postar: o story no ar no Insta e no Face (se o último tiver mais de ~22 h, reposte antes), com o adesivo de link de sempre '
                                               '(STORYIG no Insta, FACE no Face). Antes de abrir o Insta, confira o IP e os EUA no mylocation.org.')}
    P['pecas'] = {
        'titulo_decisao': 'Resumo',
        'lista': ([{'nome': IMG88, 'tipo': 'imagem das falas', 'status': 'gerar', 'onde': 'No Muse (seção da imagem).', 'descricao': 'a manta florida, a janela de cortina branca, o caderno de estrelas'}]
                  + [{'nome': nomes[i], 'tipo': ('take' if i < n else 'take do Face'), 'status': 'gerar', 'descricao': f'“{todas_falas[i]}”'} for i in range(n + nf)]),
        'decisao': [
            ('O QUE ESTE VÍDEO TESTA: a 2ª rodada do formato da astróloga (o tutorial da carta; o nora87, postado às ~03h de 30/11, foi a 1ª), agora com a cópia do v3, '
             'o vídeo dela de hoje, frase por frase e na mesma ordem, com o cômodo dela, a parede pêssego-clara e a roupa dela em outra cor (regata verde-sálvia e calça creme, para não repetir as cores do nora87 e combinar com o rosa e o verde da manta; o aluno, 30/11 ~16h15 e ~16h45) e a bandeira dos EUA pequena, num quadro no canto da parede (voltou em 30/11 ~16h30, decisão do aluno: no nora87, sem ela, a Índia foi a 2ª com 18,5%). Aqui não tem resultado pessoal na fala: '
             'os exemplos são do que ela escreve. O motivo para salvar é a frase de fechamento da carta (T16 e T17). Como no v3, nenhum CTA no meio; o fim dela (o portal 12/12) '
             f'vira o CTA do story ({tk(i_cta)} e {tk(i_cta + 1)}). A medida: os salvos e os compartilhamentos, a % aos 3, 8, 15, 30 e 60 s, as visitas ao perfil, os '
             'viewers do story e os cliques, contra o nora87 e o nora84 a 86.'),
            (f'{n} takes no Insta ({palavras} palavras, ~2:35, ~2:15 depois de acelerar para ~1,15x; o dela tem 2:50) + {nf} só do Face = {n + nf} clipes no Muse, 1 imagem só. Saem o nome '
             'do Joe Dispenza (pessoa real) e o “eu amo acompanhar… quantos pedidos foram abençoados” (soa como resultado de clientes). Sem dois-pontos na fala (o Muse leu como '
             '“brief pause” no nora87).'),
            (f'Insta e Face {v["hora"]}. No Face: abre com o {tk(n)} (outro arquivo) e termina no 1º comentário; sem o dinheiro e sem o CTA do story (regra 4.1). '
             'A TELA E O SOM IGUAIS AOS DO V3: o título rosa sobre faixas creme só nos primeiros segundos, a legenda amarela com contorno preto o vídeo todo, sem o 222 e '
             'o 11:11, sem música (medi o áudio dela: só o som do quarto); a seta grande só no CTA do fim.'),
            ('O QUE MUDOU PELO NORA87 (Insta: 68,3% pularam no começo; Face: 2,5% aos 20 s): a Nora já abre com o caderno de estrelas junto do rosto (no nora87 ela não tinha nada nas mãos), o título aparece inteiro no 1º quadro e eu acelero para ~1,15x. E A IDEIA SUA (de uma tarologa que derruba a piranha do cabelo, pega e segue falando): a abertura é montada em 3 pedaços, porque o Muse não fez a caneta cair sem querer em 3 tentativas (ela pôs no chão, ela jogou): ela começa “Let’s write the last…” com a caneta na mão (o começo do T01 de 17h20), corta para o close da caneta caindo e quicando no chão, e volta nela vendo a caneta, dizendo “oops”, abaixando, pegando e recomeçando a frase (o T01 novo). A CHECAGEM DO TAKE 1: a pergunta fica na cabeça de quem vê (“que carta é essa, e o que ela faz?”), como no dela (“Vamos fazer a última carta mágica de 2026”); '
             'o gancho visual, escrito e falado juntos (o caderno de estrelas na mão desde o 1º quadro, a caixa “The LAST magic letter of the year to make EVERYTHING come true” '
             'e a fala); formato que já viralizou: o v1 da @raissazan (431 mil views, 27,6 mil salvos), do mesmo tutorial.'),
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
    usados = {t['fix_face'] for t in B27.TEXTOS.values()} | {t['fix_face'] for t in B29.TEXTOS.values()} | {B30.TEXTOS87['fix_face']}
    assert TEXTOS88['fix_face'] not in usados
    P, n, pal = montar88()
    print('nora88', n, 'takes,', pal, 'palavras')
    for i, f in enumerate(FALA_88):
        print(f'  T{i + 1:02d} ({len(f.split())}) {f}')
    B27.salvar(P, 'nora88', 'Painel nora88 · a última carta mágica de 2026 (a cópia do v3 da astróloga) · 30/11')
