# Compara o corpo (da 40ª palavra em diante) de cada vídeo da mineração de 12/12
# com o dos 142 vídeos das minerações de 16/11 a 05/12 (o min.json de 08/12) e com os outros 10.
# Uso: python3 -I comparar_historico.py <pasta com os mNN.json do minerar.py>
import json, re, difflib, sys, pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[3]
H = json.load(open(RAIZ / 'copy-ia/2026-12-08-maioria-corpo-a/analise/min.json'))
H = [v for v in H if v['fonte'] != '16/11-aluno']
def palavras(t):
    t = re.sub(r'arquivo .*?drive \S+', ' ', t)
    return re.findall(r"[a-záéíóúñüãõâêôç']+", t.lower())
for v in H:
    v['w'] = palavras(v['texto'])
N = []
for i in range(1, 12):
    d = json.load(open(pathlib.Path(sys.argv[1]) / f'm{i:02d}.json'))
    N.append(dict(fonte='12/12', vid=f'm{i:02d}', lang=d['lang'], w=palavras(' '.join(s['texto'] for s in d['segs']))))
def r(a, b):
    A, B = a['w'][40:], b['w'][40:]
    if len(A) < 60 or len(B) < 60 or a['lang'] != b['lang']:
        return 0
    return difflib.SequenceMatcher(None, A, B, autojunk=False).ratio()
for n in N:
    sims = sorted(((r(n, h), h) for h in H + [x for x in N if x is not n]), key=lambda x: -x[0])
    fortes = [(s, h) for s, h in sims if s >= 0.80]
    medios = [(s, h) for s, h in sims if 0.60 <= s < 0.80]
    print(f"=== {n['vid']} ({n['lang']}, {len(n['w'])} palavras): {len(fortes)} com 80%+ e {len(medios)} com 60 a 79%")
    for s, h in sims[:6]:
        if s >= 0.45:
            print(f"    {s:.2f} {h['fonte']} {h['vid']} | {' '.join(h['w'][:12])}")
