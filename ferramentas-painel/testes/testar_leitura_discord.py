#!/usr/bin/env python3
"""A prova da leitura inteira (30/12/2026): cada jeito de pular a leitura tem de travar (o lido_inteiro.py, o Discord da pessoa e a copy nova)."""
import datetime, json, os, subprocess, sys, tempfile
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, A)
import conferir_volta as cv, lido_inteiro as L
R = []
def ok(n, x): R.append(bool(x)); print('ok  ' if x else 'FALHA', n)
d = tempfile.mkdtemp(); f = os.path.join(d, 'fulano.md'); reg = os.path.join(d, 'r.json'); t = os.path.join(d, 't.jsonl'); arq = os.path.join(d, 'discord-fulano.md')
ag = datetime.datetime(2026, 12, 30, 3); utc = datetime.datetime(2026, 12, 30, 6, tzinfo=datetime.timezone.utc)
def ficha(n, tam=1): open(f, 'w', encoding='utf-8').write('## 3. O DISCORD\n' + '\n'.join(f'- 03/12 11h{i:02d} · chat-geral_x.md: fala {i} ' + 'bla ' * tam for i in range(n)) + '\n- 04/12 10h00 · GRUPO DO WHATSAPP, leitura de x: do grupo\n')
def sessao(*ev):
    with open(t, 'w', encoding='utf-8') as g:
        for e in ev:
            g.write(json.dumps({'type': 'system', 'subtype': 'compact_boundary'} if e is None else {'type': 'user', 'timestamp': e[1], 'message': {'content': [{'type': 'tool_result', 'content': e[0]}]}}, separators=(',', ':')) + '\n')
def como_read(a, i=0, j=None):
    ls = open(a, encoding='utf-8').read().split('\n')
    return '\n'.join(f'{n + 1}\t{l}' for n, l in list(enumerate(ls))[i:j])
H = '2026-12-30T05:00:00Z'; le = lambda q=ag: cv.leitura_do_discord('Fulano', f, d, q, reg, lambda a: L.falta(a, t))
sessao(); ficha(12); r = le(); tx = open(arq, encoding='utf-8').read()
ok('sem ler, trava', not r[0]); ok('o arquivo traz as 12 falas', all(f'fala {i} ' in tx for i in range(12))); ok('o grupo fica fora (já está na conversa)', 'do grupo' not in tx)
sessao((como_read(arq, 0, 8), H)); ok('só o começo, trava', not le()[0]); ok('e diz as linhas que faltam', '9 a 14' in le()[1])
sessao((como_read(arq, 0, 8), H), (como_read(arq, 8), H)); ok('lido em 2 partes, passa', le()[0])
sessao((como_read(arq), H), None); ok('compactou depois de ler, trava de novo', not le()[0])
sessao((como_read(arq), H)); le(); ficha(13); ok('mensagem nova da pessoa, trava', not le()[0])
ficha(12, 1500); sessao(); ok('quem escreveu muito, sem ler, trava', not le()[0]); sessao((como_read(arq), H)); le(); sessao(None)
ok('quem escreveu muito, lido ontem, passa', le(ag + datetime.timedelta(days=1))[0]); ok('depois de 7 dias, trava', not le(ag + datetime.timedelta(days=8))[0])
open(f, 'w').write(''); ok('sem nada no Discord, passa', le()[0])
doc = os.path.join(d, 'doc.md'); open(doc, 'w', encoding='utf-8').write('# x\n\n## A\nlinha a\n\n## B\nlinha b\n')
sessao(('linha a\n## A', H), None); ok('na copy, a leitura de hoje vale mesmo com a compactação', not L.falta([doc + '#A'], t, 24, utc))
ok('a de ontem cedo, não', L.falta([doc + '#A'], t, 24, utc + datetime.timedelta(days=1))); ok('a outra seção não foi lida', L.falta([doc + '#B'], t, 24, utc)); ok('sem o registro da sessão, reprova', L.falta([doc], os.path.join(d, 'nada.jsonl')))
ok('os documentos da copy existem todos', all(L.linhas(a) for a in L.da_copy() + L.EDICAO))
raiz = os.path.dirname(A); p = os.path.join(raiz, 'copy-ia', '2026-12-30-teste-da-trava'); os.makedirs(p); x = os.path.join(p, 'TAKES-GS-FOCUS-HUB.txt'); open(x, 'w').write('teste\n')
try:
    sessao(); s = subprocess.run([sys.executable, '-I', os.path.join(A, 'trava_copy_commit.py')], input=json.dumps({'tool_input': {'command': 'git commit -m x'}, 'transcript_path': t}), capture_output=True, text=True)
finally:
    os.remove(x); os.rmdir(p)
ok('copy nova sem a leitura obrigatória: o commit para', s.returncode == 2 and 'LEITURA OBRIGATÓRIA DA COPY: REGRAS-DA-NORA.md' in s.stderr)
print(f'{sum(R)} de {len(R)}'); sys.exit(0 if all(R) else 1)
