# O painel do nora99: a "Família no céu" (o m06 da @iamlinda.bennett, 329 mil views; a mesma copy do m02, @soymercedes.rodriguez), copiada 100%
# pela regra 3.1b, com as 6 decisões do aluno (13/12/2026 ~13h10: "1B, 2A, 3A, 4C, 5A, 6A"; `referencias-virais/2026-12-12-mineracao/LEIA.md`, seção d):
#  1B sem o gancho mudo: ela fala desde o 1º quadro, com o copo de sal e a tesoura parados numa mão e a outra palma aberta (como o m02);
#     o "This only works once..." no topo por cima dos ~3 primeiros s, só no Insta (a 4c);
#  2A as datas do dia do post, no padrão da Linda (o dia de antes, o do post e o seguinte; o prazo no dia seguinte; exceção à 3.9);
#     DATA_POST abaixo: 14/12 serve para o post da noite de 13/12 (nos EUA ainda é 13/12) e para o de 14/12;
#  3A a aposta do dinheiro igual, com a data nova;  4C a dívida com "If" (a 2.3);
#  5A "open the link in my story" igual (exceção à 3.4: a trava da palavra "link" deixa só o I7 deste painel);
#  6A o Face pela seção 4 (sem datas, selos, ameaça, dinheiro, "share" e "news"; o T01 novo, a pergunta de escolha e o 1º comentário).
# Usa o gerador de 08/12 (`arquivo/paineis/scripts/dia-0812/build_muse_0812.py`) como biblioteca; o main dele não roda.
# Uso (raiz):  python3 -I arquivo/paineis/scripts/dia-1312/build_nora99.py [--seco]
import copy
import importlib.util
import pathlib
import re
import sys

R = pathlib.Path(__file__).resolve().parents[4]
_s = importlib.util.spec_from_file_location('bm0812', R / 'arquivo/paineis/scripts/dia-0812/build_muse_0812.py')
BM = importlib.util.module_from_spec(_s)
_s.loader.exec_module(BM)
M, B27 = BM.M, BM.B27

NN = 'nora99'
DIA = 'd1312'
COPY_IA = 'copy-ia/2026-12-13-familia-no-ceu'
MINERACAO = 'referencias-virais/2026-12-12-mineracao'
# 2A: o dia do post nos EUA no centro (o dia de antes, o do post e o seguinte), o prazo no dia seguinte, como a Linda (postou em 12/12: "11th 12th or 13th",
# "before Sunday December 13th"). Centrado em 14/12: vale para o post da noite de 13/12 (22h a 00h em Nova York) e para qualquer hora de 14/12.
# 13/12 ~13h35 (o aluno: "vou postar ate 18h do dia 13/12 no face e insta"): o dia do post é 13/12 (16h em Nova York), como a Linda.
DATA_POST = dict(dias='December twelfth, thirteenth or fourteenth', prazo='Monday, December fourteenth', rotulo='13/12')

