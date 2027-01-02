#!/usr/bin/env python3
"""As 4 copies do dia, na ordem da nota de conjunto (a 13.3b; 24/12/2026, a trava 6 das 6; pela nota desde 01/01/2027).

Uso, depois do minerar.py: python3 -I ferramentas-painel/mineracao/mais_repetidas.py referencias-virais/<AAAA-MM-DD>-mineracao
      [--juntar m08=m01 "<motivo>"] [--separar m09=m13 "<motivo>"] [--separar m06 "<motivo>"]
      [--funil m11=sim "<o trecho do CTA> => <o trecho do funil>"] [--funil m07=nao "<o trecho do CTA> => <por que não>"]
1. A conta, as views e a idade de cada vídeo: do RESULTADO-FINAL.md, quando o nome do arquivo traz o código do Reel; o resto eu ponho no
   contas.tsv da pasta (n, conta, views, idade; ex.: "05	@cravjulian	537000	1 d"). Sem a conta, para: não conto no escuro.
2. As cópias: a fala comparada palavra por palavra. Igual a partir de 60%; de 40 a 60% eu leio as 2 e decido (--juntar ou --separar, com o
   motivo); a que não é em inglês também.
3. A ordem, pela nota de conjunto (o nota_geral.py; a nota sai dos lotes/ da pasta, pelo link do PARA-BAIXAR.tsv): a copy vale a nota do
   melhor vídeo dela; até 5 pontos é empate, e ganha a que o CTA dá nome a algo que o funil entrega (02/01/2027, o ok do aluno: "sim, pode
   usar o desempate"), depois a que está em mais contas e em mais vídeos. Quem disputa um dos 4 lugares num empate tem de vir com o --funil: o
   trecho do CTA é procurado na fala do vídeo, e o do funil, na VSL e no briefing (FUNIL). De cada copy, copiar o de maior nota
   (até 5 pontos, o de mais views); se houver a mesma copy em inglês, o melhor em inglês. Vídeo de mais de 2 dias sai. Mineração antiga (até 2026) sem os lotes: a ordem de
   antes (contas, vídeos, views).
Grava o MAIS-REPETIDAS.md (a tabela que vai para o aluno) e o .json, que o conferir_copy.py cobra: copy fora das 4 não passa.
"""
import csv
import difflib
import glob
import json
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nota_geral as NG  # noqa: E402

IGUAL, DUVIDA = .60, .40
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
# O funil de hoje (o Tarot Manifest, 21/12/2026). Mudou o funil: trocar aqui.
FUNIL = ['TRANSCRICOES/2026-12-24-vsl-tarot-manifest-sarah-miller-23m38.md', 'MATERIAIS-FUNIL-TAROT-MANIFEST-24-12/briefing-tarot-manifest-21-12-ORIGINAL.md']


def views(s):
    m = re.match(r'([\d.,]+) ?(mil|mi)?', s.strip())
    x = m.group(1)
    return int(float(x.replace('.', '').replace(',', '.')) * {'mil': 1000, 'mi': 1000000}[m.group(2)]) if m.group(2) else int(re.sub(r'\D', '', x))


def dias(s):
    m = re.match(r'(\d+) ?(h|d|min)', s.strip())
    return None if not m else int(m.group(1)) if m.group(2) == 'd' else 0


def palavras(p):
    t = open(p, encoding='utf-8').read()
    lg = re.match(r'\[(\w\w)', t)
    return (lg.group(1) if lg else '??'), re.findall(r"[a-z0-9']+", re.sub(r'^\[[^\]]*\]\s*', '', t).lower())


def so_palavras(t):
    return ' ' + ' '.join(re.findall(r'\w+', re.sub(r"['’]", '', t.lower()))) + ' '


def pares(a, flag):
    out = {}
    while flag in a:
        i = a.index(flag)
        if i + 2 >= len(a) or a[i + 2].startswith('--') or len(a[i + 2].strip()) < 5:
            sys.exit(f'{flag} pede o vídeo e o motivo: {flag} m08=m01 "<motivo>"')
        out[a[i + 1]] = a[i + 2]
        del a[i:i + 3]
    return out


