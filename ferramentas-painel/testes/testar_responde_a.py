#!/usr/bin/env python3
"""O teste do "responde a" (24/12/2026, o 2v do CONTATOS), com a volta ao Lucas Dusi. Uso: python3 -I ferramentas-painel/testes/testar_responde_a.py"""
import importlib.util, os, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
s = importlib.util.spec_from_file_location('responde_a', os.path.join(RAIZ, 'ferramentas-painel', 'responde_a.py'))
ra = importlib.util.module_from_spec(s); s.loader.exec_module(ra)
R = []


def ok(n, c):
    R.append(bool(c)); print(('ok   ' if c else 'FALTA ') + n)


FALAS = ['- [x.txt, 24/12/2026 02:03] Já subo vídeo de venda kkk mas é por ansiedade msm', '- [x.txt, 24/12/2026 02:03] Agr criei uma avatar nova',
         '- [x.txt, 23/12/2026 17:39] a parte falada do áudio']
CERTA = '>> Já subo vídeo de venda kkk mas é por ansiedade msm\nkkkk ansiedade que vende ta valendo\n>> Agr criei uma avatar nova\nnessa tua, vc vai começar com qual copy?\nfeliz natal irmao!!'
limpo, partes = ra.separa(CERTA)
ok('tira as marcas do texto que vai na DM', '>>' not in limpo and limpo.count('\n') == 2)
ok('separa em 2 trechos', [len(l) for _, l in partes] == [1, 2])
ok('passa a certa', ra.confere(partes, FALAS) == [])
c = lambda t: ra.confere(ra.separa(t)[1], FALAS)
ok('barra sem nenhuma marca', c('kkkk ansiedade que vende ta valendo'))
ok('barra a marca com fala que a pessoa não disse', c('>> eu subo venda no 3o dia\nkkkk'))
ok('barra a marca sem trecho', c('>> Agr criei uma avatar nova\n>> Já subo vídeo de venda\nkkkk'))
ok('passa a fala cortada com reticências', c('>> Já subo vídeo de venda…\nkkkk') == [])
ok('passa a mensagem nova', c('>> mensagem nova\nfala irmao') == [])
ok('passa o áudio pela hora', c('>> áudio de 17h39\nboa') == [])
ok('barra o áudio com a hora errada', c('>> áudio de 11h02\nboa'))
ok('barra a mensagem nova junto com uma resposta (o 2m12, a volta ao Castanho de 28/12)', c('>> Agr criei uma avatar nova\nboa\n>> mensagem nova\na tua pagina ja caiu?'))
ok('passa o assunto novo no fim da última resposta', c('>> Agr criei uma avatar nova\nboa\na tua pagina ja caiu?') == [])
F = {'h': {'texto': limpo, 'partes': partes}}
BOA = '**Responde a:** "Já subo vídeo de venda kkk mas é por ansiedade msm"\n```\nkkkk ansiedade que vende ta valendo\n```\n**Responde a:** "Agr criei uma avatar nova"\n```\nnessa tua, vc vai começar com qual copy?\nfeliz natal irmao!!\n```'
ok('passa a resposta com cada bloco marcado', ra.no_final(BOA, F) == [])
ok('barra a resposta com tudo num bloco só (o que saiu em 24/12)', ra.no_final('Volta ao **Lucas Dusi**:\n```\n' + limpo + '\n```', F))
ok('barra o bloco sem a marca em cima', ra.no_final(BOA.replace('**Responde a:** "Agr criei uma avatar nova"\n', 'e depois\n'), F))
ok('barra a marca trocada', ra.no_final(BOA.replace('Agr criei uma avatar nova', 'Eu peço só na imagem'), F))
ok('não mexe em bloco que não é DM', ra.no_final('```bash\ngit status --short agora\n```', F) == [])
print(f'{sum(R)} de {len(R)}')
sys.exit(0 if all(R) else 1)
