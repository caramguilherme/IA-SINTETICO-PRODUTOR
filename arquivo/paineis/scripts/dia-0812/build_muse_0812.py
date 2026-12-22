# Os 14 painéis de 08/12/2026, em links NOVOS na tiklojinhodogui (os de 06/12 são da caram.guilherme e não abrem daqui):
#  - nora92 a nora97: a copy v2 do Muse (`MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/20-copies-de-venda-v2-08-12.md`), palavra por palavra,
#    com as ações na tela dele (as cartas The Fool e The Tower viradas, o relógio, o papel, o telefone);
#  - nora98: o CONTROLE do Dia 2 (a copy de ameaça, o corpo que mais se repete nas minerações de 17/11 a 05/12:
#    `copy-ia/2026-12-08-maioria-corpo-a/0-A-COPY-QUE-MAIS-SE-REPETE.md`), no cenário e com o hook do nora97 de 06/12, de outra blusa;
#  - noraaq03 a noraaq09: os aquecimentos reescritos pelo Muse (`…/23-aquecimentos-reescritos-08-12.md`).
# A decisão do aluno (08/12): "Os outros 5 de venda passam para a copy nova do Muse? - sim, a mesma copy do muse. ai tem algum dia… que vai ser testado
# essa copy do muse x a copy de ameaça que temos aqui / pode fazer os paineis novos, dos videos de venda e de aquecimento - com as copys do muse. e no video
# que for a copy de ameaça, vc coloca a copy de ameaça"; e, sobre o controle: "usar a que mais se repete nos últimos vídeos que eu te mandei de mineração,
# nas últimas 2-3 semanas".
# O que muda nos de venda, por causa das ações do Muse (o take sai da imagem anexada, e o fim de um take tem de ser o começo do seguinte):
#  - 3 imagens das falas: A (as 3 cartas viradas para baixo), B (a 1ª virada: The Fool) e C (a 2ª também: The Tower); a carta só vira no último take de
#    cada imagem, e as outras ações terminam onde começaram;
#  - uma colagem por imagem (regra 11.9), na ordem em que a Central não junta 2 takes (até 22 palavras).
# Reaproveita o build_mineracao_0312.py (o M) e o build_aquecimento_0312.py (o A). Uso (raiz):
#   python3 -I arquivo/paineis/scripts/dia-0812/build_muse_0812.py [--seco] [nora92 ...]
import copy, re, sys, pathlib, importlib.util, itertools

R = pathlib.Path(__file__).resolve().parents[4]
s = importlib.util.spec_from_file_location('baq', R / 'arquivo/paineis/scripts/dia-0312/build_aquecimento_0312.py')
A = importlib.util.module_from_spec(s); s.loader.exec_module(A)
M = A.M
BFG, B27, B29, B23, B24 = M.BFG, M.B27, M.B29, M.B23, M.B24
V0 = copy.deepcopy(M.V)        # os cenários de 03/12 (sem as cartas): a base dos aquecimentos e do controle
H0 = copy.deepcopy(M.HOOK3)
DOCS = 'MATERIAIS-ANALISE-COPY-MUSE/RESPOSTA-MUSE-08-12-DOCUMENTOS/'
DOC20, DOC21, DOC23 = (DOCS + '20-copies-de-venda-v2-08-12.md', DOCS + '21-plano-datas-andando-08-12.md',
                       DOCS + '23-aquecimentos-reescritos-08-12.md')
COPY_MUSE = 'copy-ia/2026-12-08-muse'
COPY_MAIORIA = 'copy-ia/2026-12-08-maioria-corpo-a'
MAIORIA_DOC = COPY_MAIORIA + '/0-A-COPY-QUE-MAIS-SE-REPETE.md'
for _f in (DOC20, DOC21, DOC23, MAIORIA_DOC):
    assert (R / _f).exists(), _f
DIA = 'd0812'
M.DIA = DIA
HORA_PLANO = {'nora92': 'Dia 1, 22h', 'nora93': 'Dia 2, 22h', 'nora98': 'Dia 2, 01h (logo depois do nora93)', 'nora94': 'Dia 3, 22h',
              'nora95': 'Dia 3, 01h', 'nora96': 'Dia 5, 01h', 'nora97': 'Dia 6, 01h',
              'noraaq03': 'Dia 1; no Dia 4 ele volta em outro painel, gerado de novo (3.2)', 'noraaq04': 'Dia 2',
              'noraaq05': 'Dia 3; no Dia 5 ele volta em outro painel, gerado de novo (3.2)',
              'noraaq06': 'Dia 3; no Dia 6 ele volta em outro painel, gerado de novo (3.2)',
              'noraaq07': 'Dia 2; no Dia 5 ele volta em outro painel, gerado de novo (3.2)', 'noraaq08': 'Dia 6',
              'noraaq09': 'Dia 1; no Dia 4 ele volta em outro painel, gerado de novo (3.2)'}


def hora(nn):
    return f'horário a combinar (no plano do Muse: {HORA_PLANO[nn]}; você me avisa antes de postar)'


# ---------------- a movimentação: as ações do Muse e a conferência por colagem ----------------
_mov0, _conf0 = B27.mov, B27.conferir


def mov(v, g):
    """O gesto 'ACAO: …' é a ação na tela do Muse (as mãos e o olhar de cada take); o resto segue o de sempre."""
    if g.startswith('ACAO:'):
        return (f'Throughout the whole 10 seconds {v["cam"]}; {v["segura"]}; {g[5:].strip()}; from the end of the final sentence of the take until the clip '
                'ends she keeps her lips closed and silent; no zoom and no cuts, each hand has exactly five fingers.')
    return _mov0(v, g)


def conferir(v, fala, gestos):
    """Com várias colagens (v['grupos']), a junção da Central se confere dentro de cada colagem, na ordem em que ela é colada."""
    if not v.get('grupos'):
        return _conf0(v, fala, gestos)
    for g in v['grupos']:
        _conf0(v, [fala[i] for i in g], [gestos[i] for i in g])


B27.mov = mov
B27.conferir = conferir


# ---------------- a leitura dos documentos do Muse ----------------
def ler20():
    t = (R / DOC20).read_text()
    partes = re.split(r'^(nora9[2-7]) — .*$', t, flags=re.M)
    out = {}
    for k in range(1, len(partes), 2):
        nn, sec = partes[k], partes[k + 1]
        linhas = sec.split('\n')
        takes = []
        for j, l in enumerate(linhas):
            m = re.match(r'^(T0[1-8]) \((\d+) palavras\) — (.+?): "(.+)"\s*$', l)
            if m:
                assert len(m.group(4).split()) == int(m.group(2)), (nn, m.group(1), 'a contagem do Muse', len(m.group(4).split()), m.group(2))
                acao = re.match(r'^\s+Ação na tela: (.+)$', linhas[j + 1]).group(1)
                takes.append(dict(t=m.group(1), rot=m.group(3), fala=m.group(4), acao=acao))
        assert [x['t'] for x in takes] == [f'T0{i}' for i in range(1, 9)], nn
        topo = re.search(r'Texto do topo, só no Insta e só durante o hook: "(.+?)"', sec).group(1)
        fm = re.search(r'Terminar com: "(.+?)" \((\d+) palavras\) e depois "(.+?)" \((\d+) palavras\)', sec)
        assert len(fm.group(1).split()) == int(fm.group(2)) and len(fm.group(3).split()) == int(fm.group(4)), nn
        st = re.search(r'^Story: "(.+?)" \((\d+) palavras\) — botão do link: "(.+?)"', sec, flags=re.M)
        out[nn] = dict(takes=takes, topo=topo, fc=fm.group(1), fd=fm.group(3), story=st.group(1), botao=st.group(3))
    assert sorted(out) == [f'nora9{i}' for i in range(2, 8)]
    return out


# os consertos mínimos das travas da 10.13 (as palavras dele, só a ordem ou uma vírgula); cada um avisado ao aluno
CONSERTOS = {
    ('noraaq06', 2): ('Follow me, and I will tell you what Pisces needs to hear next.',              # 10.13b: "Follow me," abre sozinho antes da vírgula
                      'Follow me and I will tell you what Pisces needs to hear next.'),
    ('noraaq08', 1): ('A quiet evening, a candle, and eleven eleven on the clock can make December feel different.',   # 10.13b: "A quiet evening,"
                      'Eleven eleven on the clock, a candle, and a quiet evening can make December feel different.'),
}

# as trocas da 4ª etapa da 4b aprovadas pelo aluno (08/12 ~15h50: "Pode trocar as duas, nos mesmos links"; o Muse concordou e pôs no documento dele)
TROCAS = {
    ('noraaq04', 2): ('Courage is not feeling no fear, it is standing up one more time when you are tired.',
                      'Courage is not the absence of fear, it is standing up one more time when you are tired.'),
    ('noraaq08', 3): ('Follow me for more December messages, and comment which matters most to you.',
                      'Follow me for more December messages, and comment rest, love or peace, whichever you need most.'),
    # 11/12 ~11h20, a 4.1 nova nos aquecimentos (o aluno: "Trocar nos aquecimentos"): a pergunta de escolha com os desejos do quiz no lugar da palavra; sem "money", pelo documento 23 (aquecimento sem dinheiro, a trava do montar_aq)
    ('noraaq05', 3): ("Follow me for more signs, and comment I'm ready if you want to welcome a new chapter.",
                      'Follow me for more signs, and tell me what this chapter should bring, love, peace or luck.'),
    ('noraaq06', 4): ('Follow me for your next message, and comment Pisces if this one felt familiar.',
                      'Follow me for your next message, and tell me what your heart needs most, love, peace or luck.'),
    ('noraaq07', 3): ('Follow me for more messages, and comment your sign with a star if it appears on my paper.',
                      'Follow me for more messages, and tell me which one you would welcome first, love, peace or luck.'),
}


def ler23():
    t = (R / DOC23).read_text()
    partes = re.split(r'^(aq0[3-9]) — .*$', t, flags=re.M)
    out = {}
    for k in range(1, len(partes), 2):
        nn, sec = 'nora' + partes[k], partes[k + 1]
        tks = []
        for m in re.finditer(r'^(T0[1-5]) \((\d+) palavras\) — (.+?): "(.+)"\s*$', sec, flags=re.M):
            assert len(m.group(4).split()) == int(m.group(2)), (nn, m.group(1))
            tks.append(dict(t=m.group(1), rot=m.group(3), fala=m.group(4)))
        for i, x in enumerate(tks):
            if (nn, i) in CONSERTOS:
                antes, depois = CONSERTOS[(nn, i)]
                assert x['fala'] == antes, (nn, i, x['fala'])
                x['fala'], x['conserto'] = depois, antes
            if (nn, i) in TROCAS:
                antes, depois = TROCAS[(nn, i)]
                assert x['fala'] == antes, (nn, i, x['fala'])
                x['fala'], x['troca'] = depois, antes
        fix = re.search(r'^Comentário fixado: "(.+)"\s*$', sec, flags=re.M).group(1)
        out[nn] = dict(takes=tks, fix=fix)
    assert sorted(out) == [f'noraaq0{i}' for i in range(3, 10)]
    return out


D20, D23 = ler20(), ler23()

# ---------------- as cartas, o relógio, o papel e o telefone ----------------
BACK = 'the same plain dark-blue back with a thin gold border and no text'
FOOL = ('the classic picture of The Fool tarot card, a young traveler in colorful clothes stepping toward the edge of a cliff, a white rose in one hand and a '
        'small bundle on a stick over his shoulder, mountains below and a bright yellow sky behind him, with no text, no letters and no numbers anywhere on the card')
TOWER = ('the classic picture of The Tower tarot card, a tall gray stone tower on a rocky peak under a dark stormy sky, struck by a bolt of lightning, its golden '
         'crown knocked off the top and small flames in its windows, with no people, no text, no letters and no numbers anywhere on the card')
FOOLCURTO = 'the classic Fool design with a young traveler at the edge of a cliff holding a white rose and a small bundle on a stick, under a yellow sky, with no text'
TOWERCURTO = 'the classic Tower design with a gray stone tower on a rocky peak struck by lightning, with no people and no text'
CARTAS = f'three tarot cards lying face down in a neat row, each showing {BACK}'
RELOGIO = 'a small round clock with plain tick marks and no numbers'
LOC = {'nora92': 'on the table between the zodiac mat and the camera', 'nora93': 'on the floor between her knees and the ring of candles',
       'nora94': 'on the table in front of her', 'nora95': 'on the bed beside her', 'nora96': 'on the floor beside the plate',
       'nora97': 'on the floor between her knees and the ring of candles'}
OBJ_CARTAS = ('the three cards (each one stays face down or face up exactly as in the reference image until the movement of a take turns it, and a card turned '
              'face up stays face up in its place)')
