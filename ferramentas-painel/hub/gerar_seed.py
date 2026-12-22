"""Gera os documentos iniciais do Hub de Copies (15/12/2026), um JSON por documento em ferramentas-painel/hub/seed/.

Os dados saem do projeto, nada inventado:
- o nora100: copy-ia/2026-12-15-familia-no-ceu-marlowe/TAKES-GS-FOCUS-HUB.txt (a fala) e o CLAUDE.md, 15/12 14h20 (o post);
- o nora99: arquivo/paineis/scripts/dia-1312/build_nora99.py (os takes do Insta, as datas de 13/12);
- as copies, os ganchos e a mineração: referencias-virais/2026-12-14-mineracao/ (RESULTADO-FINAL.md e LEIA.md) e
  TRANSCRICOES/2026-12-14-mineracao-15-videos.md;
- o placar: METRICAS-NORA.csv (as linhas com views desde 04/12, a avatar v5).
Os números das tabelas ficam vazios: quem preenche é o aluno.
"""
import csv, json, os, re

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(RAIZ, 'ferramentas-painel', 'hub', 'seed')
os.makedirs(OUT, exist_ok=True)
docs = {}


def doc(path, data):
    docs[path] = data


def ler(p):
    return open(os.path.join(RAIZ, p), encoding='utf-8').read()


# ---------- as falas ----------
en100 = ler('copy-ia/2026-12-15-familia-no-ceu-marlowe/TAKES-GS-FOCUS-HUB.txt').strip()
src99 = ler('arquivo/paineis/scripts/dia-1312/build_nora99.py')
DATA_POST = dict(dias='December twelfth, thirteenth or fourteenth', prazo='Monday, December fourteenth')
assert "DATA_POST = dict(dias='December twelfth, thirteenth or fourteenth', prazo='Monday, December fourteenth'" in src99
bloco = src99[src99.index('TAKES = ['):src99.index('ORD_INSTA')]
TAKES = eval(bloco.split('=', 1)[1].strip(), {'DATA_POST': DATA_POST})
en99 = '\n'.join(t[2] for t in TAKES[:32])

pt100 = """Alguém da sua família que já foi para o céu está bem ao seu lado agora
me implorando para te dizer a única coisa que você precisa falar amanhã de manhã antes de pegar o celular.
Não mexa esse dedo e não deslize a tela, ou essa bênção passa para a próxima mulher. Não diga nada.
Não conte a ninguém o que você vai viver nos próximos dias.
Se este vídeo chegou até você em 15, 16 ou 17 de dezembro, não foi por acaso.
Nem toda mulher vai pegar isto antes de quinta-feira, 17 de dezembro.
Se a sua conta não receber uma quantia de dinheiro chocante antes de quinta-feira, 17 de dezembro, eu mudo de nome.
O universo viu tudo o que você vive. Cada noite em que você chorou onde ninguém podia ouvir, e ele vai te recompensar.
O universo escolheu você. Nada vai ficar como está. Agora escute com atenção.
A sua aura está aberta e receptiva neste exato momento.
Sair deste vídeo sem compartilhar na hora vai quebrar a conexão na mesma hora e você vai perder todas essas bênçãos.
Você está prestes a viver a maior virada financeira da sua vida.
Você vai ficar em choque com tudo o que está para te acontecer.
Algo extremamente incomum está acontecendo enquanto você assiste a este vídeo agora.
Este vídeo não chegou até você por acaso. Você foi escolhida pelo universo
e o homem que te fez sentir que você não bastava vai te ver subir lá de longe.
Você vai ter tanto dinheiro que não vai saber onde guardar.
Você vai quitar cada uma das dívidas e ainda vai sobrar uma quantia que você nem imagina
porque muito dinheiro está chegando. Muito mesmo.
Você vai poder ajudar a sua família inteira e ainda realizar todos os seus desejos.
Você foi a forte para todo mundo durante anos. Agora é a sua vez.
Agora curta este vídeo. Esse é o seu primeiro selo. Salve este post para tê-lo pronto amanhã de manhã.
Esse é o seu segundo selo. Compartilhe este post. Esse é o seu terceiro selo.
Comente 2 2 2 para eu saber que você completou os três selos.
Amanhã, quando acordar, não pegue o celular ainda. Ponha a mão no coração.
Respire fundo uma vez, devagar, e diga isto. Hoje é meu. Estou aberta ao que quer vir até mim hoje.
Eu confio no tempo da minha vida. Obrigada. Obrigada. Obrigada.
Depois olhe o celular. Você está prestes a receber a notícia mais importante da sua vida.
Agora preste atenção no último e mais importante detalhe. O universo não manifesta nada sem ação.
Então abra os meus stories antes que eles sumam, porque eu deixei um segredo lá só para você."""
assert len(pt100.split('\n')) == len(en100.split('\n')) == 30