TAKES = [   # (categoria, gesto, fala, sufixo); I2 = do m06, só no Insta (as datas, a ameaça, o dinheiro, os selos, o "news")
    ('I1', 'sussurro', "Someone in your family who's gone on to heaven is standing right beside you now.", 'familia-no-ceu'),
    ('S', 'calma', "They're begging me to tell you the one thing you need to say tomorrow morning before you reach for your phone.", 'a-frase-da-manha'),
    ('I2', 'seria', "Don't move that finger and don't slide the screen away, or this blessing moves on to the next woman.", 'nao-role'),
    ('S', 'cuidado', "Say nothing and don't tell anybody what you're about to experience over the next few days.", 'nao-conte'),
    ('I2', 'sobrancelha', f"If this video came to you on {DATA_POST['dias']}, it didn't happen by chance.", 'as-datas'),
    ('I2', 'seria', f"Not every woman is going to catch this before {DATA_POST['prazo']}.", 'nem-toda-mulher'),
    ('I2', 'olhos', f"If your bank account doesn't receive a shocking sum of money before {DATA_POST['prazo']}, I'll change my name.", 'a-aposta'),
    ('S', 'confiante', "The universe saw everything you lived through. Every night you cried where nobody could hear you, and it's going to repay you.", 'o-choro'),
    ('S', 'sorriso', 'The universe chose you. Nothing will stay the way it is now. Listen closely.', 'escolhida'),
    ('S', 'inclina', 'Your aura is open and receptive right this moment.', 'a-aura'),
    ('I2', 'seria', "Leaving this video without sharing it straight away will break the connection on the spot, and you'll lose all of these blessings.", 'a-conexao'),
    ('I2', 'olhos', "You're about to experience the biggest financial turnaround of your life.", 'a-virada'),
    ('S', 'sobrancelha', "You'll be in shock at everything that's about to happen to you.", 'em-choque'),
    ('S', 'calma', 'Something extremely unusual is going on while you watch this video right now.', 'algo-incomum'),
    ('S', 'confiante', "This video didn't come to you by accident, you were picked by the universe.", 'nao-foi-acaso'),
    ('S', 'cuidado', "And the man who made you feel you weren't enough is going to watch you rise from very far away.", 'o-homem'),
    ('I2', 'olhos', "You're gonna have so much money. You won't know where to store it.", 'muito-dinheiro'),
    ('I2', 'confiante', "If there's any debt, you're going to clear every single one.", 'as-dividas'),
    ('I2', 'sorriso', "And there will still be an amount left that you can't even imagine, because a lot of money is coming.", 'o-que-sobra'),
    ('I2', 'olhos', "Really a lot. You'll be able to help your entire family and still make all your wishes come true.", 'a-familia'),
    ('S', 'sorriso', "You've been the strong one for everybody for years. Now it's your turn.", 'a-sua-vez'),
    ('I2', 'dois', "Now like this video, that's your first seal, save this post so you have it ready tomorrow morning.", 'primeiro-selo'),
    ('I2', 'pequeno', "That's your second seal, share this post, that's your third seal.", 'segundo-terceiro-selo'),
    ('I2', 'dois', 'Comment two two two so I know you completed the three seals.', 'comente-222'),
    ('S', 'calma', "Tomorrow when you wake up, don't reach for your phone yet.", 'ao-acordar'),
    ('S', 'cuidado', 'Put your hand over your heart, take one slow breath and say this.', 'mao-no-coracao'),
    ('S', 'sorriso', "Today belongs to me, I'm open to what wants to come to me today.", 'hoje-e-meu'),
    ('S', 'calma', 'I trust the timing of my life, thank you, thank you, thank you.', 'obrigada'),
    ('I2', 'olhos', "Then look at your phone, you're about to get the most important news of your life.", 'a-noticia'),
    ('S', 'inclina', 'Now pay attention to the final and most important detail, the universe manifests nothing without action.', 'o-detalhe'),
    ('I7', 'baixo', 'So follow me and tap my profile picture and open the link in my story before it vanishes.', 'cta-story'),
    ('I7', 'sorriso', 'Because I left a secret there just for you.', 'o-segredo'),
    ('F1', 'face_gancho', 'Someone you loved who is now in heaven has never really left your side.', 'FACE-gancho'),
    ('Fc', 'dois', 'Tell me below what you are asking heaven for this week, money, love, peace or luck.', 'FACE-pergunta'),
    ('Fd', 'cta_face', 'So check the first comment below right now, because I left a secret there just for you.', 'FACE-1o-comentario'),
]
ORD_INSTA = list(range(32))
ORD_FACE = [32, 1, 3, 7, 8, 9, 12, 13, 14, 15, 20, 24, 25, 26, 27, 29, 33, 34]
LINK_TAKE = TAKES[30][2]
assert 'open the link in my story' in LINK_TAKE

ROUPA = ('her plain deep burgundy long-sleeve fitted top with a scoop neck and no logo, dark jeans, and a thin gold chain with a small round gold coin pendant')
SEGURA = ("her right hand (on the left side of the image) holds the clear cut-glass tumbler of coarse white salt with the open white-handled scissors standing "
          'upright in it, still, a hand\'s width below her chin; that glass never leaves that hand, never changes hands, is never lifted toward the lens and '
          'the scissors never move; her other hand stays raised beside her shoulder with the palm open toward the lens and the fingers together')
# 13/12 ~13h35 (o aluno: "a cena tem que ser parecida com o video da mineraçao, a roupa tb"; exceção à 8.5, decidida por ele): a cena do m06, a parede
# branca com as jiboias penduradas, a mesa de madeira com a bandeja escura e o São Miguel de capa vermelha na prateleira, à esquerda dela; a bandeira (8.3)
# pequena, num quadro, ao lado da estatueta; a blusa bordô de manga comprida e a correntinha com a moeda, como a do m06.
CENA = ('in the late morning in a real lived-in American home, she sits at a light-brown wooden table, the edge of the table at the bottom of the frame '
        'with a round dark-wood tray on it at the right; behind her a plain white wall with several trailing green pothos plants hanging from above on '
        'both sides of her head; on a small wooden shelf behind her left shoulder, the same small colorful Saint Michael statue, about 30 cm tall, with a '
        'red cape and gold wings, and beside it a small real American cloth flag in a simple wooden frame with glass, about the size of a sheet of paper, '
        'never touching her head; soft late-morning daylight from a window')
