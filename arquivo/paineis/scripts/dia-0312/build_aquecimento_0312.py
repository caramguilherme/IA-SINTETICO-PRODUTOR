# Os 9 AQUECIMENTOS de 04 a 06/12/2026 (noraaq01 a noraaq09), Insta e Face, painéis novos.
# A decisão do aluno (03/12 ~11h): 5 por dia, 3 aquecimentos (de dia e às 18h) e 2 vendas; "9 aquecimentos de 20 a 30 s"; (~22h10) "os videos de
# aquecimento sim, vc precisa fazer o painel novo, do zero".
# - O jeito 1 do `GUIA-VIDEO-DE-AQUECIMENTO.md` (o mais repetido nos materiais: Gustavo, aulas 16, 53, 65, 25, 51 e 64; a comunidade): sem oferta e
#   sem story, com o fim no "me siga e comenta".
# - O cenário e o objeto do vídeo de venda copiado, com OUTRA ROUPA (o Gustavo, 18/11: "não vai usar… a mesma imagem de base"); nunca perto da venda
#   do mesmo cenário.
# - No Insta, o pedido de comentário muda a cada vídeo (3.7) e vem no fim. No Face, o T01 gerado de novo (4.2) e o mesmo pedido de seguir e comentar,
#   sem troca (4.1 de 04/12).
# DESDE 06/12/2026 ~17h (o aluno, ~02h05: "NAO. VAMOS USAR A COPY DE AQUECIMENTO DELA"; ~12h20, às trocas da 7ª resposta dela: "PODE"): a FALA do aq03 ao
#   aq09 é a copy da outra IA, palavra por palavra (`MATERIAIS-ANALISE-COPY-OUTRA-IA/RESPOSTA-6-OUTRA-IA-06-12.md`, a parte 2), com as trocas da 7ª
#   resposta (o T03 do aq03, o T01 do aq06, o T03 do aq07 e o T01 do aq08), as cenas do desejo aprovadas às ~10h50 (o T02 do aq03 e o do aq04), o aq05
#   abrindo só com "Something unexpected may be closer than you think." nas 2 redes e o aq06 com Peixes nas 2 redes (o T01-A e o T04-A, sem a caixa do
#   topo). Os dois-pontos viraram vírgula (o Muse lê "brief pause", 10.13). Os takes na ordem da Central: T01 só Insta, T02 a T04 nos 2, T05 = o T01
#   gerado de novo, só Face. Os horários ficam "a combinar" (o aluno avisa antes; 04/12 ~19h20).
# Uso (raiz): python3 -I arquivo/paineis/scripts/dia-0312/build_aquecimento_0312.py [noraaq03 ...]
import copy, sys, pathlib, importlib.util

R = pathlib.Path(__file__).resolve().parents[4]
s = importlib.util.spec_from_file_location('bm', R / 'arquivo/paineis/scripts/dia-0312/build_mineracao_0312.py')
M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
B27 = M.B27
GUIA = 'GUIA-VIDEO-DE-AQUECIMENTO.md'
RESPOSTA_7 = 'MATERIAIS-ANALISE-COPY-OUTRA-IA/RESPOSTA-7-OUTRA-IA-06-12.md'
for _f in (GUIA, RESPOSTA_7, M.COPY_OUTRA_IA):
    assert (R / _f).exists(), _f

CORPO_AQ = 'a copy de aquecimento da outra IA (a cena ou os números, as 3 cartas de 2027, os 4 desejos) + o pedido de seguir e comentar, sem oferta'
# o formato de cada cenário, sem o hook (o hook visual é só dos vídeos de venda, 04/12)
FORMATO = {'nora92': 'falado sentada à mesa, com o pêndulo sobre o tabuleiro do zodíaco',
           'nora93': 'falado ajoelhada no chão, as mãos em oração, com São Miguel no círculo de velas',
           'nora94': 'falado sentada à mesa, com a carta de São Miguel erguida ao lado do rosto',
           'nora95': 'falado sentada na cama, com o papel dos 3 signos na mão',
           'nora96': 'falado ajoelhada no chão ao lado da cama, com o prato de sal à frente'}


