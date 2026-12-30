#!/usr/bin/env python3
"""A trava do Discord lido inteiro (30/12/2026): sem o código, trava; com um pedaço, trava; inteiro, passa e vale 7 dias; mensagem nova, trava de novo."""
import datetime, importlib.util, os, re, sys, tempfile
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, A)
s = importlib.util.spec_from_file_location('conferir_volta', os.path.join(A, 'conferir_volta.py')); cv = importlib.util.module_from_spec(s); s.loader.exec_module(cv)
R = []
def ok(n, x): R.append(bool(x)); print('ok  ' if x else 'FALHA', n)
d = tempfile.mkdtemp(); f = os.path.join(d, 'fulano.md'); reg = os.path.join(d, 'r.json'); ag = datetime.datetime(2026, 12, 30, 3)
def ficha(n): open(f, 'w', encoding='utf-8').write('## 3. O DISCORD\n' + '\n'.join(f'- 03/12 11h{i:02d} · chat-geral_x.md: > respondendo a: @Beltrano {"bla " * 90}/ fala {i}' for i in range(n)) + '\n- 04/12 10h00 · GRUPO DO WHATSAPP, leitura de x: do grupo\n')
le = lambda c='', q=ag: cv.leitura_do_discord('Fulano', f, d, c, q, reg)
ficha(12); r = le(); tx = open(os.path.join(d, 'discord-fulano.md'), encoding='utf-8').read(); p = re.findall(r'parte \d de 3: (\w{3})\]', tx)
ok('sem o código, trava', not r[0]); ok('o arquivo traz as 12 falas', all(f'fala {i}' in tx for i in range(12))); ok('o grupo fica fora (já está na conversa)', 'do grupo' not in tx)
ok('o código vem em 3 partes espalhadas', len(p) == 3 and tx.index(p[0]) < tx.index(p[1]) < tx.index(p[2])); ok('só um pedaço, trava', not le(p[0] + p[1])[0])
ok('inteiro, passa', le(''.join(p))[0]); ok('no dia seguinte, não pede de novo', le('', ag + datetime.timedelta(days=1))[0]); ok('depois de 7 dias, pede', not le('', ag + datetime.timedelta(days=8))[0])
ficha(13); ok('mensagem nova dela, pede de novo', not le('', ag + datetime.timedelta(days=1))[0]); open(f, 'w').write(''); ok('sem nada no Discord, passa', le()[0])
print(f'{sum(R)} de {len(R)}'); sys.exit(0 if all(R) else 1)
