import json, re, difflib, itertools, collections, sys
import pathlib as _pl; AQUI = str(_pl.Path(__file__).resolve().parent) + '/'   # o min.json fica nesta pasta
V = json.load(open(AQUI + 'min.json'))
V = [v for v in V if v['fonte'] != '16/11-aluno']
def palavras(t):
    t = re.sub(r'arquivo .*?drive \S+', ' ', t)   # o cabeçalho do arquivo que entrou no texto (29/11)
    return re.findall(r"[a-záéíóúñü']+", t.lower())   # sem os números de tempo
for v in V:
    v['w'] = palavras(v['texto']); v['corpo'] = v['w'][40:]
N = len(V)
M = {}
for a, b in itertools.combinations(range(N), 2):
    A, B = V[a]['corpo'], V[b]['corpo']
    if len(A) < 60 or len(B) < 60 or V[a]['lang'] != V[b]['lang']:
        continue
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    if sm.real_quick_ratio() < 0.45 or sm.quick_ratio() < 0.45:
        continue
    r = sm.ratio()
    if r >= 0.45:
        M[(a, b)] = M[(b, a)] = r
LIM = float(sys.argv[1]) if len(sys.argv) > 1 else 0.80
pai = list(range(N))
def acha(x):
    while pai[x] != x:
        pai[x] = pai[pai[x]]; x = pai[x]
    return x
for (a, b), r in M.items():
    if r >= LIM:
        pai[acha(a)] = acha(b)
g = collections.defaultdict(list)
for i in range(N):
    g[acha(i)].append(i)
gs = sorted([x for x in g.values() if len(x) > 1], key=len, reverse=True)
for x in gs:
    # o medoide: o de maior semelhança média com os outros do grupo
    med = max(x, key=lambda i: sum(M.get((i, j), 0) for j in x if j != i))
    print(f'=== {len(x)} vídeos (limite {LIM}); o medoide: {V[med]["fonte"]} {V[med]["vid"]}')
    for i in sorted(x, key=lambda i: (V[i]['fonte'], V[i]['vid'])):
        print('   ', V[i]['fonte'], V[i]['vid'], V[i]['lang'], round(M.get((i, med), 1.0), 2), '|', ' '.join(V[i]['w'][:14]))
json.dump({'M': {f'{a},{b}': r for (a, b), r in M.items()}}, open(AQUI + 'M.json', 'w'))
