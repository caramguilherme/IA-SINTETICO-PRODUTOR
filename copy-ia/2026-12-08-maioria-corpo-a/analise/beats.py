# Para cada frase do medoide do corpo A (17/11 v2 da claire), em quantos vídeos do corpo A (inglês) há uma frase parecida (>= 0.6).
import json, re, difflib
import pathlib as _pl; AQUI = str(_pl.Path(__file__).resolve().parent) + '/'   # o min.json fica nesta pasta
V = json.load(open(AQUI + 'min.json'))
A_IDS = [('17/11-claire','v1'),('17/11-claire','v2'),('17/11-claire','v6'),('17/11-claire','v4'),('17/11-claire','v5'),
         ('23/11','m05'),('23/11','m09'),('23/11','m11'),('23/11','m13'),('23/11','m15'),('23/11','m16'),('23/11','m21'),
         ('23/11','m22'),('23/11','m23'),('23/11','m31'),('23/11','m47'),('23/11','m03'),('23/11','m04'),('23/11','m60'),('23/11','m10'),
         ('26/11','m01'),('26/11','m07'),('26/11','m08'),('26/11','m10'),('26/11','m03'),
         ('29/11','m02'),('29/11','m10'),('29/11','m11'),('29/11','m15'),('29/11','m13'),('05/12','m17')]
def frases(t):
    t = re.sub(r'arquivo:.*?\)', ' ', t, flags=re.I)
    t = re.sub(r'\b\d+(\.\d+)?\s', ' ', t)
    t = re.sub(r'[`*_]', ' ', t)
    fs = re.split(r'(?<=[.!?])\s+', re.sub(r'\s+', ' ', t))
    return [f.strip() for f in fs if len(f.split()) >= 3]
def norm(f):
    return re.findall(r"[a-z']+", f.lower())
docs = {}
for v in V:
    if (v['fonte'], v['vid']) in A_IDS:
        docs[(v['fonte'], v['vid'])] = frases(v['texto'])
med = docs[('17/11-claire', 'v2')]
outros = [k for k in docs if k != ('17/11-claire', 'v2')]
print('vídeos do corpo A em inglês:', len(docs))
for f in med:
    nf = norm(f)
    hits, melhor = 0, []
    for k in outros:
        r, s = max(((difflib.SequenceMatcher(None, nf, norm(g)).ratio(), g) for g in docs[k]), default=(0, ''))
        if r >= 0.6:
            hits += 1
        melhor.append((round(r, 2), k, s))
    print(f'{hits:2d}/{len(outros)} | {f}')
