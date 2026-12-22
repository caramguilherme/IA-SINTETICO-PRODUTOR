#!/usr/bin/env python3
"""A trava da copy (22/12/2026; o aluno: "aprovado a trava da copy"). Roda na copy de `copy-ia/<pasta>/` antes de ela
ir para o aluno e para o GS Focus Hub, no lugar das travas de copy que só rodavam no conferir-painel.js (até 15/12).

Confere, na cópia 100% de um vídeo minerado (a 3.1b e a 2.6 suspensa):
1. a fala igual, palavra por palavra, à transcrição do vídeo copiado; só passam as datas trocadas e as trocas
   declaradas com o motivo (--troca), como a frase de dinheiro que sai pela 2.13 (o erro de 15/12: a 1ª copy da
   marlowe saiu da fala do nora99, com ajustes, e não da transcrição);
2. as datas: o dia da semana bate com a data, e toda data cai entre a véspera do post e 3 dias depois dele;
3. a promessa de dinheiro (a 2.13): "money" só como um desejo numa lista ("love, money, peace"); "bank", "dollars",
   "financial", "$" e afins travam (--manter "<trecho>|<motivo>" libera uma frase, com o ok do aluno);
4. o tamanho dos takes: nenhum take vazio nem acima de --max-palavras (22, a 3.3).
Passou: grava `CONFERIDO.json` na pasta, com a impressão dos takes; o hook do commit (`trava_copy_commit.py`) barra os
takes de uma pasta de 22/12 em diante sem ela ou com ela velha.

Uso:
  python3 -I ferramentas-painel/conferir_copy.py copy-ia/<pasta> --viral TRANSCRICOES/<mineração>.md --bloco m04 \\
      --postagem 2026-12-22 [--troca "<de>=><para>|<motivo>"]... [--manter "<trecho>|<motivo>"]... [--max-palavras 22]
O --viral também pode ser um .txt só com a fala (sem o --bloco). Os takes: `TAKES-GS-FOCUS-HUB.txt`, um por linha.
Não pega: data escrita por extenso ("December fifteenth") e o dinheiro na imagem (as notas, as moedas): esses, eu.
"""
import argparse
import datetime
import difflib
import hashlib
import json
import os
import re
import sys

MESES = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october',
         'november', 'december']
DIAS = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
POR_EXTENSO = set('first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth '
                  'fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth thirtieth twenty '
                  'thirty'.split())
DINHEIRO = re.compile(r"\$|\b(money|financial(?:ly)?|finances?|bank|dollars?|cash|paychecks?|salary|lottery|jackpot|"
                      r"debts?|rich|riches|wealth|wealthy|fortune|millionaire|millions?|income|bills? paid)\b", re.I)
DESEJOS = re.compile(r"\b(love|peace|luck|health|purpose|happiness|joy|abundance|success|protection)\b", re.I)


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


def conferir_dinheiro(fala, manter):
    erros, liberadas = [], []
    for frase in re.split(r'(?<=[.!?])\s+', fala):
        achou = [m.group(0) for m in DINHEIRO.finditer(frase)]
        if not achou:
            continue
        if any(t.lower() in frase.lower() for t in manter):
            liberadas.append(frase)
            continue
        so_money = all(a.lower() == 'money' for a in achou)
        if so_money and len(set(x.lower() for x in DESEJOS.findall(frase))) >= 2:
            liberadas.append(frase + '  [o "money" como desejo numa lista: a 2.13 deixa]')
            continue
        erros.append(f'promessa de dinheiro (a 2.13; {", ".join(sorted(set(a.lower() for a in achou)))}): "{frase.strip()}"')
    return erros, liberadas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pasta')
    ap.add_argument('--viral', required=True)
    ap.add_argument('--bloco')
    ap.add_argument('--postagem', required=True, help='AAAA-MM-DD, o dia do post')
    ap.add_argument('--troca', action='append', default=[], help='"<de>=><para>|<motivo>"')
    ap.add_argument('--manter', action='append', default=[], help='"<trecho>|<motivo>"')
    ap.add_argument('--max-palavras', type=int, default=22)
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
    erros += conferir_datas(fala, post)
    # 3. o dinheiro
    e_din, liberadas = conferir_dinheiro(fala, manter)
    erros += e_din
    # 4. os takes
    for n, t in enumerate(takes, 1):
        np_ = len(t.split())
        if np_ > a.max_palavras:
            erros.append(f'o take {n} tem {np_} palavras (o máximo é {a.max_palavras}, a 3.3): "{t}"')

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
               'postagem': a.postagem, 'trocas': trocas, 'manter': a.manter, 'max_palavras': a.max_palavras},
              open(os.path.join(a.pasta, 'CONFERIDO.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('\npassou: a fala igual à do viral (só as datas e as trocas declaradas), as datas certas, sem promessa de '
          'dinheiro e os takes no tamanho. CONFERIDO.json gravado.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
