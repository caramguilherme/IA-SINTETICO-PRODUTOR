# Os 9 AQUECIMENTOS de 04 a 06/12/2026 (noraaq01 a noraaq09), Insta e Face, painéis novos.
# A decisão do aluno (03/12 ~11h): 5 por dia, 3 aquecimentos (de dia e às 18h) e 2 vendas; "9 aquecimentos de 20 a 30 s"; (~22h10) "os videos de
# aquecimento sim, vc precisa fazer o painel novo, do zero".
# - O jeito 1 do `GUIA-VIDEO-DE-AQUECIMENTO.md` (o mais repetido nos materiais: Gustavo, aulas 16, 53, 65, 25, 51 e 64; a comunidade): o vídeo de
#   venda copiado, cortado em ~25 a 30 s (o gancho, a promessa), sem oferta e sem story, com o fim trocado por "me siga e comenta".
# - A matriz A1 a A9: `copy-ia/2026-12-03-mineracao/3-VARIACOES.md` (os 3 prompts, regra 4b). Sem "money" na fala (assim o Face usa os mesmos takes, 4.1).
# - O cenário e o objeto do vídeo de venda copiado, com OUTRA ROUPA (o Gustavo, 18/11: "não vai usar… a mesma imagem de base"); a ordem dos dias
#   evita, no mesmo dia, o cenário das 2 vendas daquele dia.
# - No Insta, o pedido de comentário muda a cada vídeo (3.7) e vem no fim, depois da promessa (a leitura de 03/12 ~16h20: o pedido aos ~6 s do nora91
#   veio junto com a queda de 47% para 13% entre os 3 e os 8 s). No Face, sem pedido (4.1) e com o gancho gerado de novo (4.2).
# Uso (raiz): python3 -I ferramentas-painel/dia-0312/build_aquecimento_0312.py [noraaq01 ...]
import copy, sys, pathlib, importlib.util

R = pathlib.Path(__file__).resolve().parents[2]
s = importlib.util.spec_from_file_location('bm', R / 'ferramentas-painel/dia-0312/build_mineracao_0312.py')
M = importlib.util.module_from_spec(s); s.loader.exec_module(M)
B27 = M.B27
GUIA = 'GUIA-VIDEO-DE-AQUECIMENTO.md'
assert (R / GUIA).exists()

FACE_SIGNOS = '{s}, pay close attention, because this message found you for a reason.'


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


