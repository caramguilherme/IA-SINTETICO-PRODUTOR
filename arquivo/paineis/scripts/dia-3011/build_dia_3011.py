# Painéis do dia 30/11/2026 (segunda): as 2 cópias da astróloga brasileira (@raissazan; `referencias-virais/2026-11-30-astrologa/LEIA.md`).
# - nora87: a cópia do v1 ("Carta mágica do mês que REALIZA!!!!", 2:53, mais de 400 mil views): o tutorial da carta escrita "como se já tivesse
#   acontecido", em 1ª pessoa, selfie sentada na cama, regata bege e calça marrom (a roupa e o quarto dela, decisão do aluno de 30/11 ~00h50).
# - nora88: a cópia do v2 (o caderno com o círculo dos 5 mil), depois.
# As decisões do aluno (30/11 ~00h50): o v1 é o nora87 e o v2 o nora88; a roupa e o cômodo iguais aos dela (exceção à regra 8.5 só nestas 2);
# a fala reescrita em inglês; "precisa seguir a mesma linhagem" (o tamanho, o tom em 1ª pessoa, os blocos e as imagens concretas ficam; o resultado
# pessoal dela e o print do banco viram o que a mulher escreve na carta, pela HONESTIDADE). O "pode montar" veio às ~00h55.
# Usa os ajudantes do build_dia_2911.py (a avatar nova, a nora-v4-blueprint). Uso (raiz): python3 -I arquivo/paineis/scripts/dia-3011/build_dia_3011.py
import json, copy, re, pathlib, importlib.util

R = pathlib.Path(__file__).resolve().parents[4]
s = importlib.util.spec_from_file_location('b2911', R / 'arquivo/paineis/scripts/dia-2911/build_dia_2911.py')
B29 = importlib.util.module_from_spec(s); s.loader.exec_module(B29)
B27, B23, B24 = B29.B27, B29.B23, B29.B24
DIA = 'd3011'
FOLHA = B29.FOLHA