def main():
    a = sys.argv[1:]
    juntar, separar, no_funil = pares(a, '--juntar'), pares(a, '--separar'), pares(a, '--funil')
    if len(a) != 1:
        sys.exit(__doc__)
    P = a[0].rstrip('/')
    V = {os.path.basename(f)[:-4]: palavras(f) for f in sorted(glob.glob(P + '/transcricoes/m*.txt'))}
    if not V:
        sys.exit(f'sem transcrições em {P}/transcricoes: rode o minerar.py antes')
    # 1. a conta, as views e a idade
    res, info = {}, {}
    rf = P + '/RESULTADO-FINAL.md'
    if os.path.exists(rf):
        for m in re.finditer(r'· @([\w.]+) · ([\d.,]+ ?(?:mil|mi)?) views[^\n]*?· (\d+ ?(?:h|d|min))\b[^\n]*\n\s*https?://\S*?/reel/([\w-]+)', open(rf, encoding='utf-8').read()):
            res[m.group(4)] = ('@' + m.group(1), views(m.group(2)), dias(m.group(3)))
    if os.path.exists(P + '/processados.tsv'):
        for r in csv.DictReader(open(P + '/processados.tsv', encoding='utf-8'), delimiter='\t'):
            for cod, x in res.items():
                if cod in (r.get('arquivo') or ''):
                    info['m' + r['n'].zfill(2)] = x
    if os.path.exists(P + '/contas.tsv'):
        for l in open(P + '/contas.tsv', encoding='utf-8'):
            c = l.rstrip('\n').split('\t')
            if len(c) >= 4 and c[0].strip('m').isdigit():
                info['m' + c[0].strip('m').zfill(2)] = ('@' + c[1].strip().lstrip('@').lower(), views(c[2]), dias(c[3]))
    faltam = [k for k in V if k not in info or info[k][2] is None]
    if faltam:
        sys.exit(f'SEM A CONTA, AS VIEWS OU A IDADE: {", ".join(faltam)}. Achar cada um (o RESULTADO-FINAL.md, a legenda, a folha de quadros) e pôr no {P}/contas.tsv.')
    velhos = [k for k in V if info[k][2] > 2]
    ks = [k for k in V if k not in velhos]
    # a nota de cada um (a 13.3b, desde 01/01/2027)
    data = re.search(r'\d{4}-\d\d-\d\d', os.path.basename(P)).group(0)
    notas, pc = {}, NG.por_codigo(P) if os.path.isdir(P + '/lotes') else {}
    if pc and os.path.exists(P + '/PARA-BAIXAR.tsv'):
        for l in open(P + '/PARA-BAIXAR.tsv', encoding='utf-8'):
            n, c = l.split('\t')[0].strip(), NG.codigo(l)
            if n.isdigit() and c in pc:
                notas['m' + n.zfill(2)] = pc[c]
    sem = [k for k in V if k not in notas]
    if sem and (notas or data >= '2027'):
        sys.exit(f'SEM A NOTA: {", ".join(sem)}. A nota sai dos lotes/ (o que a extensão leu) pelo link do PARA-BAIXAR.tsv: pôr a linha de cada um nele.')
    # 2. as cópias
    pai = {k: k for k in ks}

    def raiz(k):
        while pai[k] != k:
            k = pai[k]
        return k
    sim = {}
    for i, x in enumerate(ks):
        for y in ks[i + 1:]:
            if V[x][0] == V[y][0]:
                sim[x, y] = difflib.SequenceMatcher(None, V[x][1], V[y][1], autojunk=False).ratio()
    sep = {frozenset(k.split('=')) for k in separar}
    for (x, y), s in sim.items():
        if s >= IGUAL and frozenset((x, y)) not in sep:
            pai[raiz(y)] = raiz(x)
    for k in juntar:
        x, _, y = k.partition('=')
        if x not in pai or y not in pai:
            sys.exit(f'--juntar {k}: vídeo que não está na lista')
        pai[raiz(x)] = raiz(y)
    decidir = [f'{x} e {y}: {s:.0%} iguais' for (x, y), s in sorted(sim.items(), key=lambda z: -z[1]) if DUVIDA <= s < IGUAL and raiz(x) != raiz(y) and frozenset((x, y)) not in sep
               and not any(raiz(p) == raiz(x) and raiz(q) == raiz(y) or raiz(p) == raiz(y) and raiz(q) == raiz(x) for p, q in (tuple(z) for z in sep if len(z) == 2 and z <= set(ks)))]
    decidir += [f'{k} não é em inglês ({V[k][0]}): é a tradução de alguma?' for k in ks if V[k][0] != 'en' and frozenset((k,)) not in sep and not any(k in z.split('=') for z in juntar)]
    if decidir:
        sys.exit('LER AS 2 E DECIDIR (--juntar ou --separar, com o motivo):\n- ' + '\n- '.join(decidir))
    # 3. a ordem
    G = {}
    for k in ks:
        G.setdefault(raiz(k), []).append(k)
    L = []
    for g in G.values():
        en = [k for k in g if V[k][0] == 'en'] or g
        teto = max(notas[k] for k in en) if notas else 0  # dentro da copy vale o mesmo empate: até 5 pontos, o de mais views
        e = max((k for k in en if not notas or teto - notas[k] <= NG.EMPATE), key=lambda k: info[k][1])
        L.append({**({'nota': round(max(notas[k] for k in g), 1), 'melhor': max(g, key=lambda k: notas[k]), 'nota_do_escolhido': round(notas[e], 1)} if notas else {}), 'videos': g, 'contas': sorted({info[k][0] for k in g}), 'escolhido': e, 'conta': info[e][0], 'views': info[e][1], 'idade_dias': info[e][2], 'comeco': ' '.join(V[e][1][:12])})
    # o desempate pelo funil (02/01/2027)
    F, erros = {}, []
    vsl = so_palavras(' '.join(open(os.path.join(RAIZ, f), encoding='utf-8').read() for f in FUNIL)) if no_funil else ''
    for k, motivo in no_funil.items():
        v, _, r = k.partition('=')
        cta, _, func = (z.strip() for z in motivo.partition('=>'))
        x = next((x for x in L if v in x['videos']), None)
        if not x or r not in ('sim', 'nao') or not cta or not func:
            sys.exit(f'--funil {k}: o jeito é --funil m11=sim "<o trecho do CTA> => <o trecho do funil>" ou m11=nao "<o trecho do CTA> => <por que não>", com um vídeo da lista')
        if not any(so_palavras(cta) in so_palavras(open(f'{P}/transcricoes/{y}.txt', encoding='utf-8').read()) for y in x['videos']):
            erros.append(f'{v}: "{cta}" não está na fala dela')
        if r == 'sim' and so_palavras(func) not in vsl:
            erros.append(f'{v}: "{func}" não está na VSL nem no briefing do funil')
        F[x['escolhido']] = r == 'sim'
        x['funil'] = {'bate': r == 'sim', 'cta': cta, 'no_funil': func}
    if erros:
        sys.exit('O DESEMPATE PELO FUNIL:\n- ' + '\n- '.join(erros))
    if notas:
        ordem = NG.das_copies([(x['escolhido'], info[k][0], notas[k], k) for x in L for k in x['videos']], F)
        disputa = {c for o in ordem[:4] if o['empate'] for c in [o['copy'], *o['empate']]}
        if data >= '2027-01-02' and (falta := [c for c in sorted(disputa) if c not in F]):
            sys.exit('EMPATE: o CTA de cada uma dá nome a algo que o funil entrega? (--funil m11=sim|nao "<o trecho do CTA> => <o trecho do funil, ou por que não>")\n- '
                     + '\n- '.join(f'{c}: …{" ".join(open(f"{P}/transcricoes/{c}.txt", encoding="utf-8").read().split()[-60:])}' for c in falta))
        L = [next(x for x in L if x['escolhido'] == o['copy']) for o in ordem]
    else:
        L.sort(key=lambda x: (-len(x['contas']), -len(x['videos']), -x['views']))
    json.dump({'data': data, 'copias': L, 'juntar': juntar, 'separar': separar, 'velhos': velhos}, open(P + '/MAIS-REPETIDAS.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    md = [f'# As copies da mineração de {data[8:]}/{data[5:7]}, ' + ('na ordem da nota de conjunto' if notas else 'das que mais se repetem') + f' ({len(ks)} vídeos; as 4 primeiras são os vídeos do dia, a 13.3b)\n',
          '| | A copy começa com | Nota | O CTA bate com o funil | Contas | Vídeos | Copiar | Views | Idade |', '|---|---|---|---|---|---|---|---|---|']
    for n, x in enumerate(L, 1):
        v = format(x['views'], ',').replace(',', '.')
        md.append(f'| {n}{" ✅" if n <= 4 else ""} | {x["comeco"]}… | {str(x["nota"]).replace(".", ",") + (" (" + x["melhor"] + ")" if x["melhor"] != x["escolhido"] else "") if notas else "–"} | {("sim" if x["funil"]["bate"] else "não") if "funil" in x else "–"} | {len(x["contas"])} | {", ".join(x["videos"])} | {x["escolhido"]}, {x["conta"]} | {v} | {x["idade_dias"]} d |')
    md += [''] + [f'- Juntei {k}: {m}' for k, m in juntar.items()] + [f'- Separei {k}: {m}' for k, m in separar.items()] + [f'- O CTA de {k.replace("=sim", " bate com o funil").replace("=nao", " não bate com o funil")}: {m}' for k, m in no_funil.items()] + ([f'- De fora, com mais de 2 dias: {", ".join(velhos)}'] if velhos else [])
    open(P + '/MAIS-REPETIDAS.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print('\n'.join(md))


if __name__ == '__main__':
    main()
