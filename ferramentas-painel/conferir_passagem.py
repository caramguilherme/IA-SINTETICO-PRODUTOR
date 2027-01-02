#!/usr/bin/env python3
"""Antes de trocar de conta: prova o que da conversa está salvo no projeto (27/12/2026; o aluno: "preciso que tudo va pra outra conta, sem deixar
nada pra tras"). Lê a conversa inteira da sessão e compara, linha a linha (as 4 primeiras palavras), com os .md/.txt/.json/.csv do git:
1. o que o aluno colou (conversas, textos); 2. as respostas prontas que eu sugeri aos alunos; 3. (02/01/2027: 50 delas não eram vistas) as respostas às
pessoas do Face, sem a linha do nome nem a do link. Mostra só o que tem menos de 70% salvo; também lista o que está
sem commit e se a branch, a main e o GitHub estão iguais. Não julga: tela de app, extrato e e-mail não precisam entrar; conversa de aluno, sim.
Não vai para o git: senha, chave, dado pessoal e o que alguém pediu segredo.   Uso: python3 ferramentas-painel/conferir_passagem.py [--desde AAAA-MM-DD ou AAAA-MM-DDTHH:MM, em UTC]"""
import argparse, glob, json, os, re, subprocess, unicodedata
from multiprocessing import Pool
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = 4; N = set()


def w(s): return re.findall(r'[a-z0-9]+', unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode())


def linhas(t):
    o = []
    for l in t.split('\n'):
        if 'http' in l or re.search(r'\[MVM\]|\d\d:\d\d\s*$|Nitro|/root/', l): continue
        l = re.sub(r'^\s*\d+\.\s+', '', l); p = w(l)
        if len(p) >= K: o.append((' '.join(p[:K]), l.strip()))
    return o


def varrer(a):
    fs, alvo = a; g = set()
    for p in fs:
        try: s = w(open(p, encoding='utf-8', errors='ignore').read())
        except OSError: continue
        g |= {q for q in (' '.join(s[i:i + K]) for i in range(len(s) - K + 1)) if q in alvo}
    return g


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--desde', default='2000-01-01'); o = ap.parse_args()
    git = lambda *a: subprocess.run(['git', *a], cwd=R, capture_output=True, text=True).stdout.strip()
    js = max(glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl')), key=os.path.getmtime); vis = set(); U = []; A = []
    for l in open(js, encoding='utf-8', errors='ignore'):
        fila = '"queued_command"' in l   # a mensagem que o aluno manda enquanto eu trabalho (01/01/2027: 15 delas não eram vistas)
        if not fila and ('"role":"user"' not in l[:3000] and '"role":"assistant"' not in l[:3000] or '"tool_result"' in l[:3000]): continue
        try: d = json.loads(l)
        except ValueError: continue
        a = d.get('attachment') or {}
        if a.get('type') == 'queued_command' and a.get('humanTurn'): d['message'] = {'role': 'user', 'content': a.get('prompt')}
        elif fila and 'message' not in d: continue
        ts = d.get('timestamp', '')[:16]
        if d.get('isSidechain') or d.get('isMeta') or d.get('isCompactSummary') or ts < o.desde: continue
        m = d.get('message', {}); c = m.get('content'); t = c if isinstance(c, str) else '\n'.join(x.get('text', '') for x in (c or []) if isinstance(x, dict) and x.get('type') == 'text')
        if not t or t[:200] in vis or 'This session is being continued' in t[:300] or '<system-reminder>' in t[:60] or 'Base directory for this skill' in t[:300]: continue
        vis.add(t[:200]); (U if m.get('role') == 'user' else A).append((ts, t))
    col = [x for x in ((ts, t, linhas(t)) for ts, t in U) if len(x[2]) >= 6]
    sug = [x for x in ((ts, b, linhas(b)) for ts, t in A if 'Responde a' in t for b in re.findall(r'```[a-z]*\n(.*?)```', t, re.S)) if x[2]]
    fc = []; pess = False   # as respostas às pessoas do Face: o bloco que sai depois de uma conversa do Face colada
    for ts, t, q in sorted([(a, b, 'u') for a, b in U] + [(a, b, 'a') for a, b in A], key=lambda x: x[0]):
        if q == 'u': pess = bool(re.search(r'responding to a user comment|Facebook created this chat|respondendo a um coment', t)) or pess and len(t) < 300
        elif pess: fc += [x for x in ((ts, b, [y for y in linhas(b) if not re.search(r'💜$|^Hi |, [A-Z][a-z-]+[ ,.]', y[1])]) for b in re.findall(r'```[a-z]*\n(.*?)```', t, re.S)) if x[2]]
    alvo = {k for x in col + sug + fc for k, _ in x[2]}
    fs = [os.path.join(R, x) for x in git('ls-files', '-z', '*.md', '*.txt', '*.json', '*.csv', '*.tsv').split('\0') if x]; fs = sorted((x for x in fs if os.path.exists(x) and os.path.getsize(x) < 9e6), key=os.path.getsize, reverse=True)
    with Pool(4) as p: G = set().union(*p.map(varrer, [(fs[i::16], alvo) for i in range(16)], chunksize=1))
    for tit, L in (('O QUE O ALUNO COLOU', col), ('AS RESPOSTAS QUE EU SUGERI', sug), ('AS RESPOSTAS ÀS PESSOAS DO FACE', fc)):
        F = [(ts, t, x) for ts, t, x in L if sum(k in G for k, _ in x) / len(x) < .7]; tot = sum(len(x) for *_, x in L); ok = sum(k in G for *_, x in L for k, _ in x)
        print(f'\n== {tit}: {len(L)}; linhas salvas: {ok} de {tot}; com menos de 70% salvo: {len(F)}')
        for ts, t, x in F: print(' ', ts, f'{sum(k in G for k, _ in x)}/{len(x)}', '|', re.sub(r'\s+', ' ', t)[:70], '|| falta:', next(y for k, y in x if k not in G)[:80])
    git('fetch', '-q', 'origin', 'claude/lucid-planck-zz5ob8', 'main'); h = git('rev-parse', 'HEAD'); sem = git('status', '--short')
    print('\n== GIT: branch', 'igual' if git('rev-parse', 'origin/claude/lucid-planck-zz5ob8') == h else 'DIFERENTE', '| main', 'igual' if git('rev-parse', 'origin/main') == h else 'DIFERENTE', '| sem commit:', len(sem.split('\n')) if sem else 0)
