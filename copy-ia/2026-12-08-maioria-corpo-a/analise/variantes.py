# Para cada frase do medoide do corpo A, lista as formas que aparecem nos outros vídeos do corpo A (inglês), com a contagem.
import json, re, difflib, collections, sys
import pathlib as _pl; AQUI = str(_pl.Path(__file__).resolve().parent) + '/'   # o min.json fica nesta pasta
V = json.load(open(AQUI + 'min.json'))
exec(open(AQUI + 'beats.py').read().split('docs = {}')[0].split("V = json.load")[0])
A_IDS = [('17/11-claire','v1'),('17/11-claire','v2'),('17/11-claire','v6'),('17/11-claire','v4'),('17/11-claire','v5'),
         ('23/11','m05'),('23/11','m09'),('23/11','m11'),('23/11','m13'),('23/11','m15'),('23/11','m16'),('23/11','m21'),
         ('23/11','m22'),('23/11','m23'),('23/11','m31'),('23/11','m47'),('23/11','m03'),('23/11','m04'),('23/11','m60'),('23/11','m10'),
         ('26/11','m01'),('26/11','m07'),('26/11','m08'),('26/11','m10'),('26/11','m03'),
         ('29/11','m02'),('29/11','m10'),('29/11','m11'),('29/11','m15'),('29/11','m13'),('05/12','m17')]
def frases(t):
    t = re.sub(r'\n\s*\d+\.\d+-\s*\d+\.\d+\s+', ' ', '\n'+t)
    t = re.sub(r'[`*_]', ' ', t)
    fs = re.split(r'(?<=[.!?])\s+', re.sub(r'\s+', ' ', t))
    return [f.strip() for f in fs if len(f.split()) >= 2]
def norm(f):
    return re.findall(r"[a-z0-9']+", f.lower())
docs = {(v['fonte'], v['vid']): frases(v['texto']) for v in V if (v['fonte'], v['vid']) in A_IDS}
med_id = ('23/11', 'm09')
med = docs[med_id]
print('MEDOIDE', med_id, len(docs), 'vídeos')
for f in med:
    nf = norm(f)
    c = collections.Counter()
    for k in docs:
        if k == med_id: continue
        r, s = max(((difflib.SequenceMatcher(None, nf, norm(g)).ratio(), g) for g in docs[k]), default=(0, ''))
        if r >= 0.55:
            c[' '.join(norm(s))] += 1
    print('\n###', f)
    for s, n in c.most_common(6):
        print(f'   {n:2d} | {s}')
