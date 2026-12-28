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
ok('passa as vendas do fim de semana com a ThaísFrias', not rep('ThaísFrias', 'deu 8 vendas no fds kkkk'))
ok('passa a pergunta da foto com o Chefinho', not rep('Chefinho', 'a foto base do avatar vc faz com a boca fechada?'))
ok('não mistura pessoas: quem não tem conversa não tem fala nossa', not jc.falas_nossas('Fulano Que Nao Existe', cv))
velha = [l for _, l in jc.falas_nossas('ThaísFrias', cv)]
ok('a versão anterior da mesma volta não conta como já dita',
   not any('ganchos mudos que vc faz no flow' in f for _, f in jc.falas_nossas('ThaísFrias', cv, 'bom saber thais, vi mt gente com medo de falar de dinheiro no face\n'
       'valeu demais pela dica!!\noutra duvida kkk\nnos ganchos mudos que vc faz no flow, vc copia a cena de video viral ou inventa a sua?')))
ok('as falas da pessoa não entram como nossas', not any('Nunca tomei não' in f for f in velha))
print(f'\n{sum(R)} de {len(R)}')
raise SystemExit(0 if all(R) else 1)