PROMPT_CENA = ('RAW photo taken in the late morning in a real lived-in American home, from about one meter in front of her at collarbone height (no phone, '
               'phone stand or tripod visible): she sits at a light-brown wooden table, the edge of the table at the bottom of the image with a round '
               'dark-wood tray on it at the right side; behind her a plain white wall with several trailing green pothos plants hanging from above on both '
               'sides of her head; on a small wooden shelf behind her left shoulder (the right side of the image), a colorful Saint Michael statue, about '
               '30 cm tall, with a red cape and gold wings, and beside it a small real American cloth flag in a simple wooden frame with glass, about the '
               'size of a sheet of paper, never touching her head; soft late-morning daylight from a window; she wears {roupa}; framed from the waist up, '
               'her face in the upper middle of the image, looking straight into the camera with a calm, serious look and her lips closed; with her right '
               'hand (on the left side of the image) she holds, a hand\'s width below her chin, one clear cut-glass tumbler about 10 cm tall filled almost '
               'to the top with coarse white salt, with one pair of open white-handled scissors standing upright in the salt, the blades down inside the '
               'salt and the white handles above the rim; her other hand is raised beside her shoulder with the palm open toward the camera and the '
               'fingers together;')

TEXTOS = dict(
    insta=("Someone in your family who's gone on to heaven is standing right beside you now 🕊️ The secret is waiting in my story 🔮\n"
           'Comment 222 so I know you completed the three seals ✨\n#manifestation #heaven #archangelmichael #usreels #godblessamerica'),
    face=("Someone you loved who is now in heaven has never really left your side 🕊️ Your reading is waiting in the first comment 🔮\n"
          '#heaven #signs #2027'),
    fix_insta="You've been the strong one for everybody for years, now it's your turn 🕊️ tap my profile picture above, the secret is waiting in my story",
    fix_face='The secret I left just for you is right here 🕊️ 👉 ',
)
STORY = ('Someone in heaven left a message for you. Open it before it vanishes.', 'OPEN YOUR SECRET ✨')


def conferir_99(v, fala, gestos, _orig=B27.conferir):
    """5A (exceção à 3.4, decidida pelo aluno): a trava da palavra "link" deixa só o CTA do story deste painel; o resto da conferência é a de sempre."""
    if v.get('nn') == NN:
        fala = [f.replace('open the link in my story', 'open my story') if f == LINK_TAKE else f for f in fala]
    return _orig(v, fala, gestos)


