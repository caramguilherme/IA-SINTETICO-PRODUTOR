#!/usr/bin/env python3
"""A trava da copy (22/12/2026; o aluno: "aprovado a trava da copy"). Roda na copy de `copy-ia/<pasta>/` antes de ela
ir para o aluno e para o GS Focus Hub, no lugar das travas de copy que só rodavam no conferir-painel.js (até 15/12).

Confere, na cópia 100% de um vídeo minerado (a 3.1b e a 2.6 suspensa):
1. a fala igual, palavra por palavra, à transcrição do vídeo copiado; só passam as datas trocadas e as trocas
   que o aluno mandou, declaradas com o motivo (--troca) (o erro de 15/12: a 1ª copy da marlowe saiu da fala do
   nora99, com ajustes, e não da transcrição);
2. as datas: o dia da semana bate com a data, e toda data cai entre a véspera do post e 3 dias depois dele;
3. o tamanho dos takes: nenhum take vazio nem acima de --max-palavras (25, a 3.3, desde 24/12/2026) nem de 8,5 s de fala estimada (o ritmo do dividir_takes.py);
4. (24/12/2026, a trava 6 das 6; pela nota de conjunto desde 01/01/2027) a copy é uma das 4 primeiras da mineração (o MAIS-REPETIDAS.json,
   do `mineracao/mais_repetidas.py`), do vídeo escolhido, e a mineração é de até 2 dias antes do post (a 13.3b e a 1.6).
   Só por ordem do aluno: --fora-da-lista "<o que ele disse>";
5. (02/01/2027, a 3.1b g; o aluno: "Deixa como regra") o CTA diz o nome do que a pessoa encontra no story, e o funil entrega isso:
   --cta "<o trecho do CTA na copy> => <o trecho da VSL ou do briefing do funil>". O viral não dá nome: trocar só essa frase (--troca).
Passou: grava `CONFERIDO.json` na pasta, com a impressão dos takes; o hook do commit (`trava_copy_commit.py`) barra os
takes de uma pasta de 22/12 em diante sem ela ou com ela velha.

Uso:
  python3 -I ferramentas-painel/conferir_copy.py copy-ia/<pasta> --viral TRANSCRICOES/<mineração>.md --bloco m04 \\
      --postagem 2026-12-22 [--troca "<de>=><para>|<motivo>"]... [--manter "<trecho>|<motivo>"]... [--max-palavras 25]
O --viral também pode ser um .txt só com a fala (sem o --bloco). Os takes: `TAKES-GS-FOCUS-HUB.txt`, um por linha.
Não pega: data escrita por extenso ("December fifteenth"): essa, eu.
O dinheiro vai igual ao viral: a 2.13 (sem promessa de dinheiro) entrou e saiu em 22/12/2026 (o aluno: "voltei atras");
a conferência dela saiu daqui.
"""
import argparse
import datetime
import difflib
import hashlib
import json
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dividir_takes import TETO, segundos  # noqa: E402

MESES = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october',
         'november', 'december']
DIAS = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
POR_EXTENSO = set('first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth '
                  'fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth thirtieth twenty '
                  'thirty'.split())


def agora():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo('America/Sao_Paulo')).replace(tzinfo=None)
    except Exception:
        return datetime.datetime.utcnow() - datetime.timedelta(hours=3)


NUMEROS = {w: str(i) for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve '
                                            'thirteen fourteen fifteen sixteen seventeen eighteen nineteen '
                                            'twenty'.split())}