# ---------------- os 9 (na ordem de postar) ----------------
# 04/12 (as vendas do dia: o R2 às 21h e o R3 à 0h) → os cenários do R4, do R1 e do R5
# 05/12 (as vendas: o R4 às 21h e o R5 à 0h) → os do R3, do R2 e do R1
# 06/12 (a venda: o R2 às 21h) → os do R4, do R3 e do R4
AQ = {
    'noraaq01': dict(base='nora95', signos=('Aries', 'Leo', 'Sagittarius'), A='A3 (o H09 + o CORPO 3 + o CTA 2)',
                     hora='até 0h00 de 03 para 04/12 (quinta; até 22h em Nova York; o aluno, 03/12 ~23h10)', prazo='assim que terminar de gerar',
                     roupa_pt='suéter lilás de tricô, de gola redonda', roupa='her plain soft lilac crew-neck knit sweater with no logo',
                     fala=["Aries Leo and Sagittarius, pay close attention, don't you dare skip this video.",
                           "I don't know your name or what you've done, but the universe saw your faith, and things are finally turning your way.",
                           "Picture waking up excited about your life, with someone wonderful showing up when you least expect it. Your unlucky chapter is closing.",
                           "Follow me for the next three signs, and comment your sign below if it's on my paper."],
                     gestos=['aponta', 'calma', 'sorriso', 'baixo'], sufs=['tres-signos', 'sua-fe', 'promessa', 'siga-comente'],
                     textos=dict(insta=("Aries, Leo and Sagittarius, this one is for you ♈️♌️♐️ Follow me for the next three signs 🔮\n"
                                        "Comment ♈️ ♌️ or ♐️ if your sign is on the paper\n#aries #leo #sagittarius #manifestation #2027"),
                                 face="Aries, Leo and Sagittarius, this message found you for a reason ✨\n#aries #leo #sagittarius #2027",
                                 fix_insta='Which sign are you? ♈️♌️♐️ The next three signs come tomorrow 🔮')),
    'noraaq02': dict(base='nora92', A='A4 (o H02 + o CORPO 1 + o CTA 2)',
                     hora='15h00 de 04/12 (sexta; 13h em Nova York)', prazo='até ~14h15 de 04/12',
                     roupa_pt='cardigã creme de tricô sobre camiseta branca', roupa='her plain cream knit cardigan over a plain white T-shirt, no logo',
                     topo='CANCER: SOMETHING BIG IS ABOUT TO HAPPEN TO YOU',
                     fala=["There's a Cancer woman lying in bed with her phone in her hand who is about to receive a great victory.",
                           "You're the one who handles everything, who never asks for help, who says I'm fine without blinking.",
                           "The worst is already over, and the universe saw every single tear.",
                           "Follow me so you don't miss your next sign, and comment Cancer below if this one reached you."],
                     gestos=['calma', 'cuidado', 'alivio', 'baixo'], sufs=['mulher-cancer', 'resolve-tudo', 'cada-lagrima', 'siga-comente'],
                     textos=dict(insta=("Cancer, something big is about to happen to you ♋️ Follow me so you don't miss your next sign 🔮\n"
                                        "Comment CANCER if this one reached you\n#cancer #zodiac #manifestation #2027"),
                                 face="Cancer, the universe saw every single tear ♋️\n#cancer #zodiac #2027",
                                 fix_insta='Cancer, the worst is already over ♋️ follow me for your next sign')),
    'noraaq03': dict(base='nora96', A='A5 (o H13 + o CORPO 5 + o CTA 2)',
                     hora='horário a combinar (o das 18h de 04/12 passou; você me avisa antes de postar)', prazo='uns 45 min antes do horário que você me avisar',
                     roupa_pt='camiseta azul-marinho de manga comprida, lisa', roupa='her plain navy-blue long-sleeve T-shirt with no logo and dark jeans',
                     fala=["After watching this video, don't say a word.",
                           "A woman in your family who is now in heaven asked me to bring you a message that can't wait.",
                           "The worst season of your life is already over, and the blessings are coming for you in one single wave.",
                           "Follow me so her next message finds you too, and write a heart in the comments if you felt her."],
                     gestos=['sussurro', 'cuidado', 'alivio', 'baixo'], sufs=['nem-uma-palavra', 'parente-no-ceu', 'pior-fase', 'siga-comente'],
                     textos=dict(insta=("Someone in heaven wanted you to hear this 🕊️ Follow me so her next message finds you too\n"
                                        "Write a ❤️ if you felt her\n#heaven #signs #manifestation #2027"),
                                 face="Someone in heaven wanted you to hear this 🕊️\n#heaven #signs #2027",
                                 fix_insta='She is still with you 🕊️ follow me for her next message')),
    'noraaq04': dict(base='nora94', A='A1 (o H06 + o CORPO 3 + o CTA 2)',
                     hora='12h00 de 05/12 (sábado; 10h em Nova York)', prazo='até ~11h15 de 05/12',
                     roupa_pt='blusa rosa-antigo de manga comprida, lisa', roupa='her plain dusty-rose long-sleeve blouse with no logo',
                     fala=["Don't move that finger, don't move that finger.",
                           "To the person watching this, the universe saw your faith, and prosperity and someone incredibly wonderful are about to appear.",
                           "Saint Michael the Archangel sent a warning. The worst is finally over, and the doors that stayed closed are opening.",
                           "Follow me so you don't miss the next message, and comment one one one below so I know it reached you."],
                     gestos=['aponta', 'sobrancelha', 'alivio', 'baixo'], sufs=['nao-mexe-o-dedo', 'sua-fe', 'sao-miguel', 'siga-comente'],
                     textos=dict(insta=("Don't move that finger 👆 Saint Michael sent this for you 🕊️ Follow me for the next message\n"
                                        "Comment 111 so I know it reached you\n#archangelmichael #111 #manifestation #2027"),
                                 face="Saint Michael sent this for you 🕊️ The doors that stayed closed are opening\n#archangelmichael #2027",
                                 fix_insta='The doors are opening 🕊️ follow me for the next message')),
    'noraaq05': dict(base='nora93', A='A2 (o H04 + o CORPO 2 + o CTA 2)',
                     hora='15h00 de 05/12 (sábado; 13h em Nova York)', prazo='até ~14h15 de 05/12',
                     roupa_pt='camisa branca de linho, de botão', roupa='her plain white linen button-up shirt with no logo, and light jeans',
                     fala=["You're going to win the lottery. There will be some kind of celebration, or you'll receive something.",
                           "Something truly extraordinary is about to happen in your life. If you're watching this, it's because the universe chose you.",
                           "The portal of abundance just opened for you, and you didn't find this video by accident.",
                           "Follow me so you don't miss what comes next, and type I'm ready in the comments if you feel it."],
                     gestos=['olhos', 'sobrancelha', 'confiante', 'baixo'], sufs=['loteria', 'escolhida', 'portal', 'siga-comente'],
                     face_gancho="If this video appeared to you today, keep your mouth shut after watching it.",
                     g_face_gancho='she leans in slightly toward the lens with a serious look and her voice gets quieter',
                     textos=dict(insta=("Something extraordinary is about to happen in your life 🍀 Follow me so you don't miss what comes next\n"
                                        "Type I'M READY if you feel it\n#manifestation #archangelmichael #luck #2027"),
                                 face="If this found you today, keep it to yourself 🤫 Something extraordinary is coming\n#archangelmichael #2027",
                                 fix_insta='The portal just opened for you 🍀 follow me for what comes next')),
    'noraaq06': dict(base='nora92', A='A8 (o H03 + o CORPO 1 + o CTA 2)',
                     hora='18h00 de 05/12 (sábado; 16h em Nova York)', prazo='até ~17h15 de 05/12',
                     roupa_pt='suéter verde-sálvia de tricô', roupa='her plain sage-green knit sweater with no logo',
                     topo='PISCES: SOMETHING BIG IS ABOUT TO HAPPEN TO YOU',
                     fala=["There's a Pisces woman lying in bed with her phone in her hand who is about to receive a great victory.",
                           "You're the one who gives everything to everyone, and nobody imagines you cry in the shower so nobody hears.",
                           "This video is the sign you've been waiting for. The worst is already over, and the universe saw every single tear.",
                           "Follow me so your next sign finds you, and comment Pisces below if you felt this one."],
                     gestos=['calma', 'cuidado', 'alivio', 'baixo'], sufs=['mulher-peixes', 'da-tudo', 'o-sinal', 'siga-comente'],
                     textos=dict(insta=("Pisces, something big is about to happen to you ♓️ Follow me so your next sign finds you 🔮\n"
                                        "Comment PISCES if you felt this one\n#pisces #zodiac #manifestation #2027"),
                                 face="Pisces, this is the sign you've been waiting for ♓️\n#pisces #zodiac #2027",
                                 fix_insta='Pisces, the universe saw every tear ♓️ follow me for your next sign')),
    'noraaq07': dict(base='nora95', signos=('Cancer', 'Virgo', 'Pisces'), A='A6 (o H10 + o CORPO 3 + o CTA 2)',
                     hora='12h00 de 06/12 (domingo; 10h em Nova York)', prazo='até ~11h15 de 06/12',
                     roupa_pt='camisa jeans clara, de botão', roupa='her plain light-blue denim button-up shirt with no logo',
                     fala=["Cancer Virgo and Pisces, pay close attention, don't you dare skip this video.",
                           "The person who stopped to watch this video is about to see a huge turn in her life, and it's no coincidence.",
                           "Saint Michael the Archangel sent a warning. The chains are breaking, and the doors that stayed closed are finally opening.",
                           "Follow me so you don't miss what's coming, and comment your sign with a star if it's on my paper."],
                     gestos=['aponta', 'sobrancelha', 'alivio', 'baixo'], sufs=['tres-signos', 'virada', 'sao-miguel', 'siga-comente'],
                     textos=dict(insta=("Cancer, Virgo and Pisces, this one is for you ♋️♍️♓️ Follow me so you don't miss what's coming 🔮\n"
                                        "Comment your sign with a ⭐ if it's on the paper\n#cancer #virgo #pisces #manifestation #2027"),
                                 face="Cancer, Virgo and Pisces, this message found you for a reason ✨\n#cancer #virgo #pisces #2027",
                                 fix_insta='Cancer, Virgo or Pisces? ♋️♍️♓️ follow me, more signs are coming')),
    'noraaq08': dict(base='nora94', A='A7 (o H07 + o CORPO 4 + o CTA 2)',
                     hora='15h00 de 06/12 (domingo; 13h em Nova York)', prazo='até ~14h15 de 06/12',
                     roupa_pt='suéter vinho de gola alta, de tricô', roupa='her plain burgundy knit turtleneck sweater with no logo',
                     fala=["To the person watching this, you're about to have the best December of your whole year.",
                           "There's a December somewhere very close where this already happened. You wake up and there's nothing to brace for.",
                           "Saint Michael the Archangel sent a sign. A season of victory is approaching your life, and the worst is finally behind you.",
                           "Follow me so you don't miss the rest of December, and comment the day you want this to start."],
                     gestos=['sobrancelha', 'sorriso', 'alivio', 'baixo'], sufs=['melhor-dezembro', 'dezembro-vivido', 'sao-miguel', 'siga-comente'],
                     textos=dict(insta=("You're about to have the best December of your whole year 🎄 Follow me so you don't miss the rest of it\n"
                                        "Comment the day you want this to start 📅\n#december #manifestation #archangelmichael #2027"),
                                 face="You're about to have the best December of your whole year 🎄\n#december #manifestation #2027",
                                 fix_insta='The best December of your year starts now 🎄 follow me for the rest of it')),
    'noraaq09': dict(base='nora95', signos=('Libra', 'Scorpio', 'Capricorn'), A='A9 (o H11 + o CORPO 3 + o CTA 2)',
                     hora='18h00 de 06/12 (domingo; 16h em Nova York)', prazo='até ~17h15 de 06/12',
                     roupa_pt='camisa verde-oliva de botão, lisa', roupa='her plain olive-green button-up shirt with no logo',
                     fala=["Libra Scorpio and Capricorn, pay close attention, don't you dare skip this video.",
                           "The universe saw your faith, and in the next few days, something very unusual is going to start happening in your life.",
                           "Someone incredibly wonderful is about to appear when you least expect it. The worst is finally behind you.",
                           "Follow me so you don't miss your turn, and comment the first letter of your name if you're one of these signs."],
                     gestos=['aponta', 'calma', 'sorriso', 'baixo'], sufs=['tres-signos', 'sua-fe', 'alguem', 'siga-comente'],
                     textos=dict(insta=("Libra, Scorpio and Capricorn, this one is for you ♎️♏️♑️ Follow me so you don't miss your turn 🔮\n"
                                        "Comment the first letter of your name if you're one of these signs\n#libra #scorpio #capricorn #manifestation #2027"),
                                 face="Libra, Scorpio and Capricorn, this message found you for a reason ✨\n#libra #scorpio #capricorn #2027",
                                 fix_insta='Libra, Scorpio or Capricorn? ♎️♏️♑️ follow me, your turn is coming')),
}

