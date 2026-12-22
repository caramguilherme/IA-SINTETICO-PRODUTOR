# Painéis da FASE DO GANCHO (01 a 04/12/2026): nora90 a nora97, Insta e Face (1 versão cada).
# 02/12 ~13h40 (conta nova): o reel de teste não existe na conta (FATOS, 02/12), então do nora91 em diante o Insta leva só a V1 (sem texto no topo),
# como reel normal, na grade da regra 7.1 (17h, 20h30, 0h00). A V2 e a V3 ficam guardadas nos dados.
# A decisão do aluno (01/12 ~17h55 e ~18h20): "Volta ao formato que vendeu no Face… Vamos testar 8 tipos de gancho… no Insta vão ser 24 vídeos…
# reels de teste… mudando só o texto que tá escrito na tela"; "o mesmo cenário, com velas, estátua e a carta que tá nos vídeos de mineração. o que vai
# mudar é o local da casa… e a roupa… 8 looks diferentes em 8 lugares diferentes"; "pode montar os 8 painéis já".
# - A fala: o pacote do nora81 (o corpo da maioria + a frase de reinício), igual ao que vendeu, SEM as letras (o T01 vira o gancho do teste) e SEM o "free"
#   (o nora81 não tinha). Os 8 ganchos saem dos 3 prompts da aula de copy com IA (regra 4b): `copy-ia/2026-12-01-nora81/3-VARIACOES.md`, seção 8.
# - A cena de todos: a carta (o Mundo, sem texto) na mão, a estátua de São Miguel e a vela branca acesa, a bandeira dos EUA; muda o cômodo e o look.
# - O Face: o gancho gerado de novo (4.2) + o corpo sem ameaça, dinheiro, selos, 7 minutos e "amanhã às 10" (4.1) + o CTA do 1º comentário (4.3).
#   Os 2 takes só do Face vão na ordem CTA → gancho, para a Central não juntar o gancho curto no fim do CTA (a 1ª frase de cada take não cabe no anterior).
# Usa os helpers do build_dia_2911.py (a avatar v4) e do build_dia_2711.py. Uso (raiz): python3 -I arquivo/paineis/scripts/dia-0112/build_fase_gancho.py [nora90 ...]
import json, copy, re, sys, pathlib, importlib.util

R = pathlib.Path(__file__).resolve().parents[4]
s = importlib.util.spec_from_file_location('b2911', R / 'arquivo/paineis/scripts/dia-2911/build_dia_2911.py')
B29 = importlib.util.module_from_spec(s); s.loader.exec_module(B29)
B27, B23, B24 = B29.B27, B29.B23, B29.B24
FB = B27.FB
# 02/12 ~15h20: a "Nora menos perfeita" (o aluno: "a nora vai ser alterada no nora91"): a folha nova `MATERIAIS-NORA-V4/nora-v4b-blueprint.png`, feita no Muse
# pela foto `nora-v4b-foto.png` + o prompt do blueprint da Central do Gustavo. A mesma Nora, ~35 anos, de pele real (poros, marquinhas, linhas finas, quase sem maquiagem).
FOLHA = 'nora-v4b-blueprint'
B29.DESC_V4 = ('her face, her warm hazel-brown eyes (never blue, gray or green), her fair complexion with many natural freckles, visible pores, a few small blemishes, '
               'faint redness around the nose and fine lines at the corners of her eyes, almost no makeup, her golden blonde wavy hair with natural highlights and '
               'slightly darker roots worn loose just past her shoulders, a few loose flyaway hairs, her small gold hoop earrings and her thin gold pendant necklace; '
               'an ordinary real woman in her mid-thirties, not a model, never retouched or smoothed')
TRAVA_V4B = (B29.TRAVA_V4.replace('apparent age early 30s, fair skin', 'apparent age mid-30s, an ordinary real woman and not a model, fair skin')
             .replace('natural light freckles across her nose and cheeks,', 'many natural freckles across her nose and cheeks, visible pores, a few small blemishes, '
                      'faint redness around the nose, fine lines at the corners of her eyes, almost no makeup,')
             .replace('worn loose past her shoulders', 'worn loose just past her shoulders, with a few loose flyaway hairs')
             .replace('short or shoulder-length hair', 'short hair')
             .replace('a warm natural smile.', 'a warm natural smile. Never smooth, retouch or beautify her face: keep every pore, freckle, blemish and fine line of the sheet.'))
for _velho in ('apparent age early 30s', 'natural light freckles across', 'short or shoulder-length hair'):
    assert _velho not in TRAVA_V4B, _velho

# 04/12/2026 ~13h40, o caminho A (o aluno: "a partir do nora92, e do aq02"): a mesma Nora com ~40 anos, o cabelo na altura dos ombros, com menos volume.
# A folha `nora-v5-blueprint` sai da `nora-v5-foto` pelos 2 prompts de `MATERIAIS-NORA-V5/PROMPTS.md`. O aq01 e o nora91 ficam na v4b.
FOLHA_V5 = 'nora-v5-blueprint'
DESC_V5 = ('her face, her warm hazel-brown eyes (never blue, gray or green), her fair complexion with many natural freckles, visible pores, a few small blemishes, '
           'faint redness around the nose, fine lines at the corners of her eyes and a few soft expression lines around her mouth, almost no makeup, her golden '
           'blonde wavy hair with natural highlights and slightly darker roots, shoulder-length, casually styled with a little less volume and a few loose flyaway '
           'hairs, her small gold hoop earrings and her thin gold pendant necklace; an ordinary real woman of about forty, not a model, never retouched or smoothed')
TRAVA_V5 = (TRAVA_V4B.replace('apparent age mid-30s', 'apparent age around 40')
            .replace('worn loose just past her shoulders, with a few loose flyaway hairs',
                     'shoulder-length, casually styled with a little less volume and a few loose flyaway hairs')
            .replace('fine lines at the corners of her eyes,', 'fine lines at the corners of her eyes and a few soft expression lines around her mouth,'))
assert 'apparent age around 40' in TRAVA_V5 and 'shoulder-length, casually styled' in TRAVA_V5 and 'expression lines around her mouth' in TRAVA_V5, 'TRAVA_V5'
COPY_IA = 'copy-ia/2026-12-01-nora81'
assert (R / COPY_IA / '3-VARIACOES.md').exists()

SEG = ('one hand holds the tarot card upright beside her shoulder, showing its front picture (a dancing figure wrapped in a flowing purple sash inside a green '
       "laurel wreath, with no text), a hand's width in front of her face and never touching or covering it; her other hand {mao}")
