#!/usr/bin/env python3
"""O assunto 9 (a legenda do post) e o 9b (o texto do fixado) na ficha, desde 25/12/2026. Roda numa cópia, sem mexer nas fichas.
Uso: python3 -I ferramentas-painel/testes/testar_legenda.py"""
import os, re, shutil, subprocess, sys, tempfile
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
T = tempfile.mkdtemp()
try:
    C = os.path.join(T, 'r'); os.makedirs(os.path.join(C, 'ferramentas-painel'))
    for f in os.listdir(R):
        if f.endswith('.md'):
            shutil.copy(os.path.join(R, f), C)
    shutil.copytree(os.path.join(R, 'HISTORICO-DISCORD'), os.path.join(C, 'HISTORICO-DISCORD'), ignore=shutil.ignore_patterns('imagens'))
    for f in os.listdir(os.path.join(R, 'ferramentas-painel')):
        if f.endswith('.py'):
            shutil.copy(os.path.join(R, 'ferramentas-painel', f), os.path.join(C, 'ferramentas-painel'))
    for f in os.listdir(R):
        if f == 'MATERIAIS-GRUPO-WPP-APPYON':
            shutil.copytree(os.path.join(R, f), os.path.join(C, f), ignore=shutil.ignore_patterns('midia', '*.png', '*.jpg', '*.ogg'))
    # (nome, @, a legenda já dita?, o fixado já dito?)
    CASOS = [('Isadora Tolentino', 'asingular', 1, 1), ('Lívia', 'lm180423', 1, 0), ('Diego Lima', 'diegolima_53120', 1, 1),
             ('Marcus', 'chin4503', 0, 1), ('marcos costa', 'marcoscosta0814', 1, 0), ('Vinicius B', 'douthzs', 0, 0),
             ('Felps', 'felps', 0, 0), ('joao (Sargento)', 'joao00527', 0, 0), ('Thiago', 'thiagomachado7196', 0, 0),
             ('ThaísFrias', 'thaisfrias0861', 0, 0), ('Lucas Dusi', 'lucasdusi', 0, 1), ('Ane & Clécia', '1993_ane', 1, 0)]
    ruim = 0
    for nome, arroba, q9, q9b in CASOS:
        r = subprocess.run([sys.executable, '-I', os.path.join(C, 'ferramentas-painel', 'ficha_aluno.py'), nome, arroba], capture_output=True, text=True)
        P = os.path.join(C, 'ferramentas-painel', 'fichas')
        fs = sorted((os.path.join(P, f) for f in os.listdir(P) if f.endswith('.md')), key=os.path.getmtime) if os.path.isdir(P) else []
        s = open(fs[-1], encoding='utf-8').read() if fs else r.stdout + r.stderr
        def le(n):
            m = re.search(r'^- (★ )?(já tocou|NADA AINDA(?: NA DM)?) \(\d+\) · ' + re.escape(n) + r'\. .*$', s, re.M)
            return (bool(m and m.group(1)), 1 if m and m.group(2) == 'já tocou' else 0) if m else (False, None)
        a, b = le('9'), le('9b'); ok = a == (True, q9) and b == (True, q9b); ruim += not ok
        print('ok  ' if ok else 'ERRO', nome, a, b, '' if ok else f'esperado {q9} {q9b}')
    print('TODOS CERTOS' if not ruim else f'{ruim} ERRADO(S)'); sys.exit(1 if ruim else 0)
finally:
    shutil.rmtree(T, ignore_errors=True)