OBJ_CARTAS_PT = 'as 3 cartas (cada uma virada para baixo ou para cima como na imagem anexada; a carta que vira fica virada, no mesmo lugar)'
TEL_SEM = '(no phone, phone stand or tripod visible)'
FIM_TEL = 'no phone, phone stand or tripod anywhere in the image'
TEL = {'nora92': 'on the table', 'nora95': 'on the bed'}


def com_tel(p, nn):
    """O nora92 e o nora95 têm o telefone dela virado para baixo na cena (a ação do Muse no T05 e no T04): o FIM da imagem deixa só ele."""
    if nn not in TEL:
        return p
    assert FIM_TEL in p, nn
    p = p.replace(FIM_TEL, f'no phone stand or tripod anywhere in the image, and no other phone than her own phone lying face down {TEL[nn]}')
    p = p.replace(TEL_SEM, f'(no phone stand or tripod visible; the only phone is her own phone lying face down {TEL[nn]})')
    B29._ok(p)
    return p


_prompt_img0 = M.prompt_img


def prompt_img(v):
    return com_tel(_prompt_img0(v), v.get('nn', ''))


M.prompt_img = prompt_img

# ---------------- os 6 de venda: o cenário de 03/12 com as cartas ----------------
SEG = {
    'nora92': ('her right hand holds the clear quartz crystal pendulum by the top of its thin silver chain, pinched between the tips of her thumb and index '
               'finger, the other three fingers gently curled, the hand keeping the same natural shape the whole clip, the crystal hanging just above the center '
               'of the round zodiac mat; her left hand rests flat on the table and moves only when the movement of a take has it touch, turn or point at '
               'something, then goes back to rest on the table'),
    'nora93': ('she stays kneeling upright on the wood floor; her hands stay pressed together in prayer at heart height except when the movement of a take has '
               'her touch, turn or point at something, and then they go back to prayer'),
    'nora94': ("one hand holds the devotional picture card upright beside her shoulder the whole clip, a hand's width in front of her face and never covering it; "
               'her other hand rests on the table and moves only when the movement of a take has it touch, turn or point at something'),
    'nora95': ("one hand holds the small white paper with the three handwritten words upright beside her shoulder the whole clip, a hand's width in front of her "
               'face and never covering it; her other hand moves only as the movement of each take describes'),
    'nora96': ('she stays kneeling on the wooden floor beside the bed, close to the camera; her hands rest on her thighs and move only when the movement of a take '
               'has her touch, turn or point at something'),
}
SEG['nora97'] = SEG['nora93']


def acrescenta(t, depois, extra):
    assert t.count(depois) == 1, (depois, t[:80])
    return t.replace(depois, depois + extra)


def cenas_com_cartas():
    V = M.V
    # nora92: as cartas na mesa, entre o tabuleiro e a câmera; o papelzinho em branco e o telefone virado; o relógio na estante
    v = V['nora92']
    v['cena_en'] = acrescenta(v['cena_en'], 'a small amethyst cluster',
                              f'; on the table between the mat and the camera, {CARTAS}, and beside them a small blank white paper slip with nothing written on it '
                              f'and her phone lying face down; on a middle shelf of the bookshelf, {RELOGIO}')
    v['objeto'] += f', {OBJ_CARTAS}, the small blank white paper slip, her phone lying face down on the table and the small round clock on the bookshelf'
    v['obj_pt'] += ', ' + OBJ_CARTAS_PT + ', o papelzinho em branco, o telefone virado para baixo e o reloginho na estante'
    v['conf_obj'] += ('; NA MESA, entre o tabuleiro e a câmera, as 3 cartas viradas para baixo, em fila, com o verso azul-escuro e a borda dourada, sem nada '
                      'escrito; o papelzinho branco em branco e o telefone dela virado para baixo; o reloginho redondo sem números na estante')
    # nora93 e nora97: as cartas no chão, entre os joelhos e o círculo de velas
    for nn in ('nora93', 'nora97'):
        v = V[nn]
        v['prompt_cena'] = acrescenta(v['prompt_cena'], 'with a few pink rose petals between them;', f' on the floor between her knees and the ring of candles, {CARTAS};')
        v['cena_video'] = acrescenta(v['cena_video'], 'in the middle of a ring of small lit tealight candles',
                                     ', with three cards on the floor between her knees and the candles, each face down or face up exactly as in the reference image')
        v['objeto'] += f', {OBJ_CARTAS}'
        v['obj_pt'] += ', ' + OBJ_CARTAS_PT
        v['conf_obj'] += '; NO CHÃO, entre os joelhos e as velas, as 3 cartas viradas para baixo, em fila, com o verso azul-escuro e a borda dourada'
    v = V['nora97']   # o vaso creme à esquerda dela (o T01 do Muse: "olha o vaso") e o relógio na parede cinza (o T04)
    v['prompt_cena'] = acrescenta(v['prompt_cena'], f'{CARTAS};',
                                  f' on the floor at her left side, a large cream ceramic floor vase about 60 centimeters tall; on the light-gray wall behind her, '
                                  f'{RELOGIO};')
    v['cena_video'] += '; a large cream ceramic floor vase at her left side and a small round clock on the light-gray wall'
    v['objeto'] += ', the large cream ceramic floor vase at her left side and the small round clock on the wall'
    v['obj_pt'] += ', o vaso creme à esquerda dela e o reloginho na parede'
    v['conf_obj'] += '; o vaso grande de cerâmica creme no chão, à esquerda dela; o reloginho redondo sem números na parede cinza'
    # nora94: as cartas na mesa, na frente dela
    v = V['nora94']
    v['cena_en'] = acrescenta(v['cena_en'], 'a lit white candle in a short glass jar', f', and closer to her, {CARTAS}')
    v['enquadre'] = 'from the waist up, so the cards on the table are visible'
    v['objeto'] += f', {OBJ_CARTAS}'
    v['obj_pt'] += ', ' + OBJ_CARTAS_PT
    v['conf_obj'] += '; NA MESA, perto dela, as 3 cartas viradas para baixo, em fila, com o verso azul-escuro e a borda dourada'
    # nora95: as cartas na cama, ao lado dela; o relógio no criado-mudo; o telefone virado na cama
    v = V['nora95']
    v['cena_en'] = acrescenta(v['cena_en'], 'turned on at her right side', f', {RELOGIO} on the nightstand under the lamp')
    v['cena_en'] += f'; on the bed beside her, {CARTAS}, and her phone lying face down next to them'
    v['enquadre'] = 'from the waist up, so the bed beside her with the cards is visible'
    v['objeto'] += f', {OBJ_CARTAS}, her phone lying face down on the bed and the small round clock on the nightstand'
    v['obj_pt'] += ', ' + OBJ_CARTAS_PT + ', o telefone virado na cama e o reloginho no criado-mudo'
    v['conf_obj'] += ('; NA CAMA, ao lado dela, as 3 cartas viradas para baixo, em fila, com o verso azul-escuro e a borda dourada, e o telefone dela virado '
                      'para baixo; o reloginho redondo sem números no criado-mudo')
    # nora96: as cartas no chão, ao lado do prato; o relógio no parapeito (a cena vem do hook: a imagem A do hook já tem as 2 coisas)
    v = V['nora96']
    v['cena_video'] += (', with three cards on the floor beside the plate, each face down or face up exactly as in the reference image, and a small round clock '
                        'on the windowsill')
    v['objeto'] += f', {OBJ_CARTAS} and the small round clock on the windowsill'
    v['obj_pt'] += ', ' + OBJ_CARTAS_PT + ' e o reloginho no parapeito'
    v['conf_obj'] += '; NO CHÃO, ao lado do prato, as 3 cartas viradas para baixo, em fila, com o verso azul-escuro e a borda dourada; o reloginho no parapeito'
    for nn in SEG:
        V[nn]['segura'] = SEG[nn]


# ---------------- as ações na tela (o Muse, documento 20), take por take ----------------
# Ajustes meus para a continuidade (avisados ao aluno): a carta só vira no último take de cada imagem, no mesmo lugar; o que ela pega, ela devolve; no
# nora92, o pêndulo fica na mão direita e a esquerda faz tudo; no nora94, a carta de São Miguel fica na mão; no nora95, o papel fica na mão; no nora96, o
# prato não se mexe (o T05 "empurra o prato" mudaria o começo do T06); no nora93 e no nora97, as mãos voltam à oração.
VIRA1 = 'picks up the leftmost card, slowly turns it face up and holds it toward the lens for two seconds so its picture is clearly visible ({}), then lays it face up back in its place'.format(FOOLCURTO)
# 09/12: o aluno quer ver ela pegar e virar a carta (no T06 ela vira "do nada, só de tocar"); no T03 a carta voou quando ela a levou até a câmera.
# Agora ela vira a carta nos dedos, baixinho, e a devolve no mesmo lugar, sem soltar.
VIRA_DEDOS = ('pinches the {0} face-down card by its long edge between her thumb and fingertips, lifts that edge so the card rises just slightly '
              'off the {3}, turns it over in one slow, continuous, clearly visible motion while still holding it, and lays it back down flat in the very '
              'same spot, face up, so its picture is clearly visible ({2}); the card never leaves her fingers until it lies flat again, then that hand '
              'rests beside it; the scene holds only one {1} card, and no card gets thrown, doubled or moved anywhere else, and the card backs stay plain '
              'dark navy blue with a thin gold border exactly as in the image')
PEND = '; the pendulum stays in her right hand the whole clip and never changes hands'
INTOCADAS = 'every card stays face down exactly where it is, untouched: none of them gets lifted, turned or moved and no new card appears'
def vd(pos, nome, curto, lugar):
    return VIRA_DEDOS.format(pos, nome, curto, lugar)
