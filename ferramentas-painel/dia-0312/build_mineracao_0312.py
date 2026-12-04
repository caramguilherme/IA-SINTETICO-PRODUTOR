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
        pref='pendulo', hora='assim que ficar pronto, hoje (noite de 03/12 ou madrugada de 04/12)', prazo='assim que terminar de gerar',
        roteiro='R1', conta='mystikjam (m01 = m04, 292 mil views, 42x os seguidores)', formato='falado sentada à mesa, com o pêndulo sobre o tabuleiro do zodíaco',
        gancho_tipo='falado desde o 1º quadro, sem hook visual (signo + cena)', corpo='o espelho da dor de Escorpião + a promessa + a condição + os selos',
        persona='Escorpião', cenario='o canto da biblioteca de casa, à noite, com velas',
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
        lugar_pt='no canto da biblioteca de casa, à noite, sentada à mesa de madeira escura, com o tabuleiro do zodíaco, o pêndulo e as 2 velas',
        cena_en=('at night in the reading corner of a real lived-in American home, she sits at a dark wooden table; behind her dark wooden bookshelves full of books and '
                 'a few green plants, softly lit by two lit candles in amber glass jars on the table; in front of her on the table lies a round black zodiac mat '
                 'with the twelve zodiac symbols in gold around its edge (only symbols, no letters, no words and no numbers); on a lower shelf behind her, a small '
                 'real American cloth flag in a simple wooden frame with glass, about the size of a sheet of paper, never touching her head'),
        mao_img=('with one hand she holds a clear quartz crystal pendulum by its thin silver chain, letting the crystal hang just above the center of the zodiac mat; '
                 'her other hand rests flat on the table beside the mat'),
        segura=('one hand holds the clear quartz crystal pendulum by its thin silver chain just above the center of the round zodiac mat, the crystal hanging '
                'still or swinging slowly in a small circle; her other hand rests flat on the table beside the mat'),
        objeto=('the clear quartz crystal pendulum in her hand, the round black zodiac mat with the gold symbols, the two lit candles in amber jars on the table '
                'and the small framed American flag on the lower shelf'),
        obj_pt='o pêndulo de cristal na mão, o tabuleiro preto do zodíaco e as 2 velas acesas',
        enquadre='from the waist up, so the zodiac mat on the table is visible', luz='warm candle and lamp light at night',
        som='quiet room sound at night', bandeira_pt='a bandeira pequena num quadro de madeira, na prateleira de baixo da estante',
        conf_obj=('o pêndulo de cristal transparente na corrente de prata, sobre o meio do tabuleiro; o tabuleiro preto redondo com os 12 símbolos dourados do '
                  'zodíaco e NENHUMA letra ou número; as 2 velas acesas em potes âmbar'),
        topo='SCORPIO: SOMETHING BIG IS ABOUT TO HAPPEN TO YOU BEFORE DECEMBER 7TH', numeros=[('777', 82, 16)],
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
        persona='a escolhida (sem signo)', cenario='a sala clara, ajoelhada no chão, com São Miguel no círculo de velas',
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
        lugar_pt='na sala clara, ajoelhada no piso de madeira, com a estátua de São Miguel no chão, no meio de um círculo de velas acesas',
        cena_en=None,
        prompt_cena=('RAW photo taken in the evening in a bright real lived-in American living room with white wainscoting on the walls and a light oak wood floor, '
                     'from about one meter in front of her at the height of her face (no phone, phone stand or tripod visible): she kneels upright on the wood floor, '
                     'both hands pressed together in prayer at heart height, looking straight into the camera with a calm, serious look and her lips closed; she '
                     'wears {roupa}; framed from her knees up, her face in the upper middle of the image; on the floor beside her, at her left side, a colorful '
                     'statue of Saint Michael the Archangel about 40 centimeters tall, fully visible (never cut off and never hidden behind her), standing in the '
                     'middle of a circle of small lit white and red candles on the floor, each with a small real flame; behind her a dark walnut sideboard, and on '
                     'it a small real American cloth flag in a simple wooden frame with glass, about the size of a sheet of paper, never touching her head; warm '
                     'lamp light mixed with the candle light;'),
        segura='she stays kneeling upright on the wood floor with both hands pressed together in prayer at heart height the whole time',
        objeto=('the colorful statue of Saint Michael the Archangel standing on the floor inside the circle of small lit white and red candles, the dark walnut '
                'sideboard and the small framed American flag on it'),
        obj_pt='a estátua de São Miguel no chão, no meio do círculo de velas brancas e vermelhas acesas',
        enquadre='from her knees up, kneeling on the floor', luz='warm lamp light mixed with candle light in the evening',
        som='quiet living room sound in the evening', bandeira_pt='a bandeira pequena num quadro de madeira, em cima do aparador de nogueira',
        conf_obj=('ela ajoelhada no chão, as 2 mãos juntas em oração na altura do coração; a estátua de São Miguel inteira no chão, à esquerda dela, no meio do '
                  'círculo de velas brancas e vermelhas acesas'),
        topo=None, numeros=[('11:11', 84, 46), ('222', 16, 46)],
        musica='um coro angelical, calmo e sem batida, bem baixo (~−30 dB, como no m03); sem riser no começo (ela fala desde o 1º quadro)',
        textos=dict(
            insta=("You're going to win the lottery 🍀 Your personal reading is waiting in my story 🔮\n"
                   "Comment I RECEIVE IT if this message is yours\n#manifestation #archangelmichael #luck #2027 #lawofattraction"),
            face="Keep this one to yourself 🤫 Your reading is waiting in the first comment 🔮\n#archangelmichael #2027 #manifestation",
            fix_insta='Your special reading is in my story 🍀 tap my profile picture above',
            fix_face='Keep this one to yourself, your reading is right here 🤫 👉 ')),
}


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
    return B29.pmuse(p)