def papel(base, signos):
    """A cena do nora95 (o papel dos signos, o m06) com outros 3 signos."""
    a, b, c = signos
    v = copy.deepcopy(base)
    for k in ('mao_img', 'segura', 'objeto', 'obj_pt', 'conf_obj'):
        v[k] = (v[k].replace('TAURUS, GEMINI and AQUARIUS', f'{a.upper()}, {b.upper()} and {c.upper()}')
                .replace('TAURUS, GEMINI e AQUARIUS', f'{a.upper()}, {b.upper()} e {c.upper()}'))
    assert f'{a.upper()}, {b.upper()} and {c.upper()}' in v['mao_img']
    v.pop('free', None)
    return v


def _tk(t01, g01, s01, corpo, g_face, s_face='FACE-gancho'):
    """Os 5 takes na ordem da Central: o T01 (só Insta), o corpo (T02 a T04, nos 2; o T04 é o pedido de seguir e comentar) e o T01 gerado de novo (só Face, 4.2)."""
    return ([('I1', t01, g01, s01)] + [('S', f, g, s) for f, g, s in corpo] + [('F1', t01, 'face_gancho', s_face)]), g_face


# ---------------- os 9 (o aq01 e o aq02 já foram ao ar: ficam só para a conferência dos pedidos da legenda, 3.7) ----------------
AQ = {
    'noraaq01': dict(postado='~0h de 04/12, Insta e Face (com a v4b)', base='nora95',
                     textos=dict(insta=("Aries, Leo and Sagittarius, this one is for you ♈️♌️♐️ Follow me for the next three signs 🔮\n"
                                        "Comment ♈️ ♌️ or ♐️ if your sign is on the paper\n#aries #leo #sagittarius #manifestation #2027"))),
    'noraaq02': dict(postado='14h45 de 04/12, Insta e Face', base='nora92',
                     textos=dict(insta=("Cancer, something big is about to happen to you ♋️ Follow me so you don't miss your next sign 🔮\n"
                                        "Comment CANCER if this one reached you\n#cancer #zodiac #manifestation #2027"))),
    'noraaq03': dict(base='nora96', aq_ia='AQ03 (a lembrança de alguém da família)',
                     roupa_pt='camiseta azul-marinho de manga comprida, lisa', roupa='her plain navy-blue long-sleeve T-shirt with no logo and dark jeans',
                     tk=_tk("After watching this video, don't say a word.", 'sussurro', 'nem-uma-palavra',
                            [("Sometimes a song in the car brings back someone in heaven, and for a second, you feel her right beside you.", 'cabeca',
                              'musica-no-carro'),
                             ("Eleven eleven on the dashboard, two two two on a receipt, or déjà vu can make an ordinary moment feel personal.", 'sobrancelha',
                              'onze-onze'),
                             ("Follow me for her next message, and leave a heart in the comments if you felt this one.", 'baixo', 'siga-comente')],
                            'she holds a calm, serious look and gives one slow nod'),
                     nota='com a cena do desejo que você aprovou às ~10h50 no T02 e, no T03, a frase nova da 7ª resposta (a de antes repetia o T02 do aq05)',
                     marca=("falado desde o 1º quadro: o T01 dela (“don't say a word”)", 'a que sente falta de alguém da família (sem signo)'),
                     textos=dict(insta=("Sometimes a song in the car brings back someone in heaven 🕊️ Follow me for her next message\n"
                                        "Leave a ❤️ in the comments if you felt this one\n#heaven #signs #manifestation #2027"),
                                 face=("Sometimes a song in the car brings back someone in heaven 🕊️\n"
                                       "Leave a ❤️ in the comments if you felt this one\n#heaven #signs #2027"),
                                 fix_insta='Did you feel her right beside you? 🕊️ follow me for her next message')),
    'noraaq04': dict(base='nora94', aq_ia='AQ04 (São Miguel e a coragem)',
                     roupa_pt='blusa rosa-antigo de manga comprida, lisa', roupa='her plain dusty-rose long-sleeve blouse with no logo',
                     tk=_tk("Don't move that finger, don't move that finger.", 'aponta', 'nao-mexe-o-dedo',
                            [("Saint Michael shows up when you're tired of fighting the same battle, especially as you look toward twenty twenty-seven.",
                              'cuidado', 'sao-miguel'),
                             ("Love, abundance, peace, purpose. Notice which matters most when eleven eleven, two two two, or déjà vu catches your attention.",
                              'pequeno', 'quatro-desejos'),
                             ("Follow me for the next message, and comment one one one if Saint Michael's reminder reached you.", 'baixo', 'siga-comente')],
                            'she raises her index finger beside her face with a serious look'),
                     nota='com a cena do desejo que você aprovou às ~10h50 no T02',
                     marca=("falado desde o 1º quadro: o T01 dela (“Don't move that finger”)", 'a cansada da mesma batalha (sem signo)'),
                     textos=dict(insta=("Saint Michael shows up when you're tired of fighting the same battle 🕊️ Follow me for the next message\n"
                                        "Comment 111 if Saint Michael's reminder reached you\n#archangelmichael #111 #manifestation #2027"),
                                 face=("Saint Michael shows up when you're tired of fighting the same battle 🕊️\n"
                                       "Comment 111 if Saint Michael's reminder reached you\n#archangelmichael #2027"),
                                 fix_insta='Which one matters most to you right now? 🕊️ follow me for the next message')),
    'noraaq05': dict(base='nora93', aq_ia='AQ05 (a expectativa de mudança)',
                     roupa_pt='camisa branca de linho, de botão', roupa='her plain white linen button-up shirt with no logo, and light jeans',
                     tk=_tk("Something unexpected may be closer than you think.", 'inclina', 'algo-inesperado',
                            [("Three cards hold a message for twenty twenty-seven; eleven eleven, two two two, or déjà vu may make you pause.", 'seria',
                              'tres-cartas'),
                             ("Love, abundance, peace, purpose. Which one matters most, and what would you change first?", 'cabeca', 'quatro-desejos'),
                             ("Follow me for more signs, and comment I'm ready if you want to welcome a new chapter.", 'baixo', 'siga-comente')],
                            'she holds a warm, knowing look and gives one small nod'),
                     nota=('abrindo só com “Something unexpected may be closer than you think.”, igual no Insta e no Face (a loteria saiu, pela 7ª resposta; '
                           'decisão sua de ~12h20)'),
                     marca=('falado desde o 1º quadro: o T01 dela (“Something unexpected may be closer than you think”)',
                            'a que espera um capítulo novo (sem signo)'),
                     textos=dict(insta=("Something unexpected may be closer than you think ✨ Follow me for more signs\n"
                                        "Comment I'M READY if you want to welcome a new chapter\n#manifestation #archangelmichael #newchapter #2027"),
                                 face=("Something unexpected may be closer than you think ✨\n"
                                       "Comment I'M READY if you want to welcome a new chapter\n#newchapter #2027"),
                                 fix_insta='Which one would you change first? ✨ follow me for more signs')),
    'noraaq06': dict(base='nora92', aq_ia='AQ06 (Peixes e a mulher que cuida de todos)',
                     roupa_pt='suéter verde-sálvia de tricô', roupa='her plain sage-green knit sweater with no logo',
                     tk=_tk("There's a Pisces woman lying in bed with her phone, wondering what the year ahead might hold.", 'calma', 'mulher-peixes',
                            [("You may be the one everyone leans on, even when your own heart is asking for room. Love, abundance, peace, purpose.",
                              'cuidado', 'todos-se-apoiam'),
                             ("Which one needs attention, and what would you change first?", 'cabeca', 'qual-precisa'),
                             ("Follow me for your next message, and comment Pisces if this one felt familiar.", 'baixo', 'siga-comente')],
                            'she holds a calm, knowing look, as if she can see the woman she is talking about'),
                     nota=('com Peixes no Insta e no Face (o T01-A, com a frase nova da 7ª resposta, sem o “great victory”, e o T04-A; decisão sua de ~10h50), '
                           'sem a caixa do topo (a “SOMETHING BIG IS ABOUT TO HAPPEN” prometia o que a fala dela não promete). A Central junta o '
                           '“Love, abundance, peace, purpose.” ao T02 dela (17 + 4 palavras): fica no T02'),
                     marca=('falado desde o 1º quadro: o T01 dela (a mulher de Peixes na cama)', 'Peixes'),
                     textos=dict(insta=("There's a Pisces woman lying in bed with her phone, wondering what the year ahead might hold ♓️ Follow me for your "
                                        "next message 🔮\nComment PISCES if this one felt familiar\n#pisces #zodiac #manifestation #2027"),
                                 face=("There's a Pisces woman lying in bed with her phone, wondering what the year ahead might hold ♓️\n"
                                       "Comment PISCES if this one felt familiar\n#pisces #zodiac #2027"),
                                 fix_insta='Pisces, which one needs your attention? ♓️ follow me for your next message')),
    'noraaq07': dict(base='nora95', signos=('Cancer', 'Virgo', 'Pisces'), aq_ia='AQ07 (Câncer, Virgem e Peixes)',
                     roupa_pt='camisa jeans clara, de botão', roupa='her plain light-blue denim button-up shirt with no logo',
                     tk=_tk("Cancer Virgo and Pisces, pay close attention and don't you dare skip this video.", 'aponta', 'tres-signos',
                            [("Three cards hold a message for twenty twenty-seven, while eleven eleven and two two two may catch your eye.", 'seria',
                              'tres-cartas'),
                             ("As twenty twenty-seven approaches, what would you like more room for, love, abundance, peace, or purpose?", 'cabeca',
                              'mais-espaco'),
                             ("Follow me for more messages, and comment your sign with a star if it appears on my paper.", 'baixo', 'siga-comente')],
                            'she raises her index finger beside her face with a serious look'),
                     nota='com a frase nova da 7ª resposta no T03 (a de antes repetia o T03 do aq05)',
                     marca=('falado desde o 1º quadro, com o papel dos 3 signos: o T01 dela', 'Câncer, Virgem e Peixes'),
                     textos=dict(insta=("Cancer, Virgo and Pisces, this one is for you ♋️♍️♓️ Follow me for more messages 🔮\n"
                                        "Comment your sign with a ⭐ if it appears on my paper\n#cancer #virgo #pisces #manifestation #2027"),
                                 face=("Cancer, Virgo and Pisces, this one is for you ♋️♍️♓️\n"
                                       "Comment your sign with a ⭐ if it appears on my paper\n#cancer #virgo #pisces #2027"),
                                 fix_insta='Cancer, Virgo or Pisces? ♋️♍️♓️ follow me for more messages')),
    'noraaq08': dict(base='nora94', aq_ia='AQ08 (o dezembro para respirar)',
                     roupa_pt='suéter vinho de gola alta, de tricô', roupa='her plain burgundy knit turtleneck sweater with no logo',
                     tk=_tk("To the person watching this, imagine a December that gives you room to breathe.", 'inclina', 'dezembro-respirar',
                            [("Eleven eleven on the clock, two two two on a receipt, or déjà vu can make an ordinary moment feel different.", 'sobrancelha',
                              'onze-onze'),
                             ("Three cards hold a message about twenty twenty-seven. Love, abundance, peace, or purpose, what matters most?", 'cabeca',
                              'tres-cartas'),
                             ("Follow me for more December messages, and comment which matters most, love, peace, or purpose.", 'baixo', 'siga-comente')],
                            'she holds a warm, knowing look and gives one small nod'),
                     nota='com a frase nova da 7ª resposta no T01 (o “best December” prometia um resultado)',
                     marca=('falado desde o 1º quadro: o T01 dela (o dezembro para respirar)', 'a que quer um dezembro mais leve (sem signo)'),
                     textos=dict(insta=("Imagine a December that gives you room to breathe 🎄 Follow me for more December messages\n"
                                        "Comment which matters most: love, peace or purpose\n#december #manifestation #archangelmichael #2027"),
                                 face=("Imagine a December that gives you room to breathe 🎄\n"
                                       "Comment which matters most: love, peace or purpose\n#december #2027"),
                                 fix_insta='A December with room to breathe 🎄 follow me for more December messages')),
    'noraaq09': dict(base='nora95', signos=('Libra', 'Scorpio', 'Capricorn'), aq_ia='AQ09 (Libra, Escorpião e Capricórnio)',
                     roupa_pt='camisa verde-oliva de botão, lisa', roupa='her plain olive-green button-up shirt with no logo',
                     tk=_tk("Libra Scorpio and Capricorn, pay close attention and don't you dare skip this video.", 'aponta', 'tres-signos',
                            [("When eleven eleven appears on the clock, two two two on a receipt, or déjà vu returns, pause.", 'sobrancelha', 'pausa'),
                             ("Three cards hold a message for twenty twenty-seven. Love, abundance, peace, or purpose, what would you like to change first?",
                              'pequeno', 'tres-cartas'),
                             ("Follow me so you don't miss your turn, and comment the first letter of your name if you're one of these signs.", 'baixo',
                              'siga-comente')],
                            'she raises her index finger beside her face with a serious look'),
                     nota='aprovada por ela como estava',
                     marca=('falado desde o 1º quadro, com o papel dos 3 signos: o T01 dela', 'Libra, Escorpião e Capricórnio'),
                     textos=dict(insta=("Libra, Scorpio and Capricorn, this one is for you ♎️♏️♑️ Follow me so you don't miss your turn 🔮\n"
                                        "Comment the first letter of your name if you're one of these signs\n#libra #scorpio #capricorn #manifestation #2027"),
                                 face=("Libra, Scorpio and Capricorn, this one is for you ♎️♏️♑️\n"
                                       "Comment the first letter of your name if you're one of these signs\n#libra #scorpio #capricorn #2027"),
                                 fix_insta='Libra, Scorpio or Capricorn? ♎️♏️♑️ follow me, your turn is coming')),
}