FOOL3 = lambda lugar: vd('leftmost', 'Fool', FOOLCURTO, lugar)
TOWER6 = lambda lugar: vd('middle', 'Tower', TOWERCURTO, lugar)
VIRA2 = 'turns the middle card face up in its place, beside the face-up one, so its picture is clearly visible ({})'.format(TOWERCURTO)
ACOES = {
    # 09/12 (regra 10.15): nenhuma carta é pega, mostrada à câmera ou devolvida; a carta que vira, vira nos dedos, à vista, no mesmo lugar; o take 2 não
    # toca em carta; dos takes 4 em diante (imagem B e C) só os objetos grandes, que a edição da imagem não perde (nada de reloginho, celular ou papel).
    'nora92': {
        2: ('the crystal in her right hand swings in a small circle and then hangs still above the mat; her left hand stays flat on the table the whole clip '
            f'and touches nothing; {INTOCADAS}; her eyes go to the cards and back to the lens'),
        3: f'her left hand {FOOL3("table")}{PEND}; her eyes follow the card and come back to the lens',
        4: ('her left hand stays flat on the table the whole clip and touches nothing; every card stays exactly where it is and nothing new appears on '
            'the table; the pendulum never leaves her right hand; she raises her eyebrows slightly, as if recognizing something familiar, and keeps '
            'looking into the lens'),
        5: ('her left hand stays flat on the table the whole clip and touches nothing; there is no phone anywhere in the scene and none appears; every '
            'card stays exactly where it is; the pendulum never leaves her right hand; she lowers her eyes for a moment with a thoughtful look and then '
            'looks back into the lens'),
        6: f'her left hand {TOWER6("table")}{PEND}',
        7: 'her left hand rests on the table beside the two face-up cards; she looks into the lens with a calm, warm look',
    },
    'nora93': {
        1: 'she glances down at the statue in front of her for a moment and then looks back into the lens with a calm, serious look; her hands stay in prayer',
        2: f'her hands stay pressed together in prayer the whole clip; {INTOCADAS}; she lowers her eyes to the cards and raises them back to the lens',
        3: f'she lowers her hands and her right hand {FOOL3("floor")}; then she brings her hands back together in prayer',
        4: ('she points toward the statue without touching it, then points at the face-up card on the floor without touching it, and brings her hands back '
            'together in prayer; her eyes follow her hand and come back to the lens'),
        5: 'her hands stay pressed together in prayer; she closes her eyes for a moment, then opens them and looks into the lens',
        6: f'she lowers her hands and her right hand {TOWER6("floor")}; then she brings her hands back together in prayer',
        7: 'her hands stay pressed together in prayer; she lowers her eyes to the two face-up cards, then raises them to the lens with a relieved smile',
    },
    'nora94': {
        1: 'she raises the index finger of her free hand beside her face with a serious look, then lowers that hand to the table',
        2: f'her free hand rests flat on the table the whole clip and touches nothing; {INTOCADAS}; the picture card stays upright in her other hand',
        3: f'her free hand {FOOL3("table")}; the picture card stays upright in her other hand',
        4: ('her free hand points at the face-up card on the table without touching it, then at the purple amethyst cluster, and goes back to rest; her eyes '
            'follow her hand'),
        5: 'her free hand rests on the purple amethyst cluster for a moment; she looks at it with a caring look and then back at the lens',
        6: f'her free hand {TOWER6("table")}; the picture card stays upright in her other hand',
        7: 'her free hand rests on the table between the two face-up cards; she looks into the lens with a proud, calm look',
    },
    'nora95': {
        1: 'she holds the paper still beside her shoulder and keeps the index finger of her other hand raised beside her face, with a calm, serious look',
        2: f'she lowers her raised hand and that hand {FOOL3("bed")}; the paper stays upright in her other hand',
        3: 'her free hand points at the paper in her other hand, then at the cards on the bed without touching them, and goes back to her lap',
        4: 'she glances down at the cards on the bed and back at the lens; her free hand stays in her lap and the paper stays upright in her other hand',
        5: 'she looks at the paper in her hand for a moment, then looks back into the lens; her free hand stays in her lap and touches nothing',
        6: f'her free hand {TOWER6("bed")}; the paper stays upright in her other hand',
        7: 'her free hand rests beside the two face-up cards on the bed; she looks into the lens with a calm, hopeful look',
    },
    'nora96': {
        1: ('she glances down at the pale-pink plate half under the bed and then back into the lens with a calm, serious look; her hands rest on her thighs'),
        2: f'her hands rest on her thighs the whole clip and touch nothing; {INTOCADAS}; she glances at the cards and back at the lens',
        3: f'one hand {FOOL3("floor")}',
        4: 'one hand points at the pale-pink plate without touching it and goes back to rest on her thigh; her eyes follow her hand',
        5: 'her fingertips rest on the rim of the pale-pink plate for a moment and she looks down at it, then her hand goes back to her thigh',
        6: f'one hand {TOWER6("floor")}',
        7: 'one hand rests beside the two face-up cards on the floor; she looks into the lens with a relieved, calm look',
    },
    'nora97': {
        1: ('she glances at the tall cream ceramic vase at her left side and then back into the lens with a calm, knowing look; her hands stay in prayer'),
        2: f'her hands stay pressed together in prayer the whole clip; {INTOCADAS}; she lowers her eyes to the cards and raises them back to the lens',
        3: f'she lowers her hands and her right hand {FOOL3("floor")}; then she brings her hands back together in prayer',
        4: ('she points at the statue in front of her and brings her hands back together in prayer; her eyes follow her hand and come back to the lens'),
        5: 'she points at the face-up card on the floor without touching it, then points toward the statue without touching it, and brings her hands back together in prayer',
        6: f'she lowers her hands and her right hand {TOWER6("floor")}; then she brings her hands back together in prayer',
        7: ('she rests her fingertips beside the two face-up cards for a moment, then brings her hands back together in prayer and looks into the lens with a '
            'relieved look'),
    },
}
VIRA = {'nora92': 3, 'nora93': 3, 'nora94': 3, 'nora95': 2, 'nora96': 3, 'nora97': 3}   # o take que vira a 1ª carta; a 2ª vira sempre no T06
# o T01 de cada um, quando não tem ação (o gesto de sempre); o F1 (o T01 gerado de novo, só Face) repete o gesto ou a ação do T01
G_T01 = {'nora92': 'calma'}
SUF = {
    'nora92': ['escorpiao-cama', 'pendulo-tres-cartas', 'mostra-1a-carta', 'numeros', 'telefone-a-noite', 'sem-ritual', 'desejo-celular', 'cta-story'],
    'nora93': ['ajoelhada-oracao', 'tres-cartas', 'mostra-1a-carta', 'numeros', 'acordar-a-noite', 'nada-para-acreditar', 'desejo-acordar', 'cta-story'],
    'nora94': ['nao-mexe-o-dedo', 'tres-cartas', 'mostra-1a-carta', 'numeros', 'decisao-adiada', 'sem-ritual', 'desejo-orgulho', 'cta-story'],
    'nora95': ['tres-signos', 'mostra-1a-carta', 'qual-carta', 'numeros', 'decisao', 'nada-para-decifrar', 'desejo-acordar', 'cta-story'],
    'nora96': ['sal-no-prato', 'tres-cartas', 'mostra-1a-carta', 'numeros', 'peso', 'nao-e-so-seu', 'desejo-mais-leve', 'cta-story'],
    'nora97': ['segredo-no-vaso', 'tres-cartas', 'mostra-1a-carta', 'numeros', 'escolha-adiada', 'nada-para-responder', 'desejo-dormir', 'cta-story'],
}
KW = {'nora92': '222', 'nora93': 'amen', 'nora94': '888', 'nora95': 'blessed', 'nora96': 'yes', 'nora97': 'i believe'}
# 11/12 ~11h55: a mistura que serve nos 2 funis do link, o tarot e a numerologia (o aluno: "Usar a mistura"): money, love, peace or luck; nos aquecimentos, love, peace or luck.
# 11/12 ~11h45: as opções trocadas pelas do quiz novo, o "Abundance Numbers" (o aluno: "Trocar as opções"; MATERIAIS-FUNIL-NB-ING-11-12/LEIA.md).
# 11/12 ~10h30, a 4.1 nova (o aluno: "o pedido no Face pode tirar. Aí a gente usa uma outra pergunta pra pessoa poder responder… Amor, dinheiro ou paz…
# Alguma parada que faça sentido com o funil"; a 42ª leitura: o "Comment [palavra]" conta como engajamento não autêntico): no Face, uma pergunta de escolha
# com os desejos do quiz ("What does your heart want most right now?", BRIEFING-MANIFESTACAO.md), sem palavra imposta. Os já postados ficam como foram.
FC_NOVO = {
    'nora94': 'Tell me below what your next chapter needs most, money, love, peace or luck.',
    'nora95': 'Tell me in the comments what your heart wants first, money, love, peace or luck.',
    'nora96': 'What would you make room for first, money, love, peace or luck? Tell me below.',
    'nora97': 'Which one is your heart quietly asking for, money, love, peace or luck? Tell me below.',
}
# 11/12 ~11h35: as mesmas perguntas para a 2ª rodada do Dia 4 (combinadas com o Muse na 14ª mensagem); entram quando os painéis da 2ª rodada forem gerados
FC_RODADA2 = {
    'nora92': 'Tell me in the comments what you hope finds you first, money, love, peace or luck.',
    'nora93': 'Tell me below what your heart is hoping for most, money, love, peace or luck.',
    'noraaq09': 'Follow me so you do not miss your turn, and tell me what you want first, love, peace or luck.',   # a fala do T04, nas 2 redes
}
for _nn, _fc in FC_NOVO.items():
    D20[_nn]['fc'] = _fc
    KW[_nn] = None


def takes_venda(nn):
    """(categoria, fala, gesto, sufixo) na ordem T01…T08 do Muse, depois o Fc (T09), o Fd (T10) e o F1 (T11). As colagens são outra coisa (grupos)."""
    d = D20[nn]
    out = []
    for k, x in enumerate(d['takes'], 1):
        cat = 'I1' if k == 1 else 'I7' if k == 8 else 'S'
        if k in ACOES[nn]:
            g = f'{nn}-T0{k}'
            M.G[g] = 'ACAO: ' + ACOES[nn][k]
        else:
            g = G_T01.get(nn, 'calma') if k == 1 else 'baixo'
        out.append((cat, x['fala'], g, SUF[nn][k - 1]))
    out.append(('Fc', d['fc'], 'dois', f'FACE-comente-{KW[nn].replace(" ", "-")}' if KW[nn] else 'FACE-pergunta'))
    out.append(('Fd', d['fd'], 'cta_face', 'FACE-1o-comentario'))
    out.append(('F1', d['takes'][0]['fala'], out[0][2], 'FACE-gancho'))
    return out


def junta(a, b):
    """A Central junta a 1ª frase do take seguinte ao anterior se as 2 somam até 22 palavras (B27.conferir)."""
    prox = re.split(r'(?<=[.!?])\s+', b)[0]
    return len(a.split()) + len(prox.split()) <= 22


def ordem_ok(falas, ordem):
    return not any(junta(falas[ordem[j]], falas[ordem[j + 1]]) for j in range(len(ordem) - 1))


def colagens(nn, tks):
    """Uma colagem por imagem (A, B, C), na ordem que a Central não junta; se nenhuma ordem serve, o take do Face sai numa colagem só dele, com a mesma imagem."""
    v1 = VIRA[nn] - 1
    grupos = [('A', list(range(0, v1 + 1)) + [10]), ('B', list(range(v1 + 1, 6))), ('C', [6, 7, 8, 9])]
    falas = [f for _, f, _, _ in tks]
    out = []
    for img, g in grupos:
        achou = next((list(p) for p in itertools.permutations(g) if ordem_ok(falas, p) and p[0] == min(g) or
                      ordem_ok(falas, p) and img == 'C' and p[0] == 6), None)
        if achou:
            out.append((img, achou))
            continue
        for tira in [i for i in g if tks[i][0] in ('F1', 'Fc', 'Fd')]:
            resto = [i for i in g if i != tira]
            achou = next((list(p) for p in itertools.permutations(resto) if ordem_ok(falas, p) and p[0] == min(resto)), None)
            if achou:
                out += [(img, achou), (img, [tira])]
                break
        else:
            raise AssertionError((nn, img, 'nenhuma ordem de colagem serve'))
    return out


CORPO = 'a copy v2 do Muse (as 3 cartas de 2027, a venda de visualização com a 1ª carta virada, os sinais, a cena concreta, a quebra de objeção, o future pacing) + o CTA com motivo'
TEXTOS = {
    'nora92': dict(
        insta=("There's a Scorpio woman lying in bed, wondering what her next chapter might hold ♏️ Your first card already knows, pick three in my Stories 🔮\n"
               'Picture putting your phone down, finally knowing what you want next ✨\n#scorpio #manifestation #2027 #lawofattraction #zodiac'),
        face=("There's a Scorpio woman lying in bed, wondering what her next chapter might hold ♏️ The next part is waiting in the first comment 🔮\n"
              '#scorpio #2027 #manifestation'),
        fix_insta='Scorpio, your first card already knows ♏️ tap my profile picture above and pick three in my Stories',
        fix_face='Scorpio, your three cards are waiting right here ♏️ 👉 '),
    'nora93': dict(
        insta=('I am kneeling before Saint Michael because one prayer has not been answered yet 🕊️ Your first card already knows, pick three in my Stories 🔮\n'
               'Imagine waking up without that knot in your stomach, knowing what to do next ✨\n#manifestation #archangelmichael #2027 #lawofattraction #prayer'),
        face=('I am kneeling before Saint Michael because one prayer has not been answered yet 🕊️ The next part is waiting in the first comment 🔮\n'
              '#archangelmichael #2027 #prayer'),
        fix_insta='One prayer has not been answered yet 🕊️ tap my profile picture above, your three cards are in my Stories',
        fix_face='Your heart already knows the question, the next part is right here 🕊️ 👉 '),
    'nora94': dict(
        insta=("Don't move that finger 👆 The next chapter deserves a closer look. The second part of this message is waiting in my Stories 🔮\n"
               'Picture ending this year proud of yourself, already sure of your next step ✨\n#manifestation #archangelmichael #2027 #lawofattraction #newchapter'),
        face=("Don't move that finger 👆 The next chapter deserves a closer look. The next part is waiting in the first comment 🔮\n"
              '#archangelmichael #2027 #newchapter'),
        fix_insta='Your cards are already speaking 🕊️ tap my profile picture above, the second part is in my Stories',
        fix_face='Your cards are already speaking, the next part of this message is here 🕊️ 👉 '),
    'nora95': dict(
        insta=('Taurus, Gemini and Aquarius ♉️♊️♒️ Your sign may catch your eye, but your question matters just as much. Your first card already knows, pick '
               'three in my Stories 🔮\nPicture waking up sure of your next step ✨\n#taurus #gemini #aquarius #manifestation #2027'),
        face=('Taurus, Gemini and Aquarius ♉️♊️♒️ Your question matters just as much as your sign. The next part is waiting in the first comment 🔮\n'
              '#zodiac #2027 #manifestation'),
        fix_insta='Taurus, Gemini and Aquarius, this reading was meant for you ✨ tap my profile picture above',
        fix_face='Taurus, Gemini and Aquarius, your three cards are right here ✨ 👉 '),
    'nora96': dict(
        insta=('The salt is on the plate, but what are you still trying to put out of sight? 🧂 The second part of this message is waiting in my Stories 🔮\n'
               'Imagine starting the new year lighter, without that weight every morning ✨\n#manifestation #2027 #lawofattraction #newyear #lettinggo'),
        face=('The salt is on the plate, but what are you still trying to put out of sight? 🧂 The rest of this message is waiting in the first comment 🔮\n'
              '#2027 #manifestation #lettinggo'),
        fix_insta='That weight was never yours to carry alone 🧂 tap my profile picture above, the second part is in my Stories',
        fix_face='That weight was never yours to carry alone, the rest of the message is here 🕊️ 👉 '),
    'nora97': dict(
        insta=('There is a secret under this vase, and it has been waiting for you to find it 🤫 Your first card already knows, pick three in my Stories 🔮\n'
               'Picture falling asleep without that doubt keeping you awake ✨\n#manifestation #archangelmichael #2027 #lawofattraction #newchapter'),
        face=('There is a secret under this vase, and it has been waiting for you to find it 🤫 The next part is waiting in the first comment 🔮\n'
              '#archangelmichael #2027 #manifestation'),
        fix_insta='A secret has been waiting for you to find it 🤫 tap my profile picture above and pick three in my Stories',
        fix_face='A secret has been waiting for you to find it, open the next part here 🤫 👉 '),
}
MARCA = {
    'nora92': ('hook visual de 5 planos (a cama que se abre até o cofre; no Face A e B, a capela) + o T01 do Muse (a escorpiana na cama)', 'Escorpião'),
    'nora93': ('hook visual de 5 planos (o ar-condicionado chovendo notas sobre São Miguel; só no Insta) + o T01 do Muse (a oração sem resposta)',
               'a que tem uma oração sem resposta (sem signo)'),
    'nora94': ('hook visual de 4 planos (a árvore de notas com o topo em chamas; só no Insta) + o T01 do Muse (“Don\'t move that finger”)',
               'a do próximo capítulo (sem signo)'),
    'nora95': ('hook visual de 4 planos (o rodapé arrancado com o pé de cabra; só no Insta) + o T01 do Muse (os 3 signos no papel)', 'Touro, Gêmeos e Aquário'),
    'nora96': ('hook visual (o sal no prato, empurrado para debaixo da cama) + o T01 do Muse (o sal no prato)', 'a que quer largar um peso (sem signo)'),
    'nora97': ('hook visual de 5 planos (o fundo falso da despensa; no Face A, a capela) + o T01 do Muse (o segredo debaixo do vaso)',
               'a que tem uma dúvida que tira o sono (sem signo)'),
}
# 10/12 (o aluno: "sim, troca o hook do nora97"; o Muse viu que o nora98 já abre com o vaso no Dia 2): o nora97 troca para o hook 10 da 4ª resposta
# da outra IA, o fundo falso da despensa (`MATERIAIS-ANALISE-COPY-OUTRA-IA/RESPOSTA-4-OUTRA-IA-05-12.md`, "Hook 10"). O nora98 segue com o vaso.
_DESP = ('in the walk-in pantry of her own home (narrow, with white wooden shelves full of ordinary groceries, a light-gray wall and a dark wood '
         'floor; an ordinary American house, never a church, chapel, museum, store or warehouse), ')