COLS = ['Nora · Insta', 'Nora · Face']

# ---------- os dias e as copies ----------
doc('dias/2026-12-15', dict(rotulo='15/12', titulo='Família no céu da @marlowe.reed1 · o 1º vídeo pelo GS Focus Hub',
    intro='O mesmo vídeo no Insta e no Face, com a ameaça (a decisão de 15/12). Postado às 14h20, com o story.'))
doc('copies/nora100', dict(dia='2026-12-15', ordem=1, idioma='EN', formato='venda',
    titulo='Copy 1 — Inglês: Família no céu + 3 selos (nora100)',
    gancho='Sem teste de gancho: cópia 100% da @marlowe.reed1, a fala desde o 1º quadro',
    fizemos='Cópia 100% do m04 da mineração de 14/12 (@marlowe.reed1). Mudaram só as datas: "December 15th, 16th or 17th" e "before Thursday, December 17th". Feito no GS Focus Hub (30 takes); na edição, a legenda, o 222 e o 444, a seta e o riser com a batida da abertura dela.',
    tipo='Variação de copy validada (cópia 100%), avatar Nora v5. E um teste: o mesmo vídeo nas 2 redes, com a ameaça.',
    olhar='Views e retenção com 24 h, contra o nora99. No Face: views, comentários e a Recomendação da Página, contra o nora99-FACE (que foi sem a ameaça). Toques no story.',
    tela='222 no alto à direita e 444 embaixo à direita, o vídeo todo · a seta vermelha desde "I trust the timing of my life" · a legenda branca no meio',
    cols=COLS, tabela={c: {'Postado em': '15/12 14h20'} for c in COLS}, pt=pt100, en=en100))
doc('dias/2026-12-13', dict(rotulo='13/12', titulo='Família no céu da @iamlinda.bennett · cópia 100% (nora99)',
    intro='A hora e as redes do post estão a confirmar. Os números de 24 h ainda não vieram.'))
doc('copies/nora99', dict(dia='2026-12-13', ordem=1, idioma='EN', formato='venda',
    titulo='Copy 1 — Inglês: Família no céu + 3 selos (nora99)',
    gancho='Sem teste de gancho: a fala desde o 1º quadro, com o copo de sal e a tesoura na mão (a decisão 1B)',
    fizemos='Cópia 100% do m06 da mineração de 12/12 (@iamlinda.bennett, 329 mil), com as 6 decisões de 13/12 (1B, 2A, 3A, 4C, 5A, 6A): sem o gancho mudo de 8,4 s, as datas do dia do post, "open the link in my story". Gerado pelo vídeo inteiro numa mensagem ao Muse (35 takes).',
    tipo='Variação de copy validada (cópia 100%), avatar Nora v5. No Face, a versão sem a ameaça (a seção 4 de então).',
    olhar='Views e retenção com 24 h no Insta e no Face; a régua para comparar com o nora100.',
    tela='a legenda · os números na tela · a seta do CTA',
    cols=COLS, tabela={}, pt='', en=en99))

# ---------- copies de referência ----------
tr = ler('TRANSCRICOES/2026-12-14-mineracao-15-videos.md')
partes = re.split(r'\n## (m\d\d)', tr)
fala = {}
for i in range(1, len(partes), 2):
    corpo = partes[i + 1].split('\n', 1)[1]
    fala[partes[i]] = re.sub(r'Língua:.*\n', '', corpo).strip()


def gancho_marcado(t, n_frases=1):
    frases = re.split(r'(?<=[.!?])\s+', t, maxsplit=n_frases)
    return '{{' + ' '.join(frases[:n_frases]) + '}} ' + (frases[n_frases] if len(frases) > n_frases else '')


