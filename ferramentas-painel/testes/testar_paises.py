#!/usr/bin/env python3
"""O assunto 18, os países da Página do Face (30/12/2026): a pista pega o que os alunos escreveram e não confunde com o "tier" da comissão."""
import importlib.util, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
s = importlib.util.spec_from_file_location('ficha', os.path.join(R, 'ficha_aluno.py')); F = importlib.util.module_from_spec(s); s.loader.exec_module(F)
pad = next(p for n, p in F.ASSUNTOS if n.startswith('18.'))
SIM = ['Deixei só tier 1', 'deixo com aqueles do tier 1 sabe', 'Eu usava todos do tier 1 e tier 2 que tão no mapa mental', 'vou mudar o meu tbm, deixar so tier 1',
       'aq eu nem boto restrição', 'só botei pra n aparecer filipinas', 'Eu tô testando sempre engajar sem restrição de país', 'e restringir só alguns países ali',
       'é bom mundo todo pra fazer as primeiras vendas', 'Depois fiz o esquema de restrição de pais', 'eu coloquei pra aparecer so naqueles paises do tier']
NAO = ['Viramos referência do nicho de manifestação no mundo todo', 'mas se vc fizesse as 100 vendas para subir para o tier 2, vc mantinha ele', 'no tier 2 recebe 10% de recorrência', 'na casa de meus pais',
       'nunca tinha aberto o discord', 'a DM caiu de novo', 'pode usar qualquer outro pais no proxy']
err = 0
for t in SIM + NAO:
    ok = bool(re.search(pad, F.norm(t))) == (t in SIM); err += not ok
    print('ok  ' if ok else 'ERRO', t)
for c in ('PRIORIDADE com o 18', F.PRIORIDADE.count('18.') == 1),:
    err += not c[1]; print('ok  ' if c[1] else 'ERRO', c[0])
print(f'{len(SIM) + len(NAO) + 1 - err} de {len(SIM) + len(NAO) + 1}'); raise SystemExit(bool(err))