_PL = M._pl
HOOK97 = dict(
    ia='o fundo falso da despensa (o hook 10 da 4ª resposta da outra IA; a estante que corre, o painel, a alavanca, a caixa e a parede de compartimentos)',
    texto=None,
    planos=[
        _PL('RAW photo in daylight ' + _DESP + 'seen from the side at a three-quarter angle, framed from her knees up: she stands upright on the floor next to a '
            'tall white wooden shelf unit full of jars, cans and boxes, both hands flat on the side of the shelf unit, about to push it, with a focused, '
            'secretive look and her lips closed;',
            'She pushes the whole shelf unit sideways along the wall; it rolls smoothly on hidden wheels, and a thin vertical seam appears in the wall behind it.',
            'the low rumble of the shelf rolling on the floor',
            'na despensa da casa dela (as prateleiras brancas com mantimentos): ela em pé no chão, as 2 mãos espalmadas na lateral da estante alta',
            'ela empurra a estante inteira de lado, ela corre sobre rodinhas escondidas, e aparece uma fresta vertical na parede'),
        _PL('RAW photo in daylight, in the same pantry of her own home as the previous image (the same white shelves, the same light-gray wall and dark wood floor; '
            'an ordinary house, never a church, chapel or museum), closer: the shelf unit has been rolled aside, and the light-gray wall behind it shows a tall '
            'wooden panel with a small recessed metal handle; her right hand grips the recessed handle;',
            'She pulls the handle and the wooden panel swings open toward her, showing a dark space behind the wall.', 'the creak of the wooden panel',
            'a estante já de lado; na parede, o painel alto de madeira com a alcinha de metal embutida; a mão direita dela na alça',
            'ela puxa a alça e o painel abre na direção dela, mostrando o escuro atrás da parede', prev=True),
        _PL('RAW photo in daylight, in the same pantry of her own home as the previous image (the same white shelves, the same light-gray wall and dark wood floor; '
            'an ordinary house, never a church, chapel or museum), close-up of a long black metal lever fixed on the inside of the open wall, and her right hand '
            'gripping its rubber end; the rest of the hidden space is still dark;',
            'She pulls the lever down, and with a click a narrow metal drawer slides out of the wall by itself.', 'a sharp metallic click and a sliding sound',
            'o close da alavanca preta de metal dentro da parede aberta, a mão direita dela na ponta de borracha',
            'ela puxa a alavanca para baixo e uma gaveta estreita de metal desliza sozinha para fora da parede'),
        _PL('RAW photo in daylight, in the same pantry of her own home as the previous image (the same light-gray wall; an ordinary house, never a church, chapel or '
            'museum), close-up of the narrow metal drawer that came out of the wall: on it, a closed flat gray metal box with a hinged lid; her two hands hold '
            'the front edge of the lid;',
            'She lifts the lid open, and the box is full of banded bundles of hundred-dollar bills; the box and the bundles stay where they are.',
            'the metal squeak of the hinge',
            'o close da gaveta de metal com a caixa cinza fechada; as 2 mãos dela na beirada da tampa',
            'ela levanta a tampa e a caixa está cheia de maços de notas de 100; a caixa e os maços ficam no lugar (ela não pega nenhum)', dinheiro=True),
        _PL('RAW photo in daylight, in the same pantry of her own home as the previous image (the same white shelves, the same light-gray wall and dark wood floor; '
            'an ordinary house, never a church, chapel or museum), wider, from a little behind her: the whole wooden panel stands wide open, and the hidden '
            'space behind the pantry wall is lit by a warm light: a wall of small open compartments, from the floor to the ceiling, each packed with banded '
            'bundles of hundred-dollar bills; she stands upright on the floor in front of it, half turned toward the camera;',
            'The warm light in the hidden space brightens a little; she turns her head to the camera with a calm, knowing look and her lips closed.',
            'a low hum and a soft click of the light',
            'o painel aberto e, atrás da parede, a parede de compartimentos do chão ao teto, todos com maços de notas de 100; ela em pé no chão, meio virada para a câmera',
            'a luz do esconderijo acende um pouco e ela olha para a câmera; ela não pega nada', dinheiro=True)],
    face=_PL('RAW photo in daylight, in the same pantry of her own home as the previous image (the same white shelves, the same light-gray wall and dark wood floor), '
             'wider, from a little behind her: the whole wooden panel stands wide open, and behind the pantry wall there is a small hidden chapel: a statue of '
             'Saint Michael the Archangel with white wings on a simple stone shelf and many white candles, each with a small real flame; she stands upright on the '
             'floor in its doorway, half turned toward the camera;',
             'The candle flames flicker softly; she turns her head to the camera with a calm, knowing look and her lips closed.',
             'the soft crackle of the candles',
             'o painel aberto e, atrás da parede, a capelinha escondida com São Miguel e as velas acesas (chama de verdade); NENHUM dinheiro; ela em pé na porta',
             'as chamas tremem e ela olha para a câmera; nenhum dinheiro'))
# 11/12 ~00h05 (o aluno: "O NORA98 VAI SEM HOOK VISUAL… OS VIDEOS VAO COMEÇAR COM A AVATAR FALANDO DESDE O INICIO DO VIDEO"): a regra 4c nova,
# do nora94 ao nora98 sem hook; o nora92 e o nora93 (já postados) ficam como foram.
SEM_HOOK = {'nora94', 'nora95', 'nora96', 'nora97', 'nora98'}
TOPO_DIA3 = {'nora94': 'o lado SEM dinheiro do teste do topo do Dia 3 (o hook mostra as notas; o texto, não)',
             'nora95': 'o lado COM dinheiro do teste do topo do Dia 3'}


def preparar_vendas():
    cenas_com_cartas()
    for nn in D20:
        d = D20[nn]
        v = M.V[nn]
        tks = takes_venda(nn)
        cols = colagens(nn, tks)
        h = copy.deepcopy(HOOK97 if nn == 'nora97' else H0[nn])
        h['texto'] = d['topo']
        if nn in SEM_HOOK:   # a 4c nova (11/12): sem hook visual; o texto do topo vai por cima dos ~3 s da abertura da fala, só no Insta
            v['topo_fala'] = d['topo']
            v['formato'] = re.sub(r'^hook visual[^+]*\+ ', '', v['formato'])
            v['musica'] = re.sub(r'; no hook, [^)]*\)', '', v['musica'])
            MARCA[nn] = ('falado desde o 1º quadro, sem hook visual (regra 4c, 11/12) + o T01 do Muse' + MARCA[nn][0].split('+ o T01 do Muse', 1)[1], MARCA[nn][1])
            if nn == 'nora96':   # sem o hook do sal, a imagem das falas sai inteira de um prompt (o prato até a metade debaixo da cama, como no fim do hook)
                pc = H0['nora96']['prompt_a']
                for velho, novo in (
                        ('on the floor in front of her, an empty round pale-pink ceramic plate and, next to it, a tall clear glass jar full of coarse pink salt;',
                         'on the floor right beside the bed, a round pale-pink ceramic plate with a small pile of coarse pink salt sits half under the bed, its '
                         f'front edge and the salt still visible, and beside the plate, {CARTAS}; in front of her, a tall clear glass jar of coarse pink salt;'),
                        ('looking straight into the camera with a calm, secretive look; she holds the index finger of one hand against her closed lips in a '
                         'silent shush gesture and her other hand rests on her thigh;',
                         'looking straight into the camera with a calm, serious look and her lips closed; both hands rest on her thighs;'),
                        ('about the size of a sheet of paper, never touching her head;',
                         f'about the size of a sheet of paper, never touching her head, and next to the flag, {RELOGIO};')):
                    assert velho in pc, velho
                    pc = pc.replace(velho, novo)
                v['prompt_cena'] = pc
                v['conf_obj'] += '; ao lado do prato, as 3 cartas viradas para baixo, em fila; o reloginho no parapeito; as 2 mãos nas coxas'
            h = None
        if h and nn == 'nora96':   # os nomes do hook do sal passam para d0812 (os de d0312 são os de 06/12); a imagem A do hook ganha as cartas e o relógio
            for k in ('img_a', 'clip1', 'img_b', 'clip2'):
                h[k] = h[k].replace('d0312', DIA)
            h['prompt_a'] = acrescenta(h['prompt_a'], 'a tall clear glass jar full of coarse pink salt;',
                                       f' beside the plate, {CARTAS};')
            h['prompt_a'] = acrescenta(h['prompt_a'], 'on the windowsill, a small real American cloth flag in a simple wooden frame with glass, about the size of '
                                       'a sheet of paper, never touching her head;', f' on the windowsill, next to the flag, {RELOGIO};')
            h['prompt_clip1'] = h['prompt_clip1']
            h['conf_a'] += '; ao lado do prato, as 3 cartas viradas para baixo, em fila; o reloginho no parapeito'
            h['conf_b'] += '; as 3 cartas ainda viradas para baixo ao lado do prato'
            h['conf_fala'] += '; as 3 cartas viradas para baixo ao lado do prato'
            h['mudanca_fala'] += ' The three face-down cards stay in their place on the floor beside the plate.'
        v.update(nn=nn, hora=hora(nn), takes=tks, hook3=h, textos=TEXTOS[nn], gancho_tipo=MARCA[nn][0], persona=MARCA[nn][1], corpo=CORPO, kw=KW[nn],
                 face_pedido=d['fc'], ab=(nn == 'nora92'), grupos=[g for _, g in cols], colagens=cols)
    M.STORY.update({nn: (D20[nn]['story'], D20[nn]['botao']) for nn in D20})