# A cena do sal sem o hook (o aquecimento é "simples: sem pré-hook", Gustavo, 18/11): a imagem já com o sal no prato na frente dela (no nora96, o prato
# vai até a metade debaixo da cama, o fim do hook; aqui, não)
PROMPT_SAL = ('RAW photo taken at night in a real lived-in American bedroom, from about one meter in front of her at the height of her face (no phone, phone '
              'stand or tripod visible): she kneels on the medium-brown wooden floor right beside her bed, the side of the bed with a peach-beige duvet hanging '
              'down at the right side of the image; behind her a window with closed white blinds and soft warm lamp light; on the floor in front of her, a '
              'round pale-pink ceramic plate with a small pile of coarse pink salt and, next to it, a tall clear glass jar of pink salt; she wears {roupa}; '
              'framed from her waist up, her face in the upper middle of the image, looking straight into the camera with a calm, serious look and her lips '
              'closed; both hands rest on her thighs; on the windowsill, a small real American cloth flag in a simple wooden frame with glass, about the size '
              'of a sheet of paper, never touching her head;')
SAL_NA_FRENTE = dict(
    objeto=('the pale-pink plate with the small pile of pink salt and the glass jar of pink salt on the floor, the bed with the peach-beige duvet and the '
            'window blinds'),
    obj_pt='o prato rosa com o sal e o pote de sal no chão, na frente dela',
    conf_obj='o prato rosa com o montinho de sal e o pote de vidro de sal rosa no chão, na frente dela',
    cena_video=('at night in a real lived-in American bedroom, she kneels on the medium-brown wooden floor right beside her bed, the side of the bed with a '
                'peach-beige duvet at the right; behind her a window with closed white blinds and soft warm lamp light; on the floor in front of her, a '
                'pale-pink plate with a small pile of coarse pink salt and a tall glass jar of pink salt beside it'),
)


