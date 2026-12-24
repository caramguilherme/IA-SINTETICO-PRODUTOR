#!/usr/bin/env python3
"""Divide a copy em takes de 10 s do Muse gastando o menos possível, sem faltar nem sobrar palavra (24/12/2026; o aluno: "quantas palavras a
gente vai usar por take… pra tentar economizar takes, mas tb que nao coma palavras e nao tenha erros").
Uso: python3 -I dividir_takes.py <copy.txt> [--max 25] [--saida TAKES-GS-FOCUS-HUB.txt]      (a copy inteira ou já em linhas: junta e divide de novo)
O que manda não é só a contagem: é o tempo. O ritmo foi medido no nora100, o 1º vídeo do app (30 takes, 468 palavras):
- 4,7 sílabas por segundo, e ~0,45 s de respiro entre 2 frases; data e número contam pelo que se fala ("17th" = se-ven-teenth);
- o take cabe até TETO segundos (dos 10 do clipe; o resto é margem para o take lento, que fala até 30% mais devagar);
- abaixo de PISO segundos sobra tempo parado, e é aí que o Muse repete ou inventa palavra (o nora99: 3 repetições em 35 takes curtos).
A divisão: no menor número de takes, cortando no fim de frase; corta no meio (vírgula, and, because, so, but) só se a frase não couber ou se isso
economizar take; foge de deixar a mesma palavra de conteúdo em 2 frases do mesmo take (o Muse troca uma pela outra, a 10.13a) e de take curto.
No fim, confere que nenhuma palavra saiu, entrou ou mudou de lugar."""
import re, sys
RITMO, RESPIRO, TETO, PISO, MEIO = 4.7, 0.45, 8.5, 4.0, 0.4
COMUM = set("the a an and or but so to of in on at for from with this that it its it's is are was were be been you your you're you'll you've yours i me my i'm i've i'll he she they them we our not no don't doesn't didn't won't can can't will what when where who how there here if as by up out now just all every going get have has had do does did one more very really right then than into over after before about because".split())
NUM = {'2': 1, '3': 1, '5': 1, '7': 2, '10': 1, '11': 3, '12': 1, '15': 2, '16': 2, '17': 3, '20': 2, '21': 3, '22': 3, '23': 3, '24': 3, '25': 3, '26': 3, '27': 4, '28': 3, '29': 3, '30': 2, '31': 3, '2026': 6, '2027': 7, '222': 3, '444': 3, '777': 6, '333': 3, '1111': 6}


def silabas(p):
    d = re.sub(r'\D', '', p)
    if d: return NUM.get(d, 2 * len(d)) + ('st' in p or 'th' in p) * (d in ('20', '30'))
    s = re.sub(r"[^a-z]", '', p.lower()); s = re.sub(r'(?<=[^aeiouy])e$|(?<=[^aeioudt])ed$|(?<=[^aeiouscxz])es$', '', s)
    return max(1, len(re.findall(r'[aeiouy]+', s)))


def segundos(t):
    w = [re.sub(r"[^a-z0-9']", '', x.lower()) for x in t.split()]; devagar = sum(1 for i, x in enumerate(w) if x and x in w[max(0, i - 1):i] + w[i + 1:i + 2])  # "2 2 2" (medido no nora100: 4,8 s para 12 palavras): o repetido sai pausado
    return (sum(map(silabas, t.split())) + 2 * devagar) / RITMO + RESPIRO * (len(re.findall(r'[.?!](?=\s)', t)))


def conteudo(f): return {w for w in re.findall(r"[a-z0-9']+", f.lower()) if len(w) > 3 and w not in COMUM}


def pedacos(txt, mx):
    """Os pedaços e o preço de cortar depois de cada um: 0 = fim de frase; MEIO = vírgula ou antes de and/because/so/but; o dobro = onde a frase
    já vinha quebrada em linha, ou no meio dela, se não couber de outro jeito."""
    linhas = [l.split() for l in txt.splitlines() if l.strip()]; W = [w for l in linhas for w in l]; quebra, i = set(), 0
    for l in linhas: i += len(l); quebra.add(i)
    fim = [k for k in range(1, len(W) + 1) if re.search(r'[.?!…]["”\']?$', W[k - 1]) or k == len(W)]; r = []; ini = 0
    for f in fim:
        c = {k: MEIO for k in range(ini + 5, f - 4) if W[k - 1].endswith(',') and not re.search(r'\d', W[k - 1]) or W[k].lower() in ('and', 'because', 'so', 'but', 'or') and not re.search(r'\d', W[k + 1])}
        for k in quebra:
            if ini + 4 < k < f - 4: c[k] = min(c.get(k, 9), 2 * MEIO)
        L = [ini] + sorted(c) + [f]
        for x, y in zip(L, L[1:]):
            q = W[x:y]
            if len(q) > mx or segundos(' '.join(q)) > TETO: m = x + len(q) // 2; r += [(' '.join(W[x:m]), 2 * MEIO), (' '.join(W[m:y]), c.get(y, 0))]
            else: r.append((' '.join(q), c.get(y, 0)))
        ini = f
    return r


def dividir(txt, mx):
    P = pedacos(txt, mx); n = len(P); M = [(0, 0, [])] + [None] * n
    for i in range(1, n + 1):
        for j in range(max(0, i - 30), i):
            if M[j] is None: continue
            t = ' '.join(p for p, _ in P[j:i]); s = segundos(t)
            if i - j > 1 and (len(t.split()) > mx or s > TETO): continue
            f = [conteudo(x) for x in re.split(r'(?<=[.?!…])\s+', t)]; rep = sum(len(f[a] & f[b]) for a in range(len(f)) for b in range(a))
            c = M[j][0] + 1 + P[i - 1][1] + .25 * min(rep, 2) + (max(0, PISO - s) ** 2) * .1; d = M[j][1] + (s - 6.8) ** 2
            if M[i] is None or (round(c, 3), d) < (round(M[i][0], 3), M[i][1]): M[i] = (c, d, M[j][2] + [t])
    return M[n][2]


def main():
    a = sys.argv[1:]; mx = int(a[a.index('--max') + 1]) if '--max' in a else 25; txt = open(a[0], encoding='utf-8').read(); T = dividir(txt, mx)
    assert ' '.join(T).split() == txt.split(), 'a divisão mexeu na copy'
    for n, t in enumerate(T, 1):
        s = segundos(t); f = re.split(r'(?<=[.?!…])\s+', t); rep = {w for i in range(len(f)) for j in range(i) for w in conteudo(f[i]) & conteudo(f[j])}
        print(f'{n:02d}  {len(t.split()):2d} pal  {s:4.1f} s{"  LONGO" if len(t.split()) > mx or s > TETO else "  curto" if s < PISO else ""}{"  repete: " + ", ".join(sorted(rep)) if rep else ""}  | {t}')
    print(f'\n{len(T)} takes (até {mx} palavras e {TETO} s), {len(txt.split())} palavras, ~{sum(map(segundos, T)):.0f} s de fala; nenhuma palavra a mais nem a menos')
    if '--saida' in a: open(a[a.index('--saida') + 1], 'w', encoding='utf-8').write('\n'.join(T) + '\n')


if __name__ == '__main__': main()