# ---------------- a fala do nora87 (os blocos do v1, na mesma ordem) ----------------
# v1, 0 a 12 s: o gancho e o "agora que tá chegando outubro" → dezembro; 12 a 64 s: a origem (a Verônica, fora: nome real) e os resultados dela
# (viram as frases da carta, mais abaixo); 64 a 75 s: o papel e a caneta; 75 a 108 s: o título e o "como se já tivesse acontecido", com o exemplo
# dela; 108 a 138 s: o que não acontece, o que surpreende, conferir no fim do mês; 138 a 156 s: a frase do salto quântico e "não fica ansiosa";
# 156 a 169 s: "manda pra quem precisa" e a frase do próximo vídeo. O CTA do story entra cedo (~15 s, o teste do CTA mais cedo da FILA) e no fim.
# Refeito em 30/11 ~01h15 (o aluno: "deixe igual ao dela… o mesmo gancho, o mesmo corpo, o mesmo cta, formato, angulo, persona, tudo"): a mesma ordem do v1,
# frase por frase: o gancho em 1ª pessoa no passado, "agora que tá chegando outubro" → dezembro, a origem (a mulher do vídeo; a Verônica sai, nome real),
# o que ela pôs na carta, o papel e a caneta, o título, o "como se já tivesse acontecido" com o exemplo dela, o que não acontece, as flores, conferir
# no fim do mês, o salto quântico, "não fica ansiosa", o "manda pra quem precisa" e a frase do próximo vídeo. Sem o CTA cedo (o v1 não tem). O único
# acréscimo é o CTA do story no fim, depois do dela. Os resultados dela (Itacaré um mês depois, o pedido de casamento, a pendência em 2 dias, os 500 mil)
# viram o que a Nora ESCREVEU na carta + "and it all started moving so fast", sem dizer o que aconteceu (HONESTIDADE: resultado de pessoa apresentado como real).
FRASES_87 = [
    "This is how I wrote my magic letter this month, and almost everything I put in it came true.",
    "Now that December is coming, make yours too.",
    "Because things happened that I honestly couldn't even imagine.",
    "I was searching for ways to manifest, and I came across a woman's video.",
    "She was teaching a letter that changed her life, and she said the unexpected things she wrote in it happened.",
    "And it was the same with me.",
    "I wrote about a trip I wanted, with nothing planned at all.",
    "I wrote about my relationship growing in a beautiful way.",
    "I asked for something pending in my life to be solved.",
    "And I asked for my videos to reach the right people.",
    "And it all started moving so fast.",
    "So grab your paper and your pen.",
    "I like my little manifestation notebook, because I write everything in it.",
    "But a simple sheet of paper works too: keep it, to check everything at the end of the month.",
    "She also teaches that the title is important.",
    "So for example: December, the month everything happened.",
    "You won't write it like you're asking for something.",
    "You'll write it like you're telling the universe how everything happened.",
    "For example: Universe, I'm so grateful, so happy, because I took that trip and had amazing days.",
    "Universe, thank you, because at work I got that promotion.",
    "Write it as if it already happened, and feel it while you write.",
    "And then what happens?",
    "Sometimes you'll read your letter and see that something didn't happen, because it didn't make sense for you anymore.",
    "She says she asked for unexpected things, work she never imagined.",
    "She even wrote that she got flowers, and flowers showed up out of nowhere.",
    "The letter puts action in your life, and motivation too, as if it's all already happening.",
    "Then, at the end of December, you just go back and check everything that happened.",
    "And you feel that emotion, because so much happens.",
    "There's one line she teaches that I even put in my letter.",
    "This month, I had a quantum leap: everything expanded, everything was solved, and now I'm light, happy and prosperous.",
    "That is so good for shifting your energy field.",
    "Don't get anxious, wondering if it's really going to happen.",
    "It's a magic letter. It's the universe.",
    "So use this for yourself, and send it to whoever you feel needs it.",
    "I just found a phrase I say for my life that helps so much with everything unexpected I want.",
    "And I'm going to make a video teaching that phrase too.",
    "Until then, tap my profile picture and check my story.",
    "There's a quick, free reading there that shows what twenty twenty-seven is already holding for you.",
]
FALA_87 = B29.empacotar(FRASES_87)
GESTOS_87 = [
    'she talks with a warm, animated look, both hands open in a small gesture at collarbone height',
    'she raises one hand at shoulder height with a bright, excited smile',
    'she tilts her head slightly with a remembering look, one hand moving in a small circle at collarbone height',
    'she nods with an impressed look, both hands together at collarbone height',
    'she smiles widely and presses one hand lightly to her collarbone, then the hand opens',
    'she smiles softly, both hands moving in small natural gestures at collarbone height',
    'she looks excited, both hands opening outward at shoulder height',
    'she gives a playful look, both hands making a small framing gesture at collarbone height',
    'she shrugs lightly with a relaxed smile, one hand turning palm up at collarbone height',
    'she raises one finger beside her shoulder for a moment with a curious look, then the hand opens',
    'she shakes her head gently, then nods, both hands open at collarbone height',
    'her face lights up with a happy smile, both hands open wide at shoulder height',
    'she presses one hand softly to her collarbone with a grateful look',
    'she holds a sincere look with both hands still at collarbone height, then raises her eyebrows with a curious look',
    'she gives a calm, understanding look, one hand moving slowly at collarbone height',
    'she raises her eyebrows, impressed, and gives a small knowing nod',
    'she looks surprised and delighted, both hands opening outward at shoulder height',
    'she leans in with a confident look, both hands moving in small firm gestures at collarbone height',
    'she smiles warmly, one hand making a small ticking motion in the air at collarbone height',
    'she gives a soft, emotional smile, both hands resting together at collarbone height, then leans in slightly',
    'she holds a calm, peaceful look, both hands opening slowly at shoulder height',
    'she gives a soft, reassuring smile and a small shake of her head',
    'she smiles warmly with a caring look, both hands open at collarbone height',
    'she leans in slightly toward the lens with an eager look, one finger lifted beside her shoulder',
    'she gives one warm nod with a bright look, one hand pointing softly toward the lens for a moment, then it opens',
    'she holds a hopeful look and a warm, inviting smile, both hands together at collarbone height',
]
assert len(FALA_87) == len(GESTOS_87), (len(FALA_87), FALA_87)
SUF_87 = ['carta-magica', 'dezembro', 'a-busca', 'a-mulher', 'a-viagem', 'relacionamento', 'os-videos', 'papel-caderno', 'a-folha', 'o-titulo',
          'como-se-ja', 'exemplo-viagem', 'exemplo-promocao', 'sentir', 'nao-acontece', 'inesperado', 'as-flores', 'acao', 'conferir', 'emocao-frase',
          'salto-quantico', 'nao-ansiosa', 'mande', 'a-frase', 'cta-story', 'leitura-free']