CARTA_IMG = ("with one hand she holds one tarot card upright beside her shoulder, a hand's width away from her face, showing its front: a classic illustrated "
             'picture of a dancing figure wrapped in a flowing purple sash inside a green laurel wreath, with no text, no letters and no numbers anywhere on the card')
ESTATUA_IMG = ('on the {sup} at her left side, a colorful statue of Saint Michael the Archangel about 30 centimeters tall, fully visible in the frame (never cut '
               'off and never hidden behind her), and a lit white candle in a clear glass jar with a small real flame')

# ---------------- os 8 vídeos ----------------
V = {
    'nora90': dict(
        dia='d0112', pref='quarto', hora='assim que ficar pronto, na madrugada de 02/12 (a janela com mais EUA; a sessão caiu e o horário da 0h00 passou)', prazo='assim que terminar de gerar',
        data='Thursday, December third', codigo='G17', porta='QUALIFICAÇÃO DE PÚBLICO (os números que se repetem)',
        gancho="If you keep seeing eleven eleven, this message is for you.",
        g_gancho='she holds a calm, knowing look and gives one slow nod', suf='onze-onze',
        v2='11:11 again??', v3='Seeing 11:11? Good news is coming…',
        roupa_pt='regata branca canelada e calça jeans clara', lugar_pt='no quarto, à noite, sentada na beirada da cama, com o criado-mudo à esquerda e o abajur aceso',
        roupa='her plain white ribbed tank top with no logo and light-wash blue jeans',
        cena_en=('at night in a real lived-in American bedroom, she sits on the edge of a made bed with a light-gray linen duvet; behind her a sage-green wall; '
                 'a small wooden nightstand at her left side with a warm bedside lamp turned on; on the sage-green wall above the nightstand, a real American '
                 'cloth flag in a simple wooden frame with glass, about 60 centimeters wide, never touching her head'),
        sup='wooden nightstand', mao='rests on her lap', enquadre='from the waist up',
        lugar_en='on the edge of her bed', luz='warm bedside lamp light at night', som='quiet bedroom sound at night',
        bandeira_pt='a bandeira num quadro de madeira na parede verde-sálvia, acima do criado-mudo'),
    'nora91': dict(
        dia='d0112', pref='cozinha', hora='até ~02h15 de 03/12 (madrugada; 00h15 em Nova York)', prazo='assim que terminar de gerar',
        data='Thursday, December third', codigo='G07', porta='PROMESSA (o "você está prestes a…")',
        gancho="You're about to have people asking how your luck changed so fast.",
        g_gancho='her eyebrows lift with a bright, excited look and a knowing smile grows', suf='sorte',
        v2='Nobody will understand what happened…', v3='Your luck changes this week…',
        roupa_pt='camiseta branca com a bandeira dos EUA estampada na frente e calça jeans escura', lugar_pt='na cozinha, de dia, sentada num banquinho à ilha de mármore branco, com os armários azul-claros atrás',
        roupa='her plain white crew-neck T-shirt with a large American flag printed on the front, fully visible, and dark blue jeans',
        cena_en=('in the morning in natural daylight in a real lived-in American kitchen, she sits on a wooden stool at a white marble kitchen island; behind her '
                 'light-blue kitchen cabinets and a window over the sink with soft daylight; her T-shirt with the American flag printed on the front stays fully '
                 'visible and is never covered by the card'),
        sup='marble kitchen island', mao='rests on the marble island', enquadre='from the waist up',
        lugar_en='at her kitchen island', luz='soft natural morning daylight from the kitchen window', som='quiet kitchen sound in the morning',
        bandeira_pt='a bandeira estampada na camiseta, à mostra'),
    'nora92': dict(
        dia='d0212', pref='sala', hora='18h00 de 03/12 (quinta; 16h em Nova York)', prazo='até ~17h15 de 03/12',
        data='Friday, December fourth', codigo='G03', porta='CURIOSIDADE (a "fofoca": alguém mais recebeu?)',
        gancho="Did anyone else get the message Archangel Michael sent last night? One of you really needs to hear it.",
        g_gancho='she tilts her head slightly with a curious, serious look', suf='mensagem-ontem',
        v2="Last night's message wasn't for me…", v3='Archangel Michael: your blessing is coming…',
        roupa_pt='vestido midi liso verde-oliva de manga curta', lugar_pt='na sala, à tarde, sentada no sofá de veludo terracota, com a mesinha lateral à esquerda e a janela grande',
        roupa='her plain olive-green short-sleeve midi dress with no pattern and no logo',
        cena_en=('in the afternoon in a real lived-in American living room, she sits on a terracotta velvet sofa; behind her a warm white wall with a large window '
                 'and sheer curtains letting in soft daylight; a small round wooden side table at her left side; on the warm white wall, a real full-size American '
                 'cloth flag hanging vertically from two small hooks, in natural folds, never touching her head'),
        sup='round wooden side table', mao='rests on her knee', enquadre='from mid-thigh up, so her dress is visible',
        lugar_en='on her living room sofa', luz='soft afternoon daylight from the large window', som='quiet living room sound in the afternoon',
        bandeira_pt='a bandeira pendurada na vertical na parede branca'),
    'nora93': dict(
        dia='d0212', pref='varanda', hora='21h00 de 03/12 (quinta; 19h em Nova York)', prazo='até ~20h15 de 03/12',
        data='Friday, December fourth', codigo='G01', porta='MEDO (o aviso)',
        gancho="Don't say the universe didn't warn you, because this one is for a woman watching right now.",
        g_gancho='she leans in slightly toward the lens with a serious, warning look', suf='aviso-universo',
        v2="Don't scroll past this one…", v3='The universe is about to answer you…',
        roupa_pt='saia jeans curta e blusinha branca de alça', lugar_pt='na varanda da frente, ao entardecer, sentada na cadeira de balanço branca, com a mesinha ao lado e a bandeira no poste da varanda',
        roupa='her short light-wash denim skirt and a plain white cami top with thin straps, no logo',
        cena_en=('at dusk on the front porch of a real American suburban house, she sits in a white wooden rocking chair; behind her the white porch railing and '
                 'the quiet street with trees in the soft dusk light; a small white side table at her left side; a real American cloth flag on a short pole '
                 'mounted on the white porch post behind her, in natural folds, never touching her head'),
        sup='small white side table', mao='rests on the arm of the rocking chair', enquadre='from mid-thigh up, so her skirt is visible',
        lugar_en='in the rocking chair on her front porch', luz='soft natural dusk light on the porch', som='quiet porch sound at dusk with distant birds',
        bandeira_pt='a bandeira no poste da varanda'),
    'nora94': dict(
        dia='d0212', pref='garagem', hora='0h00 de 04/12 (22h de quinta em Nova York)', prazo='até ~23h15 de 03/12',
        data='Friday, December fourth', codigo='G19', porta='QUEBRA DE OBJEÇÃO ("você não está louca")',
        # 02/12 ~02h: era "You're not crazy, that number…": a abertura curta antes da vírgula (embolou no T09 do nora90 e no T10 do nora89); com o ponto
        # do G19, o "You're not crazy." (3 palavras) caberia no fim do CTA do Face e a Central juntaria. Uma frase só, com a abertura de 7 palavras:
        gancho="You're not crazy for noticing that number, it really is following you, and today you'll find out why.",
        g_gancho='she shakes her head gently once with a warm, reassuring look', suf='nao-esta-louca',
        v2="That number isn't random…", v3="That number means it's finally your turn…",
        roupa_pt='jardineira jeans sobre camiseta branca lisa', lugar_pt='na garagem, à luz do dia que entra pela porta aberta, sentada num banquinho alto à bancada de trabalho, com o painel de ferramentas atrás',
        roupa='her blue denim overalls over a plain white T-shirt with no logo',
        cena_en=('in daylight in a real lived-in American garage with the big garage door open behind the camera, she sits on a tall wooden stool at a wooden '
                 'workbench; behind her a pegboard wall with neatly hung hand tools; on the pegboard wall, a real American cloth flag hanging vertically from two '
                 'small hooks, in natural folds, never touching her head'),
        sup='wooden workbench', mao='rests on the workbench', enquadre='from the waist up',
        lugar_en='at the workbench in her garage', luz='natural daylight coming in through the open garage door', som='quiet garage sound in the daytime',
        bandeira_pt='a bandeira pendurada na vertical no painel de ferramentas'),
    'nora95': dict(
        dia='d0312', pref='escritorio', hora='18h00 de 04/12 (sexta; 16h em Nova York)', prazo='até ~17h15 de 04/12',
        data='Saturday, December fifth', codigo='G05', porta='DOR / PROBLEMA (o app do banco antes de dormir)',
        gancho="If you've been checking your bank app before bed and pretending you're fine, stop scrolling.",
        gancho_face="If you've been lying awake doing the math and pretending you're fine, stop scrolling.",
        g_gancho='she holds a gentle, understanding look with a small frown of concern', suf='app-do-banco',
        v2='Read this before you sleep tonight…', v3='Relief is closer than you think…',
        roupa_pt='camisa branca de botão com as mangas dobradas e calça de alfaiataria bege', lugar_pt='no escritório de casa, de manhã, sentada à escrivaninha branca, com a estante e as plantas atrás',
        roupa='her plain white button-up shirt with the sleeves rolled up and beige tailored trousers, no logo',
        cena_en=('in the morning in a bright real home office, she sits at a white desk; behind her a light wooden bookshelf with books and green plants; on the '
                 'pale wall beside the bookshelf, a real American cloth flag in a simple black frame with glass, about 60 centimeters wide, never touching her head'),
        sup='white desk', mao='rests on the desk', enquadre='from the waist up',
        lugar_en='at her home office desk', luz='bright natural morning daylight', som='quiet home office sound in the morning',
        bandeira_pt='a bandeira num quadro preto na parede, ao lado da estante'),
    'nora96': dict(
        dia='d0312', pref='banheiro', hora='21h00 de 04/12 (sexta; 19h em Nova York)', prazo='até ~20h15 de 04/12',
        data='Saturday, December fifth', codigo='G16', porta='INIMIGO COMUM (o "pensa positivo")',
        gancho="Everyone tells you to just stay positive, but that's not what's been holding your blessings back.",
        g_gancho='she shakes her head slowly once with a knowing look', suf='pensa-positivo',
        v2="It's not your mindset…", v3='Your blessings were never blocked by you…',
        roupa_pt='conjunto de moletom cinza-mescla (blusa com capuz e calça)', lugar_pt='no banheiro, à noite, sentada na beirada da banheira branca, com a bancada da pia à esquerda',
        roupa='her matching heather-gray sweatsuit, a plain hoodie and joggers with no logo',
        cena_en=('at night in a real lived-in American bathroom with warm light, she sits on the edge of a white bathtub; behind her white subway tiles; a '
                 'light wooden vanity counter at her left side; on the tiled wall, a small real American cloth flag in a simple wooden frame with glass, never '
                 'touching her head'),
        sup='wooden vanity counter', mao='rests on her lap', enquadre='from the waist up',
        lugar_en='on the edge of her bathtub', luz='warm bathroom light at night', som='quiet bathroom sound at night',
        bandeira_pt='a bandeira num quadro pequeno de madeira na parede de azulejo'),
    'nora97': dict(
        dia='d0312', pref='quintal', hora='0h00 de 05/12 (22h de sexta em Nova York)', prazo='até ~23h15 de 04/12',
        data='Saturday, December fifth', codigo='G11', porta='HISTÓRIA / RELATO (a confissão da Nora)',
        gancho="I almost didn't post this, but Archangel Michael gave me a message for one of you.",
        g_gancho='she pauses for a second, then holds a soft, sincere look', suf='quase-nao-postei',
        v2='The message I almost kept to myself…', v3='One of you gets good news tomorrow…',
        roupa_pt='suéter de tricô vermelho-escuro de gola alta e calça jeans preta', lugar_pt='no quintal, ao entardecer, sentada à mesa de madeira do pátio, com a cerca de madeira e as plantas atrás',
        roupa='her plain deep-red knit turtleneck sweater with no logo and black jeans',
        cena_en=('at dusk in a real American backyard patio, she sits at an outdoor wooden table; behind her a wooden fence with green plants and a string of '
                 'small patio lights turned on; on the wooden fence, a real American cloth flag hanging vertically, in natural folds, never touching her head'),
        sup='outdoor wooden table', mao='rests on the table', enquadre='from the waist up',
        lugar_en='at the wooden table on her backyard patio', luz='soft natural dusk light in the backyard', som='quiet backyard sound at dusk',
        bandeira_pt='a bandeira pendurada na vertical na cerca de madeira'),
}