# A5 sem o hook do sal (o aquecimento é "simples: sem pré-hook", Gustavo, 18/11): a imagem já com o sal no prato, como a das falas do nora96
PROMPT_SAL = ('RAW photo taken at night in a real lived-in American bedroom, from about one meter in front of her at the height of her face (no phone, phone '
              'stand or tripod visible): she kneels on the medium-brown wooden floor right beside her bed, the side of the bed with a peach-beige duvet hanging '
              'down at the right side of the image; behind her a window with closed white blinds and soft warm lamp light; on the floor in front of her, a '
              'round pale-pink ceramic plate with a small pile of coarse pink salt and, next to it, a tall clear glass jar of pink salt; she wears {roupa}; '
              'framed from her waist up, her face in the upper middle of the image, looking straight into the camera with a calm, serious look and her lips '
              'closed; both hands rest on her thighs; on the windowsill, a small real American cloth flag in a simple wooden frame with glass, about the size '
              'of a sheet of paper, never touching her head;')


# 04/12/2026 ~13h40, a 4ª etapa da 4b nos aquecimentos (a trava pede; `copy-ia/2026-12-03-mineracao/4-POTENCIALIZACAO.md`): 1 take cada, na cena concreta
# do swipe file, sem dinheiro (o Face usa os mesmos takes).
POT_AQ = {
    'noraaq02': (3, "Picture finally sleeping through the night, without that weight on your shoulders. The universe saw every single tear."),
    'noraaq03': (3, "The worst season of your life is over. Picture waking up with peace in your heart and blessings coming in one wave."),
    'noraaq04': (2, "To the person watching this, the universe saw your faith, and someone incredibly wonderful is about to walk into your life."),
    'noraaq05': (3, "The portal of abundance just opened, and your lucky era is starting. You didn't find this video by accident."),
    'noraaq06': (3, "This video is the sign you've been waiting for. Your unlucky chapter is closing, and the universe saw every tear."),
    'noraaq07': (2, "The person who stopped to watch this video is about to see things finally going her way, and it's no coincidence."),
    'noraaq08': (3, "Saint Michael the Archangel sent a sign. Picture waking up excited about your day, with the worst finally behind you."),
    'noraaq09': (2, "The universe saw your faith, and in the next few days, things are finally going to start turning your way."),
}
for _k, (_t, _f) in POT_AQ.items():
    AQ[_k]['fala'][_t - 1] = _f


