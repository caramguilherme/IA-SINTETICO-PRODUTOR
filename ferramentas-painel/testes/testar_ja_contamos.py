#!/usr/bin/env python3
"""O teste da trava do que nós já contamos (27/12/2026, o 2w do CONTATOS), com a novidade que eu sugeri às ~23h45 e o aluno recusou.
Uso: python3 -I ferramentas-painel/testes/testar_ja_contamos.py"""
import importlib.util, os
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def carrega(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(RAIZ, 'ferramentas-painel', n + '.py'))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m


cv, jc = carrega('conferir_volta'), carrega('ja_contamos')
R = []


def ok(n, c):
    R.append(bool(c)); print(('ok   ' if c else 'FALTA ') + n)


MUSE = 'agr quero postar mais, mas o muse só libera 13 takes por semana em cada conta'
HEYGEN = 'to pensando em ir pro avatar 3 do heygen'
rep = lambda nome, l, sug='': jc.repete(l, jc.falas_nossas(nome, cv, sug), cv)
for nome in ('ThaísFrias', 'Baran', 'Chefinho', 'Marcus', 'Ricardo Júnior', 'BH Scale', 'Joana', 'Larissa vilaca', 'Kassio Nunes'):
    ok(f'pega o limite do Muse, já contado: {nome}', rep(nome, MUSE))
for nome in ('Baran', 'Ricardo Júnior', 'Raissa Cedro'):
    ok(f'pega o "pensando no HeyGen", já contado: {nome}', rep(nome, HEYGEN))
ok('pega o "voltei a postar" que o Baran já sabe', rep('Baran', 'fiquei uns 9 dias sem postar e voltei no natal, os 2 videos passaram de 75k no face'))
ok('pega o "copio 100%" que o Marcus já sabe', rep('Marcus', 'aqui to copiando 100% de video viral'))
# 28/12/2026: os 2 testes abaixo usavam a conversa de verdade da ThaísFrias e venceram quando ela seguiu; agora, uma conversa fixa de mentira.
import tempfile
RAIZ_CERTA, tmp = cv.RAIZ, tempfile.mkdtemp()
os.makedirs(os.path.join(tmp, 'MATERIAIS-DMS-COLADAS')); os.makedirs(os.path.join(tmp, 'MATERIAIS-GRUPO-WPP-APPYON'))
open(os.path.join(tmp, 'MATERIAIS-GRUPO-WPP-APPYON', 'QUEM-E-QUEM.md'), 'w').write('| a | b | c |\n')
VOLTA = 'bom saber fulana, vi mt gente com medo disso\nvaleu demais pela dica!!\nnos ganchos mudos que vc faz no flow, vc copia a cena ou inventa a sua?'
open(os.path.join(tmp, 'CONTATOS-ALUNOS.md'), 'w').write('## SUGERIDO (24/12/2026 ~17h00; DM à Fulana Teste (ful), a volta)\n- **Sugerido:**\n```\n' + VOLTA + '\n```\n')
cv.RAIZ = tmp
ok('passa as vendas do fim de semana com quem ainda não sabe', not rep('Fulana Teste', 'deu 8 vendas no fds kkkk'))
ok('a conversa fixa é lida', len(jc.falas_nossas('Fulana Teste', cv)) == 3)
ok('a versão anterior da mesma volta não conta como já dita', not jc.falas_nossas('Fulana Teste', cv, VOLTA))
cv.RAIZ = RAIZ_CERTA
ok('passa a pergunta da foto com o Chefinho', not rep('Chefinho', 'a foto base do avatar vc faz com a boca fechada?'))
ok('não mistura pessoas: quem não tem conversa não tem fala nossa', not jc.falas_nossas('Fulano Que Nao Existe', cv))
velha = [l for _, l in jc.falas_nossas('ThaísFrias', cv)]
ok('as falas da pessoa não entram como nossas', not any('Nunca tomei não' in f for f in velha))
# 28/12/2026, o 2z: o que o aluno contou no grupo do WhatsApp (o erro da volta ao BH Scale, ao Vitor Kretzer e ao Felps às ~02h54)
VENDAS = 'sairam 8 vendas no fim de semana, 7 no sabado e 1 no domingo'
VIDEOS = 'voltei a postar e 2 videos deram 80k cada no face'
IPHONE = 'fiz a imagem com cara de foto de iphone, igual vc me falou, e 2 videos deram 80k cada no face'
do_grupo = lambda nome, l: any(d.endswith('no grupo') for _, d, _ in rep(nome, l))
for nome in ('BH Scale', 'Vitor Kretzer', 'Felps', 'Vinicius B', 'Baran'):
    ok(f'pega as vendas já contadas no grupo: {nome}', do_grupo(nome, VENDAS))
    ok(f'pega os 2 vídeos já contados no grupo: {nome}', do_grupo(nome, VIDEOS) and do_grupo(nome, IPHONE))
for nome in ('Mary', 'Adão Gomes', 'Davi Lopes', 'Raissa Cedro', 'gustavintrem', 'Thiago'):
    ok(f'quem não está no grupo não recebe fala do grupo: {nome}', not jc.no_grupo(nome, cv) and not do_grupo(nome, VENDAS))
ok('quem entrou depois só tem o que veio depois (o Vinicius B, 24/12)', jc.no_grupo('Vinicius B', cv) and min(d[3:5] + d[:2] for d, _, _ in jc.no_grupo('Vinicius B', cv)) >= '1224')
ok('a pergunta nova ao BH Scale não conta como já contada no grupo', not do_grupo('BH Scale', 'vi gente quebrando a fala em partes de uns 30s, pra ele nao repetir o movimento'))
print(f'\n{sum(R)} de {len(R)}')
raise SystemExit(0 if all(R) else 1)