doc('refs/a1', dict(lista='copies', num='A1', titulo='Família no céu', views='~799 mil somadas (5 vídeos)',
    resumo='5 vídeos de 4 contas, 95 a 100% iguais em inglês · manifestação, mulher 45+', cta=True,
    fonte='mineração de 14/12: m04, m10, m06, m13, m05 (espanhol)', texto=gancho_marcado(fala['m04'])))
doc('refs/a2', dict(lista='copies', num='A2', titulo='O "frequency aligner" (a letra do nome)', views='728 mil somadas (3 vídeos; 1,26 mi com o m14)',
    resumo='3 contas, 79 a 89% iguais · o CTA "check my frequency… your portal is about to close"', cta=True,
    fonte='mineração de 14/12: m02, m03, m12', texto=gancho_marcado(fala['m02'])))
doc('refs/a3', dict(lista='copies', num='A3', titulo='Os signos: "be very careful… keep this to yourself"', views='170 ou 242 mil somadas (2 vídeos)',
    resumo='2 contas, 73% iguais · Taurus, Libra, Capricorn', cta=True,
    fonte='mineração de 14/12: m09, m15', texto=gancho_marcado(fala['m09'])))
doc('refs/a4', dict(lista='copies', num='A4', titulo='A mulher deitada com o celular', views='~394 mil somadas (2 vídeos)',
    resumo='1 conta (@mystikjam), 71% iguais · Aquarius e Scorpio', cta=True,
    fonte='mineração de 14/12: m07, m11', texto=gancho_marcado(fala['m11'])))

GANCHOS = [
    ('g1', 'G1', 'Alguém da sua família que está no céu está do seu lado agora', fala['m04'].split(' begging')[0],
     'A Família no céu, em 4 contas (mineração de 14/12, ~799 mil somadas); fala desde o 1º quadro.',
     'É a copy que mais se repete; a família e os antepassados casam com os 2 funis (o freio herdado do Life Path).',
     'Abrir o vídeo com ele, falando desde o 1º quadro, com um objeto parado na mão.'),
    ('g2', 'G2', 'Por que eu coloquei a chave de casa debaixo do travesseiro?', fala['m14'].split('?')[0] + '?',
     'm14, @robincooktarot, 527 mil; a mão põe a chave debaixo do travesseiro com a fala junto ("PUT YOUR KEY UNDER YOUR PILLOW AND DON\'T TELL ANYONE…").',
     'Uma ação estranha no 1º segundo, com a fala junto; o corpo depois é parecido com o da Família no céu (um parente que já se foi).',
     'Empilhar na frente do corpo da Família no céu (o método do Kobata: 1 gancho novo por post).'),
    ('g3', 'G3', 'Coloque sal no seu xixi hoje antes de dormir', fala['m03'].split('.')[0] + '.',
     'm03, @_master.wei, 37 mil; o sal na palma com a fala junto ("PUT SALT ON YOUR PEE").',
     'Estranheza: a pessoa para para entender; o sal é ritual conhecido do nicho.',
     'Só no Insta e com cuidado: é estranho de propósito; testar contra o G2.'),
    ('g4', 'G4', 'A tesoura no copo de sal (gancho visual mudo)', 'This only works once…',
     'm13, @iamlinda.bennett, 451 mil; 8,6 s mudos antes da fala, com o riser no fim (a base do nora99).',
     'O único gancho mudo dos 15; o nora92 perdeu gente num gancho mudo de 6,9 s, então testar mais curto.',
     'Se testar, no máximo ~3 s mudos, com o texto de curiosidade na tela (o relato da Eduarda Kelly).'),
    ('g5', 'G5', 'Tem uma mulher de Aquário deitada com o celular na mão', fala['m07'].split(' who is')[0],
     'm07, @mystikjam (220 ou 174 mil); aponta para o olho grego; "AQUARIUS: THIS CRACKED THIS MORNING…" na tela.',
     'A cena concreta (deitada com o celular) faz a pessoa se ver; o signo qualifica.',
     'Trocar o signo pelo de cada dia, ou pela cena sem signo.'),
    ('g6', 'G6', 'Câncer, Escorpião e Peixes, fiquem de boca fechada', fala['m01'].split('.')[0] + '.',
     'm01, @dresmith001, 153 mil; o cartão na mão é o título ("CANCER, SCORPIO, AND PISCES · BETWEEN DECEMBER 12TH AND DECEMBER 15TH").',
     'Junta o signo, a data e o "keep your mouth shut" do corpo A.',
     'Com o cartão do título na mão, as datas do dia do post.'),
    ('g7', 'G7', 'Se você vê este vídeo hoje, olhe a hora agora', fala['m08'].split('.')[0] + '.',
     'm08, @soma_chhaya, 2,3 mi; close, luz vermelha; o 7:07 na tela. Autoridade do nicho (a correção de 14/12).',
     'Faz a pessoa agir (olhar a hora) no 1º segundo; o número na hora.',
     'Só o gancho: o CTA dela é o serviço próprio e não vai para a Nora.'),
]
for gid, num, frase, original, origem, porque, como in GANCHOS:
    doc('refs/' + gid, dict(lista='ganchos', num=num, frase=frase, original=original, origem=origem, porque=porque, como=como))

