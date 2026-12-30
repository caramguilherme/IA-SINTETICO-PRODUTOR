#!/usr/bin/env python3
"""A trava da queda da conta do aluno (quedas.py, 30/12/2026), nas frases que já saíram erradas e nas que não podem travar."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import quedas as q
R = []
def ok(n, x): R.append(bool(x)); print('ok  ' if x else 'FALHA', n)
for l in ('a minha parou de cair dps daquele domingo, e ja deu 17 vendas nela',   # o erro da ThaísFrias
          '3 meses é brabo, a minha nao caiu mais dps de domingo',                  # o erro do Thiago
          'mas liguei a dm automatica, e a pagina caiu 3 dias seguidos (sexta, sabado e domingo)',
          'fora ela, caiu meu face e insta pessoal, mas voltou tudo dps de pedir analise',
          'a minha caiu de novo ontem, mas voltou'):
    ok('trava: ' + l[:60], q.da_queda_dele(l))
for l in ('com ela ligada nas tuas 4, alguma ja caiu?', 'tua pagina ja caiu alguma vez?', 'e vc ja caiu alguma vez por causa dela?',
          'vou pegar qnd cair a comissao', 'as vendas de sabado vao cair so quinta ne?', 'na tua pagina vc deixa só o tier 1 ou os 2?',
          '>> caiu ja sim, vai cair de novo provavelmente man', 'ja deu 17 vendas aqui'):
    ok('passa: ' + l[:60], not q.da_queda_dele(l))
ok('a lista do FATOS existe e tem 29/12', '29/12/2026' in q.datas())
ok('a última da lista é a mais nova, também na virada do ano', q.datas('**As quedas da Página (x):** 29/12/2026, 02/01/2027 e 13/12/2026. | 05/05/2027')[-1] == '02/01/2027')
for t in ('sem a linha', '**As quedas da Página (x):** nenhuma data'):
    try: q.datas(t); ok('sem a lista, para: ' + t, False)
    except SystemExit: ok('sem a lista, para: ' + t, True)
print(f'{sum(R)} de {len(R)}'); sys.exit(0 if all(R) else 1)
