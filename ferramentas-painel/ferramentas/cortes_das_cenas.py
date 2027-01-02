#!/usr/bin/env python3
"""Acha onde cada cena começa no vídeo do app (02/01/2027; antes era à mão). Transcreve (AssemblyAI), casa a fala com os takes NA ORDEM DO APP e prende
cada virada na troca de imagem mais perto. Uso: python3 cortes_das_cenas.py <app.mp4> <ORDEM-NO-APP.txt ou TAKES-GS-FOCUS-HUB.txt> <pasta de saída>
Grava palavras.json e cortes.txt (os segundos, separados por vírgula: é o que o ordenar_cenas.py e o voz_unica.py pedem) e diz a fala que saiu diferente.
Cena com "SEM TROCA DE IMAGEM" perto da virada: olhar à mão."""
import difflib, json, os, re, subprocess, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import qa_video as Q


def main(v, takes, pasta):
    os.makedirs(pasta, exist_ok=True); L = [l.strip() for l in open(takes, encoding='utf-8') if l.strip() and not l.startswith('#')]; J = os.path.join(pasta, 'palavras.json')
    troca = subprocess.Popen(['ffmpeg', '-nostdin', '-i', v, '-an', '-vf', "scale=180:-2,select='gt(scene,0.05)',showinfo", '-f', 'null', '-'], stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    if os.path.exists(J): W = json.load(open(J))
    else:
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vn', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy(); W = Q.transcrever(x); json.dump(W, open(J, 'w'))
    T = [float(t) for t in re.findall(r'pts_time:([0-9.]+)', troca.communicate()[1])]
    A = [(p, i) for i, l in enumerate(L) for p in Q.norm(l)]; B = [(p, k) for k, w in enumerate(W) for p in Q.norm(w[0])]
    de = {}
    for a, b, n in difflib.SequenceMatcher(None, [p for p, _ in A], [p for p, _ in B], autojunk=False).get_matching_blocks():
        for k in range(n): de.setdefault(A[a + k][1], []).append(B[b + k][1])
    C = []
    for i in range(1, len(L)):
        if i not in de or i - 1 not in de: sys.exit(f'PAROU: a fala da linha {i + 1} ({L[i][:50]}…) não foi achada no vídeo: cena faltando ou fora da ordem dada')
        fim, ini = W[max(de[i - 1])][2], W[min(de[i])][1]
        if ini < fim: sys.exit(f'PAROU: a linha {i + 1} aparece antes do fim da {i} ({ini:.2f} < {fim:.2f}): a ordem dada não é a do vídeo')
        P = [t for t in T if fim - .35 <= t <= ini + .25]; c = min(P, key=lambda t: abs(t - (fim + ini) / 2)) if P else (fim + ini) / 2; C.append(round(c, 3)); print(f'linha {i + 1:2}: {c:7.2f} s (a fala: {fim:.2f} a {ini:.2f})' + ('' if P else '  SEM TROCA DE IMAGEM: olhar'))
    open(os.path.join(pasta, 'cortes.txt'), 'w').write(','.join(map(str, C))); ruim, olhar = Q.falas(L, W); print(len(L), 'cenas,', len(C), 'cortes'); print('FALA DIFERENTE:', *(ruim or ['nada']), sep='\n  '); print('olhar:', *(olhar or ['nada']), sep='\n  ')


if __name__ == '__main__': main(*sys.argv[1:4]) if len(sys.argv) == 4 else sys.exit(__doc__)
