#!/usr/bin/env python3
"""A conversa como 2 pessoas (24/12/2026; o aluno: "eu vou tocar em um assunto com ele, na conversa privada, que ele nao me falou.. ele falou
no chat, dia 21… como eu vou lembrar? nao quero que pareça coisa de ia, que eu gravo tudo, que eu sei tudo / a conversa tem que ser com base
no que estamos falando ali… a nao ser que seja algo recente (menos de 24h)… quero tb fazer uma amizade com o pessoal, e nao ficar só tirando
duvidas e fazendo perguntas"; o item 2t do CONTATOS). O conferir_volta.py chama as 3 conferências daqui:

  1. cita_canal: a linha que diz que viu a pessoa num canal, post, fórum, ranking ou grupo ("vi no chat que vc…", "vc comentou no…").
     Com conversa aberta na DM, só com menos de 24 h; na 1ª DM, que precisa de um motivo para chamar, até 7 dias (o 2q).
  2. so_no_canal: a linha que usa, sem dizer de onde, um número ou um assunto que a pessoa só contou no Discord ou no grupo há mais de 24 h
     (os "20 dias sem vender" do Gabriel, os "1,8k cliques" do dudupm), e que não está na conversa da DM.
  3. so_pergunta: a volta com mais perguntas do que linhas de conversa.
  4. comprida (o 2u, ~02h09; o aluno: "vc ta sugerindo respostas mt grandes, querendo explicar demais… isso passa um ar de IA"; "ngm tem tempo
     pra ficar escrevendo tanto"): mais de 6 linhas ou de 90 palavras, sem contar o cumprimento e a ponte (era 4 e 65; ele mudou em 24/12/2026 ~16h49: "fechamos em 5/6
     linhas a regra, com exceçoes logico"). A medida é a dele: a do Diego (4
     linhas, 63 palavras) ele gostou; as da Isadora (103), da Maraisa (113) e da Larissa (145) achou grandes.
"""
import datetime, os, re, unicodedata

LUGAR = r'(chat|chats|canal|canais|vitorias|vitoria|forum|post|posts|ranking|grupo|discord|anuncios|call)'
SUA = r'(vc|voce|teu|tua|teus|tuas|seu|sua|seus|suas|tu)'
PONTE = r'^(e )?(outra|mais uma|so mais uma|agora uma|uma) (duvida|pergunta|coisa|curiosidade)\b[a-z ]*$|^so mais uma\b[a-z ]*$'


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]+', ' ', s)).strip()


def cita_canal(l):
    n = norm(l)
    return bool(re.search(r'\bvi (la |ali |aqui )?(no|na|num|numa|nos) (\w+ ){0,2}?' + LUGAR + r'\b.*\b' + SUA + r'\b', n)
                or re.search(r'\bvi (que |q )?(ontem |hj |hoje )?' + SUA + r'\b', n)
                or re.search(r'\b(vc|voce|tu) (falou|comentou|disse|postou|mandou|contou|perguntou|escreveu)\b.*\b(no|na|num|la) (\w+ ){0,2}?' + LUGAR + r'\b', n)
                or re.search(r'\b(teu|tua|seu|sua) (post|resultado|print|pergunta|mensagem|msg) (la )?(no|do|na|da) (\w+ ){0,2}?' + LUGAR + r'\b', n)
                or re.search(r'\b(teu|seu) post\b', n))


def numeros(t):
    """Os números do texto, sem data, hora nem a numeração das linhas coladas: "1,8k" e "1.800" viram 1800."""
    t = re.sub(r'(?m)^\s*\d+\.\s', ' ', t)
    t = re.sub(r'\d{1,2}/\d{1,2}(/\d{4})?|\d{1,2}:\d{2}|\d{1,2}h\d{0,2}\b|https?://\S+|\S+\.(png|jpg|webp|md|txt|ogg)', ' ', t)
    out = set()
    for x, k in re.findall(r'(?<![\w.,])(\d[\d.,]*)\s?(k|mil)?(?![\w])', t, re.I):
        x = x.rstrip('.,')
        try:
            v = float(x.replace('.', '').replace(',', '.')) if re.search(r'\.\d{3}(\D|$)', x) else float(x.replace(',', '.'))
        except ValueError:
            continue
        out.add(round(v * (1000 if k else 1), 2))
    return out