# ---------------- o controle do Dia 2 (nora98): o corpo A, a copy que mais se repete ----------------
CONTROLE = [   # (categoria, gesto, fala); I2 = do corpo da maioria, só no Insta (a ameaça, o dinheiro, os 7 minutos, os selos, o "amanhã às onze")
    ('I1', 'sussurro', "Keep your mouth shut. If this video showed up for you today, don't tell anyone what's about to happen."),
    ('S', 'calma', "I don't know your name or what you did, but the universe saw your faith. A major turnaround is coming your way."),
    ('S', 'sobrancelha', 'In the coming days, something very unusual is going to start happening in your life.'),
    ('I2', 'olhos', 'There is money and prosperity and someone incredibly wonderful about to show up unexpectedly.'),
    ('I2', 'seria', 'But if you turn your back on this message, the blessings will turn their backs on you too. So take this seriously.'),
    ('S', 'confiante', 'Saint Michael the Archangel has sent a warning. A season of victory and prosperity is coming into your life.'),
    ('S', 'alivio', 'The worst is finally over. I can already see the chains that kept you trapped in scarcity breaking apart.'),
    ('S', 'sorriso', "The doors that wouldn't open for you are finally going to start opening."),
    ('I2', 'inclina', 'In the next seven minutes, a powerful energy of abundance will wash over you and stay for the rest of your life.'),
    ('I2', 'encoraja', "So send this video to yourself right now, because in seven minutes, you're going to come back and confirm this energetic shift."),
    ('I2', 'dois', 'Now save this video, because that will be your first seal. Double tap quickly on the screen.'),
    ('I2', 'pequeno', 'That will be your second seal. Comment two two two so I can see that you did everything.'),
    ('I2', 'confiante', "If you did everything right, tomorrow at eleven you're going to receive incredibly good news confirming the start of this new phase."),
    ('S', 'cuidado', 'But the universe is warning me this shift will only happen to people whose energy is aligned with the frequency of abundance.'),
    ('I2', 'calma', "That's why I left a quick, free reading in my stories that will reveal if you're one of them."),
    ('F1', 'face_gancho', None),
    ('I7', 'baixo', 'So tap my profile picture down below and go check it out right now.'),
    ('I2', 'sorriso', "Because you could be one step away from living everything you've ever dreamed of."),
    ('Fc', 'dois', 'Comment seven seven seven below if you feel this message was meant for you.'),
    ('Fd', 'cta_face', "That's why I left you a quick, free reading. Check the first comment below right now."),
]
SUF98 = ['boca-fechada', 'o-universo-viu', 'algo-incomum', 'dinheiro', 'ameaca', 'sao-miguel', 'correntes', 'portas', 'sete-minutos', 'mande-para-voce',
         'primeiro-selo', 'segundo-selo', 'amanha-as-onze', 'frequencia', 'leitura-rapida', 'FACE-gancho', 'cta-story', 'um-passo', 'FACE-comente-777',
         'FACE-1o-comentario']


def preparar_controle():
    v = copy.deepcopy(V0['nora97'])
    t01 = CONTROLE[0][2]
    tks = [(c, (t01 if c == 'F1' else f), g, SUF98[i]) for i, (c, g, f) in enumerate(CONTROLE)]
    h = None   # a 4c nova (11/12): sem hook visual
    v['topo_fala'] = 'THE BIG WIN IS NEAR. TELL NO ONE.'
    v.update(nn='nora98', pref='controle', hora=hora('nora98'), prazo=M.PRAZO,
             conta='a loira do m03 (o cenário e o hook do nora97 de 06/12: o vaso que gira e vira cofre), com a copy que mais se repete nas minerações de 17/11 a 05/12',
             roteiro='o controle do Dia 2', roupa_pt='blusa cinza-chumbo lisa, de manga comprida, e calça jeans escura',
             roupa='her plain charcoal-gray long-sleeve fitted top with a round neck and no logo, and dark jeans',
             takes=tks, hook3=h, textos=dict(
                 insta=("Keep your mouth shut 🤫 If this video showed up for you today, don't tell anyone what's about to happen. Your quick reading is waiting "
                        'in my stories 🔮\nComment 222 so I can see you did everything ✨\n#manifestation #archangelmichael #222 #lawofattraction #2027'),
                 face=('Keep your mouth shut 🤫 Something very unusual is about to start happening in your life. Your quick reading is waiting in the first comment 🔮\n'
                       '#manifestation #archangelmichael #2027'),
                 fix_insta="The doors that wouldn't open are finally going to start opening 🕊️ tap my profile picture above, your quick reading is in my stories",
                 fix_face='A season of victory is coming into your life, your quick reading is here 🕊️ 👉 '),
             gancho_tipo=('falado desde o 1º quadro, sem hook visual (regra 4c, 11/12) + o T01 da maioria (“Keep your mouth shut”)'),
             persona='a escolhida (sem signo)', corpo='o corpo da maioria (o corpo A: a fé, São Miguel, as correntes, os 7 minutos, os selos, a frequência) + o CTA da leitura rápida',
             formato='falado ajoelhada no chão, as mãos em oração, com São Miguel no círculo de velas', kw='777',
             face_pedido=CONTROLE[18][2], ab=False, free=True, g_face_gancho='she leans in slightly toward the lens with a serious look and her voice gets quieter',
             ord_insta=list(range(15)) + [16, 17], ord_face=[15, 1, 2, 5, 6, 7, 18, 13, 19], grupos=None)
    M.V['nora98'] = v
    M.NOME_CAT['I2'] = 'do corpo da maioria, só Insta'
    M.STORY['nora98'] = ('Is this shift meant for you? A quick reading will tell you.', "SEE IF IT'S YOU")


# ---------------- os aquecimentos (o documento 23) ----------------
PROMPT_SAL_VAZIO = A.PROMPT_SAL.replace('a round pale-pink ceramic plate with a small pile of coarse pink salt and, next to it, a tall clear glass jar of pink salt',
                                        'an empty round pale-pink ceramic plate and, next to it, a tall clear glass jar full of coarse pink salt')
assert PROMPT_SAL_VAZIO != A.PROMPT_SAL
SAL_VAZIO = dict(
    objeto='the empty pale-pink plate and the glass jar full of pink salt on the floor, the bed with the peach-beige duvet and the window blinds',
    obj_pt='o prato rosa vazio e o pote de vidro cheio de sal rosa no chão, na frente dela',
    conf_obj='o prato rosa VAZIO e o pote de vidro cheio de sal rosa no chão, na frente dela',
    cena_video=('at night in a real lived-in American bedroom, she kneels on the medium-brown wooden floor right beside her bed, the side of the bed with a '
                'peach-beige duvet at the right; behind her a window with closed white blinds and soft warm lamp light; on the floor in front of her, an empty '
                'pale-pink plate and a tall glass jar full of coarse pink salt beside it'),
)
GESTOS_AQ = {
    'noraaq03': (['calma', 'cabeca', 'sobrancelha', 'baixo'], 'she holds a calm, serious look and gives one slow nod',
                 ['mulher-que-fala-com-o-ceu', 'musica-no-carro', 'onze-onze', 'siga-comente']),
    'noraaq04': (['confiante', 'cuidado', 'pequeno', 'baixo'], 'she holds a calm, confident look and nods slowly',
                 ['sao-miguel-ao-lado', 'a-mesma-batalha', 'coragem', 'siga-comente']),
    'noraaq05': (['calma', 'seria', 'sorriso', 'baixo'], 'she holds a warm, knowing look and gives one small nod',
                 ['um-capitulo', 'tres-cartas', 'fechar-a-porta', 'siga-comente']),
    'noraaq06': (['calma', 'cuidado', 'encoraja', 'sorriso', 'baixo'], 'she holds a calm, knowing look, as if she can see the woman she is talking about',
                 ['pisciana-na-cama', 'todos-se-apoiam', 'siga-no-meio', 'uma-noite-so-sua', 'siga-comente']),
    'noraaq07': (['aponta', 'seria', 'sorriso', 'baixo'], 'she raises her index finger beside her face with a serious look',
                 ['tres-signos', 'tres-cartas', 'um-comodo-maior', 'siga-comente']),
    'noraaq08': (['inclina', 'cabeca', 'pequeno', 'baixo'], 'she holds a warm, knowing look and gives one small nod',
                 ['dezembro-para-respirar', 'onze-onze', 'tres-cartas', 'siga-comente']),
    'noraaq09': (['aponta', 'sobrancelha', 'pequeno', 'baixo'], 'she raises her index finger beside her face with a serious look',
                 ['tres-signos', 'onze-onze', 'tres-cartas', 'siga-comente']),
}
TEXTOS_AQ = {
    'noraaq03': dict(insta=('There is a woman who still talks to someone in heaven every night 🕊️ Follow me for her next message\n'
                            'Leave a ❤️ if you felt her beside you\n#heaven #signs #manifestation #2027'),
                     face='There is a woman who still talks to someone in heaven every night 🕊️\nLeave a ❤️ if you felt her beside you\n#heaven #signs #2027'),
    'noraaq04': dict(insta=('Saint Michael is standing beside you, and he has not left yet 🕊️ Follow me for the next message\n'
                            'Comment 111 if his reminder reached you\n#archangelmichael #courage #manifestation #2027'),
                     face='Saint Michael is standing beside you, and he has not left yet 🕊️\nComment 111 if his reminder reached you\n#archangelmichael #courage #2027'),
    'noraaq05': dict(insta=('She has been waiting all year for one chapter to finally turn ✨ Follow me for more signs\n'
                            "What should this chapter bring, love, peace or luck? Tell me in the comments\n#newchapter #manifestation #2027 #lawofattraction"),
                     face=("She has been waiting all year for one chapter to finally turn ✨\nWhat should this chapter bring, love, peace or luck? Tell me in the comments\n"
                           '#newchapter #2027')),
    'noraaq06': dict(insta=("There's a Pisces woman lying in bed, wondering what the year ahead might hold ♓️ Follow me for your next message\n"
                            'What does your heart need most, love, peace or luck? Tell me in the comments\n#pisces #zodiac #manifestation #2027'),
                     face=("There's a Pisces woman lying in bed, wondering what the year ahead might hold ♓️\nWhat does your heart need most, love, peace or luck? Tell me in the comments\n"
                           '#pisces #zodiac #2027')),
    'noraaq07': dict(insta=("Cancer, Virgo and Pisces, don't skip this one ♋️♍️♓️ Follow me for more messages\n"
                            'Which would you welcome first, love, peace or luck? Tell me in the comments\n#cancer #virgo #pisces #manifestation #2027'),
                     face=("Cancer, Virgo and Pisces, don't skip this one ♋️♍️♓️\nWhich would you welcome first, love, peace or luck? Tell me in the comments\n"
                           '#cancer #virgo #pisces #2027')),
    'noraaq08': dict(insta=('Imagine a December that gives you room to breathe 🎄 Follow me for more December messages\n'
                            'Comment rest, love or peace, whichever you need most this December\n#december #manifestation #2027 #lawofattraction'),
                     face='Imagine a December that gives you room to breathe 🎄\nComment rest, love or peace, whichever you need most this December\n#december #2027'),
    'noraaq09': dict(insta=('Libra, Scorpio and Capricorn, one of you was meant to see this today ♎️♏️♑️ Follow me so you don\'t miss your turn\n'
                            'Comment your first initial below\n#libra #scorpio #capricorn #manifestation #2027'),
                     face=('Libra, Scorpio and Capricorn, one of you was meant to see this today ♎️♏️♑️\nComment your first initial below\n'
                           '#libra #scorpio #capricorn #2027')),
}


# 11/12 ~13h20, o teste C2 da FILA (o João Chubs, 8º do ranking; o aluno: "ja vamos testar hj"): no Insta, as 2 últimas hashtags
# viram as americanas (#usreels #godblessamerica); ficam as 3 primeiras do nicho (5 no total, a regra 5.2). O Face fica como está.
TAGS_EUA = ['#usreels', '#godblessamerica']


def tags_eua(txt):
    linhas = txt.split('\n')
    i = max(k for k, l in enumerate(linhas) if l.strip().startswith('#'))
    tags = [t for t in linhas[i].split() if t.startswith('#') and t not in TAGS_EUA]
    linhas[i] = ' '.join(tags[:3] + TAGS_EUA)
    return '\n'.join(linhas)


for _t in list(TEXTOS.values()) + list(TEXTOS_AQ.values()):
    _t['insta'] = tags_eua(_t['insta'])