TEXTOS = {
    'nora90': dict(
        insta="If you keep seeing 11:11, this message found you for a reason ✨ Your private reading is waiting in my story 🔮\nComment 111 if 11:11 keeps finding you\n#manifestation #1111 #angelnumbers #2027 #lawofattraction",
        face="If you keep seeing 11:11, this message is for you ✨ Your reading is waiting in the first comment 🔮\n#manifestation #1111 #2027",
        fix_insta='11:11 found you again 🔢 tap my profile picture above, your reading is in my story',
        fix_face='Seeing 11:11 again? Your message is right here 🔢 👉 '),
    'nora91': dict(
        insta="You're about to have people asking how your luck changed so fast 🍀 Your private reading is waiting in my story 🔮\nComment 777 if you're ready for your lucky turn\n#manifestation #luck #abundance #2027 #lawofattraction",
        face="Your luck is about to change ✨ Your reading is waiting in the first comment 🔮\n#manifestation #2027 #luck",
        fix_insta='Your lucky turn starts in my story 🍀 tap my profile picture above',
        fix_face='Your lucky turn starts with this reading 🍀 👉 '),
    'nora92': dict(
        insta="Did anyone else get the message from last night? 🌙 Your private reading is waiting in my story 🔮\nComment 🙏 if this message was for you\n#manifestation #archangelmichael #2027 #lawofattraction",
        face="Last night's message found its way to you 🌙 Your reading is waiting in the first comment 🔮\n#archangelmichael #2027 #manifestation",
        fix_insta="Last night's message is in my story 🌙 tap my profile picture above",
        fix_face="Last night's message for you is right here 🌙 👉 "),
    'nora93': dict(
        insta="Don't say the universe didn't warn you ⚠️ Your private reading is waiting in my story 🔮\nComment 444 if you're taking this sign\n#manifestation #signs #2027 #lawofattraction",
        face="Consider this your sign ✨ Your reading is waiting in the first comment 🔮\n#manifestation #2027 #signs",
        fix_insta='Your sign is in my story ✨ tap my profile picture above',
        fix_face='Consider this your sign, your reading is here 🕊️ 👉 '),
    'nora94': dict(
        insta="You're not crazy, that number really is following you 🔢 Your private reading is waiting in my story 🔮\nComment 333 if a number keeps finding you\n#manifestation #angelnumbers #2027 #lawofattraction",
        face="You're not crazy, that number is a sign 🔢 Your reading is waiting in the first comment 🔮\n#angelnumbers #2027 #manifestation",
        fix_insta='That number led you here 🔢 tap my profile picture above, your reading is in my story',
        fix_face='That number led you here for a reason 🔢 👉 '),
    'nora95': dict(
        insta="If you've been checking your bank app before bed, this is for you 🌙 Your private reading is waiting in my story 🔮\nComment 888 if you're ready for relief\n#manifestation #abundance #2027 #lawofattraction",
        face="If you've been lying awake doing the math, this is for you 🌙 Your reading is waiting in the first comment 🔮\n#manifestation #2027 #peace",
        fix_insta='Relief is closer than you think 🌙 tap my profile picture above, your reading is in my story',
        fix_face='Before you sleep tonight, open your reading here 🌙 👉 '),
    'nora96': dict(
        insta="It was never about staying positive ✨ Your private reading is waiting in my story 🔮\nComment 555 if you're ready to let go\n#manifestation #blessings #2027 #lawofattraction",
        face="It was never about staying positive ✨ Your reading is waiting in the first comment 🔮\n#manifestation #2027 #blessings",
        fix_insta="What's been holding you back is in my story 🔓 tap my profile picture above",
        fix_face="What's really been holding you back is answered here 🔓 👉 "),
    'nora97': dict(
        insta="I almost didn't post this 💌 Your private reading is waiting in my story 🔮\nComment 999 if this message is yours\n#manifestation #archangelmichael #2027 #lawofattraction",
        face="This message almost didn't reach you 💌 Your reading is waiting in the first comment 🔮\n#archangelmichael #2027 #manifestation",
        fix_insta='The message I almost kept is in my story 💌 tap my profile picture above',
        fix_face='The message I almost kept to myself is here 💌 👉 '),
}

