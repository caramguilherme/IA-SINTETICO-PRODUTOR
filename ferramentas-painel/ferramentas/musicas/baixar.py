#!/usr/bin/env python3
"""As músicas do aluno (24/12/2026), do Drive dele para esta pasta. Os arquivos ficam fora do git (são músicas de artistas); a lista é a
musicas.tsv, com o id do Drive e o sha256. Rodar no começo de cada sessão que for editar.
Uso: python3 -I baixar.py          baixa as que faltam e confere cada uma
     python3 -I baixar.py 10       só a de número 10 (a "MUSICA 02")"""
import concurrent.futures as cf, hashlib, os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__))
L = [l.rstrip('\n').split('\t') for l in open(os.path.join(A, 'musicas.tsv'), encoding='utf-8')][1:]


def uma(l):
    n, arq, _, _, ident, sha = l[:6]; p = os.path.join(A, arq); h = lambda: hashlib.sha256(open(p, 'rb').read()).hexdigest()
    if os.path.exists(p) and h() == sha: return f'tem     {n} {arq}'
    subprocess.run(['curl', '-sS', '-L', '--max-time', '80', '-o', p, f'https://drive.usercontent.google.com/download?id={ident}&export=download&confirm=t'])
    if os.path.exists(p) and h() == sha: return f'baixou  {n} {arq}'
    if os.path.exists(p): os.remove(p)
    return f'FALHOU  {n} {arq}: o arquivo saiu do Drive ou mudou; pedir ao aluno'


with cf.ThreadPoolExecutor(5) as ex: R = list(ex.map(uma, [l for l in L if len(sys.argv) < 2 or l[0] in sys.argv[1:]]))
print('\n'.join(R)); sys.exit(any(r.startswith('FALHOU') for r in R))