def montar_aq(nn):
    a = A.AQ[nn]
    d = D23[nn]
    base = V0[a['base']]
    v = A.papel(base, a['signos']) if a.get('signos') else copy.deepcopy(base)
    num = nn[-2:]
    gs, g_face, sufs = GESTOS_AQ[nn]
    assert len(gs) == len(d['takes']) == len(sufs), nn
    falas = [x['fala'] for x in d['takes']]
    takes = ([('I1', falas[0], gs[0], sufs[0])] + [('S', falas[i], gs[i], sufs[i]) for i in range(1, len(falas))]
             + [('F1', falas[0], 'face_gancho', 'FACE-gancho')])
    for k in ('hook3', 'hook', 'hook2', 'face_pedido', 'kw', 'face_gancho', 'fala', 'gestos', 'sufs', 'face', 'topo_quando', 'topo_so_hook', 'free'):
        v.pop(k, None)
    v.update(nn=nn, aq=True, hora=hora(nn), prazo=M.PRAZO, roupa=a['roupa'], roupa_pt=a['roupa_pt'], takes=takes, g_face_gancho=g_face,
             textos=dict(TEXTOS_AQ[nn], fix_insta=d['fix'], fix_face=''), gancho_tipo=f'falado desde o 1º quadro: o T01 do Muse (“{falas[0]}”)',
             persona=a['marca'][1], corpo='a copy de aquecimento do Muse (08/12: 1 desejo só, uma cena concreta por take) + o pedido de seguir e comentar, com motivo',
             formato='aquecimento, ' + A.FORMATO[a['base']], pref=f'aq{num}-{base["pref"]}', ab=False, topo=None,
             musica=base['musica'].split('; ')[0] + (' (como no m06)' if a['base'] == 'nora95' else ''), grupos=None)
    if a['base'] == 'nora96':   # o documento 23: "o prato rosa vazio e o pote de vidro cheio de sal rosa no chão, na frente dela"
        v.update(SAL_VAZIO, prompt_cena=PROMPT_SAL_VAZIO)
    assert 'money' not in ' '.join(falas).lower(), nn
    M.V[nn] = v
    P, n, palavras = M.montar(nn)
    T = v['textos']
    nt = len(falas)
    P['roteiro']['titulo'] = (f'{nn} · AQUECIMENTO {num} · Insta e Face · {v["hora"]} · a copy do Muse (08/12), o {a["aq_ia"].split(" (")[0]} · o cenário do '
                              f'{v["roteiro"]} ({v["lugar_pt"]}), de {v["roupa_pt"]}')
    P['pre_gancho']['conceito'] = (f'Aquecimento (sem oferta e sem story): o cenário e o objeto do vídeo de venda do {v["roteiro"]} ({v["conta"]}), com outra roupa '
                                   f'({v["roupa_pt"]}), para não ser a mesma imagem da venda. ' + M.AVATAR_TXT + ' Ela fala desde o 1º quadro, sem hook visual.'
                                   + (' Na cena, o prato rosa VAZIO e o pote cheio de sal (o documento 23 do Muse).' if a['base'] == 'nora96' else ''))
    t_ins = ', '.join(f'T{i:02d}' for i in range(1, nt + 1))
    t_face = ', '.join(f'T{i:02d}' for i in range(2, nt + 1))
    P['edicao_linha'][0]['como'] = (f'INSTA ({nn}-final, sem texto no topo): {t_ins}, na ordem (o pedido de seguir e comentar no fim'
                                    + (', e o do meio no T03, o teste do aq06' if nn == 'noraaq06' else '') + '). '
                                    f'FACE ({nn}-final-FACE, sem texto no topo): T{nt + 1:02d} (o T01 gerado de novo, 4.2), {t_face} (o mesmo pedido, sem troca; '
                                    f'4.1 de 04/12). Fica fora do Face só o T01; fica fora do Insta só o T{nt + 1:02d}.')
    P['comentario_fixado'] = {'insta': T['fix_insta'], 'face': 'Nenhum no Face: o aquecimento não leva link nem comentário da Página.'}
    conserto = [x for x in d['takes'] if x.get('conserto')]
    troca = [x for x in d['takes'] if x.get('troca')]
    P['pecas']['decisao'] = [
        (f'O AQUECIMENTO {num} COM A COPY DO MUSE (o documento 23, de 08/12; o aluno: “pode fazer os paineis novos, dos videos de venda e de aquecimento - com as '
         f'copys do muse”): a fala é a dele, palavra por palavra' + (f', com 1 conserto da trava 10.13b (a abertura curta antes da vírgula): “{conserto[0]["conserto"]}” '
                                                                     f'virou “{conserto[0]["fala"]}”, as mesmas palavras' if conserto else '')
         + (f'; e a troca da 4ª etapa da 4b que você aprovou em 08/12 (e o Muse também): “{troca[0]["troca"]}” virou “{troca[0]["fala"]}”' if troca else '')
         + f'. Sem oferta, sem story, sem dinheiro e sem as palavras de abundância na fala (o Face usa os mesmos takes). A copy: `{DOC23}`; os 4 prompts sobre ela: '
         f'`{COPY_MUSE}/`.'),
        *(['O TESTE DESTE AQUECIMENTO (o Muse): o pedido de seguir no meio, aos ~10 s (o T03), e de novo no fim; 1 variável, 1 vídeo. A medida: a retenção aos 3 e '
           'aos 8 s e os seguidores por view contra os outros aquecimentos do mesmo dia. No Dia 3, ele vai junto com o teste do topo do nora94 e do nora95: são 2 '
           'testes no mesmo dia (13.3b pede 1); a decisão é sua.'] if nn == 'noraaq06' else []),
        (f'A roupa muda ({v["roupa_pt"]}); o cenário e o objeto são os do {v["roteiro"]} ({v["conta"]}), o do {a["base"]}. No plano do Muse (o documento 23), '
         f'o {nn} vai no {HORA_PLANO[nn]}, nunca no dia da venda do mesmo cenário.'),
        (f'A marca no CSV (13.3b): formato “{v["formato"]}”; gancho “{v["gancho_tipo"]}”; corpo “{v["corpo"]}”; cenário “{v["cenario"]}”; '
         f'persona “{v["persona"]}”.'),
        f'{n} takes no Insta ({palavras} palavras, ~{round(palavras / 2.6)} s) + 1 só do Face (o T{nt + 1:02d}) = {n + 1} clipes no Muse, todos com a mesma imagem e pela Central.',
        (f'Insta: {v["hora"]}, como reel normal no feed, sem seta. Face: no mesmo horário, sem texto no topo; abre com o T01 gerado de novo (4.2) e termina no '
         'mesmo pedido de seguir e comentar (sem troca, 4.1 de 04/12); sem comentário com link. A legenda no meio da tela. **Marque o rótulo de IA no post, '
         'no Insta e no Face.** A medida: as views e a % aos 3 e aos 8 s, e os seguidores por view (o Muse); a régua do Gustavo (sprint 3): 100 views ou mais '
         'em ~6 de cada 10 aquecimentos.'),
    ]
    return P, n, palavras


# ---------------- depois do M.montar: as 3 imagens e as colagens dos de venda; os textos novos ----------------
NOMES_IMG = {'A': ('IMG', 'as 3 cartas viradas para baixo'), 'B': ('IMG-B', 'a 1ª carta virada, The Fool'),
             'C': ('IMG-C', 'a 1ª e a 2ª viradas, The Fool e The Tower')}
ESTADO_EN = {'A': ('In the attached image the three cards lie face down: each card stays face down until the movement of a Prompt turns it, and a card '
                   'turned face up stays face up in its place.'),
             'B': ('In the attached image the leftmost card already lies face up (The Fool picture) and the other two lie face down: each card stays as it is '
                   'until the movement of a Prompt turns it, and a card turned face up stays face up in its place.'),
             'C': ('In the attached image the first two cards already lie face up (The Fool and The Tower pictures) and the third lies face down: the third '
                   'card is never turned, and the face-up cards stay face up in their places.')}


def img_nome(v, k):
    return f'{DIA}-{v["pref"]}-' + NOMES_IMG[k][0]