# ---------- a mineração (agentes) ----------
res = ler('referencias-virais/2026-12-14-mineracao/RESULTADO-FINAL.md')
link = {m.group(2): m.group(1) for m in re.finditer(r'(https://www\.instagram\.com/[^\s]+/reel/([^/\s]+)/)', res)}
MIN = [
    ('m01', '@dresmith001', 'en', '153 mil', '1 d', ['Dg3Mtu_tx6T'], 'Cancer, Scorpio and Pisces, keep your mouth shut.', 'não: fala desde 0,04 s; o cartão com o título na mão', 'o corpo A com signos e datas', ['signos', 'corpo A', 'datas']),
    ('m02', '@drjulianrosscards', 'en', '618 mil', '2 d', ['Dg08Qb7NS1Z'], 'If your name starts with the letter A, M, K, S, J, C, E, L, R, B, or H, be very careful.', 'não: fala desde 0,14 s; a estátua de São Miguel na mão', 'a letra do nome qualifica; o "frequency aligner"', ['letra do nome', 'aligner']),
    ('m03', '@_master.wei', 'en', '37 mil', '2 d', ['Dg0_PQ9p1lT'], 'Put salt on your pee tonight before going to bed.', 'a ação com a fala junto: o sal na palma', 'estranheza no 1º segundo', ['sal', 'estranheza', 'aligner']),
    ('m04', '@marlowe.reed1', 'en', '204 ou 66 mil', '1 d', ['Dg3i44kR0GK', 'Dg56aeaRZri'], "Someone in your family who's gone on to heaven is standing right beside you now", 'não: fala desde 0,17 s; aponta para a câmera', 'a Família no céu, a base do nora100', ['família no céu', 'copiada']),
    ('m05', '@soymercedes.rodriguez', 'es', '38 mil', '2 d', ['Dg0iaFdR0Yg'], 'Alguien de tu familia que ya está en el cielo está justo a tu lado en este momento.', 'não; a estátua de São Miguel', 'a Família no céu em espanhol', ['família no céu', 'espanhol']),
    ('m06', '@hellenmanifest', 'en', '40 ou 130 mil', '2 d', ['Dg0pMBNSZRh', 'Dg06kUPNBur'], "Someone in your family who's gone on to heaven is standing right beside you now", 'não: fala desde 0,36 s; a carta de São Miguel na mão', 'a Família no céu', ['família no céu']),
    ('m07', '@mystikjam', 'en', '220 ou 174 mil', '2 d', ['Dg2ehhruAmL', 'Dg1d4gaOsC0'], 'There is an Aquarius woman lying in bed with her cell phone in her hand', 'a ação com a fala junto: aponta para o olho grego', 'a cena concreta e o signo', ['signo', 'cena']),
    ('m08', '@soma_chhaya', 'en', '2,3 mi', '1 d', ['Dg4Ic38OsYx'], 'If you see this video on Sunday, December 13th, I want you to look at the time right now.', 'não: fala desde 0,01 s; close, luz vermelha', 'a ação de olhar a hora; o 7:07', ['número na hora', 'autoridade']),
    ('m09', '@hellenmanifest', 'en', '130 ou 40 mil', '2 d', ['Dg06kUPNBur', 'Dg0pMBNSZRh'], 'Taurus Libra Capricorn, be very careful.', 'não; o papel com os signos na mão', 'signos e silêncio', ['signos']),
    ('m10', '@marlowe.reed1', 'en', '66 ou 204 mil', '20 h', ['Dg56aeaRZri', 'Dg3i44kR0GK'], "Someone in your family who's gone on to heaven is standing right beside you now", 'igual ao m04, espelhado', 'o mesmo vídeo postado 2 vezes', ['família no céu', 'espelhado']),
    ('m11', '@mystikjam', 'en', '174 ou 220 mil', '2 d', ['Dg1d4gaOsC0', 'Dg2ehhruAmL'], 'There is a Scorpio woman lying in bed with her cell phone in her hand', 'não; as mãos na bancada, cartas, vela', 'a cena concreta e o signo', ['signo', 'cena']),
    ('m12', '@eleanorsoracle', 'en', '73 mil', '1 d', ['Dg3MLtURs1J'], 'Someone in your family who is resting in heaven is right beside you now, sweetheart.', 'não: fala desde 0,30 s; a carta de São Miguel', 'a abertura da Família no céu com o corpo do aligner', ['família no céu', 'aligner']),
    ('m13', '@iamlinda.bennett', 'en', '451 mil', '2 d', ['Dg3HKDlhTXb'], "Someone in your family who's gone on to heaven is standing right beside you now", 'sim: 8,6 s mudos, a tesoura no copo de sal', 'a Família no céu com gancho visual; a base do nora99', ['família no céu', 'gancho mudo']),
    ('m14', '@robincooktarot', 'en', '527 mil', '1 d', ['Dg3-FithWIT'], 'Why do you think I put my house key under my pillow?', 'a ação com a fala junto: a chave debaixo do travesseiro; riser antes', 'a pergunta estranha e a ação', ['chave', 'estranheza', 'aligner']),
    ('m15', '@aurelia.vance0', 'en', '112 mil', '1 d', ['Dg44UyVgHFR'], 'Aries, Capricorn or Libra.', 'não; aponta para a câmera', 'signos e a aposta "I\'ll change my name"', ['signos']),
]
for mid, perfil, idi, views, idade, codes, gf, gv, porque, tags in MIN:
    doc('mineracao/2026-12-14-' + mid, dict(nome=mid + ' · ' + perfil, data='2026-12-14', perfil=perfil, idioma=idi, views=views,
        postado=idade + ' antes de 14/12', metricas=('qual dos 2 links é qual não se sabe' if len(codes) > 1 else ''),
        links=[link[c] for c in codes if c in link], gancho_falado=gf, gancho_visual=gv, porque=porque, etiquetas=tags, voto=''))

