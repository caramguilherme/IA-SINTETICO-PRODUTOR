#!/usr/bin/env python3
"""Quem já falou de um assunto nas conversas salvas (17/12/2026; o aluno, depois de eu deixar o Adão, o gustavintrem e a
Ane & Clécia fora da lista de quem usa o HeyGen: "Você não lembrou? Não passou na sua trava, na sua régua?").

Uso:  python3 -I ferramentas-painel/quem_falou.py "<termo>" ["<outro termo>" ...]
Varre cada conversa do CONTATOS-ALUNOS.md (cada seção "## …") e as linhas do FATOS-DO-ALUNO.md, e lista, por pessoa,
as linhas que citam o termo (sem acento e sem maiúsculas). Rodar sempre que o aluno pedir "quem usa / quem falou de X",
antes de responder, e não deixar ninguém de fora por critério meu: quem decide para quem mandar é o aluno.
"""
import os
import re
import sys
import unicodedata
from collections import OrderedDict

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def pessoa(cab):
    m = re.search(r';\s*(?:DM d[oa]s?\s+)?([^;(,]+?)\s*(?:\[MVM\]|\(|,|;|$)', cab[3:])
    return m.group(1).strip() if m else cab[3:60]


def main():
    termos = [norm(t) for t in sys.argv[1:]]
    if not termos:
        sys.exit(__doc__)
    achou = OrderedDict()
    txt = open(os.path.join(RAIZ, 'CONTATOS-ALUNOS.md'), encoding='utf-8').read()
    for parte in re.split(r'(?m)^(?=## )', txt):
        cab = parte.split('\n', 1)[0]
        if not cab.startswith('## '):
            continue
        for l in parte.split('\n')[1:]:
            if any(t in norm(l) for t in termos):
                achou.setdefault(pessoa(cab), []).append(l.strip()[:200])
    for l in open(os.path.join(RAIZ, 'FATOS-DO-ALUNO.md'), encoding='utf-8'):
        if any(t in norm(l) for t in termos):
            m = re.match(r'- \*\*([^(*:]+)', l)
            achou.setdefault('FATOS: ' + (m.group(1).strip() if m else '?'), []).append(l.strip()[:200])
    for p, ls in achou.items():
        print(f'\n== {p} ({len(ls)})')
        for l in list(dict.fromkeys(ls))[:4]:
            print('   ·', l)
    print(f'\n{len(achou)} pessoas/linhas com {sys.argv[1:]}')


if __name__ == '__main__':
    main()