def tres_imagens(P, v, nn):
    tks = v['takes']
    N = len(tks)
    cats = [c for c, *_ in tks]
    falas = [f for _, f, _, _ in tks]
    nomes = [x['arquivo'] for x in P['videos']]
    movs = [x['movimentacao'] for x in P['videos']]
    cols = v['colagens']
    imA, imB, imC = img_nome(v, 'A'), img_nome(v, 'B'), img_nome(v, 'C')
    nimg = {'A': imA, 'B': imB, 'C': imC}
    loc = LOC[nn]
    mud_b = (f'the leftmost of the three cards {loc} now lies face up in its place, showing its front, {FOOL}; the other two still lie face down, showing {BACK}'
             + ('; her raised hand now rests in her lap, and the paper stays upright in her other hand' if nn == 'nora95' else '') + '.')
    mud_c = (f'the middle card {loc} now also lies face up in its place, beside the first one, showing its front, {TOWER}; the first card still shows the same '
             f'Fool picture and the third card still lies face down, showing {BACK}.')
    pb = com_tel(B29.pedit(imA, mud_b), nn)
    pc = com_tel(B29.pedit(imB, mud_c), nn)
    et = P['pre_gancho']['etapas']
    ia = next(k for k, e in enumerate(et) if e.get('nome') == imA)
    novas = [
        {'titulo': '0. A imagem B das falas (editada da A): a 1ª carta virada, The Fool', 'nome': imB, 'tipo': 'img', 'anexar': f'1º a {imA}; 2º a {M.FOLHA}',
         'quadros': (f'1 imagem por vez. Confira: a mesma Nora, a mesma roupa, o mesmo lugar e o mesmo enquadramento da {imA}; a carta da esquerda virada para cima '
                     'NO MESMO LUGAR, com a figura do The Fool (o rapaz na beira do penhasco, a rosa branca, a trouxinha no pau, o céu amarelo) e NENHUM texto; '
                     'as outras 2 ainda viradas para baixo' + ('; a mão que estava erguida agora no colo, o papel na outra mão' if nn == 'nora95' else '')
                     + f'; todos os outros objetos da {imA} continuam no mesmo lugar ({v["obj_pt"]}): se faltar algum, gere de novo (regra 10.15); 5 dedos em cada mão. Salve como {imB}.'), 'prompt': pb},
        {'titulo': '0. A imagem C das falas (editada da B): a 2ª carta virada, The Tower', 'nome': imC, 'tipo': 'img', 'anexar': f'1º a {imB}; 2º a {M.FOLHA}',
         'quadros': (f'1 imagem por vez. Confira: tudo igual à {imB}, menos a carta do meio, agora virada para cima NO MESMO LUGAR, com a figura da The Tower '
                     '(a torre de pedra no alto do rochedo, o raio, a coroa caindo, as chaminhas nas janelas, sem pessoas) e NENHUM texto; a da esquerda segue '
                     f'com o The Fool e a 3ª segue virada para baixo; todos os outros objetos da {imB} continuam no mesmo lugar: se faltar algum, gere de novo (regra 10.15); 5 dedos em cada mão. Salve como {imC}.'), 'prompt': pc},
    ]
    et[ia + 1:ia + 1] = novas
    for k, e in enumerate(et, 1):
        e['titulo'] = re.sub(r'^\d+\. ', f'{k}. ', e['titulo'])
        if not re.match(r'^\d+\. ', e['titulo']):
            e['titulo'] = f'{k}. ' + e['titulo']
    P['pre_gancho']['conceito'] += (' AS 3 IMAGENS DAS FALAS (as ações do Muse com as cartas): a A, com as 3 cartas viradas para baixo; a B, editada da A, com a 1ª '
                                    'virada (The Fool, a 1ª carta do quiz); a C, editada da B, com a 2ª também (The Tower, a 2ª do quiz). A 3ª (The Star) nunca vira.')
    usa = {}
    for img, g in cols:
        for i in g:
            usa[i] = img
    P['imagens_titulo'] = 'As 3 imagens das falas'
    P['refs'] = [f'{nimg[k]}: ' + ', '.join(f'T{i + 1:02d}' for i in sorted(i for i in range(N) if usa[i] == k)) + f' ({NOMES_IMG[k][1]})' for k in 'ABC']
    P['imagens'] = [{'rotulo': f'IMAGEM {j} · {nimg[k]}', 'cena': NOMES_IMG[k][1], 'anexar': f'a {nimg[k]}'} for j, k in enumerate('ABC', 1)]
    for i, x in enumerate(P['videos']):
        j = 'ABC'.index(usa[i]) + 1
        x['primeiro_quadro'] = f'IMAGEM {j} ({nimg[usa[i]]})'
    ct = P['central']
    nc = len(cols)
    for sc in ct['config']:
        for campo in sc['campos']:
            if campo['campo'] == 'COLE SUA COPY AQUI':
                campo['valor'] = ('a fala da colagem que você está fazendo (seção “A fala e a movimentação”), uma colagem por vez: '
                                  + '; '.join(f'a colagem {k + 1} tem {len(g)} take' + ('s' if len(g) > 1 else '') + f' ({nimg[img]})' for k, (img, g) in enumerate(cols)))
            elif campo['campo'] == 'Movimentação':
                campo['valor'] = 'as linhas da mesma colagem, uma por take: ' + ', '.join(f'{len(g)} na colagem {k + 1}' for k, (_, g) in enumerate(cols))
            elif campo['campo'] == 'Conferir':
                campo['valor'] = '; '.join(f'colagem {k + 1}: {len(g)} take' + ('s' if len(g) > 1 else '') for k, (_, g) in enumerate(cols)) + ' (8 ou 10 s cada)'
            elif campo['campo'].startswith('LIVRE'):
                campo['valor'] = (f'colar o texto abaixo (a Nora {v["lugar_pt"]}, de {v["roupa_pt"]}); o mesmo nas {nc} colagens (a imagem de cada colagem muda: '
                                  f'{imA}, {imB} e {imC})')
    def tk(i):
        return f'T{i + 1:02d}'
    ct['colagens'] = [{'titulo': (f'{nn}: colagem {k + 1} de {nc}, na {nimg[img]} ({NOMES_IMG[img][1]}): ' + ', '.join(tk(i) for i in g)
                                  + f' ({len(g)} take' + ('s' if len(g) > 1 else '') + ', nesta ordem: a Central não junta 2 takes)'),
                       'fala': ' '.join(falas[i] for i in g), 'movimentacao': [movs[i] for i in g], 'takes': list(g)} for k, (img, g) in enumerate(cols)]
    ag = ct['agente']
    base = B23.base(nn)['central']['agente']['aviso']
    velho = 'Name each clip with its prompt number (01, 02, 03 and so on).'
    assert velho in base
    fim_regra = (' Each clip says only the words of its own Prompt, once: never words from the previous or the next Prompt, never a sentence twice; '
                 'if the words end before the clip ends, she stays silent.')
    avisos = []
    for k, (img, g) in enumerate(cols):
        t = base.replace(velho, ('This batch has only 1 prompt: generate it ONCE and name it exactly: ' if len(g) == 1 else
                                 'Name each clip with exactly this file name, so the downloaded file already has it: ')
                         + ', '.join(f'Prompt {j + 1} = {nomes[i]}' for j, i in enumerate(g)) + '.')
        t += fim_regra + ' ' + ESTADO_EN[img] + BFG.contagem_muse([falas[i] for i in g]) + BFG.SEM_SUSPIRO
        avisos.append({'titulo': f'AVISO DA COLAGEM {k + 1} ({", ".join(tk(i) for i in g)}; a {nimg[img]})', 'tag': f'cole antes do bloco da Central da colagem {k + 1}',
                       'imagem': nimg[img], 'texto': t})
    ag['aviso'] = avisos[0]['texto']
    ag['avisos'] = avisos
    ag['imagem'] = imA
    lista = ' · '.join(f'{tk(i)} começa em “{" ".join(f.split()[:5])}…” → {nomes[i]}' for i, f in enumerate(falas))
    passos = [f'AS IMAGENS: na seção das imagens, lá em cima, na ordem: a {imA} (A, as 3 cartas viradas para baixo), a {imB} (B, editada da A) e a {imC} '
              '(C, editada da B)' + (', e as do hook.' if v.get('hook3') else '.')]
    for k, (img, g) in enumerate(cols):
        msg = ''
        if len(g) > 6:
            msg = (' O Muse gera 5 ou 6 por vez: depois dos primeiros, mande na mesma conversa, com a mesma imagem: “Now generate the remaining prompts from my '
                   'previous message, exactly as written, in the same order, using the attached image as the first frame of every clip, and name each clip with '
                   'exactly this file name: ' + ', '.join(f'Prompt {j + 1} = {nomes[i]}' for j, i in enumerate(g) if j >= 6) + '.”')
        passos.append(f'COLAGEM {k + 1} de {nc} ({", ".join(tk(i) for i in g)}, nesta ordem; a {nimg[img]}). Na Central: os mesmos campos (seção da Central); cole a fala e '
                      + (f'as {len(g)} linhas' if len(g) > 1 else 'a linha') + f' de movimentação da “Colagem {k + 1} de {nc}”. Confira: {len(g)} take'
                      + ('s' if len(g) > 1 else '') + f'. No Muse: anexe a {nimg[img]} + o AVISO DA COLAGEM {k + 1} + o “COPIAR TUDO JUNTO” da colagem {k + 1}.' + msg)
    passos += [
        f'Confira os nomes ao baixar (o site põe “media-generation-” na frente e um código no fim; pode deixar). Se algum vier com nome aleatório, ouça o começo e renomeie: {lista}.',
        (f'Confira cada take de 0,1 em 0,1 s nas ações: a carta que vira mostra a figura certa, sem texto, e fica virada no mesmo lugar; o que ela pega, ela devolve; '
         f'o rosto da folha nova e os olhos castanhos (iguais em todos); {v["roupa_pt"]}; ela fala uma vez só, sem suspiro, e fecha a boca no fim. Se a ação sair '
         'errada 2 vezes, gere o take com ela parada (o Muse: “gerar só a fala parada é melhor do que inventar uma prova”) e me avise. Se o Muse recusar: '
         '“Generate prompt X again, exactly as written.” Se a voz de um take sair diferente, gere de novo pedindo “exactly the same voice as the other clips of '
         'this video”. Se aparecer o erro de limite do dia, me avise com quantos saíram.'),
    ]
    ag['passos'] = passos
    ag['titulo'] = f'No Muse: {nc} colagens, cada uma com o seu aviso e a sua imagem'
    ins_txt = ', '.join(tk(i) for i in range(N) if cats[i] in M.SO_INSTA)
    face_txt = ', '.join(tk(i) for i in range(N) if cats[i] in M.SO_FACE)
    ag['intro'] = (f'No Muse, na mesma conversa da Nora (a voz). {nc} colagens da Central, uma por imagem (as cartas mudam de uma para a outra), cada uma com o seu '
                   f'aviso: ' + '; '.join(f'a colagem {k + 1} com a {nimg[img]} ({len(g)} clipe' + ('s' if len(g) > 1 else '') + ')' for k, (img, g) in enumerate(cols))
                   + f'. Os do corpo vão no Insta e no Face; só no Insta: {ins_txt}; só no Face: {face_txt}.')
    lst = P['pecas']['lista']
    k0 = next(k for k, x in enumerate(lst) if x['nome'] == imA)
    lst[k0]['descricao'] = v['lugar_pt'] + '; a A: as 3 cartas viradas para baixo'
    lst[k0 + 1:k0 + 1] = [{'nome': imB, 'tipo': 'imagem das falas', 'status': 'gerar', 'onde': 'No Muse (seção da imagem).', 'descricao': 'a B: a 1ª carta virada (The Fool)'},
                          {'nome': imC, 'tipo': 'imagem das falas', 'status': 'gerar', 'onde': 'No Muse (seção da imagem).', 'descricao': 'a C: a 2ª também (The Tower)'}]
    ct['conferir'] = (f'Conferir em cada take: o rosto da folha nova (loira, sardas, a pele real com poros e linhas finas), os olhos castanhos, de {v["roupa_pt"]}, '
                      f'{v["lugar_pt"]}; {v["obj_pt"]}; a carta que vira mostra a figura certa e fica virada; ela fala uma vez só e diz os números por extenso.')
    return cols


def textos_venda(P, v, nn):
    d = D20[nn]
    N = len(v['takes'])
    def tk(i):
        return f'T{i + 1:02d}'
    P['roteiro']['titulo'] = (f'{nn} · Insta e Face · {v["hora"]} · venda com a copy v2 do Muse (08/12) · {v["lugar_pt"]}, de {v["roupa_pt"]}')
    cols = v['colagens']
    dec = P['pecas']['decisao']
    assert dec[0].startswith('A COPY DA OUTRA IA') and dec[1].startswith('A ORDEM DA COLAGEM'), nn
    vira = VIRA[nn]
    dec[0] = (f'A COPY DO MUSE (v2 de 08/12, o documento 20; o aluno: “sim, a mesma copy do muse… pode fazer os paineis novos, dos videos de venda e de aquecimento '
              f'- com as copys do muse”): a fala é a dele, palavra por palavra, do T01 ao T08, e o fim do Face (o pedido de comentário e o 1º comentário); sem '
              f'pedido de comentar, salvar, mandar ou seguir no Insta (3.7b, suspensa até o nora97). A copy: `{DOC20}`; os 4 prompts sobre ela: `{COPY_MUSE}/`. '
              f'O cenário, a roupa e o objeto seguem os do {v["roteiro"]} da mineração de 03/12 ({v["conta"]}).')
    dec[1] = (f'AS AÇÕES NA TELA DO MUSE e as 3 imagens: a carta da esquerda vira no {tk(vira - 1)} (a figura do The Fool, a 1ª do quiz, sem dizer o nome) e a do meio '
              'no T06 (a The Tower, a 2ª do quiz); a 3ª (The Star) nunca vira. Como cada take começa da imagem anexada, há 3 imagens das falas (A, B e C) e a '
              'carta só vira no último take de cada uma; as outras ações (apontar, tocar, olhar) terminam onde começaram. Ajustes meus para a continuidade: '
              + {'nora92': 'o pêndulo fica na mão direita e a esquerda faz tudo; no T05, ela levanta o telefone e devolve virado para baixo; o T02 toca a carta em vez de levantá-la.',
                 'nora93': 'as mãos voltam à oração depois de cada ação; o T02 toca a carta em vez de levantá-la; o T07 olha para as 2 cartas e sorri (o “abre os olhos” pediria começar de olhos fechados).',
                 'nora94': 'a carta de São Miguel fica na mão o vídeo todo; o T02 toca a carta em vez de erguê-la; o T05 toca a ametista sem soltar a carta de São Miguel.',
                 'nora95': 'o papel fica na mão o vídeo todo; o T05 olha o papel e toca a carta do meio em vez de pô-lo de lado; o T07 deixa as cartas onde estão.',
                 'nora96': 'o prato não se mexe (o “empurra o prato mais para debaixo da cama” do T05 mudaria o começo do T06): ela toca a borda e olha.',
                 'nora97': 'as mãos voltam à oração depois de cada ação; o T05 toca a carta “no chão” (o documento diz “na mesa”, mas a cena é no chão).'}[nn]
              + ' Se uma ação sair errada 2 vezes, vai o take com ela parada (o Muse: “gerar só a fala parada é melhor do que inventar uma prova”).')
    dec.insert(2, (f'AS COLAGENS (regra 11.9): uma por imagem, na ordem em que a Central não junta 2 takes (até 22 palavras): '
                   + '; '.join(f'a {k + 1}ª com a {img_nome(v, img)}: ' + ', '.join(tk(i) for i in g) for k, (img, g) in enumerate(cols))
                   + '. Na edição: o Insta = T01 a T08; o Face = ' + ', '.join(tk(i) for i in [10] + list(range(1, 7)) + [8, 9])
                   + f' (o {tk(10)} é o T01 gerado de novo, 4.2; o {tk(8)}, o pedido de comentário; o {tk(9)}, o 1º comentário).'))
    if nn == 'nora93':
        dec.insert(3, ('O TESTE DO DIA 2 (o plano do Muse; o aluno: “ai tem algum dia… que vai ser testado essa copy do muse x a copy de ameaça”): '
                       'este vídeo é o lado “copy do Muse” (22h); o nora98 é o lado “copy de ameaça” (01h), no mesmo cenário, de outra blusa e com outro '
                       'hook (a abertura não repete, 3.2b). A medida, nos 2: as views, a % aos 3 e aos 8 s, os toques no story e os cliques do Tracker. '
                       'Nada muda na copy deste vídeo até a leitura.'))
    for k, x in enumerate(dec):
        if x.startswith('O HOOK VISUAL'):
            dec[k] = x.replace('“' + H0[nn]['texto'] + '”', '“' + v['hook3']['texto'] + '”') if H0[nn]['texto'] in x else x
            if nn in TOPO_DIA3:
                dec[k] += f' O texto do topo do Muse é {TOPO_DIA3[nn]}.'
    k = [k for k, x in enumerate(dec) if 'todos com a mesma imagem e pela Central' in x]
    assert len(k) == 1, nn
    dec[k[0]] = dec[k[0]].replace('todos com a mesma imagem e pela Central', f'com as 3 imagens (A, B e C), pela Central, em {len(cols)} colagens')
    if nn == 'nora92':
        k = next(k for k, x in enumerate(dec) if x.startswith('O HOOK VISUAL'))
        velho = 'No Face: o teste A/B (4.9), a versão A com o hook e o final sem dinheiro.'
        assert velho in dec[k]
        dec[k] = dec[k].replace(velho, 'No Face: o teste A/B com 3 versões (4.9): a A e a B com o hook e o final sem dinheiro (a A muda, a B com o corte em J) e a C sem o hook.')
        k = next(k for k, x in enumerate(dec) if x.startswith('**O FACE VAI PELO TESTE A/B**'))
        dec[k] = ('**O FACE VAI PELO TESTE A/B COM 3 VERSÕES** (regra 4.9; o plano do Muse para o Dia 1, confirmado por ele em 08/12: “o Face do nora92 com A mudo, B '
                  'com corte em J e C sem hook”; tudo da edição): Painel de negócios → Todas as ferramentas → Testes A/B → Criar teste A/B, com 3 variantes. '
                  'Versão A = nora92-final-FACE-A (o hook com o final da capela, mudo: a voz do T01 entra depois do hook); Versão B = nora92-final-FACE-B (o mesmo '
                  'hook, com o corte em J: a voz do T01 entra ainda no último plano); Versão C = nora92-final-FACE-C (sem o hook, abrindo direto no T01 gerado de '
                  'novo). Formato Reel; a mesma legenda e o mesmo rótulo de IA nas 3. Duração de 30 min a 1 h; a métrica que a lista der mais perto das views. '
                  'Quando o vencedor for postado, o 1º comentário com o link vai nele. Me mande o print da tela das opções antes de publicar.')
        e = P['edicao_linha']
        e[0]['como'] = e[0]['como'].replace('FACE (nora92-final-FACE-A e -B', 'FACE (nora92-final-FACE-A, -B e -C')
        assert 'NO FACE, O TESTE A/B (4.9)' in e[0]['como']
        e[0]['como'] = re.sub(r' NO FACE, O TESTE A/B \(4\.9\).*$', (' NO FACE, O TESTE A/B COM 3 VERSÕES (4.9 e o plano do Muse): nora92-final-FACE-A (o hook com '
                              'o final da capela, mudo, e a voz depois dele), nora92-final-FACE-B (o mesmo hook, com o corte em J) e nora92-final-FACE-C (sem o hook); '
                              'o resto igual nas 3.'), e[0]['como'])
        assert 'nora92-final-FACE-A e nora92-final-FACE-B' in e[3]['como']
        e[3]['como'] = e[3]['como'].replace('os 3 prontos: nora92-final (Insta), nora92-final-FACE-A e nora92-final-FACE-B (o teste A/B do Face)',
                                            'os 4 prontos: nora92-final (Insta), nora92-final-FACE-A, -B e -C (o teste A/B do Face, com 3 versões)')
        assert '[o hook, só na A] + ' in e[0]['como'] and 'na frente do Insta e da versão A do Face' in e[1]['como']
        e[0]['como'] = e[0]['como'].replace('[o hook, só na A] + ', '[o hook, na A e na B] + ')
        e[1]['como'] = e[1]['como'].replace('na frente do Insta e da versão A do Face', 'na frente do Insta e das versões A e B do Face')
        e[1]['como'] += ' No Face: na A, o hook mudo, e a voz entra depois dele; na B, o corte em J, como no Insta; a C, sem o hook.'