def montar(nn):
    v = dict(V[nn])
    nome_img = f'{DIA}-{v["pref"]}-IMG'
    cena_video = (v['cena_en'] if v.get('cena_en') else
                  ('in the evening in a bright real lived-in American living room with white wainscoting and a light oak wood floor, she kneels upright on the floor; '
                   'beside her on the floor a colorful statue of Saint Michael the Archangel, fully visible, inside a circle of small lit white and red candles; '
                   'behind her a dark walnut sideboard with a small framed American flag on it'))
    v.update(cena=('Casual real video ' + cena_video + ', filmed from a static camera about one meter in front of her, looking exactly like a real phone video. '),
             cam='the camera stays static about one meter in front of her with an unchanged framing', fix_muse=True, img=nome_img, lugar_en=v['lugar_pt'])
    fala = list(v['fala']); gestos = [G[g] for g in v['gestos']]; sufs = list(v['sufs'])
    n = len(fala)
    assert len(gestos) == n and len(sufs) == n, (nn, n, len(gestos), len(sufs))
    g_face = v['face_gancho'] or fala[0]
    face = [(CTA_FACE_G, G_CTA_FACE, 'FACE-cta-comentario'), (g_face, v['g_face_gancho'], 'FACE-gancho')]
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
    prompt = prompt_img(v)
    conf = ('Confira primeiro o rosto (a mesma mulher da folha nova, a nora-v4b-blueprint: loira, com sardas, os olhos castanhos, cara de ~35 anos, a pele real '
            'com poros, marquinhas e linhas finas, quase sem maquiagem, o cabelo ondulado solto um pouco abaixo dos ombros; se vier lisinha ou com cara de modelo, '
            f'gere de novo), depois: {v["roupa_pt"]}; {v["conf_obj"]}; {v["bandeira_pt"]}; 5 dedos em cada mão; nada escrito em lugar nenhum.')
    P['pre_gancho'] = {'titulo_secao': 'A imagem (no Muse, antes dos takes)',
                       'conceito': (f'A cópia do vídeo da mineração de 03/12 ({v["roteiro"]}, {v["conta"]}): {v["lugar_pt"]}, de {v["roupa_pt"]}, igual ao vídeo. '
                                    'A Nora menos perfeita (a nora-v4b-blueprint, de 02/12). Ela fala desde o 1º quadro: sem gancho visual, como o vídeo copiado.'),
                       'modo': 'Muse, na conversa da Nora, 1 imagem por vez, só com a nora-v4b-blueprint (a folha nova, de 02/12) anexada.',
                       'etapas': [{'titulo': f'A imagem de todos os takes: {v["lugar_pt"]}; no Muse, só com o blueprint', 'nome': nome_img, 'tipo': 'img',
                                   'anexar': f'só a {BFG.FOLHA} (a folha nova da Nora menos perfeita, de 02/12, em 1K)',
                                   'quadros': f'1 imagem por vez. {conf} Salve como {nome_img}.', 'prompt': prompt}]}
    P['imagens_titulo'] = 'A imagem das falas'
    P['refs'] = [f'{nome_img}: T01 a T{n + nf:02d}']
    P['imagens'] = [{'rotulo': f'IMAGEM 1 · {nome_img}', 'cena': 'gerada no Muse (seção da imagem)', 'anexar': f'a {nome_img}'}]
    T = v['textos']
    P['roteiro'] = {
        'id': f'{nn}-{v["pref"].upper()}-{DIA[1:]}',
        'titulo': f'{nn} · Insta e Face · {v["hora"]} · a cópia do {v["roteiro"]} da mineração de 03/12 · {v["lugar_pt"]}, de {v["roupa_pt"]}',
        'duracao_total': round(palavras / 2.6), 'descricao_instagram': T['insta'], 'descricao_face': T['face'],
    }
    P['videos'] = [{'rotulo': (f'T{i + 1:02d}' if i < n else f'T{i + 1:02d} (só Face)'), 'cena': (sufs[i] if i < n else face[i - n][2]), 'duracao': 10,
                    'primeiro_quadro': f'IMAGEM 1 ({nome_img})', 'acao': '', 'b_roll': '', 'fala': todas_falas[i], 'movimentacao': movs[i], 'arquivo': nomes[i]}
                   for i in range(n + nf)]
    nums = ' e '.join(f'o {t}' for t, _, _ in v['numeros'])
    P['texto_tela'] = {'hook': (f'No Insta, o texto do topo igual ao do vídeo copiado: “{v["topo"]}”, o vídeo todo.' if v['topo'] else
                                'Sem texto no topo, como o vídeo copiado.') + ' No Face, sem texto no topo.',
                       'hook_comeca': '0 s' if v['topo'] else '—', 'hook_termina': 'o fim' if v['topo'] else '—',
                       'hook_alt': f'A legenda eu ponho na edição, no meio da tela (12.3); {nums} na tela, como no vídeo copiado.', 'extras': []}
    B24.mapa(P)
    m = P['mapa_tela']
    m['estilos'][0] = ({'nome': 'Texto no topo (eu ponho)', 'fonte': 'Inter, negrito, caixa alta', 'cor': 'branca com contorno preto', 'tamanho': '2 a 3 linhas',
                        'contorno': 'preto', 'obs': f'“{v["topo"]}”, só no Insta, o vídeo todo (como no {v["roteiro"]}).'} if v['topo'] else
                       {'nome': 'Texto no topo', 'fonte': '—', 'cor': '—', 'tamanho': '—', 'contorno': '—', 'obs': f'NENHUM, como no {v["roteiro"]}.'})
    m['regras'] = [('O texto do topo igual ao do vídeo copiado, só no Insta; ' if v['topo'] else 'Sem texto no topo, como o vídeo copiado; ')
                   + f'{nums} na tela; a legenda no meio (12.3) e a seta grande no fim.', 'Eu ponho tudo (P45); você monta só o vídeo e a música.']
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
         f'cole a fala inteira, do T01 ao T{n + nf:02d}. Confira: {n + nf} takes (o T{n + 1:02d} começa em “{" ".join(face[0][0].split()[:4])}…” e o T{n + 2:02d} é o gancho do Face).'),
        (f'O vídeo inteiro (T01 a T{n + nf:02d}, {n + nf} clipes): no Muse, anexe a {nome_img} + o aviso do Muse + o “COPIAR TUDO JUNTO”. O Muse gera 5 ou 6 '
         f'por vez: depois dos primeiros, mande na mesma conversa, com a mesma imagem: {msg} Repita a mesma mensagem até sair o T{n + nf:02d}.'),
        f'Confira os nomes ao baixar (o site põe “media-generation-” na frente e um código no fim; pode deixar). Se algum vier com nome aleatório, ouça o começo e renomeie: {lista}.',
        (f'Confira cada take: o rosto da folha nova (loira, sardas, a pele real); os olhos castanhos (iguais em todos); {v["roupa_pt"]}; {v["obj_pt"]}; ela fala '
         'uma vez só, sem suspiro, e fecha a boca no fim. Se o Muse recusar: “Generate prompt X again, exactly as written.”'),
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
    fora = [i for i in range(1, n) if (i + 1) not in v['face']]
    como = (f'INSTA ({nn}-final{", com o texto do topo" if v["topo"] else ", sem texto no topo"}): T01 ao T{n:02d}, na ordem. FACE ({nn}-final-FACE, sem texto no topo, '
            f'com a caixa do comentário no fim): {tk(n + 1)} (o gancho de novo) + ' + ', '.join(f'T{i:02d}' for i in v['face']) + f' + {tk(n)} (o comentário). '
            'Ficam fora do Face: o T01 (o Face abre com o gancho gerado de novo) e ' + ', '.join(tk(i) for i in fora)
            + ' (o dinheiro, a ameaça, os pedidos, os prazos e o story; regra 4.1).')
    P['edicao_linha'] = [
        {'quando': 'O que vai em cada vídeo', 'texto': f'Você monta 1 arquivo só, com os {n + nf} takes de fala. A versão do Insta e a do Face eu separo aqui.', 'como': como},
        {'quando': 'A. Antes de tudo', 'texto': f'Projeto novo no CapCut com o {nn}-cortado', 'como': 'Começa direto no T01, sem gancho visual (como o vídeo copiado). Os takes só do Face ficam no fim, como vieram da FusionZ.'},
        {'quando': '1. Do começo ao fim', 'texto': f'A música: {v["musica"]}', 'como': 'Começa no 1º quadro, por baixo da voz o vídeo todo (o som da mineração: a música triste, sem batida e baixa em 7 dos 8 vídeos).'},
        {'quando': f'2. Exportar e me mandar {v["prazo"]}', 'texto': 'Exporte SEM nenhum texto e mande aqui no chat do Code',
         'como': f'1080×1920, nome {nn}-montado (acima de 30 MB, link do Drive). Eu devolvo em ~20 min os 2 prontos: {nn}-final (Insta) e {nn}-final-FACE.'},
    ]
    P['story'] = {'ja_postado': True, 'nota': BFG.STORY_N}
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
            (f'Insta: {v["hora"]}, como reel normal no feed. Face: no mesmo horário, sem texto no topo; abre com o gancho gerado de novo (regra 4.2) e termina no 1º '
             'comentário, sem dinheiro, selos, ameaça, pedidos e prazos (regra 4.1). A legenda no meio da tela; a seta grande no fim.'),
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