# ---------- ganchos visuais ----------
GV = [
    ('gv1', 'A tesoura no copo de sal', 'Gancho mudo: a tesoura entra no copo de sal; o riser no fim; a fala só depois.', 'm13, @iamlinda.bennett (451 mil)', ['mudo', 'sal'], 'ideia'),
    ('gv2', 'A chave debaixo do travesseiro', 'A mão põe a chave debaixo do travesseiro com a fala junto, desde o 1º segundo.', 'm14, @robincooktarot (527 mil)', ['ação + fala', 'quarto'], 'ideia'),
    ('gv3', 'O sal na palma', 'O sal grosso na palma aberta enquanto fala.', 'm03, @_master.wei (37 mil)', ['ação + fala', 'sal'], 'ideia'),
    ('gv4', 'O cartão com o título na mão', 'O título do vídeo escrito num cartão que ela segura.', 'm01, @dresmith001 (153 mil)', ['texto na mão'], 'ideia'),
]
for gid, nome, desc, origem, tags, st in GV:
    doc('ganchos_visuais/' + gid, dict(nome=nome, descricao=desc, origem=origem, etiquetas=tags, status=st, resultados=''))

# ---------- agentes ----------
AG = [
    (1, 'copy', '✍️', 'Copy (Gerente)', 'Conversa com você, escolhe a copy, monta os takes para o GS Focus Hub e passa as tarefas aos outros.'),
    (2, 'editor', '🎞️', 'Editor', 'Confere a fala take por take, põe a legenda, os números, a seta e os sons do vídeo copiado.'),
    (3, 'minerador', '🔎', 'Minerador', 'Monta os lotes da extensão, aplica a régua v3, transcreve os vídeos e grava a Mineração.'),
    (4, 'analista', '📊', 'Analista', 'Lê os números que você preenche no Hub de testes e grava o Placar por avatar.'),
    (5, 'estrategista', '🧭', 'Estrategista', 'Lê a mineração e o placar e escreve o Plano do dia.'),
    (6, 'ganchos', '🎬', 'Ganchos Visuais', 'Cria as variações de gancho visual a partir da mineração e grava os Ganchos visuais.'),
]
for ordem, aid, ic, nome, func in AG:
    doc('agentes/' + aid, dict(ordem=ordem, icone=ic, nome=nome, funcao=func, status='parado', atualizado='15/12',
        nota='Regras em agentes/' + aid + '/CLAUDE.md. Ainda sem conversa própria aberta.'))