def montar(nn):
    a = AQ[nn]
    assert not a.get('postado'), f'o {nn} já foi ao ar ({a["postado"]}): não se gera de novo'
    base = M.V[a['base']]
    v = papel(base, a['signos']) if a.get('signos') else copy.deepcopy(base)
    num = nn[-2:]
    takes, g_face = a['tk']
    for k in ('hook3', 'hook', 'hook2', 'face_pedido', 'kw', 'face_gancho', 'fala', 'gestos', 'sufs', 'face', 'topo_quando', 'topo_so_hook', 'free'):
        v.pop(k, None)
    v.update(aq=True, hora=M.HORA, prazo=M.PRAZO, roupa=a['roupa'], roupa_pt=a['roupa_pt'], takes=takes, g_face_gancho=g_face,
             textos=dict(a['textos'], fix_face=''), gancho_tipo=a['marca'][0], persona=a['marca'][1], corpo=CORPO_AQ,
             formato='aquecimento, ' + FORMATO[a['base']], pref=f'aq{num}-{base["pref"]}', ab=False, topo=None,
             musica=base['musica'].split('; ')[0] + (' (como no m06)' if a['base'] == 'nora95' else ''))
    if a['base'] == 'nora96':
        v.update(SAL_NA_FRENTE, prompt_cena=PROMPT_SAL)
    falas = [f for _, f, _, _ in takes]
    assert 'money' not in ' '.join(falas).lower(), nn
    assert [c for c, *_ in takes] == ['I1', 'S', 'S', 'S', 'F1'], nn
    M.V[nn] = v
    P, n, palavras = M.montar(nn)
    T = v['textos']
    P['roteiro']['titulo'] = (f'{nn} · AQUECIMENTO {num} de 9 · Insta e Face · {v["hora"]} · a copy da outra IA, o {a["aq_ia"]} · o cenário do '
                              f'{v["roteiro"]} ({v["lugar_pt"]}), de {v["roupa_pt"]}')
    P['pre_gancho']['conceito'] = (f'Aquecimento (sem oferta e sem story): o cenário e o objeto do vídeo de venda do {v["roteiro"]} ({v["conta"]}), com outra roupa '
                                   f'({v["roupa_pt"]}), para não ser a mesma imagem da venda. ' + M.AVATAR_TXT + ' Ela fala desde o 1º quadro, sem hook visual.')
    P['edicao_linha'][0]['como'] = (f'INSTA ({nn}-final, sem texto no topo): T01, T02, T03 e T04, na ordem (o pedido de seguir e comentar no fim). '
                                    f'FACE ({nn}-final-FACE, sem texto no topo): T05 (o T01 gerado de novo, 4.2), T02, T03 e T04 (o mesmo pedido de seguir e '
                                    'comentar, sem troca; 4.1 de 04/12). Fica fora do Face só o T01; fica fora do Insta só o T05.')
    P['comentario_fixado'] = {'insta': T['fix_insta'], 'face': 'Nenhum no Face: o aquecimento não leva link nem comentário da Página.'}
    P['pecas']['decisao'] = [
        (f'O AQUECIMENTO {num} DE 9 COM A COPY DA OUTRA IA (decisão sua, 06/12 ~02h05: “VAMOS USAR A COPY DE AQUECIMENTO DELA”; ~12h20, às trocas da '
         f'7ª resposta dela: “PODE”): a fala é a do {a["aq_ia"]}, palavra por palavra, {a["nota"]}. Sem oferta, sem story e sem dinheiro na fala (o Face usa '
         f'os mesmos takes). A copy: `{M.COPY_OUTRA_IA}` (a parte 2) e `{RESPOSTA_7}`; os 4 prompts sobre ela: `{M.COPY_IA}/`.'),
        (f'A roupa muda ({v["roupa_pt"]}); o cenário e o objeto são os do {v["roteiro"]} ({v["conta"]}), o do {a["base"]}. Nunca perto da venda do mesmo '
         'cenário (a agenda de 04/12 ~19h20).'),
        (f'A marca no CSV (13.3b): formato “{v["formato"]}”; gancho “{v["gancho_tipo"]}”; corpo “{v["corpo"]}”; cenário “{v["cenario"]}”; '
         f'persona “{v["persona"]}”.'),
        f'{n} takes no Insta ({palavras} palavras, ~{round(palavras / 2.6)} s) + 1 só do Face (o T05) = {n + 1} clipes no Muse, todos com a mesma imagem e pela Central.',
        (f'Insta: {v["hora"]}, como reel normal no feed, sem seta. Face: no mesmo horário, sem texto no topo; abre com o T01 gerado de novo (4.2) e termina no '
         'mesmo pedido de seguir e comentar (sem troca, 4.1 de 04/12); sem comentário com link. A legenda no meio da tela. **Marque o rótulo de IA no post, '
         'no Insta e no Face.** A medida: as views e a % aos 3 s; a régua do Gustavo (sprint 3): 100 views ou mais em ~6 de cada 10 aquecimentos.'),
    ]
    return P, n, palavras


