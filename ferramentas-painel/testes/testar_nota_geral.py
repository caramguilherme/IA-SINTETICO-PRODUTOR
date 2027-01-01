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
print(f'{ok} checagens, todas certas')