STORY_90 = ('O story de 30/11 (~16h10) venceu por volta das 16h10 de hoje: se ainda não repostou, reposte antes do nora90, no Insta e no Face, com o adesivo de '
            'link de sempre (STORYIG no Insta, FACE no Face). Antes de abrir o Insta, confira o IP e os EUA no mylocation.org.')
STORY_N = ('Não faça story novo neste vídeo: só reposte o de sempre antes de ele vencer (24 h depois do último), no Insta e no Face, com o adesivo de link '
           '(STORYIG no Insta, FACE no Face). Antes de abrir o Insta, confira o IP e os EUA no mylocation.org.')


def fala_pacote(v, antigo=False):
    """O pacote do nora81 com o gancho do teste no lugar das letras, a data do post e sem o "free" (o nora81 não tinha)."""
    corpo = list(B27.CORPO); g = list(B23.GESTO[1:]); sf = list(B27.SUF[1:])
    fala, gestos, sufs = [v['gancho']] + corpo, [v['g_gancho']] + g, [v['suf']] + sf
    k = next(i for i, f in enumerate(fala) if f.startswith('If you did everything right'))
    fala[k] = 'But it gets better: if you did' + fala[k][len('If you did'):].replace("you'll receive", "you'll get")
    k = sufs.index('mulher-deitada') + 1
    fala.insert(k, B27.REINICIO1); gestos.insert(k, B27.G_REINICIO1); sufs.insert(k, 'reinicio')
    k = next(i for i, f in enumerate(fala) if 'Saturday, November twenty-eighth' in f)
    fala[k] = fala[k].replace('Saturday, November twenty-eighth', v['data'])
    # 02/12 ~02h (os erros do Muse no nora90; a regra de 01/12 03h do LICOES, que não tinha entrado nestes painéis):
    # - T09: a abertura curta antes da vírgula ("In seven minutes,") embolou ("In 7 Minji of Bents"): as mesmas palavras, sem a abertura solta;
    # - T10: "That's your first seal… That's your second seal" (o "seal" e o "That's" nas 2 frases) saiu "That save this video": sem palavra repetida.
    k = next(i for i, f in enumerate(fala) if f.startswith('In seven minutes, '))
    if antigo:   # o nora90 já foi gerado com a fala antiga
        return fala, gestos, sufs
    fala[k] = 'An energy of abundance will surround you in seven minutes, so send this video to yourself and come back to feel it.'
    k = next(i for i, f in enumerate(fala) if f.startswith('Now save this video.'))
    fala[k] = "Now save this video, that's your first seal. Then tap the screen twice for the second, and write amen in the comments."
    # 02/12 ~03h (o aluno: "do nora91 em diante, a gente precisa que a pessoa engaje no vídeo. comente, salve, encaminha pra alguém… se ngm
    # interage, o insta nao entrega o video"; e o "Me siga" do CTA da aula 2 do sprint): o envio para outra pessoa no T09 (era "to yourself")
    # e o "follow me" no CTA do story (T14). O comentário e o salvar já estão no T10. Só no Insta (o Face não leva pedido: 4.1).
    k = next(i for i, f in enumerate(fala) if f.startswith('An energy of abundance'))
    fala[k] = 'An energy of abundance will surround you in seven minutes, so send this video to a woman who needs this blessing too.'
    k = next(i for i, f in enumerate(fala) if f.startswith('So tap my profile picture'))
    fala[k] = "So follow me and tap my profile picture right now. You could be one step away from everything you've dreamed of."
    # 02/12 ~16h40 (o aluno: "o cta eh no final, e ngm chega la. precisa ser no inicio, onde tem publico ainda"; o nora90 teve 3% aos 60 s e 12% aos
    # 15 s): os pedidos de engajamento sobem para o T03 (~6 s, onde ficava "Now, this part matters."): salvar, mandar e comentar numa frase só.
    # O T09 e o T10 perdem os pedidos (não repetir o mesmo pedido 2 vezes). O T03 sai do Face (4.1: o Face não leva pedido).
    k = sufs.index('reinicio')
    fala[k] = 'Now save this video, send it to a woman who needs this blessing, and comment amen below.'
    sufs[k] = 'pedido'
    k = next(i for i, f in enumerate(fala) if f.startswith('An energy of abundance'))
    fala[k] = 'An energy of abundance will surround you in seven minutes, so stay with me until the end.'
    k = next(i for i, f in enumerate(fala) if f.startswith('Now save this video, that'))
    fala[k] = 'Then tap the screen twice, that is your seal for this blessing.'
    txt = ' '.join(fala).lower()
    assert 'receive' not in txt and 'free' not in re.findall(r"[a-z']+", txt)
    return fala, gestos, sufs


