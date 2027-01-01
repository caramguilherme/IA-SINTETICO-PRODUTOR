#!/usr/bin/env python3
"""O teste da nota de conjunto: python3 -I ferramentas-painel/testes/testar_nota_geral.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'mineracao'))
import nota_geral as N
ok = 0
def t(nome, c):
    global ok
    if not c: sys.exit('FALHOU: ' + nome)
    ok += 1; print('ok', nome)
t('o exemplo do aluno: 400 mil melhor em tudo ganha de 600 mil', N.nota(400e3, 60, 3.5, 3, 8) > N.nota(600e3, 20, 1.5, 2, 5))
t('muita view com pouca reação cai (897 mil, 313x, 0,51% de comentário)', N.nota(897e3, 313, .51, .36, .79) < N.nota(154e3, 39, 3.71, 2.53, 6.24))
t('com a reação igual, mais views ganha', N.nota(600e3, 30, 3, 3, 7) > N.nota(200e3, 30, 3, 3, 7))
t('com o resto igual, mais longe do normal ganha', N.nota(300e3, 90, 3, 3, 7) > N.nota(300e3, 15, 3, 3, 7))
t('os pesos somam 100', sum(N.PESOS.values()) == 100)
t('nunca passa de 100 nem cai de 0', N.nota(9e9, 9e9, 90, 90, 90) == 100 and N.nota(1, .01, 0, 0, 0) == 0)
o = N.das_copies([('a', 'c1', 74, 'a1'), ('b', 'c2', 70, 'b1'), ('b', 'c3', 60, 'b2'), ('c', 'c4', 64, 'c1'), ('c', 'c5', 50, 'c2'), ('c', 'c6', 50, 'c3')])
t('empate até 5 pontos: ganha a de mais contas', [x['copy'] for x in o][:2] == ['b', 'a'])
t('mais de 5 pontos atrás não passa, mesmo em mais contas', o[2]['copy'] == 'c')
t('a mesma copy conta uma vez, pelo melhor vídeo', o[0]['melhor'] == 'b1' and len(o) == 3)
# o caminho inteiro, com uma mineração de mentira: a nota -> a lista para baixar -> a ordem das copies
import json, random, subprocess, tempfile
AQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'mineracao')
py = lambda f, *a: (lambda r: (r.returncode, r.stdout + r.stderr))(subprocess.run([sys.executable, '-I', os.path.join(AQ, f), *a], capture_output=True, text=True))
with tempfile.TemporaryDirectory() as d:
    P = d + '/2027-01-05-mineracao'; os.makedirs(P + '/lotes'); os.makedirs(P + '/transcricoes')
    A = N.R.COD; cod = lambda h: (lambda n: ''.join(A[(n >> (6 * i)) & 63] for i in range(10, -1, -1)))((int((1798000000 - h * 3600) * 1000) - 1314220021721) << 23)
    #        conta, normal, views, curtidas, comentários, compart., horas
    L = [('muita', 30000, 600000, 30000, 9000, 12000, 20), ('melhor', 6000, 400000, 32000, 14000, 12000, 21), ('repete1', 5000, 300000, 24000, 9000, 9000, 22), ('repete2', 9000, 90000, 6000, 2500, 2000, 23),
         ('velho', 1000, 900000, 90000, 40000, 40000, 60), ('normal', 90000, 120000, 9000, 4000, 4000, 20)]
    cab = 'conta;seguidores;normal_12;link;idade;views;curtidas;comentarios;compartilhamentos;salvos;reposts;audio;legenda'
    open(P + '/lotes/a.md', 'w').write('```\n' + cab + '\n' + '\n'.join(f'{c};1000;{n};https://www.instagram.com/reel/{cod(h)}/;{h} h;{v};{cu};{co};{cp};;;;x' for c, n, v, cu, co, cp, h in L) + '\n```\n')
    c, s = py('nota_geral.py', P, '--gravar'); q = [l.split('\t')[1] for l in open(P + '/PARA-BAIXAR.tsv', encoding='utf-8')][1:] if c == 0 else []
    t('a lista sai na ordem da nota, sem o de mais de 48 h e sem o que está no normal da conta: ' + ' '.join(q), q == ['melhor', 'repete1', 'muita', 'repete2'] or q == ['melhor', 'repete1', 'repete2', 'muita'])
    c, s = py('nota_geral.py', P, '--gravar'); t('não escreve por cima da lista já numerada', c == 1 and 'já existe' in s)
    rnd = random.Random(5); W = [x + y + z for x in 'bdfgklmnprst' for y in 'aiou' for z in 'bdgkmnpt']; X = {k: ' '.join(rnd.choice(W) for _ in range(120)) for k in ('muita', 'melhor', 'repete')}
    for i, k in enumerate(q, 1):
        open(f'{P}/transcricoes/m{i:02d}.txt', 'w').write('[en; x] ' + X[k.rstrip('12')])
    c, s = py('mais_repetidas.py', P); j = json.load(open(P + '/MAIS-REPETIDAS.json'))['copias'] if c == 0 else []
    t('no empate, a copy em 2 contas passa a de 1; e a de mais views não é a 1ª', c == 0 and [x['conta'] for x in j][-1] == '@muita' and j[0]['conta'] in ('@repete1', '@melhor'))
    t('de cada copy, copia o de maior nota', next(x for x in j if len(x['contas']) == 2)['conta'] == '@repete1')
    os.rename(P + '/lotes', P + '/x'); c, s = py('mais_repetidas.py', P); t('mineração de 2027 sem os números: para, não volta à ordem antiga', c == 1 and 'SEM A NOTA' in s)
print(f'{ok} checagens, todas certas')