def textos_controle(P, v):
    dec = P['pecas']['decisao']
    assert dec[0].startswith('A COPY DA OUTRA IA') and dec[1].startswith('A ORDEM DA COLAGEM')
    dec[0] = ('O CONTROLE DO DIA 2 (o plano do Muse: a copy do Muse do nora93 às 22h contra a copy de ameaça à 01h; o aluno: “no video que for a copy de ameaça, vc '
              'coloca a copy de ameaça”; e “usar a que mais se repete nos últimos vídeos… de mineração, nas últimas 2-3 semanas”): a fala é o corpo A, o maior grupo '
              'das minerações de 17/11 a 05/12 (23 vídeos com 80% ou mais do corpo igual; 13 abrem com “Keep your mouth shut”), frase por frase na forma que mais se '
              f'repete, com as trocas mínimas das regras (sem data, 3.9; a 10.13b; até 22 palavras; “Saint” e os números por extenso). Os números e as trocas: '
              f'`{MAIORIA_DOC}`; os 4 prompts sobre ela: `{COPY_MAIORIA}/`. A 3.7b (sem iscas) foi suspensa só para a copy do Muse: aqui as iscas são o controle.')
    dec[1] = ('A ORDEM: 1 colagem só (1 imagem, sem cartas), na ordem do painel. No Insta: T01 a T15, T17 e T18 (a ameaça, o dinheiro, os 7 minutos, os selos, o '
              '“amanhã às onze” e o pedido de comentário vão só no Insta). No Face (4.1: sem ameaça, dinheiro, selos, “mande para você”, 7 minutos e “amanhã às '
              'onze”; como no nora77-FACE): T16 (o T01 gerado de novo, 4.2), T02, T03, T06, T07, T08, T19 (o pedido de comentário, sem troca), T14 e T20 (o 1º '
              'comentário, 4.3). O “prosperity”, o “scarcity” e o “abundance” ficam no Face, como no nora77-FACE: é o teste da 4.8, não regra.')
    dec.insert(2, ('O CENÁRIO E A ABERTURA: o cenário do nora97 de 06/12 (ajoelhada com São Miguel no círculo de velas), com a blusa cinza-chumbo (o nora97 de '
                   '08/12 vai de preto e o nora93, de caramelo). SEM HOOK VISUAL (a regra 4c nova; o aluno, 11/12: “O NORA98 VAI SEM HOOK VISUAL”): ela fala '
                   'desde o 1º quadro; no Insta, o texto do topo “THE BIG WIN IS NEAR. TELL NO ONE.” por cima dos ~3 s da abertura. O mesmo cenário do nora93: a '
                   'copy e a abertura são o que muda (o nora93 teve o hook com a voz a ~2,5 s). Risco, a 2.6: a fala da maioria é de quem vende Appyon; as trocas '
                   'são as mínimas, como no nora81.'))
    for k, x in enumerate(dec):
        if 'O HOOK VISUAL' in x[:20] and v.get('hook3'):
            dec[k] = x.replace('“' + H0['nora97']['texto'] + '”', '“' + v['hook3']['texto'] + '”')
    P['roteiro']['titulo'] = (f'nora98 · Insta e Face · {v["hora"]} · O CONTROLE DO DIA 2: a copy de ameaça (o corpo que mais se repete nas minerações) · '
                              f'{v["lugar_pt"]}, de {v["roupa_pt"]}')
    e = P['edicao_linha']
    assert e[0]['como'].count(' Ficam fora do Face: ') == 1
    e[0]['como'] = re.sub(r' Ficam fora do Face: [^.]*\.', '', e[0]['como'])
    e[0]['como'] += (' Ficam fora do Face: T01 (o T01 do Insta), T04, T05, T09 a T13, T15 e T18 (o corpo da maioria só do Insta) e T17 (o CTA do story). '
                     'Ficam fora do Insta: T16, T19 e T20.')


# Os comentários da Página postados à mão, fora de um painel (a regra 5.5: um texto só volta 2 semanas depois).
# 13/12/2026: o aq05 do Face ganhou o comentário com o link FACE depois dos 17 comentários (a ideia do aluno).
FIX_FACE_A_MAO = {'Love, peace or luck, whatever you chose, your private reading is right here 🕊️ 👉 ',
                  'Libra, Scorpio or Capricorn ♎♏♑ your private reading is right here 👉 '}  # o 2º: o aq09 do Face, 13/12


def checar_textos(nns):
    usados = ({t['fix_face'] for t in B27.TEXTOS.values()} | {t['fix_face'] for t in B29.TEXTOS.values()} | {t['fix_face'] for t in BFG.TEXTOS.values()}
              | {t['fix_face'] for t in M._TEXTOS.values()} | FIX_FACE_A_MAO)
    novos = [M.V[nn]['textos']['fix_face'] for nn in nns if not M.V[nn].get('aq')]
    assert not usados & set(novos) and len(set(novos)) == len(novos), 'o texto do comentário da Página repete (5.5)'
    pedidos = ([M.V[nn]['textos']['insta'].split('\n')[1] for nn in nns] + [a['textos']['insta'].split('\n')[1] for a in A.AQ.values() if a.get('postado')])
    antigos = {t['insta'].split('\n')[1] for t in BFG.TEXTOS.values()}
    assert len(set(pedidos)) == len(pedidos) and not antigos & set(pedidos), 'a 2ª linha da legenda do Insta repete (3.7)'


def sobra_outra_ia(P, nn):
    import json
    t = json.dumps(P, ensure_ascii=False)
    for w in ('outra IA', 'd0312-', '06/12 ~17h10'):
        assert w not in t or nn.startswith('noraaq') and w == 'outra IA' and False, (nn, w, t[max(0, t.find(w) - 200):t.find(w) + 100])


def montar_venda(nn):
    v = M.V[nn]
    P, n, palavras = M.montar(nn)
    if nn == 'nora98':
        textos_controle(P, v)
    else:
        tres_imagens(P, v, nn)
        textos_venda(P, v, nn)
    return P, n, palavras


BUSCA = ('Painel de produção de um vídeo curto: a fala dividida em takes, os prompts de imagem e de vídeo para copiar, os avisos de cada colagem e '
         'as instruções de edição e de postagem. Quem usa copia cada bloco com um botão e segue os passos na ordem. Uma página longa de seções com '
         'caixas de texto e botões de copiar, parecida com um roteiro de gravação ou uma ficha técnica.')


def salvar(P, nn, rot):
    """O B27.salvar e, logo depois do <title>, a meta claude:search que o guia dos artifacts pede em toda página nova."""
    B27.salvar(P, nn, rot)
    f = R / f'PAINEL-{nn.upper()}.html'
    h = f.read_text(encoding='utf-8')
    assert h.count('</title>') == 1 and 'claude:search' not in h and len(BUSCA) < 600
    f.write_text(h.replace('</title>', '</title>\n<meta name="claude:search" content="' + BUSCA + '">', 1), encoding='utf-8')


# 11/12 (o pente fino; o aluno: "Fazer as 2 travas"): os painéis dos vídeos que já foram ao ar não se gravam de novo. Rodado, o gerador
# os refazia com as regras de depois (o perfil de voz de 10/12, a 4c de 11/12) e eles ficavam diferentes do que foi usado e publicado.
# A cada post novo, entra aqui o vídeo e a hora (só regrava com --forcar-postado).
# Aposentados pelo aluno em 14/12 (as cartas do tarot, que não casam com os 2 funis de hoje): não se gravam mais; os painéis em arquivo/paineis/.
APOSENTADOS = {'nora94', 'nora95', 'nora96', 'nora97'}
POSTADOS = {'nora92': '09/12 01h50', 'nora93': '10/12 23h55', 'noraaq04': '09/12 23h47', 'noraaq09': '08/12 18h08', 'nora98': '11/12 02h28', 'noraaq05': '11/12 16h40'}

# 15/12/2026 ~13h, o aluno: "A gente não vai mais usar painel… esquece painel, não vai precisar mais, porque consumia muito token…".
# Os painéis foram para arquivo/paineis/; este gerador não grava mais painel (fica só como biblioteca das funções).
if __name__ == "__main__" and "--forcar-painel" not in sys.argv:
    sys.exit("Sem painel desde 15/12/2026 (decisão do aluno). A copy sai como texto em copy-ia/ e os takes vão para o GS Focus Hub.")

if __name__ == '__main__':
    seco = '--seco' in sys.argv
    forcar = '--forcar-postado' in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    M.COPY_IA = COPY_MUSE
    preparar_vendas()
    preparar_controle()
    todos = [f'nora9{i}' for i in range(2, 9)] + [f'noraaq0{i}' for i in range(3, 10)]
    quais = args or todos
    for nn in quais:
        M.COPY_IA = COPY_MAIORIA if nn == 'nora98' else COPY_MUSE
        M.SO_INSTA = ('I1', 'I7', 'I2') if nn == 'nora98' else ('I1', 'I7')
        if not seco:
            for _a in ('1-ESTRUTURA-INVISIVEL.md', '2-MODELAGEM.md', '3-VARIACOES.md', '4-POTENCIALIZACAO.md'):
                assert (R / M.COPY_IA / _a).exists(), (nn, M.COPY_IA, _a)
        P, n, pal = montar_aq(nn) if nn.startswith('noraaq') else montar_venda(nn)
        print(nn, n, 'takes no Insta,', pal, 'palavras,', len(M.V[nn]['takes']), 'clipes de fala',
              '' if nn.startswith('noraaq') or nn == 'nora98' else '· colagens: ' + ' | '.join(f'{img}: ' + ','.join(f'T{i + 1:02d}' for i in g) for img, g in M.V[nn]['colagens']))
        if nn in APOSENTADOS:
            print(f'   {nn} foi aposentado em 14/12 (as cartas do tarot): o painel não se grava (está em arquivo/paineis/)')
            continue
        if not seco and nn in POSTADOS and not forcar:
            print(f'   {nn} já foi ao ar ({POSTADOS[nn]}): o painel não se grava de novo (o arquivo e o link ficam como foram)')
        elif not seco:
            rot = (f'Painel {nn} · aquecimento {nn[-2:]} · a copy do Muse (08/12)' if nn.startswith('noraaq') else
                   'Painel nora98 · o controle do Dia 2 · a copy de ameaça (o corpo que mais se repete)' if nn == 'nora98' else
                   f'Painel {nn} · venda com a copy v2 do Muse (08/12) · {M.V[nn]["pref"]}')
            salvar(P, nn, rot)
    checar_textos([nn for nn in quais])