# 02/12 ~02h: o CTA do Face sem o "reading" nas 2 frases (no nora90, o Muse falou a 2ª frase 2 vezes; o fim do T15 saiu com sobra no nora85 e no nora86)
CTA_FACE_G = "That's why I left you a quick reading. Check the first comment below to get it."
PARADA = set("a an the and or but so if to of in on at for with this that that's it is are you your you're i me my her she he his we our they their be been "
             "was were will would can could do does did not no just as by from up out about there there's what who whose which when how all one".split())


# 06/12 ~02h05, a exceção da 10.13b (o aluno: "nao é pra mudar palavra e frase, senao fica diferente do que a outra ia sugeriu"): nas copies da outra IA,
# do nora92 ao nora97 e do aq03 ao aq09, estes 2 começos abrem o take como ela escreveu; só eles.
EXC_1013B = ('Love, abundance, peace, purpose.', 'Three cards,')


def checar_muse(nn, falas):
    """A regra de 01/12 03h (LICOES), em código: (1) nenhuma palavra de conteúdo repetida entre 2 frases do mesmo take; (2) nenhuma abertura de
    até 3 palavras sozinha antes de uma vírgula, num take com mais palavras depois dela (menos a exceção da 10.13b); (3) sem dois-pontos na fala
    (o Muse lê "brief pause" em voz alta; LICOES 30/11)."""
    for i, t in enumerate(falas):
        frs = [x for x in re.split(r'(?<=[.!?])\s+', t) if x]
        conj = [set(re.findall(r"[a-z']+", f.lower().replace('’', "'"))) - PARADA for f in frs]
        for a in range(len(conj)):
            for b in range(a + 1, len(conj)):
                assert not (conj[a] & conj[b]), (nn, f'T{i + 1:02d}', 'palavra repetida entre 2 frases', conj[a] & conj[b], t)
        assert ':' not in t, (nn, f'T{i + 1:02d}', 'dois-pontos na fala (o Muse lê "brief pause")', t)
        m = re.match(r"^([^,.!?]+),\s+(.+)$", t)
        if m and len(m.group(1).split()) <= 3 and len(m.group(2).split()) > 4 and not t.startswith(EXC_1013B):
            raise AssertionError((nn, f'T{i + 1:02d}', 'abertura curta antes da vírgula', t))


def contagem_muse(falas):
    """A regra 3 de 01/12 03h: o aviso do Muse com a contagem de palavras, a 1ª e a última palavra de cada Prompt e o tempo de fala."""
    partes = []
    for i, t in enumerate(falas):
        w = t.split()
        seg = max(3, round(len(w) / 2.8))
        partes.append(f'Prompt {i + 1} has exactly {len(w)} words, from "{" ".join(w[:2])}" to "{w[-1]}" (about {seg} seconds of speech)')
    return (' WORD COUNT, say exactly these words once and stop after the last one: ' + '; '.join(partes) + '. If a Prompt is short, the clip stays '
            'short or she stays silent after the last word: she never repeats a sentence, never adds a word and never takes a word from another Prompt.')


def prompt_img(v):
    assert ', she sits ' in v['cena_en']
    hora = v['cena_en'].split(', she sits')[0]
    p = (f'RAW photo taken {hora}, from about one meter in front of her at collarbone height (no phone, phone stand or tripod visible): she sits '
         + v['cena_en'].split(', she sits ', 1)[1] + f'; she wears {v["roupa"]}; framed {v["enquadre"]}, her face in the upper middle of the image, looking '
         'straight into the camera with a calm, serious look and her lips closed; ' + CARTA_IMG + '; ' + ESTATUA_IMG.format(sup=v['sup'])
         + f'; her other hand {v["mao"]};')
    return B29.pmuse(p)


# 03/12: o nora91 saiu com suspiros entre as frases e a boca fora da fala em partes (LICOES, 03/12 ~02h30)
SEM_SUSPIRO = (' No sighs, no audible breaths between sentences, no breathy sounds before the first word: she starts speaking on the first frame. '
               'Her lips are perfectly synced to every word, opening and closing exactly with each syllable.')

def voz_sem_suspiro(campo):
    """10/12 (o aluno: "nos takes do nora93 sairam varios suspiros e respiraçoes antes e depois… do nora94 pra frente… corrigir"; regra 10.14 d):
    o perfil de voz da Central pedia "real breathing" (Naturalness), o contrário da 10.14; sai, e entra o pedido sem suspiro."""
    if 'No sighs, no audible breaths between sentences' in campo['copiar'] and 'breathing' not in campo['copiar']:
        return
    assert 'real breathing, natural micro-pauses' in campo['copiar']
    campo['copiar'] = campo['copiar'].replace('real breathing, natural micro-pauses', 'natural micro-pauses that stay completely silent (no sighs, no audible breaths, no breathy sounds before, between or after the sentences)')
    campo['copiar'] = campo['copiar'].replace('a natural pause before the key word', 'a natural, silent pause before the key word')
    campo['copiar'] += SEM_SUSPIRO
    assert 'breathing' not in campo['copiar']