def montar(nn):
    a = AQ[nn]
    base = M.V[a['base']]
    v = papel(base, a['signos']) if a.get('signos') else copy.deepcopy(base)
    num = nn[-2:]
    v.update(aq=True, hora=a['hora'], prazo=a['prazo'], roupa=a['roupa'], roupa_pt=a['roupa_pt'], fala=a['fala'], gestos=a['gestos'], sufs=a['sufs'],
             face=[2, 3, 4], textos=dict(a['textos'], fix_face=''), topo=a.get('topo'), topo_so_hook=False,
             pref=f'aq{num}-{base["pref"]}')
    v.pop('hook', None)
    v.pop('hook2', None)   # 04/12: o hook visual é só dos vídeos de venda
    if a['base'] == 'nora96':
        v['prompt_cena'] = PROMPT_SAL
    if a.get('face_gancho'):
        v['face_gancho'], v['g_face_gancho'] = a['face_gancho'], a['g_face_gancho']
    elif a.get('signos'):
        s1, s2, s3 = a['signos']
        v['face_gancho'] = FACE_SIGNOS.format(s=f'{s1} {s2} and {s3}')
    else:
        v['face_gancho'] = None
    assert 'money' not in ' '.join(v['fala']).lower(), nn
    M.V[nn] = v
    P, n, palavras = M.montar(nn)
    nome_img = f'{M.DIA}-{v["pref"]}-IMG'
    T = v['textos']
    P['roteiro']['titulo'] = (f'{nn} · AQUECIMENTO {num} de 9 · Insta e Face · {v["hora"]} · {a["A"]} · o cenário do {v["roteiro"]} ({v["lugar_pt"]}), '
                              f'de {v["roupa_pt"]}')
    P['roteiro']['duracao_total'] = round(palavras / 2.6)
    P['pre_gancho']['conceito'] = (f'Aquecimento (sem oferta e sem story): o cenário e o objeto do vídeo de venda do {v["roteiro"]} ({v["conta"]}), com outra roupa '
                                   f'({v["roupa_pt"]}), para não ser a mesma imagem da venda. ' + M.AVATAR_TXT + ' Ela fala desde o 1º quadro.')
    ag = P['central']['agente']
    ag['passos'][0] = (f'Na Central: preencha como na seção da Central (o LIVRE, a voz, o prompt de consistência de voz e as {n + 1} linhas de movimentação do '
                       f'{nn}) e cole a fala inteira, do T01 ao T{n + 1:02d}. Confira: {n + 1} takes (o T{n + 1:02d} é o gancho do Face, gerado de novo).')
    ag['intro'] = (f'No Muse, na mesma conversa da Nora (a voz). São {n + 1} clipes de fala, todos com a {nome_img}, pela Central, numa colagem só: os {n} do Insta '
                   f'e, no fim, o gancho do Face gerado de novo.')
    face_txt = f'T{n + 1:02d} (o gancho de novo) + ' + ', '.join(f'T{i:02d}' for i in v['face'])
    # 04/12 (o aluno: "os videos no face precisam voltar a pedir comentario"): o Face do aquecimento leva o T04 (seguir e comentar, sem troca)
    P['edicao_linha'][0]['como'] = (f'INSTA ({nn}-final{", com o texto do topo" if v["topo"] else ", sem texto no topo"}): T01 ao T{n:02d}, na ordem (o pedido de '
                                    f'seguir e comentar no fim). FACE ({nn}-final-FACE, sem texto no topo): {face_txt} (o mesmo pedido de seguir e comentar, sem troca; '
                                    'regra 4.1 de 04/12). Fica fora do Face só o T01 (o Face abre com o gancho gerado de novo).')
    P['comentario_fixado'] = {'insta': T['fix_insta'], 'face': 'Nenhum no Face: o aquecimento não leva link, comentário com link nem pedido.'}
    P['story'] = {'ja_postado': True, 'nota': ('Aquecimento: não faça story por causa deste vídeo e não fale do story. O story novo do dia sai com o vídeo de venda das '
                                               '21h (regra 6.1, 04/12); se o de ontem ainda estiver no ar, deixe. Antes de abrir o Insta, confira o IP e os EUA no mylocation.org.')}
    P['pecas']['decisao'] = [
        (f'O AQUECIMENTO {num} DE 9 (decisão sua de 03/12: 3 por dia, de dia e às 18h; o jeito 1 do `{GUIA}`, o mais repetido nos materiais): o vídeo de venda da '
         f'mineração cortado em ~25 a 30 s (o gancho e a promessa), sem oferta e sem story, com o fim trocado por “me siga e comenta”. É o {a["A"]} da matriz '
         f'(`{M.COPY_IA}/3-VARIACOES.md`), sobre o {v["roteiro"]} ({v["conta"]}).'),
        (f'A roupa muda ({v["roupa_pt"]}); o cenário e o objeto são os do {v["roteiro"]}. No mesmo dia, as vendas usam outros cenários, para nenhum vídeo do dia '
         'parecer repetido.'),
        (f'A marca no CSV (13.3b): formato “aquecimento, {v["formato"]}”; gancho “{v["gancho_tipo"]}”; corpo “cortado, sem oferta”; cenário “{v["cenario"]}”; '
         f'persona “{v["persona"] if not a.get("signos") else " e ".join(a["signos"])}”.'),
        f'{n} takes no Insta ({palavras} palavras, ~{round(palavras / 2.6)} s) + 1 só do Face = {n + 1} clipes no Muse, todos com a mesma imagem e pela Central.',
        (f'Insta: {v["hora"]}, como reel normal no feed. Face: no mesmo horário, sem texto no topo; abre com o gancho gerado de novo (4.2) e termina no mesmo pedido '
         'de seguir e comentar (sem troca, 4.1 de 04/12); sem comentário com link. Marque o rótulo de IA no post, no Insta e no Face. A medida: as views e a % aos 3 s contra as vendas e o horário (o teste do horário de 03/12); a régua do '
         'Gustavo (sprint 3): 100 views ou mais em ~6 de cada 10 aquecimentos.'),
    ]
    return P, n, palavras


if __name__ == '__main__':
    pedidos = [a['textos']['insta'].split('\n')[1] for a in AQ.values()] + [v['textos']['insta'].split('\n')[1] for v in M.V.values() if not v.get('aq')]
    assert len(set(pedidos)) == len(pedidos), 'o pedido de comentário repete (3.7)'
    quais = sys.argv[1:] or [k for k in AQ if k != 'noraaq01']   # 04/12: o aq01 já foi ao ar com a v4b; não se gera de novo
    for nn in quais:
        P, n, pal = montar(nn)
        print(nn, n, 'takes,', pal, 'palavras')
        B27.salvar(P, nn, f'Painel {nn} · aquecimento {nn[-2:]} de 9 · {AQ[nn]["hora"].split(" (")[0]}')