def falas_do_canal(ficha, agora):
    """As mensagens da própria pessoa no Discord e no grupo, da ficha: (data e hora, texto)."""
    if not os.path.exists(ficha):
        return []
    out = []
    for m in re.finditer(r'(?m)^- (\d\d)/(\d\d) (\d\d)h(\d\d) · ([^\n]*?\.md|GRUPO DO WHATSAPP[^:\n]*): (.*)$', open(ficha, encoding='utf-8').read()):
        d, me, h, mi = (int(m.group(i)) for i in range(1, 5))
        try:
            q = datetime.datetime(agora.year, me, d, h, mi)
        except ValueError:
            continue
        out.append((q if q <= agora else q.replace(year=agora.year - 1), m.group(6)))
    return out


def ja_disse_no_canal(q, canal, raizes, tem_raiz):
    """As mensagens da pessoa no Discord e no grupo que podem já responder à pergunta `q`, da que mais bate para a que menos bate.
    A linha inteira entra (com o trecho citado), porque a resposta curta ("Eu crio com avatar 3 e 6") depende do que ela respondeu."""
    rz = raizes(q)
    if len(rz) < 2:
        return []
    nq = {x for x in numeros(q)}
    out = []
    for quando, t in canal:
        nt = norm(t)
        bate = [r for r in rz if tem_raiz(r, nt)]
        propria = norm(' '.join(p for p in t.split(' / ') if 'respondendo a:' not in p))
        if len(bate) >= max(2, (len(rz) + 2) // 3) and any(tem_raiz(r, propria) for r in bate):
            out.append((len(bate) + (1 if nq & numeros(t) else 0), quando, t))
    out.sort(key=lambda o: (o[0], o[1]), reverse=True)
    return [(quando, t) for _, quando, t in out]


def so_no_canal(l, dm, canal, agora, raizes, tem_raiz):
    """A mensagem do canal (com mais de 24 h) de onde a linha saiu, ou None. `dm` é o texto só do que foi trocado na DM."""
    n = norm(l)
    if not re.search(r'\b' + SUA + r'\b|\bte\b|\baquel\w\b|\bnaquel\w\b', n):
        return None
    ndm = norm(dm)
    nums = {x for x in numeros(l) if x >= 5} - numeros(dm)
    novas = [r for r in raizes(l) if not tem_raiz(r, ndm)]
    todas = raizes(l)
    melhor = None
    for q, t in canal:
        if (agora - q).total_seconds() <= 24 * 3600:
            continue
        nt = norm(t)
        cn = nums & numeros(t)
        cr = [r for r in novas if tem_raiz(r, nt)]
        ct = [r for r in todas if tem_raiz(r, nt)]
        if (cn and ct) or len(cn) >= 2 or len(cr) >= 2:
            peso = len(cn) * 2 + len(cr)
            if not melhor or peso >= melhor[0]:  # no empate, a mais recente
                melhor = (peso, q, t, sorted(cn), cr)
    return melhor


def so_pergunta(texto, perguntas, cumprimento):
    """(perguntas, linhas de conversa) quando há mais perguntas do que conversa; senão, None."""
    conversa = [l for l in (x.strip() for x in texto.split('\n')) if l and l not in perguntas and not re.search(PONTE, norm(l))
                and not (l.count('?') == 1 and re.search(cumprimento, norm(l.split('?', 1)[0])))]
    return (len(perguntas), len(conversa)) if len(perguntas) > len(conversa) else None


MAX_LINHAS, MAX_PALAVRAS = 6, 90  # era 4 e 65 até 24/12/2026 ~16h49
LINHAS_COM_CASO = 8  # 28/12/2026, o 2m12: o caso do aluno contado inteiro (o que caiu e como voltou), com o --caso do conferir_volta.py


def comprida(texto, cumprimento):
    """(linhas, palavras) quando a volta passa do tamanho; senão, None. O cumprimento e a ponte ("outra duvida kkk") não contam."""
    ls = [l for l in (x.strip() for x in texto.split('\n')) if l and not re.search(PONTE, norm(l))
          and not (l.count('?') == 1 and re.search(cumprimento, norm(l.split('?', 1)[0])))]
    n = sum(len(l.split()) for l in ls)
    return (len(ls), n) if len(ls) > MAX_LINHAS or n > MAX_PALAVRAS else None