assert len(SUF_87) == len(FALA_87)
# os 2 só do Face (regras 4.1 a 4.3): a abertura gerada de novo (outro arquivo) e o fim no 1º comentário
FACE87_ABRE = FRASES_87[0]
G_FACE87_ABRE = GESTOS_87[0]
FACE87_CTA = "Until then, check the first comment below: I left you a quick reading there."
G_FACE87_CTA = 'she glances down toward the bottom of the frame with a warm, encouraging smile, then back at the lens'

# ---------------- a cena: o quarto e a roupa do v1, SEM a bandeira (decisões do aluno, 30/11 ~00h50 e ~01h05: "queria testar o 87 e o 88 sem bandeira dos eua, exatamente igual aos dois videos da tarologa") ----------------
FP87 = ('on the white wall at the left of the wardrobe, a real full-size American cloth flag hanging vertically from two small hooks, in natural folds, '
        'never touching her head')
SEG87 = ('both hands move freely in small natural talking gestures at collarbone or shoulder height, never covering her face and never dropping below her waist')
IMG87 = f'{DIA}-quarto-IMG'
V87 = dict(
    hora='assim que ficar pronto, em 30/11 (a fala diz “Now that December is coming” e “this month”: vale até ~01h de 01/12 de Brasília, quando ainda é 30/11 em Nova York)', prazo='assim que puder', pref='quarto',
    roupa_pt='regata bege canelada e calça marrom, com uma pulseira fina de fio vermelho', obj_pt='nada nas mãos (ela fala gesticulando, como no v1)',
    lugar_pt='sentada de pernas cruzadas na cama de roupa de cama branca, de dia, no quarto claro de paredes brancas, com o armário branco alto atrás (sem bandeira, como no v1)',
    roupa='her plain beige ribbed sleeveless tank top and plain brown pants, with no logo, and a thin red string bracelet on one wrist',
    cena=('Casual real video in natural daylight in a bright bedroom with white walls, she sits cross-legged on her bed with white bedding; behind her a tall '
          'white built-in wardrobe with closed doors; no flag anywhere; soft daylight from a window at her side; filmed from a static camera about an arm\'s length '
          'in front of her at eye level, slightly above, looking exactly like a real phone video. '),
    cam='the camera stays static about an arm\'s length in front of her at eye level, slightly above, with an unchanged framing',
    segura=SEG87,
    objeto='the white bed and the white wardrobe',
    som='quiet bedroom sound in the daytime', lugar_en='cross-legged on her bed in her bright bedroom', luz='soft natural daylight from a window',
    free=True, fix_muse=True,
    copia=('o v1 da @raissazan (mais de 400 mil views): a selfie na cama, de regata bege e calça marrom, falando com as mãos desde o 1º quadro, o tutorial da '
           'carta escrita “como se já tivesse acontecido”, na ordem dos blocos dela'),
)
PROMPT_IMG87 = B29.pmuse(
    'RAW photo taken in natural daylight from about an arm\'s length in front of her at eye level, slightly above (no phone, phone stand or tripod visible): '
    'she sits cross-legged on her bed with white bedding in a bright bedroom with white walls; behind her a tall white built-in wardrobe with closed doors; '
    'no flag and no decoration on the walls; soft daylight comes from a window at her side; she wears a plain beige ribbed sleeveless tank top and plain brown pants, with no logo, and a thin '
    'red string bracelet on one wrist; framed from the waist up, her face in the upper middle of the image, looking straight into the camera with a warm, '
    'animated look and her lips closed; both hands raised at collarbone height in a natural talking gesture, palms slightly open, never covering her face;')

