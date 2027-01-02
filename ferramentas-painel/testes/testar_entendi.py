#!/usr/bin/env python3
"""A prova do que eu entendi (entendi.py) e a trava da sessão nova (30/12/2026), nos erros que já aconteceram."""
import json, os, re, subprocess, sys, tempfile
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, A)
import entendi as en, lido_inteiro as L, responde_a as ra
R = []
def ok(n, x, s=''): R.append(bool(x)); print('ok  ' if x else 'FALHA', n, '' if x else str(s)[:300])
F = ['- [chat-geral, 03/12 11h21] > respondendo a: @Beltrano qual vc usa no heygen? / Eu crio com avatar 3 e 6 / Pra alternar qualidade', '- [dm, 20/12] troco só os hooks do video', '- [dm, 21/12] sim']
q = ['e no heygen, vc usa o avatar 3 ou o 4?']; E = 'E: usa o avatar 3 e o 6 | "Eu crio com avatar 3 e 6"\n'
c = lambda t, p=q: en.confere(t, p, F)[0]
ok('O ERRO DO CAIO: "nada dito" do avatar 3, e ele já tinha dito', any('ELA JÁ FALOU DISSO' in x and '03/12 11h21' in x for x in c(E + 'P: vc usa o avatar 3 ou o 4? | nada dito | heygen, avatar, muse')))
ok('a fala dos outros (a citada) não conta como dela', not any('JÁ FALOU' in x for x in en.confere(E + 'P: qual vc usa no beltrano? | nada dito | beltrano, fulano, ciclano', ['qual vc usa no beltrano?'], F)[0]))
ok('a pergunta sem prova trava', c(E)); ok('sem dizer o que entendi, trava', any('o que eu entendi' in x for x in c('P: vc usa o avatar 3 ou o 4? | "Eu crio com avatar 3 e 6" | falta saber qual rende mais')))
ok('fala inventada trava', any('não é dela' in x for x in c('E: usa o 4 | "eu uso o avatar 4 sempre"\n'))); ok('fala curta demais trava', any('curta' in x for x in c('E: x | "avatar"\n', [])))
ok('"nada dito" com 1 palavra só trava', any('3 ou mais palavras' in x for x in c(E + 'P: vc usa o avatar 3 ou o 4? | nada dito | veo')))
ok('"nada dito" com palavras de outro assunto trava', any('3 ou mais palavras' in x for x in c(E + 'P: vc usa o avatar 3 ou o 4? | nada dito | banana, laranja, limao')))
ok('sem dizer o que falta saber, trava', any('ainda não se sabe' in x for x in c(E + 'P: vc usa o avatar 3 ou o 4? | "Eu crio com avatar 3 e 6" | ok')))
ok('tudo provado, passa', not c(E + 'P: de onde vc tira os hooks? | "troco só os hooks" | falta de onde eles vêm', ['e de onde vc tira os hooks?'])); ok('assunto novo de verdade, passa', not c(E + 'P: vc poe legenda? | nada dito | legenda, descrição, caption', ['e vc poe legenda?']))
ok('1ª conversa, sem fala nenhuma, passa', not en.confere('P: vc poe legenda? | nada dito | legenda, descrição, caption', ['vc poe legenda?'], [])[0])
f = {'x': {'nome': 'Caio', 'texto': 'boa irmao, ta indo bem demais', 'partes': [('sim', ['boa irmao, ta indo bem demais'])], 'entendi': ['usa o avatar 3 e o 6']}}; b = '**Responde a:** "sim"\n```\nboa irmao, ta indo bem demais\n```'
ok('a resposta sem o que entendi trava', any('o que eu entendi' in x for x in ra.no_final(b, f))); ok('com o que entendi, passa', not ra.no_final('**O que eu entendi:** usa o avatar 3 e o 6\n\n' + b, f))
d = tempfile.mkdtemp(); t = os.path.join(d, f'teste-{os.getpid()}.jsonl')
def sessao(ini, ler=()):
    with open(t, 'w', encoding='utf-8') as g:
        g.write(json.dumps({'type': 'user', 'timestamp': ini, 'message': {'content': 'oi'}}) + '\n')
        for a in ler: g.write(json.dumps({'timestamp': ini, 'message': {'content': [{'type': 'tool_result', 'content': '\n'.join(l for _, l in L.linhas(a))}]}}) + '\n')
sessao('2027-01-02T10:00:00Z'); ok('sessão nova sem ler nada: trava em todos', len(L.sessao_nova(t)) == len(L.SESSAO)); ok('a conversa de um agente fica fora', not L.sessao_nova(t, '/x/agentes/copy'))
sessao('2027-01-02T10:00:00Z', L.SESSAO[:-1]); ok('faltando 1 documento: trava nele', len(L.sessao_nova(t)) == 1)
m = os.path.join(L.RAIZ, 'ferramentas-painel/fichas/.sessao-lida.json'); antes = open(m).read() if os.path.exists(m) else '[]'
sessao('2027-01-02T10:00:00Z', L.SESSAO); ok('tudo lido: passa', not L.sessao_nova(t)); sessao('2027-01-02T10:00:00Z'); ok('e não pede de novo na mesma sessão', not L.sessao_nova(t)); open(m, 'w').write(antes)
sessao('2026-12-27T10:00:00Z'); ok('a que já estava aberta fica fora', not L.sessao_nova(t)); open(m, 'w').write(antes)
sys.path.insert(0, A); import conferir_volta as cv
if not os.path.exists(os.path.join(A, 'fichas', 'caio1094.md')):   # conta nova: as fichas ficam fora do git (01/01/2027)
    import subprocess; subprocess.run([sys.executable, '-I', os.path.join(A, 'ficha_aluno.py'), 'Caio1094'], capture_output=True)
caio = cv.falas_originais('Caio1094') + cv.discord_da_pessoa(os.path.join(A, 'fichas', 'caio1094.md'))
ok('no arquivo DE VERDADE do Caio, a pergunta do Avatar 3 trava', any('JÁ FALOU DISSO' in x for x in en.confere('P: vc usa o avatar 3 ou o 4? | nada dito | avatar 3, avatar 4, heygen', q, caio)[0]), len(caio))
print(f'{sum(R)} de {len(R)}'); sys.exit(0 if all(R) else 1)