def montar(nn):
    v = dict(V[nn])
    dia = v['dia']
    nome_img = f'{dia}-{v["pref"]}-IMG'
    v.update(
        cena=('Casual real video ' + v['cena_en'] + ', with a colorful statue of Saint Michael the Archangel, fully visible, and a lit white candle in a clear glass '
              f'jar on the {v["sup"]} at her left side, filmed from a static camera about one meter in front of her at collarbone height, looking exactly like a real phone video. '),
        cam='the camera stays static about one meter in front of her at collarbone height with an unchanged framing',
        segura=SEG.format(mao=v['mao']),
        objeto=(f'the tarot card with its front picture in her hand, the colorful statue of Saint Michael the Archangel and the lit white candle in a clear glass jar on '
                f'the {v["sup"]}, and the American flag'),
        obj_pt='a carta (o Mundo, sem texto) na mão, a estátua de São Miguel e a vela branca acesa',
        fix_muse=True, img=nome_img)
    fala, gestos, sufs = fala_pacote(v, antigo=(nn == 'nora90'))
    g_face = v.get('gancho_face', v['gancho'])
    face = [(CTA_FACE_G if nn != 'nora90' else B29.CTA_FACE, B29.G_CTA_FACE, 'FACE-cta-comentario'), (g_face, v['g_gancho'], 'FACE-gancho')]
    n, nf = len(fala), len(face)
    todas_falas = fala + [f for f, _, _ in face]
    todos_gestos = gestos + [g for _, g, _ in face]
    B27.conferir(dict(v, segura='her hands stay as in the reference image'), todas_falas, todos_gestos)
    if nn != 'nora90':   # o nora90 já foi gerado com a fala antiga (02/12 ~01h); os outros passam pela regra de 01/12 03h
        checar_muse(nn, todas_falas)
    for i in range(n + nf):
        fw = re.findall(r"[a-z']+", todas_falas[i].lower()); mw = re.findall(r"[a-z']+", B27.mov(v, todos_gestos[i]).lower())
        sobra = (set(zip(fw, fw[1:])) & set(zip(mw, mw[1:]))) - B27.COMUNS - B27.EXTRA
        assert not sobra, (nn, i + 1, sobra)
    nomes = [f'{dia}-{v["pref"]}-T{i + 1:02d}-{sufs[i]}' for i in range(n)] + [f'{dia}-{v["pref"]}-T{n + j + 1:02d}-{face[j][2]}' for j in range(nf)]
    movs = [B27.mov(v, todos_gestos[i]) for i in range(n + nf)]
    palavras = sum(len(f.split()) for f in fala)
    B23.ROUPA = v['roupa']
    P = B23.base(nn)
    P['trava_referencia'] = TRAVA_V4B
    P['figurino'] = v['roupa']
    P['copyIA'] = COPY_IA
    prompt = prompt_img(v)
    conf = (f'Confira primeiro o rosto (a mesma mulher da folha nova, a nora-v4b-blueprint: loira, com sardas, os olhos castanhos, cara de ~35 anos, a pele real com poros, marquinhas e linhas finas, quase sem maquiagem, o cabelo ondulado solto um pouco abaixo dos ombros; se vier lisinha ou com cara de modelo, gere de novo), depois: '
            f'{v["roupa_pt"]}; a carta erguida ao lado do ombro com a figura do Mundo (uma figura dançando com uma faixa roxa, dentro de uma coroa verde) e NENHUM texto '
            f'na carta; a estátua de São Miguel inteira à esquerda dela; a vela branca acesa no pote de vidro; {v["bandeira_pt"]}; 5 dedos em cada mão; nada escrito em '
            'lugar nenhum. Se a carta vier com letras, gere de novo.')
    P['pre_gancho'] = {'titulo_secao': 'A imagem (no Muse, antes dos takes)',
                       'conceito': (f'O mesmo cenário dos 8 vídeos da fase do gancho (a carta, a estátua de São Miguel e a vela, como nos vídeos da mineração), '
                                    f'{v["lugar_pt"]}, de {v["roupa_pt"]}. A Nora menos perfeita (a nora-v4b-blueprint, de 02/12). Ela fala desde o 1º quadro: sem gancho visual.'),
                       'modo': 'Muse, na conversa da Nora, 1 imagem por vez, só com a nora-v4b-blueprint (a folha nova, de 02/12) anexada.',
                       'etapas': [{'titulo': f'A imagem de todos os takes: {v["lugar_pt"]}; no Muse, só com o blueprint', 'nome': nome_img, 'tipo': 'img',
                                   'anexar': f'só a {FOLHA} (a folha nova da Nora menos perfeita, de 02/12, em 1K)',
                                   'quadros': f'1 imagem por vez. {conf} Salve como {nome_img}.', 'prompt': prompt}]}
    P['imagens_titulo'] = 'A imagem das falas'
    P['refs'] = [f'{nome_img}: T01 a T{n + nf:02d}']
    P['imagens'] = [{'rotulo': f'IMAGEM 1 · {nome_img}', 'cena': 'gerada no Muse (seção da imagem)', 'anexar': f'a {nome_img}'}]
    T = TEXTOS[nn]
    P['roteiro'] = {
        'id': f'{nn}-{v["pref"].upper()}-{dia[1:]}',
        'titulo': f'{nn} · Insta (1 versão, a V1) e Face {v["hora"]} · a fase do gancho: {v["codigo"]}, {v["porta"]} · {v["lugar_pt"]}, de {v["roupa_pt"]}',
        'duracao_total': 98, 'descricao_instagram': T['insta'], 'descricao_face': T['face'],
    }
    P['videos'] = [{'rotulo': (f'T{i + 1:02d}' if i < n else f'T{i + 1:02d} (só Face)'), 'cena': (sufs[i] if i < n else face[i - n][2]), 'duracao': 10,
                    'primeiro_quadro': f'IMAGEM 1 ({nome_img})', 'acao': '', 'b_roll': '', 'fala': todas_falas[i], 'movimentacao': movs[i], 'arquivo': nomes[i]}
                   for i in range(n + nf)]
    P['texto_tela'] = {'hook': 'Sem texto no topo (a V1, como os vídeos que venderam), no Insta e no Face.', 'hook_comeca': '—', 'hook_termina': '—',
                       'hook_alt': (f'Guardados, sem uso por agora (o reel de teste não existe na conta da Nora, FATOS 02/12): V2 “{v["v2"]}” e V3 “{v["v3"]}”. '
                                    'A legenda eu ponho na edição, no meio da tela (12.3).'),
                       'extras': []}
    B24.mapa(P)
    P['comentario_fixado'] = {'insta': T['fix_insta'], 'face': T['fix_face'] + FB}
    ct = P['central']
    ct['config'] = B27.config(v, n + nf)
    for sc in ct['config']:
        for campo in sc['campos']:
            # 03/12 (o nora91: suspiros e a boca fora da fala; o aluno: "sim, pode"): do nora92 em diante, a voz sem suspiro e a boca colada na fala
            if campo['campo'].startswith('Prompt de consistência de voz') and nn not in ('nora90', 'nora91'):
                assert 'a small natural pause before the key word' in campo['copiar']
                campo['copiar'] = campo['copiar'].replace('a small natural pause before the key word', 'a small natural pause before the key word (silent: no sighs, no audible breaths)')
                campo['copiar'] += SEM_SUSPIRO
            if campo['campo'].startswith('Perfil de voz') and nn not in ('nora90', 'nora91'):
                voz_sem_suspiro(campo)
            if campo['campo'].startswith('LIVRE'):
                campo['valor'] = f'colar o texto abaixo (a imagem: {nome_img}; a Nora {v["lugar_pt"]}, de {v["roupa_pt"]})'
                if v['enquadre'] != 'from the waist up':
                    assert 'from the waist up' in campo['copiar']
                    campo['copiar'] = campo['copiar'].replace('from the waist up', v['enquadre'].replace(', so her dress is visible', '').replace(', so her skirt is visible', ''))
    ct['colagens'] = [{'titulo': f'{nn}: a colagem do T01 ao T{n + nf:02d} (os {nf} últimos são só do Face)', 'fala': ' '.join(todas_falas),
                       'movimentacao': movs, 'takes': list(range(n + nf))}]
    ct['conferir'] = (f'Conferir em cada take: o rosto da folha nova (loira, sardas, a pele real com poros e linhas finas), os olhos castanhos, de {v["roupa_pt"]}, {v["lugar_pt"]}; a carta, a '
                      'estátua e a vela; ela fala uma vez só e diz as datas e os números por extenso.')
    ag = copy.deepcopy(ct['agente'])
    ag['imagem'] = nome_img
    velho = 'Name each clip with its prompt number (01, 02, 03 and so on).'
    assert velho in ag['aviso']
    ag['aviso'] = ag['aviso'].replace(velho, 'Name each clip with exactly this file name, so the downloaded file already has it: '
                                      + ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(n + nf)) + '.')
    ag['aviso'] += (' Each clip says only the words of its own Prompt, once: never words from the previous or the next Prompt, never a sentence twice; '
                    'if the words end before the clip ends, she stays silent.')
    if nn != 'nora90':
        ag['aviso'] += contagem_muse(todas_falas)
    if nn not in ('nora90', 'nora91'):
        ag['aviso'] += SEM_SUSPIRO
    lista = ' · '.join(f'T{i + 1:02d} começa em “{" ".join(f.split()[:5])}…” → {nomes[i]}' for i, f in enumerate(todas_falas))
    msg = ('“Now generate the remaining prompts from my previous message, exactly as written, in the same order, using the attached image as the first '
           'frame of every clip, and name each clip with exactly this file name: ' + ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(6, n + nf)) + '.”')
    ag['passos'] = [
        (f'Na Central: preencha como na seção da Central (o LIVRE, a voz, o prompt de consistência de voz e as {n + nf} linhas de movimentação do {nn}) e '
         f'cole a fala inteira, do T01 ao T{n + nf:02d}. Confira: {n + nf} takes (o T{n + 1:02d} começa em “{" ".join(face[0][0].split()[:4])}…” e o T{n + 2:02d} é o gancho do Face).'),
        (f'O vídeo inteiro (T01 a T{n + nf:02d}, {n + nf} clipes): no Muse, anexe a {nome_img} + o aviso do Muse + o “COPIAR TUDO JUNTO”. O Muse gera 5 ou 6 '
         f'por vez: depois dos primeiros, mande na mesma conversa, com a mesma imagem: {msg} Repita a mesma mensagem até sair o T{n + nf:02d}.'),
        f'Confira os nomes ao baixar (o site põe “media-generation-” na frente e um código no fim; pode deixar). Se algum vier com nome aleatório, ouça o começo e renomeie: {lista}.',
        (f'Confira cada take: o rosto da folha nova (loira, sardas, a pele real); os olhos castanhos (iguais em todos); {v["roupa_pt"]}; a carta, a estátua e a vela; ela fala '
         'uma vez só e fecha a boca no fim. Se o Muse recusar: “Generate prompt X again, exactly as written.”'),
        ('Se a voz de algum take sair diferente das outras, gere aquele de novo na mesma conversa, pedindo “exactly the same voice as the other clips of this video”. '
         'Se aparecer o erro de limite do dia, me avise com quantos saíram.')]
    ag['intro'] = (f'No Muse, na mesma conversa da Nora (a voz). São {n + nf} clipes de fala, todos com a {nome_img}, pela Central, numa colagem só: os {n} do Insta '
                   f'e, no fim, os {nf} só do Face (o CTA do comentário e o gancho gerado de novo).')
    ct['agente'] = ag
    P['silencio'] = {
        'intro': (f'Arraste na “M2M FusionZ” os {n + nf} takes de fala de uma vez (T01 a T{n + nf:02d}), sem separar nada. Ela junta pela ordem do nome, então os '
                  f'{nf} só do Face ficam no fim. Sai 1 arquivo só. “Zoom nos cortes” = DESLIGADO.'),
        'nome': f'{nn}-cortado', 'juntar': 'LIGADO', 'transicao': 'Corte seco', 'ordem': f'T01 a T{n + nf:02d} (os {nf} últimos são os do Face)',
        'depois': [f'Suba os {n + nf} takes e espere a Prévia.', f'Confira a primeira palavra do T01 e a última do T{n + nf:02d}.',
                   'Se um corte comeu o fim de uma palavra, arraste a borda dele ou suba a margem de respiro.', f'Clique em Cortar e baixar e salve como {nn}-cortado.'],
    }

    def tk(i):
        return f'T{i + 1:02d}'
    idx = {s_: i for i, s_ in enumerate(sufs)}
    face_corpo = [idx['mulher-deitada']] + ([idx['reinicio']] if 'reinicio' in idx else []) + [idx['datas'], idx['fe'], idx['arcanjo'], idx['correntes'], idx['alinhada']]
    fora = {'aviso': 'a ameaça', 'sete-minutos': 'os 7 minutos e o pedido de envio', 'selos-amen': 'os selos e o amen', 'amanha': '“amanhã às 10”',
            'leitura': 'o CTA do story', 'cta-story': 'o CTA do story'}
    if 'pedido' in idx:
        fora = {'pedido': 'os pedidos de salvar, mandar e comentar', 'aviso': 'a ameaça', 'sete-minutos': 'os 7 minutos', 'selos-amen': 'o selo',
                'amanha': '“amanhã às 10”', 'leitura': 'o CTA do story', 'cta-story': 'o CTA do story'}
    como = (f'INSTA ({nn}-final, sem texto no topo): T01 ao T{n:02d}, na ordem. FACE ({nn}-final-FACE, sem texto no topo, com a caixa do comentário no fim): {tk(n + 1)} (o gancho de novo) + '
            + ', '.join(tk(i) for i in face_corpo) + f' (eu tiro o “money” do {tk(idx["fe"])}) + {tk(n)} (o comentário). Ficam fora do Face: o T01 (o Face abre '
            f'com o {tk(n + 1)}), ' + ', '.join(f'o {tk(idx[s_])} ({d})' for s_, d in fora.items()) + '.')
    P['edicao_linha'] = [
        {'quando': 'O que vai em cada vídeo', 'texto': f'Você monta 1 arquivo só, com os {n + nf} takes de fala. A versão do Insta e a do Face eu separo aqui.', 'como': como},
        {'quando': 'A. Antes de tudo', 'texto': f'Projeto novo no CapCut com o {nn}-cortado', 'como': 'Começa direto no T01, sem gancho visual. Os takes só do Face ficam no fim, como vieram da FusionZ.'},
        {'quando': '1. Do começo ao fim', 'texto': 'Música de sempre (“Ambient Mystical Drone”), −18 dB, o vídeo todo', 'como': 'Começa no 1º quadro.'},
        {'quando': f'2. Exportar e me mandar {v["prazo"]}', 'texto': 'Exporte SEM nenhum texto e mande aqui no chat do Code',
         'como': f'1080×1920, nome {nn}-montado (acima de 30 MB, link do Drive). Eu devolvo em ~20 min os 2 prontos: {nn}-final (Insta) e {nn}-final-FACE.'},
    ]
    P['story'] = {'ja_postado': True, 'nota': STORY_90 if nn == 'nora90' else STORY_N}
    t1 = (f'O QUE ESTE VÍDEO TESTA (a fase do gancho, decisão sua de 01/12; 1 de 8): o gancho {v["codigo"]}, a porta {v["porta"]}: “{v["gancho"]}”. O resto é a fala '
          'do nora81 (as letras saem; o corpo e o CTA ficam iguais, sem o “free”, como no nora81). No Insta, 1 versão só, sem texto no topo (a V1, como o nora81, o '
          'nora83, o nora84 e o nora76-FACE), como reel normal: o reel de teste não existe na conta da Nora (FATOS, 02/12). A medida, com ~24 h: a % aos 3 s, a % aos '
          '8 s e o skip contra os outros 7 ganchos e o nora81 (49 a 55% aos 3 s).')
    P['pecas'] = {
        'titulo_decisao': 'Resumo',
        'lista': ([{'nome': nome_img, 'tipo': 'imagem das falas', 'status': 'gerar', 'onde': 'No Muse (seção da imagem).', 'descricao': v['lugar_pt']}]
                  + [{'nome': nomes[i], 'tipo': ('take' if i < n else 'take do Face'), 'status': 'gerar', 'descricao': f'“{todas_falas[i]}”'} for i in range(n + nf)]),
        'decisao': [
            t1,
            f'{n} takes no Insta ({palavras} palavras, ~1:35) + {nf} só do Face = {n + nf} clipes no Muse, todos com a mesma imagem e pela Central.',
            (f'Insta: 1 versão ({nn}-final), às {v["hora"]}, como reel normal no feed (os horários de 03/12, decisão do aluno: o nora92 às 18h de 03/12 e os outros de 3 em 3 h, 18h, 21h e 0h00). Face: no mesmo horário, 1 versão, sem texto no topo; abre com o gancho gerado de novo (regra 4.2) e termina no 1º comentário, sem '
             'dinheiro, selos, ameaça e prazos (regra 4.1). Legenda simples; 222 e 11:11 nos cantos; seta grande no fim.'),
            ('A CHECAGEM DO TAKE 1: ela fala desde o 1º quadro, com a carta na mão, a estátua e a vela (o gancho visual e o falado juntos, sem ação antes da fala, '
             f'então sem riser); o gancho é a porta {v["porta"]}, saída dos 3 prompts da aula de copy com IA (`{COPY_IA}/3-VARIACOES.md`); sem texto no topo; a 2ª frase (“There’s a woman lying down…”) segue a do nora81.'),
        ],
    }
    P['ordem'] = ['pecas', 'prehook', 'central', 'cenas', 'agente', 'silencio', 'textotela', 'story', 'descricao', 'comentario', 'respostasface']
    return P, n, palavras