# A legenda do post: a dela (print do aluno, 30/11 01h17), em inglês e na mesma ordem. Trocas: "@veronicadnr (tá na rede vizinha)" vira
# "another woman's video" (pessoa real); "me pede o LINK que eu envio" vira o story + o pedido de comentário (no Insta, nunca direct com link);
# "em agosto… meses atrás" vira "this month" (igual à fala). O "salva a data. Depois volta para ler" fica (só no Insta; no Face, sem pedido).
TEXTOS87 = dict(
    insta=("I wrote a “magic letter” this month… and when I read it again, I realized almost EVERYTHING I had put in it was already moving.\n\n"
           "So many things written in that letter started to happen.\n\n"
           "I learned this technique from another woman's video and decided to try it exactly the way she taught.\n\n"
           "And that's when I understood something: sometimes we don't even notice how much has changed until we go back to what we wrote.\n\n"
           "Now I'm writing a new one for December, and I'll watch what happens in the next months.\n\n"
           "Comment ✍️ when yours is done. Your private reading is waiting in my story 🔮\n\n"
           "And if you write your letter, save the date. Then come back and read it. You might be surprised by what changed.\n\n"
           "#manifestation #scripting #lawofattraction #2027 #december"),
    face=("I wrote a “magic letter” this month… and when I read it again, I realized almost EVERYTHING I had put in it was already moving.\n\n"
          "I learned this technique from another woman's video and decided to try it exactly the way she taught.\n\n"
          "Sometimes we don't even notice how much has changed until we go back to what we wrote.\n\n"
          "Your reading is waiting in the first comment 🔮\n#manifestation #2027 #scripting"),
    fix_insta='Write it like it already happened ✍️ then tap my profile picture above, your reading is in my story',
    fix_face='Your 2027 reading is right here ✍️ 👉 ',
)
HOOK87 = 'Magic letter of the month that COMES TRUE!!!!'