def palavras(t):
    # o número por extenso e o em algarismo contam igual ("two two two" e "2 2 2", "eleven eleven" e "11 11")
    t = t.replace('’', "'").replace('‘', "'")
    # os números do nicho falados um a um: "1111" = "11 11", "222" = "2 2 2" (a transcrição junta; o Muse precisa separado)
    t = re.sub(r'\b(\d\d)\1\b(?!\s*(?:dollars|people))', r'\1 \1', t); t = re.sub(r'\b(\d)\1\1\b', r'\1 \1 \1', t)
    return [NUMEROS.get(w.lower(), w.lower()) for w in re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?", t)]


def ler_viral(caminho, bloco):
    t = open(caminho, encoding='utf-8').read()
    if bloco:
        linhas = t.split('\n')
        ini = [i for i, l in enumerate(linhas) if re.match(r'##\s+' + re.escape(bloco) + r'\b', l)]
        if len(ini) != 1:
            sys.exit(f'o bloco "{bloco}" aparece {len(ini)} vezes em {caminho} (preciso de 1)')
        corpo = []
        for l in linhas[ini[0] + 1:]:
            if l.startswith('## '):
                break
            if l.startswith('Língua:'):
                continue
            corpo.append(l)
        t = '\n'.join(corpo)
    t = re.sub(r'^\[\w\w; a fala começa em [^\]]*\]', ' ', t.strip())  # o cabeçalho das transcrições da mineração (24/12/2026)
    return re.sub(r'\[\d+(?:\.\d+)?\]', ' ', t).strip()


def e_data(w):
    return (w in MESES or w in DIAS or w in POR_EXTENSO or re.fullmatch(r'\d{1,2}(st|nd|rd|th)', w)
            or (w.isdigit() and 1 <= int(w) <= 31))


def data_firme(w):
    return w in MESES or w in DIAS or re.fullmatch(r'\d{1,2}(st|nd|rd|th)', w) or (w.isdigit() and int(w) <= 31)


def ano_de(mes, post):
    if mes - post.month > 6:
        return post.year - 1
    if post.month - mes > 6:
        return post.year + 1
    return post.year


def conferir_datas(fala, post):
    erros = []
    nmes = '|'.join(MESES)
    for m in re.finditer(r'\b(' + '|'.join(DIAS) + r'),?\s+(' + nmes + r')\s+(\d{1,2})(?:st|nd|rd|th)?\b', fala, re.I):
        mes = MESES.index(m.group(2).lower()) + 1
        try:
            d = datetime.date(ano_de(mes, post), mes, int(m.group(3)))
        except ValueError:
            erros.append(f'data que não existe: "{m.group(0)}"')
            continue
        if DIAS[d.weekday()] != m.group(1).lower():
            erros.append(f'o dia da semana não bate: "{m.group(0)}" ({d.strftime("%d/%m/%Y")} é {DIAS[d.weekday()]})')
    for m in re.finditer(r'\b(' + nmes + r')\s+((?:\d{1,2}(?:st|nd|rd|th)?)(?:\s*,\s*\d{1,2}(?:st|nd|rd|th)?)*'
                         r'(?:,?\s*(?:or|and)\s+\d{1,2}(?:st|nd|rd|th)?)?)', fala, re.I):
        mes = MESES.index(m.group(1).lower()) + 1
        for n in re.findall(r'\d{1,2}', m.group(2)):
            try:
                d = datetime.date(ano_de(mes, post), mes, int(n))
            except ValueError:
                erros.append(f'data que não existe: "{m.group(0)}"')
                continue
            if not (post - datetime.timedelta(days=1) <= d <= post + datetime.timedelta(days=3)):
                erros.append(f'data longe do dia do post ({post.strftime("%d/%m")}): {d.strftime("%d/%m")} em "{m.group(0)}"')
    return erros


def da_lista(viral, bloco, post):
    """(erros, em quantas contas e vídeos a copy se repetiu)"""
    m = re.search(r'(\d{4}-\d\d-\d\d)-mineracao', viral)
    n = re.search(r'm\d\d', bloco or os.path.basename(viral))
    if not m or not n:
        return ['não sei de que mineração é o viral (o --viral de uma mineração e o --bloco mNN)'], None
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    arq = os.path.join(raiz, 'referencias-virais', m.group(0), 'MAIS-REPETIDAS.json')
    if not os.path.exists(arq):
        return [f'falta a tabela das copies do dia: rode o mineracao/mais_repetidas.py referencias-virais/{m.group(0)}'], None
    j, erros = json.load(open(arq, encoding='utf-8')), []
    lugar = next((k for k, c in enumerate(j['copias'], 1) if n.group(0) in c['videos']), None)
    if lugar is None:
        return [f'o {n.group(0)} não está na tabela (tem mais de 2 dias ou não é desta mineração)'], None
    c = j['copias'][lugar - 1]
    if lugar > 4:
        erros.append(f'o {n.group(0)} é o {lugar}º da lista: só as 4 primeiras viram vídeo (a 13.3b)')
    elif c['escolhido'] != n.group(0):
        erros.append(f'nesta copy, o vídeo escolhido pela nota é o {c["escolhido"]} ({c["conta"]}), não o {n.group(0)}')
    d = (post - datetime.date.fromisoformat(m.group(1))).days
    if d > 2 or d < 0:
        erros.append(f'a mineração é de {m.group(1)} e o post, de {post}: só virais de até 2 dias')
    return erros, {'lugar': lugar, 'contas': len(c['contas']), 'videos': len(c['videos']), 'conta': c['conta'], 'views': c['views']}


VAGO = (r"\bsecond part\b", r"\b(some|one (last|more)|the (next|last|final)) ?(thing|step)\b", r"\bwhat (comes|you do|happens) (next|right after|after)\b", r"\bthe rest\b")


def cta_no_funil(cta, fala):
    """os erros do --cta: o trecho está no fim da copy, diz o nome de uma coisa, e essa coisa está no funil de hoje (o FUNIL do mais_repetidas.py)"""
    if '=>' not in cta:
        return ['falta dizer o que o CTA promete no story e onde o funil entrega isso (a 3.1b g): --cta "<o trecho do CTA na copy> => <o trecho do funil>". Se o CTA do viral não dá nome, trocar só essa frase, com o --troca']
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mineracao'))
    import mais_repetidas as M
    de, func = (x.strip() for x in cta.split('=>', 1))
    f, d, erros = M.so_palavras(fala), M.so_palavras(de), []
    i = f.rfind(d) if len(d.split()) >= 3 else -1
    if i < 0:
        erros.append(f'--cta: "{de}" não está na copy, igual (3 palavras ou mais)')
    elif i < len(f) * .6:
        erros.append(f'--cta: "{de}" não está no fim da copy: é a frase do CTA que conta')
    if m := next((m for p in VAGO if (m := re.search(p, de, re.I))), None):
        erros.append(f'--cta: "{m.group(0)}" não diz o que é (o CTA do perfume: 5 vendas em 83 checkouts): dar nome ao que a pessoa encontra no story')
    vsl = M.so_palavras(' '.join(open(os.path.join(M.RAIZ, x), encoding='utf-8').read() for x in M.FUNIL))
    if len(M.so_palavras(func).split()) < 2 or M.so_palavras(func) not in vsl:
        erros.append(f'--cta: "{func}" não está na VSL nem no briefing do funil')
    return erros


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cta', default='', help='"<o trecho do CTA na copy> => <o trecho do funil>" (a 3.1b g)')
    ap.add_argument('--fora-da-lista', default='', help='só por ordem do aluno: o que ele disse')
    ap.add_argument('pasta')
    ap.add_argument('--viral', required=True)
    ap.add_argument('--bloco')
    ap.add_argument('--postagem', required=True, help='AAAA-MM-DD, o dia do post')
    ap.add_argument('--troca', action='append', default=[], help='"<de>=><para>|<motivo>"')
    ap.add_argument('--manter', action='append', default=[], help='"<trecho>|<motivo>"')
    ap.add_argument('--max-palavras', type=int, default=25)
    a = ap.parse_args()

    arq = os.path.join(a.pasta, 'TAKES-GS-FOCUS-HUB.txt')
    takes_txt = open(arq, encoding='utf-8').read()
    takes = [l.strip() for l in takes_txt.split('\n') if l.strip()]
    fala = ' '.join(takes)
    post = datetime.date.fromisoformat(a.postagem)
    viral = ler_viral(a.viral, a.bloco)
    erros = []

    # as trocas declaradas, aplicadas na transcrição antes da comparação
    trocas = []
    for t in a.troca:
        if '|' not in t or '=>' not in t.split('|')[0]:
            erros.append(f'troca sem o formato "<de>=><para>|<motivo>": {t}')
            continue
        dp, motivo = t.rsplit('|', 1)
        de, para = dp.split('=>', 1)
        if not motivo.strip():
            erros.append(f'troca sem motivo: {t}')
        i = viral.lower().find(de.strip().lower())
        if i < 0:
            erros.append(f'a troca não está na transcrição do viral: "{de.strip()}"')
            continue
        viral = viral[:i] + para.strip() + viral[i + len(de.strip()):]
        trocas.append({'de': de.strip(), 'para': para.strip(), 'motivo': motivo.strip()})
    manter = []
    for m in a.manter:
        if '|' not in m or not m.split('|', 1)[1].strip():
            erros.append(f'--manter sem o motivo: {m}')
            continue
        manter.append(m.split('|', 1)[0].strip())

    # 1. a fala igual à do viral, só com as datas trocadas
    v, c = palavras(viral), palavras(fala)
    sm = difflib.SequenceMatcher(None, v, c, autojunk=False)
    trocas_de_data = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal':
            continue
        lado_v, lado_c = v[i1:i2], c[j1:j2]
        if (op == 'replace' and all(e_data(w) for w in lado_v + lado_c)
                and any(data_firme(w) for w in lado_v + lado_c)):
            trocas_de_data += 1
            continue
        ctx_v = ' '.join(v[max(0, i1 - 5):i2 + 5])
        ctx_c = ' '.join(c[max(0, j1 - 5):j2 + 5])
        o_que = {'replace': 'trocado', 'delete': 'falta na copy', 'insert': 'a mais na copy'}[op]
        erros.append(f'a fala não bate com o viral ({o_que}): viral "…{ctx_v}…" / copy "…{ctx_c}…"')

    # 2. as datas
    for e in conferir_datas(fala, post):  # a data longe só passa com o --manter dela, com a ordem do aluno (24/12/2026)
        q = re.search(r'data longe do dia do post .* em "(.+)"$', e)
        if q and q.group(1) in manter:
            print(f'data mantida por ordem do aluno: {q.group(1)}')
        else:
            erros.append(e)
    # 4. a lista das que mais se repetem
    e4, repete = da_lista(a.viral, a.bloco, post)
    if a.fora_da_lista.strip():
        print(f'FORA DA LISTA, por ordem do aluno: {a.fora_da_lista}')
    else:
        erros += e4
    if repete:
        print(f'a copy se repetiu em {repete["contas"]} conta(s) e {repete["videos"]} vídeo(s); a {repete["lugar"]}ª da lista; copiada da {repete["conta"]}')
    # 5. o CTA com nome
    if post >= datetime.date(2027, 1, 2):
        erros += cta_no_funil(a.cta, fala)
    # 3. os takes
    liberadas = []
    for n, t in enumerate(takes, 1):
        np_ = len(t.split())
        if np_ > a.max_palavras:
            erros.append(f'o take {n} tem {np_} palavras (o máximo é {a.max_palavras}, a 3.3): "{t}"')
        elif segundos(t) > TETO:
            erros.append(f'o take {n} leva ~{segundos(t):.1f} s de fala (o máximo é {TETO}, a 3.3; dividir com o dividir_takes.py): "{t}"')

    print(f'copy: {arq} ({len(takes)} takes, {len(c)} palavras); viral: {a.viral}{" #" + a.bloco if a.bloco else ""} '
          f'({len(v)} palavras); post: {post.strftime("%d/%m/%Y")}')
    print(f'datas trocadas: {trocas_de_data}; trocas declaradas: {len(trocas)}')
    for l in liberadas:
        print(f'liberada: {l}')
    if erros:
        print('\nTRAVA DA COPY (22/12/2026): a copy não vai para o aluno nem para o app assim.')
        for e in erros:
            print(f'- {e}')
        return 1
    sha = hashlib.sha1(takes_txt.encode('utf-8')).hexdigest()
    json.dump({'takes_sha1': sha, 'quando': agora().strftime('%d/%m/%Y %Hh%M'), 'viral': a.viral, 'bloco': a.bloco,
               'postagem': a.postagem, 'cta': a.cta, 'trocas': trocas, 'manter': a.manter, 'repete': repete, 'fora_da_lista': a.fora_da_lista, 'max_palavras': a.max_palavras},
              open(os.path.join(a.pasta, 'CONFERIDO.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('\npassou: a fala igual à do viral (só as datas e as trocas declaradas), as datas certas e os takes no '
          'tamanho. CONFERIDO.json gravado.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