if __name__ == '__main__':
    # 11/12 (pente fino): a fase do gancho acabou em 03/12; o nora92 em diante sai do dia-0812/build_muse_0812.py. Rodar este gravaria
    # por cima dos painéis de hoje (o PAINEL-NORA94 ao 97 na raiz). Ele segue só como biblioteca dos geradores novos.
    sys.exit('11/12: a fase do gancho acabou; os painéis saem do arquivo/paineis/scripts/dia-0812/build_muse_0812.py')
    # os textos do comentário da Página não repetem os de antes (regra 5.5: um texto só volta depois de 2 semanas)
    usados = {t['fix_face'] for t in B27.TEXTOS.values()} | {t['fix_face'] for t in B29.TEXTOS.values()}
    novos = [t['fix_face'] for t in TEXTOS.values()]
    assert not usados & set(novos) and len(set(novos)) == len(novos)
    assert len({t['insta'].split('\n')[1] for t in TEXTOS.values()}) == len(TEXTOS)   # o pedido de comentário muda a cada post (3.7)
    quais = sys.argv[1:] or list(V)
    for nn in quais:
        P, n, pal = montar(nn)
        v = V[nn]
        print(nn, n, 'takes,', pal, 'palavras')
        B27.salvar(P, nn, f'Painel {nn} · a fase do gancho ({v["codigo"]}) · {v["pref"]} · {v["hora"].split(" (")[0]}')
