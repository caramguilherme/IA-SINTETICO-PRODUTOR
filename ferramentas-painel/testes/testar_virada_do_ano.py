"""A virada do ano (30/12/2026): as contas com "dd/mm" sem o ano. Uso: python3 -I ferramentas-painel/testes/testar_virada_do_ano.py"""
import datetime, os, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [P, os.path.join(P, 'mineracao')]
import conferir_copy as CC, conferir_fatos as CF, ficha_aluno as F, ler_perfil_nora as LP
ok = tot = 0


def confere(nome, deu, certo):
    global ok, tot
    tot += 1; ok += deu == certo
    if deu != certo: print('ERRO', nome, '| deu', deu, '| certo', certo)


J, D = datetime.date(2027, 1, 2), datetime.date(2026, 12, 30)
confere('a ficha em janeiro: 02/01 vem depois de 30/12', sorted(['02/01', '30/12', '09/10'], key=lambda d: F.com_ano(d[3:], d[:2], J)), ['09/10', '30/12', '02/01'])
confere('a ficha em dezembro: nada muda', sorted(['30/12', '05/11', '09/10'], key=lambda d: F.com_ano(d[3:], d[:2], D)), ['09/10', '05/11', '30/12'])
confere('a ficha: o dia de hoje é deste ano', F.com_ano('01', '02', J), (2027, 1, 2))


cls = next(c for c in vars(CF).values() if isinstance(c, type) and hasattr(c, 'filtra')); pl = cls.__new__(cls)
pl.linhas = [{'id': 'a-fb', 'postado': '27/12 18h30'}, {'id': 'b-fb', 'postado': '29/12 21h06'}, {'id': 'c-fb', 'postado': '02/01 13h'}, {'id': 'd-fb', 'postado': '10/11 9h'}]
f = lambda a, b: [r['id'] for r in pl.filtra('fb', a, b, set(), [])]
confere('a faixa que atravessa o ano (28/12..03/01)', f((28, 12), (3, 1)), ['b-fb', 'c-fb'])
confere('a faixa dentro do ano (01/11..28/12)', f((1, 11), (28, 12)), ['a-fb', 'd-fb'])
confere('a data da fala no post de 31/12: "January 1st" é de 2027', CC.ano_de(1, datetime.date(2026, 12, 31)), 2027)
confere('a data da fala no post de 02/01: "December 31st" é de 2026', CC.ano_de(12, datetime.date(2027, 1, 2)), 2026)
BR = LP.BR
confere('o perfil do Insta lido em janeiro: 29/12 é de 2026', LP.com_ano(12, 29, 21, 6, datetime.datetime(2027, 1, 2, 12, tzinfo=BR)).year, 2026)
confere('o perfil do Insta lido em janeiro: 01/01 é de 2027', LP.com_ano(1, 1, 13, 0, datetime.datetime(2027, 1, 2, 12, tzinfo=BR)).year, 2027)
print(f'{ok} de {tot}'); sys.exit(ok != tot)