def preparar():
    v = copy.deepcopy(BM.V0['nora97'])
    for k in ('mao_img', 'papel', 'hook', 'topo_so_hook'):
        v.pop(k, None)
    v.update(
        nn=NN, pref='familia-no-ceu', prazo=M.PRAZO,
        hora=('13/12 até as 18h, no Insta e no Face (o aluno, ~13h35: "vou postar ate 18h do dia 13/12 no face e insta"; a Página voltou da '
              'suspensão às ~12h53: a Recomendação conferida de novo antes de postar)'),
        roteiro='a Família no céu (a 3.1b)', conta='a @iamlinda.bennett (o m06, 329 mil views; a mesma copy no m02, @soymercedes.rodriguez, 36,6 mil)',
        formato='falado sentada à mesa, com o copo de sal e a tesoura numa mão e a outra palma aberta (como o m06 e o m02)',
        gancho_tipo='falado desde o 1º quadro, sem hook visual (a decisão 1B; a 4c) + o T01 do m06 (“Someone in your family who’s gone on to heaven…”)',
        persona='a mulher que perdeu alguém e é a forte de todos (sem signo)',
        corpo='o corpo do m06: o parente no céu, a frase da manhã, o segredo, as datas, a dor escondida, a virada, os selos, a afirmação e o CTA do segredo',
        cenario='como o do m06: a parede branca com as jiboias penduradas, a mesa de madeira e São Miguel na prateleira',
        lugar_pt='sentada à mesa de madeira, de manhã, na frente da parede branca com as jiboias penduradas e São Miguel na prateleira (como no m06)',
        roupa_pt='blusa vinho lisa, de manga comprida e decote redondo, calça jeans escura e a correntinha dourada com a moedinha (como a do m06)',
        roupa=ROUPA, prompt_cena=PROMPT_CENA, cena_video=CENA, cena_en=CENA, segura=SEGURA,
        objeto=('the clear cut-glass tumbler of coarse white salt with the open white-handled scissors standing in it, the shelf with the pothos plants and the '
                'small Saint Michael statue, the trailing pothos plants and the small framed American flag'),
        obj_pt='o copo de vidro com sal grosso e a tesoura branca aberta em pé dentro dele',
        conf_obj=('o copo de vidro lavrado, quase cheio de sal grosso branco, com UMA tesoura de cabo branco aberta em pé dentro do sal (as lâminas dentro, os '
                  'cabos para fora), na mão direita dela (à esquerda da imagem), um palmo abaixo do queixo; a outra mão erguida ao lado do ombro, com a palma '
                  'aberta para a câmera; atrás, a parede branca com as jiboias penduradas; na prateleira, a estatueta colorida de São Miguel (~30 cm, capa vermelha), não uma estátua de pedra'),
        bandeira_pt='a bandeira pequena num quadro de madeira, na prateleira, ao lado do São Miguel',
        enquadre='from the waist up', luz='soft late-morning daylight from a window', som='quiet home sound in the late morning',
        topo=None, topo_fala='This only works once...', numeros=[('11:11', 50, 86)],
        numeros_onde={'11:11': 'embaixo, no meio, com um ✨ de cada lado, o vídeo todo (como no m06)'},
        musica='uma música calma, de coro angelical e taças, sem batida, bem baixa (~19 dB abaixo da voz, como no m06)',
        kw='222', face_pedido=TAKES[33][2], ab=False, free=False,
        g_face_gancho='she leans in slightly toward the lens with a warm, serious look and her voice gets softer',
        takes=[(c, f, g, s) for c, g, f, s in TAKES], hook3=None, textos=TEXTOS, grupos=None, ord_insta=ORD_INSTA, ord_face=ORD_FACE)
    M.V[NN] = v
    M.STORY[NN] = STORY
    M.NOME_CAT['I2'] = 'do m06, só Insta (as datas, a ameaça, o dinheiro, os selos)'