def montar87():
    nn, v = 'nora87', V87
    fala, gestos, sufs = list(FALA_87), list(GESTOS_87), list(SUF_87)
    face = [(FACE87_ABRE, G_FACE87_ABRE, 'FACE-carta-magica'), (FACE87_CTA, G_FACE87_CTA, 'FACE-cta-comentario')]
    n, nf = len(fala), len(face)
    todas_falas = fala + [f for f, _, _ in face]
    todos_gestos = gestos + [g for _, g, _ in face]
    B27.conferir(v, todas_falas, todos_gestos)
    for i in range(n + nf):
        fw = re.findall(r"[a-z']+", todas_falas[i].lower()); mw = re.findall(r"[a-z']+", B27.mov(v, todos_gestos[i]).lower())
        sobra = (set(zip(fw, fw[1:])) & set(zip(mw, mw[1:]))) - B27.COMUNS - B27.EXTRA
        assert not sobra, (i + 1, sobra)
    nomes = [f'{DIA}-{v["pref"]}-T{i + 1:02d}-{sufs[i]}' for i in range(n)] + [f'{DIA}-{v["pref"]}-T{n + j + 1:02d}-{face[j][2]}' for j in range(nf)]
    movs = [B27.mov(v, g) for g in todos_gestos]
    palavras = sum(len(f.split()) for f in fala)
    v_img = dict(v, img=IMG87)
    B23.ROUPA = v['roupa']
    P = B23.base(nn)
    P['trava_referencia'] = B29.TRAVA_V4
    P['figurino'] = v['roupa']
    conf = (f'Confira primeiro o rosto (a mesma mulher da folha nova, a nora-v4-blueprint: loira, com sardas, os olhos castanho-esverdeados, o cabelo solto), depois: {v["roupa_pt"]}; '
            '5 dedos em cada mão; nada escrito em lugar nenhum.')
    et = [{'titulo': 'A imagem de todos os takes: sentada na cama, no quarto branco, de regata bege; no Muse, só com o blueprint', 'nome': IMG87, 'tipo': 'img',
           'anexar': f'só a {FOLHA} (a folha da avatar nova, em 1K)',
           'quadros': (f'1 imagem por vez. {conf} Como no vídeo da astróloga: sentada de pernas cruzadas na cama de roupa de cama branca, o armário branco alto atrás, '
                       'a luz do dia, as mãos na altura do peito como quem está falando, as tatuagens pequenas nos antebraços; SEM bandeira (como no v1). '
                       f'Se as mãos vierem paradas no colo, gere de novo. Salve como {IMG87}.'),
           'prompt': PROMPT_IMG87}]
    P['pre_gancho'] = {'titulo_secao': 'A imagem (no Muse, antes dos takes)',
                       'conceito': f'A cópia de {v["copia"]}. A avatar nova (a nora-v4-blueprint: loira, sardas, olhos castanho-esverdeados) {v["lugar_pt"]}, de {v["roupa_pt"]}.',
                       'modo': 'Muse, na conversa da Nora, 1 imagem por vez, só com a nora-v4-blueprint (a folha nova).',
                       'etapas': et}
    P['imagens_titulo'] = 'A imagem das falas'
    P['refs'] = [f'{IMG87}: T01 a T{n + nf:02d}']
    P['imagens'] = [{'rotulo': f'IMAGEM 1 · {IMG87}', 'cena': 'gerada no Muse (seção da imagem)', 'anexar': f'a {IMG87}'}]
    T = TEXTOS87
    P['roteiro'] = {
        'id': f'{nn}-{v["pref"].upper()}-{DIA[1:]}',
        'titulo': f'{nn} · Insta e Face {v["hora"]} · O TESTE DO DIA: a cópia da astróloga, a carta mágica (v1, 400 mil+) · {v["lugar_pt"]}, de {v["roupa_pt"]}',
        'duracao_total': 166,
        'descricao_instagram': T['insta'], 'descricao_face': T['face'],
    }
    P['videos'] = [{'rotulo': (f'T{i + 1:02d}' if i < n else f'T{i + 1:02d} (só Face)'), 'cena': (sufs[i] if i < n else face[i - n][2]), 'duracao': 10,
                    'primeiro_quadro': 'IMAGEM 1 (' + IMG87 + ')', 'acao': '', 'b_roll': '', 'fala': todas_falas[i], 'movimentacao': movs[i], 'arquivo': nomes[i]}
                   for i in range(n + nf)]
    P['texto_tela'] = {'hook': HOOK87, 'hook_comeca': '0,0 s', 'hook_termina': 'fim da 1ª frase', 'hook_alt': '', 'extras': []}
    B24.mapa(P)
    m = P['mapa_tela']
    # a tela igual à do v1 (folha de quadros e print do aluno de 30/11 01h17): o título rosa sobre faixas creme, em 3 linhas, no alto, só nos
    # primeiros segundos; a legenda amarela, em negrito, com contorno preto, na altura do peito, o vídeo todo; sem o 222 e o 11:11 (ela não usa)
    m['estilos'][0] = {'nome': 'Texto no topo (eu ponho)', 'fonte': 'Instrument Sans SemiBold (a mais parecida com a dela entre 9 letras livres; a do Insta, Instagram Sans, não tem download oficial)', 'cor': 'letra rosa #FF78A8 sobre faixas creme #FFF2B1 (medidas no vídeo dela)',
                       'tamanho': '3 linhas: “Magic letter of the month / that / COMES TRUE!!!!”', 'contorno': '—',
                       'obs': 'No alto, só nos primeiros segundos, como no v1 (“Carta mágica do mês / que / REALIZA!!!!”): o texto se digita letra por letra de 0 a ~2,5 s e some aos ~4 s.'}
    m['estilos'][1] = {'nome': 'Legenda (eu ponho)', 'fonte': 'Instrument Sans Medium', 'cor': 'amarela #F0F02C (medida no vídeo dela), em minúsculas', 'tamanho': '1 a 2 linhas', 'contorno': 'preto fino',
                       'obs': 'Na altura do peito (~77% da altura), o vídeo todo, como no v1.'}
    m['numeros'] = []
    m['regras'][0] = ('A tela igual à do v1: o título rosa sobre faixas creme só nos primeiros segundos, a legenda amarela com contorno preto o vídeo todo, '
                      'sem o 222 e o 11:11 (ela não usa); a seta grande só no CTA do story do fim (o nosso acréscimo).')
    P['comentario_fixado'] = {'insta': T['fix_insta'], 'face': T['fix_face'] + B29.FB}
    ct = P['central']
    ct['config'] = B27.config(v_img, n + nf)
    for sc in ct['config']:
        for campo in sc['campos']:
            if campo['campo'].startswith('LIVRE'):
                campo['valor'] = f'colar o texto abaixo (a imagem: {IMG87}; a Nora {v["lugar_pt"]}, de {v["roupa_pt"]})'
            elif campo['campo'] == 'Atmosfera / mood':
                campo['valor'] = 'Caloroso e acolhedor'   # LICOES-ATIVAS 4.4: fala de amiga (o v1 é uma conversa animada, não um segredo)
    ct['colagens'] = [{'titulo': f'{nn}: a colagem do T01 ao T{n + nf:02d} (os {nf} últimos são só do Face)', 'fala': ' '.join(todas_falas),
                       'movimentacao': movs, 'takes': list(range(n + nf))}]
    ct['conferir'] = (f'Conferir em cada take: o rosto da folha nova (loira, sardas), os olhos castanho-esverdeados, de {v["roupa_pt"]}, {v["lugar_pt"]}; ela fala uma vez só, '
                      'com as mãos na altura do peito, e diz os números por extenso.')
    ag = copy.deepcopy(ct['agente'])
    ag['imagem'] = IMG87
    velho = 'Name each clip with its prompt number (01, 02, 03 and so on).'
    assert velho in ag['aviso']
    ag['aviso'] = ag['aviso'].replace(velho, 'Name each clip with exactly this file name, so the downloaded file already has it: '
                                      + ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(n + nf)) + '.')
    ag['aviso'] += (' Each clip says only the words of its own Prompt, once: never words from the previous or the next Prompt, never a sentence twice; '
                    'if the words end before the clip ends, she stays silent.')
    lista = ' · '.join(f'T{i + 1:02d} começa em “{" ".join(f.split()[:5])}…” → {nomes[i]}' for i, f in enumerate(todas_falas))
    msg = ('“Now generate the remaining prompts from my previous message, exactly as written, in the same order, using the attached image as the first '
           'frame of every clip, and name each clip with exactly this file name: ' + ', '.join(f'Prompt {i + 1} = {nomes[i]}' for i in range(6, n + nf)) + '.”')
    ag['passos'] = [
        (f'Na Central: preencha como na seção da Central (o LIVRE, a voz, o prompt de consistência de voz, a atmosfera “Caloroso e acolhedor” e as {n + nf} linhas de '
         f'movimentação do {nn}) e cole a fala inteira, do T01 ao T{n + nf:02d}. Confira: {n + nf} takes (o T{n + 1:02d} começa em “{" ".join(face[0][0].split()[:4])}…”).'),
        (f'O vídeo inteiro (T01 a T{n + nf:02d}, {n + nf} clipes): no Muse, anexe a {IMG87} + o aviso do Muse + o “COPIAR TUDO JUNTO”. O Muse gera 5 ou 6 por vez: '
         f'depois dos primeiros, mande na mesma conversa, com a mesma imagem: {msg} Repita a mesma mensagem até sair o T{n + nf:02d}.'),
        f'Confira os nomes ao baixar (o site põe “media-generation-” na frente e um código no fim; pode deixar). Se algum vier com nome aleatório, ouça o começo e renomeie: {lista}.',
        (f'Confira cada take: o rosto da folha nova (loira, sardas); os olhos castanho-esverdeados (iguais em todos); {v["roupa_pt"]}; as mãos falando na altura do peito; '
         'ela fala uma vez só e fecha a boca no fim. Se o Muse recusar: “Generate prompt X again, exactly as written.”'),
        ('Se a voz de algum take sair diferente das outras, gere aquele de novo na mesma conversa, pedindo “exactly the same voice as the other clips of this video”. '
         'Se aparecer o erro de limite do dia, me avise com quantos saíram.'),
    ]
    ag['intro'] = (f'No Muse, na mesma conversa da Nora (a voz). São {n + nf} clipes de fala, todos com a {IMG87}, pela Central, numa colagem só: os {n} do Insta e, '
                   f'no fim, os {nf} só do Face.')
    ct['agente'] = ag
    P['silencio'] = {
        'intro': (f'Arraste na “M2M FusionZ” os {n + nf} takes de uma vez (T01 a T{n + nf:02d}), sem separar nada. Ela junta pela ordem do nome, então os {nf} só do Face '
                  'ficam no fim. Sai 1 arquivo só. “Zoom nos cortes” = DESLIGADO.'),
        'nome': f'{nn}-cortado', 'juntar': 'LIGADO', 'transicao': 'Corte seco', 'ordem': f'T01 a T{n + nf:02d} (os {nf} últimos são os do Face)',
        'depois': [f'Suba os {n + nf} takes e espere a Prévia.', f'Confira a primeira palavra do T01 e a última do T{n + nf:02d}.',
                   'Se um corte comeu o fim de uma palavra, arraste a borda dele ou suba a margem de respiro.', f'Clique em Cortar e baixar e salve como {nn}-cortado.'],
    }

    def tk(i):
        return f'T{i + 1:02d}'

    def onde(frase):
        return next(i for i, t in enumerate(fala) if frase in t)
    i_send = onde('send it to whoever'); i_cta2 = onde('tap my profile picture')
    como = (f'INSTA ({nn}-final): T01 ao T{n:02d}, na ordem. FACE ({nn}-final-FACE): {tk(n)} (a abertura de novo, outro arquivo) + {tk(1)} ao {tk(i_cta2)} + {tk(n + 1)} '
            f'(o comentário). Eu tiro na edição: o pedido de mandar para alguém do {tk(i_send)} (“So use this for yourself, and send it to whoever you feel needs it.”: '
            f'fica “It’s a magic letter. It’s the universe.”), o CTA do story do {tk(i_cta2)} (“Until then, tap my profile picture and check my story.”: fica “And I’m going '
            f'to make a video teaching that phrase too.”) e o {tk(i_cta2 + 1)} inteiro. Fica fora do Face o T01 (o Face abre com o {tk(n)}).')
    P['edicao_linha'] = [
        {'quando': 'O que vai em cada vídeo', 'texto': f'Você monta 1 arquivo só, com os {n + nf} takes. Os 2 vídeos (Insta e Face) eu separo aqui.', 'como': como},
        {'quando': 'A. Antes de tudo', 'texto': f'Projeto novo no CapCut com o {nn}-cortado',
         'como': 'Começa direto no T01, sem gancho. Os takes só do Face ficam no fim, como vieram da FusionZ.'},
        {'quando': '1. Do começo ao fim', 'texto': 'SEM música (como no v1)', 'como': 'Eu medi o áudio do vídeo dela: nas pausas só tem o som do quarto, sem música. Deixe só o som dos takes. Sem riser (regra 12.4).'},
        {'quando': f'2. Exportar e me mandar {v["prazo"]}', 'texto': 'Exporte SEM nenhum texto e mande aqui no chat do Code',
         'como': f'1080×1920, nome {nn}-montado (acima de 30 MB, link do Drive). Eu devolvo em ~20 min os 2 prontos: o {nn}-final (Insta) e o {nn}-final-FACE.'},
    ]
    P['story'] = {'ja_postado': True, 'nota': B29.STORY}
    P['pecas'] = {
        'titulo_decisao': 'Resumo',
        'lista': ([{'nome': IMG87, 'tipo': 'imagem das falas', 'status': 'gerar', 'onde': 'No Muse (seção da imagem).', 'descricao': 'a cama, o armário branco, a regata bege'}]
                  + [{'nome': nomes[i], 'tipo': ('take' if i < n else 'take do Face'), 'status': 'gerar', 'descricao': f'“{todas_falas[i]}”'} for i in range(n + nf)]),
        'decisao': [
            ('O QUE ESTE VÍDEO TESTA (o teste do dia): o formato da astróloga, a cópia do v1 da @raissazan (mais de 400 mil views), igual ao dela, frase por frase e na '
             'mesma ordem (decisão do aluno: “o mesmo gancho, o mesmo corpo, o mesmo cta, formato, angulo, persona, tudo”), com a roupa e o quarto dela e SEM a bandeira dos EUA '
             '(olhar a fatia da Índia na leitura). Como no v1, nenhum CTA no meio: o fim é o dela (“manda pra quem precisa” + a frase que ela vai ensinar no próximo vídeo), '
             f'e o único acréscimo é o CTA do story logo depois ({tk(i_cta2)} e {tk(i_cta2 + 1)}). A medida: os salvos e os compartilhamentos (o que tira um vídeo dos ~125), '
             'a % aos 3, 8, 15, 30 e 60 s, as visitas ao perfil, os viewers do story e os cliques do Insta no Tracker, contra o nora84 ao nora86.'),
            (f'{n} takes no Insta ({palavras} palavras, ~2:46, abaixo dos 3 min da regra 12.6; o dela tem 2:53) + {nf} só do Face = {n + nf} clipes no Muse, 1 imagem só. '
             'Os resultados dela (Itacaré um mês depois, o pedido de casamento, a pendência em 2 dias, os 500 mil views) viraram o que a Nora escreveu na carta (a viagem sem '
             'nada marcado, o relacionamento, a pendência, os vídeos chegando às pessoas certas) + “And it all started moving so fast”, sem dizer o que aconteceu, com que '
             'número nem em quantos dias (HONESTIDADE: resultado de pessoa apresentado como real); o print do banco não entra. Os nomes da Verônica e do Joe Dispenza saem '
             '(pessoas reais): fica “a woman’s video”.'),
            (f'Insta e Face {v["hora"]}. No Face: abre com o {tk(n)} (outro arquivo) e termina mandando para o 1º comentário; sem o pedido de mandar e sem o CTA do '
             'story (regra 4.1). A TELA E O SOM IGUAIS AOS DO V1 (decisão do aluno: “tudo”): o título rosa sobre faixas creme só nos primeiros segundos, a legenda amarela com contorno '
             'preto o vídeo todo, sem o 222 e o 11:11, sem música; a seta grande só no CTA do fim. A legenda do post é a dela, em inglês (o “salva a data” só no Insta).'),
            ('A CHECAGEM DO TAKE 1: a pergunta fica na cabeça de quem vê (“que carta é essa, e o que aconteceu?”), como no dela (“Como eu fiz a carta mágica em agosto que '
             'praticamente materializou tudo que eu coloquei nela”); o gancho visual, escrito e falado juntos (ela falando com as mãos desde o 1º quadro, a caixa “Magic letter '
             'of the month that COMES TRUE!!!!” e a fala); formato que já viralizou: o v1 da @raissazan (mais de 400 mil views).'),
        ],
    }
    P['ordem'] = ['pecas', 'prehook', 'central', 'cenas', 'agente', 'silencio', 'textotela', 'story', 'descricao', 'comentario', 'respostasface']
    return P, n, palavras


if __name__ == '__main__':
    # 11/12 (o pente fino; o aluno: "Fazer as 2 travas"): os vídeos deste gerador já foram ao ar, e os painéis estão em arquivo/paineis/.
    # Rodado, ele gravaria painéis antigos na raiz. Ele segue só como biblioteca dos geradores novos.
    raise SystemExit('11/12: gerador antigo, travado; os painéis de hoje saem do arquivo/paineis/scripts/dia-0812/build_muse_0812.py')
    usados = {t['fix_face'] for t in B27.TEXTOS.values()} | {t['fix_face'] for t in B29.TEXTOS.values()}
    assert TEXTOS87['fix_face'] not in usados
    P, n, pal = montar87()
    print('nora87', n, 'takes,', pal, 'palavras')
    for i, f in enumerate(FALA_87):
        print(f'  T{i + 1:02d} ({len(f.split())}) {f}')
    B27.salvar(P, 'nora87', 'Painel nora87 · a carta mágica (a cópia da astróloga) · 30/11')
