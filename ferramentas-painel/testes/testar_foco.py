#!/usr/bin/env python3
"""O foco das voltas (31/12/2026, o 2h10): a ordem, a volta fora do foco e a pista do assunto 19.
Uso: python3 -I ferramentas-painel/testes/testar_foco.py"""
import os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); sys.dont_write_bytecode = True; sys.path.insert(0, R)
import ficha_aluno as F
import foco
n_ok = tot = 0


def ok(nome, c):
    global n_ok, tot
    tot += 1; n_ok += bool(c); print(('ok   ' if c else 'ERRO ') + nome)


# as perguntas de verdade das voltas de 30/12: em que ponto do foco cada uma toca
for q, p in (('na tua vc deixa só o tier 1 ou os 2?', 6), ('na tua vc vai deixar só tier 1 ou aberta pra todos?', 6), ('na tua apareceu qual motivo?', 2), ('la aparece o motivo, oq ta escrito na tua?', 2),
             ('aqui é a da meta tb, ja deu restriçao na tua por causa dela?', 2), ('vc faz igual ele ensina, um perfil só de adm e outro pra postar?', 2),
             ('e faz mais 2 com o msm gancho, ainda faz assim?', 3), ('qnd um video estoura, vc posta ele dnv igual ou muda algo?', 3), ('vc espelha ele ou grava outro?', 3),
             ('e vcs, com o avatar 3 ja voltaram a vender bem?', 4), ('qnd vc saiu do avatar 3 pro 4 ou 6, a venda mudou ou foi igual?', 4), ('oq vc escreve no comentario fixado?', 5),
             ('vc vende a cada quantos checkouts?', 1), ('qnd da mt checkout e pouca venda, oq vc muda?', 1), ('qnts cliques vc faz pra sair uma venda?', 1)):
    ok(f'{p}º: {q}', p in foco.no_foco(F.norm(q)))
for q in ('e a nota de 100 na calcinha, vc postou? kkk', 'vc troca take por take ou do video inteiro de uma vez?', 'esse tratamento da imagem no claude, vc usa um prompt pronto?', 'qnts cliques vc ja somou no total?'):
    ok('fora do foco: ' + q, not foco.no_foco(F.norm(q)))
FICHA = ['- ★ NADA AINDA (0) · 18. os países', '- ★ já tocou (2) · 15. a Página', '- ★ NADA AINDA NA DM (0) · 17. a DM', '- ★ NADA AINDA (0) · 9b. o fixado', '- ★ NADA AINDA (0) · 4. dinheiro', '- ★ já tocou (1) · 16. o Avatar 3', '- ★ NADA AINDA (0) · 19. repetir', '- ★ NADA AINDA (0) · 20. as métricas']
ok('o que falta sai na ordem do foco', [p for p, _ in foco.faltando(FICHA)] == [1, 2, 3, 5, 6])
ok('volta só de fora do foco: para', len(foco.fora_do_foco(['vc usa um prompt pronto?'], FICHA)) == 5)
ok('volta com uma do foco: passa', not foco.fora_do_foco(['vc usa um prompt pronto?', 'oq vc escreve no fixado?'], FICHA))
ok('volta sem pergunta: não é daqui (é o fechamento)', not foco.fora_do_foco([], FICHA))
ok('ficha com o foco todo tocado: passa', not foco.fora_do_foco(['vc usa um prompt pronto?'], ['- ★ já tocou (1) · 15. a Página', '- ★ NADA AINDA (0) · 4. dinheiro']))
ok('lê a linha de cima da pergunta', not foco.fora_do_foco(foco.com_a_linha_de_cima(['vc troca em todo video?'], 'boa irmao\ne o texto da tua dm automatica\nvc troca em todo video?'), FICHA))
ok('a linha de cima fora do foco segue parando', len(foco.fora_do_foco(foco.com_a_linha_de_cima(['vc troca em todo video?'], 'boa irmao\ne o gancho visual\nvc troca em todo video?'), FICHA)) == 5)
ja, fal = foco.macetes([F.norm(x) for x in ('oi mano', 'uso o avatar 3 no heygen', 'corto em partes de 30s pra nao repetir o movimento', 'a voz eu pego no elevenlabs')])
ok('macetes: o que ela contou', [x.split(' ')[0] for x in ja] == ['corta', 'a'] and any('voz' in x for x in ja))
ok('macetes: o que falta', len(fal) == 4 and any('prompt' in x for x in fal))
ok('macetes: quem não usa o HeyGen não aparece', foco.macetes(['faço tudo no muse', 'a voz é do flow']) == ([], []))
nums = {n.split('.', 1)[0] for n, _ in F.ASSUNTOS}
ok('todo número do foco existe na ficha e é ★', all(n in nums and (n + '.') in F.PRIORIDADE for n in foco.NUMEROS))
pad = next(p for n, p in F.ASSUNTOS if n.startswith('19.'))
for t in ('Agora se vc espelha, acelera 1,05 e coloca um filtro, já é um vídeo novo', 'repostei o mesmo vídeo a dois dias atrás e deu 13K de visu', 'quando um dá bom, pode fazer várias vezes só trocando a roupa',
          'repito a copy que valida com quantos ganchos der', 'mesmo replicando o q tinha dado certo', 'eu só troquei o ambiente e já viralizou, repeti com o mesmo hook'):
    ok('19 pega: ' + t[:60], re.search(pad, F.norm(t)))
for t in ('deixo a voz salva e ai só espelho', 'o avatar repete o movimento depois de 30s no video', 'espelha a tela do iphone pra ver o video', 'postei 3 videos hoje', 'o video viralizou na india'):
    ok('19 não pega: ' + t[:60], not re.search(pad, F.norm(t)))
pad = next(p for n, p in F.ASSUNTOS if n.startswith('20.'))
for t in ('80 checkouts e 15 vendas', 'No primeiro mês era 1 venda a cada 14 checkout', 'deu checkout mas quando fui ver o publico era 60+', 'fica na média de 10% de conversão, 10 checkouts uma venda', 'um dia ter 40 checkout e 8 vendas e no outro dia 50 e uma venda'):
    ok('20 pega: ' + t[:60], re.search(pad, F.norm(t)))
for t in ('nenhum checkout ainda', 'eu quero mais é o checkout', 'hoje vendi 3', 'mandei o link e ela clicou'):
    ok('20 não pega: ' + t[:60], not re.search(pad, F.norm(t)))
print(f'{n_ok} de {tot}'); sys.exit(n_ok != tot)