def textos_99(P, v):
    dec = P['pecas']['decisao']
    assert dec[0].startswith('A COPY DA OUTRA IA') and dec[1].startswith('A ORDEM DA COLAGEM')
    so_insta = [f'T{i + 1:02d}' for i in ORD_INSTA if i not in ORD_FACE]
    dec[0] = ('A COPY: a “Família no céu”, copiada 100% (a 3.1b; a 2.6 suspensa desde 13/12): o m06 da @iamlinda.bennett (329 mil views) e o m02 da '
              '@soymercedes.rodriguez (a mesma copy em espanhol), a que mais se repete na mineração de 12/12 (`' + MINERACAO + '/LEIA.md`, seção b). As suas '
              'decisões (13/12, “1B, 2A, 3A, 4C, 5A, 6A”): sem o gancho mudo; as datas e a aposta do dinheiro iguais, com a data do post; a dívida com “If”; o '
              '“open the link in my story” igual; o Face pela seção 4. As trocas de forma (frase inteira e pontuação, para o Muse e a Central): `'
              + COPY_IA + '/2-MODELAGEM.md`. Se o Muse recusar o take do “link” (T31), gere de novo “exactly as written” 1 vez; se recusar de novo, me avise '
              'que eu troco para “open my story” (sem truque, a 2.12).')
    dec[1] = ('A ORDEM: 1 colagem só (1 imagem), na ordem do painel; o Muse em lotes de 6. No Insta: T01 a T32. No Face (4.1: sem as datas, a ameaça, o '
              'dinheiro, os selos, o “share” e o “news”): T33 (o T01 gerado de novo, 4.2), T02, T04, T08, T09, T10, T13 a T16, T21, T25 a T28, T30, T34 (a '
              'pergunta de escolha, 4.1) e T35 (o 1º comentário, 4.3).')
    dec.insert(2, (f'AS DATAS (a decisão 2A): a fala diz “{DATA_POST["dias"]}” e “before {DATA_POST["prazo"]}”, centradas em {DATA_POST["rotulo"]}, o dia do post '
                   '(até as 18h de 13/12, 16h em Nova York), como a Linda (o dia de antes, o do post e o seguinte; o prazo no dia seguinte). Se o post passar '
                   'para 14/12, me avise antes de gerar, que eu troco as datas. Depois do prazo, o vídeo não se reposta (o Caio1094: “quando passa a data não entrega mais”).'))
    dec.insert(3, ('O CENÁRIO E A ABERTURA: como o do m06 (o aluno, 13/12: “a cena tem que ser parecida com o video da mineraçao, a roupa tb”; exceção '
                   'à 8.5, decidida por ele): a parede branca com as jiboias penduradas, a mesa de madeira com a bandeja escura e o São Miguel de capa vermelha '
                   'na prateleira, à esquerda dela, com a bandeira pequena num quadro ao lado (8.3); a blusa bordô de manga comprida e a correntinha com a moeda, '
                   'como a do m06 (o aq05 foi de camisa branca). O copo de sal com a tesoura fica parado na mão o vídeo todo, como no m06 e no m02: nada de pôr a '
                   'tesoura no copo nem de mexer no copo (a 4c e a 10.15). SEM HOOK VISUAL (a decisão 1B): ela fala desde o 1º quadro; no Insta, o texto do '
                   'topo “This only works once...” por cima dos ~3 primeiros s.'))
    pal = sum(len(TAKES[i][2].split()) for i in ORD_INSTA)
    for k, x in enumerate(dec):
        if ' palavras, ~' in x and 'de fala)' in x:
            s = round(pal / 3.0)
            dec[k] = re.sub(r'~\d+:\d+ de fala\)', f'~{s // 60}:{s % 60:02d} de fala, a ~3 palavras por segundo, como a Nora no nora98 e a Linda no m06; '
                            'o Reel fica abaixo de 3 min, a 12.6, sem folga para pausa: na edição eu corto os silêncios)', x)
    dec.insert(4, ('O QUE ESTE VÍDEO TESTA (13.3b): a copy que mais se repete na mineração de 12/12, 100% igual, na Nora (a 3.1b, a 2.6 suspensa: “copiar 100% '
                   'até destravar e começar a vender”). Como se mede: com ~24 h, as views (abaixo de 500 → o gancho, a 13.5), a curva (3 s e 8 s), os '
                   'compartilhamentos e salvos, e o clique no Tracker; no Insta, contra o nora93 e o nora98. Antes e depois do post: o Status da conta no Insta e, '
                   'no Face, a Recomendação da Página (a 2.6: no 1º aviso de conteúdo não original, volta a modelar).'))
    P['roteiro']['titulo'] = (f'nora99 · Insta e Face · {v["hora"]} · a Família no céu (a copy da mineração de 12/12, 100% igual) · {v["lugar_pt"]}, '
                              f'de {v["roupa_pt"]}')
    e = P['edicao_linha']
    assert e[0]['como'].count(' Ficam fora do Face: ') == 1
    e[0]['como'] = re.sub(r' Ficam fora do Face: [^.]*\.', '', e[0]['como'])
    e[0]['como'] += (f' Ficam fora do Face: {", ".join(so_insta)} (as datas, a ameaça, o dinheiro, os selos, o “news” e o CTA do story). '
                     'Ficam fora do Insta: T33, T34 e T35.')


# 15/12/2026 ~13h, o aluno: "A gente não vai mais usar painel… esquece painel, não vai precisar mais, porque consumia muito token…".
# Os painéis foram para arquivo/paineis/; este gerador não grava mais painel (fica só como biblioteca das funções).
if __name__ == "__main__" and "--forcar-painel" not in sys.argv:
    sys.exit("Sem painel desde 15/12/2026 (decisão do aluno). A copy sai como texto em copy-ia/ e os takes vão para o GS Focus Hub.")

if __name__ == '__main__':
    seco = '--seco' in sys.argv
    B27.conferir = conferir_99
    M.DIA = DIA
    M.COPY_IA = COPY_IA
    M.MINERACAO_DIR = MINERACAO
    M.SO_INSTA = ('I1', 'I7', 'I2')
    for _a in ('1-ESTRUTURA-INVISIVEL.md', '2-MODELAGEM.md', '3-VARIACOES.md', '4-POTENCIALIZACAO.md'):
        assert (R / COPY_IA / _a).exists(), _a
    preparar()
    P, n, pal = M.montar(NN)
    textos_99(P, M.V[NN])
    face = sum(len(TAKES[i][2].split()) for i in ORD_FACE)
    print(NN, n, 'takes no Insta,', pal, 'palavras no Insta,', face, 'no Face,', len(TAKES), 'clipes de fala')
    if not seco:
        BM.salvar(P, NN, 'Painel nora99 · a Família no céu · a copy da mineração de 12/12, 100% igual')
    BM.checar_textos([NN])