if __name__ == '__main__':
    # 08/12: os painéis do nora92 ao nora97 e do aq03 ao aq09 saem do arquivo/paineis/scripts/dia-0812/build_muse_0812.py (a copy do Muse);
    # os de 06/12 ficaram em arquivo/paineis/PAINEL-*-0612.html. Este gerador não grava mais na raiz.
    sys.exit('08/12: os painéis do nora92 ao nora97 e do aq03 ao aq09 saem do arquivo/paineis/scripts/dia-0812/build_muse_0812.py; '
             'os de 06/12 estão em arquivo/paineis/PAINEL-*-0612.html')
    pedidos = [a['textos']['insta'].split('\n')[1] for a in AQ.values()] + [v['textos']['insta'].split('\n')[1] for v in M.V.values() if not v.get('aq')]
    assert len(set(pedidos)) == len(pedidos), 'o pedido de comentário repete (3.7)'
    quais = sys.argv[1:] or [k for k in AQ if not AQ[k].get('postado')]   # o aq01 e o aq02 já foram ao ar: não se geram de novo
    for nn in quais:
        P, n, pal = montar(nn)
        print(nn, n, 'takes no Insta,', pal, 'palavras')
        B27.salvar(P, nn, f'Painel {nn} · aquecimento {nn[-2:]} de 9 · a copy da outra IA · {M.HORA.split(" (")[0]}')