# ---------- placar (o CSV, views desde 04/12) ----------
rows = list(csv.DictReader(open(os.path.join(RAIZ, 'METRICAS-NORA.csv'), encoding='utf-8-sig')))
for rede, key in (('Instagram', 'insta'), ('Facebook', 'face')):
    vs = []
    for r in rows:
        p = r['postado'][:5]
        if r['rede'] == rede and re.match(r'\d\d/12', p) and int(p[:2]) >= 4 and r['views'].strip():
            vs.append((float(r['views']), float(r['comentarios'] or 0), r['video'].split(' ')[0]))
    if vs:
        doc('placar/nora-v5-' + key, dict(avatar='Nora v5 (~40 anos, desde 04/12)', rede=rede, videos=len(vs),
            views=str(round(sum(v[0] for v in vs) / len(vs))), coment=str(round(sum(v[1] for v in vs) / len(vs), 1)).replace('.', ','),
            resumo='Os números anotados: ' + ', '.join(f'{n} {int(v)}' for v, _, n in vs) + '. Faltam os números do nora93, nora98, aq05, nora99 e nora100.'))

# ---------- rotina (o modelo, de exemplo: o aluno ajusta) ----------
tarefas = [('Analisar o dia anterior e anotar os números', 'os prints de 24 h no Hub de testes', 30, 0),
           ('Mineração da manhã', 'os lotes da extensão e a lista do que baixar', 30, 3),
           ('Copy 01', 'a copy que mais se repete, só as datas mudam', 30, 4),
           ('Takes no GS Focus Hub', 'colar os takes e gerar', 30, 1),
           ('Conferir e editar o vídeo', 'mandar o vídeo final ao Claude', 30, 5),
           ('Postar no Insta e no Face + story', 'rótulo de IA, link FACE no 1º comentário', 20, 2),
           ('Responder os alunos', 'colar as conversas para a resposta', 30, 6)]
doc('rotina/modelo', dict(meta='', gmv=19, premios=[dict(nome='AirPods 4', meta=5000, ic='🎧'), dict(nome='Apple Watch 11', meta=10000, ic='⌚'), dict(nome='iPhone 17 Pro', meta=30000, ic='📱'), dict(nome='MacBook M4', meta=60000, ic='💻'), dict(nome='BMW 320i', meta=350000, ic='🚗')], metaHoras=6,  # a campanha Creators Start da Appyon (print de 15/12 ~18h20; MATERIAIS-APPYON-PREMIOS-15-12)
    blocos=[dict(id='b1', inicio='14:00', horas=4,
    tasks=[dict(id='t%d' % i, nome=n, desc=d, min=m, cor=c, feito=False) for i, (n, d, m, c) in enumerate(tarefas)])]))

# o modelo de verdade (o aluno, 16/12 ~00h55: "das 9h ate umas 19h, ai eu saio treinar, e depois consigo continuar das 23h em diante"; 3 ou 4 vídeos às 12h, 16h, 19h e depois das 23h)
docs['rotina/modelo'].update(json.load(open(os.path.join(RAIZ, 'ferramentas-painel', 'hub', 'rotina-1612.json'), encoding='utf-8')))

# ---------- plano de amanhã ----------
doc('plano/2026-12-16', dict(texto='Por volta das 14h20: os prints de 24 h do nora100 no Insta e no Face (views, retenção aos 3 e 8 s, países, comentários, salvos, compartilhamentos, seguidores) e os toques no story; o story vence às 14h20.\nNo Face, a Recomendação da Página, para ver se a ameaça mudou algo.\nOs números do nora99 (a hora e as redes) também.\nMineração da manhã, se for repetir a copy com o vídeo de até 2 dias.'))

for path, data in docs.items():
    fn = os.path.join(OUT, path.replace('/', '__') + '.json')
    json.dump(data, open(fn, 'w', encoding='utf-8'), ensure_ascii=False)
print(len(docs), 'documentos em', OUT)
