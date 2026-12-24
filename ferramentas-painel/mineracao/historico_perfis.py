#!/usr/bin/env python3
"""O histórico de cada perfil nas minerações pela extensão (16/12/2026; o aluno: "Tem alguma maneira de
descobrirmos perfis que não compensa seguir, pq os números são pessimos?").

Uso: python3 -I historico_perfis.py [--saida HISTORICO-PERFIS.md]
Lê referencias-virais/*-mineracao/lotes/mineracao-lote-NN.md e o RESULTADO*.md mais completo de cada pasta.
Para cada perfil e cada mineração: BAIXAR, talvez, avaliado (um Reel de até 2 d que não passou),
+2d (destaque com mais de 2 d), sem destaque, não abre. O veredito:
- "deixar de seguir": avaliado em 3 ou mais minerações, nunca BAIXAR nem talvez, e o normal_12 mais alto abaixo de 5 mil;
- "olhar": avaliado em 2 ou mais, nunca BAIXAR nem talvez, e sem nenhum Reel de até 2 d com destaque;
- "manter": já deu BAIXAR ou talvez, ou ainda tem pouco histórico.
"""
import pathlib, re, sys, statistics
RAIZ = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from regua_v3 import num  # noqa: E402

saida = None
if '--saida' in sys.argv:
    saida = pathlib.Path(sys.argv[sys.argv.index('--saida') + 1])
ren = RAIZ / 'referencias-virais' / 'PERFIS-RENOMEADOS.tsv'  # quem trocou de nome segue com o histórico (24/12/2026, montar_lista.py)
novo_nome = {c[0].lower(): c[1].lower() for c in (l.split('\t') for l in ren.read_text(encoding='utf-8').splitlines()[1:]) if len(c) > 1} if ren.exists() else {}
hist = {}  # conta -> {mineracao: (status, normal, seguidores)}
ordem = []
for pasta in sorted(RAIZ.glob('referencias-virais/*-mineracao')):
    lotes = sorted(pasta.glob('lotes/mineracao-lote-*.md'))
    if not lotes:
        continue
    m = pasta.name[:10]; ordem.append(m)
    res = sorted(pasta.glob('RESULTADO*.md'), key=lambda p: (('FINAL' in p.name), len(p.name)))
    rtxt = res[-1].read_text(encoding='utf-8') if res else ''
    baixar = set(re.findall(r'BAIXAR · [^@]*@([A-Za-z0-9._]+)', rtxt))
    talvez = set(re.findall(r'^- @([A-Za-z0-9._]+) ·', rtxt.split('## Talvez')[1].split('\n## ')[0], re.M)) if '## Talvez' in rtxt else set()
    for lote in lotes:
        for linha in lote.read_text(encoding='utf-8').splitlines():
            c = linha.split(';')
            if len(c) < 6 or c[0] == 'conta' or not re.fullmatch(r'@?[A-Za-z0-9._]+', c[0].strip()):
                continue
            conta = c[0].strip().lstrip('@').lower()
            idade = c[4].strip().lower(); dona = conta
            while dona in novo_nome: dona = novo_nome[dona]
            if conta in baixar: st = 'BAIXAR'
            elif conta in talvez: st = 'talvez'
            elif 'não abre' in idade or 'nao abre' in idade: st = 'não abre'
            elif 'sem destaque' in idade: st = 'sem destaque'
            elif 'mais de 2' in idade: st = '+2d'
            else: st = 'avaliado'
            ant = hist.setdefault(dona, {}).get(m)
            rank = ['não abre', 'sem destaque', '+2d', 'avaliado', 'talvez', 'BAIXAR']
            if ant and rank.index(ant[0]) >= rank.index(st):
                continue
            hist[dona][m] = (st, num(c[2]), c[1].strip())
linhas = []
for conta, h in hist.items():
    sts = [v[0] for v in h.values()]
    normais = [v[1] for v in h.values() if v[1]]
    nmax = max(normais) if normais else None
    aval = [s for s in sts if s != 'não abre']
    bom = any(s in ('BAIXAR', 'talvez') for s in sts)
    if bom or len(aval) < 2: ver = 'manter'
    elif len(aval) >= 3 and (nmax or 0) < 5000: ver = 'deixar de seguir'
    elif all(s in ('sem destaque', '+2d') for s in aval): ver = 'olhar'
    else: ver = 'manter'
    seg = [v[2] for v in h.values() if v[2]][-1:] or ['']
    linhas.append((ver, conta, seg[0], nmax, ' · '.join(f'{m[8:10]}/{m[5:7]} {h[m][0]}' for m in ordem if m in h)))
pes = {'deixar de seguir': 0, 'olhar': 1, 'manter': 2}
linhas.sort(key=lambda x: (pes[x[0]], x[3] or 0))
fmt = lambda n: '' if n is None else f'{n:,.0f}'.replace(',', '.')
notas = RAIZ / 'referencias-virais' / 'PERFIS-NOTAS.md'; notas = notas.read_text(encoding='utf-8') if notas.exists() else ''  # escritas à mão; vão para o fim
out = [f'# O histórico dos perfis nas minerações ({", ".join(m[8:10] + "/" + m[5:7] for m in ordem)})', '',
       'Gerado pelo `ferramentas-painel/mineracao/historico_perfis.py`. O veredito está no topo do script.', '']
for ver in ('deixar de seguir', 'olhar', 'manter'):
    grupo = [l for l in linhas if l[0] == ver]
    out += [f'## {ver} ({len(grupo)})', '', '| perfil | seguidores | normal_12 (o maior) | minerações |', '|---|---|---|---|']
    out += [f'| {l[1]} | {l[2]} | {fmt(l[3])} | {l[4]}' + (' · **nota no fim**' if f'@{l[1]} ' in notas + ' ' else '') + ' |' for l in grupo] + ['']
texto = '\n'.join(out + ([notas] if notas else []))
if saida:
    saida.write_text(texto, encoding='utf-8')
print(texto)
