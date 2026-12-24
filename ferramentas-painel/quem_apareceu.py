#!/usr/bin/env python3
"""Quem apareceu na leitura do Discord e já conversa com o aluno (24/12/2026; o aluno aprovou a troca da ordem "com as 3
proteções": antes, a ordem mandava ler o CONTATOS-ALUNOS.md inteiro a cada leitura, e ele não cabe).

Uso, com todos os .md da leitura já em HISTORICO-DISCORD/:
  python3 -I ferramentas-painel/quem_apareceu.py HISTORICO-DISCORD/*_23-12_00h47_a_17h19.md [--saida PASTA]
  python3 -I ferramentas-painel/quem_apareceu.py --lido <código>      (depois de ler o apareceram.md inteiro com o Read)

O que sai no apareceram.md:
  1. as regras das conversas (o começo do CONTATOS, inteiro) e as retomadas do PENDENCIAS-DO-ALUNO.md;
  2. cada pessoa que escreveu e já tem conversa salva: o que ela disse nesta leitura, de quem é a vez, a última fala dela e a
     última volta nossa. Quem for receber uma resposta ainda passa pela ficha_aluno.py inteira e pelo buscar_assunto.py;
  3. quem escreveu e não tem conversa, com o alerta de quem pode ser alguém conhecido com outro nome.

A trava: o trava_contatos_commit.py barra o commit que muda o número da leitura em "Discord lido até" (CLAUDE.md) se esta lista
não foi feita com todos os arquivos dela e lida (o código está em 2 partes, no meio e no fim).
"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buscar_assunto as B  # noqa: E402
import conferir_volta as V  # noqa: E402
import ficha_aluno as F  # noqa: E402

RAIZ = B.RAIZ
MARCA = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.apareceram.json')
FORA = ('resumo-', 'PROMPT-', 'PARA-A-', 'LEIA')
TETO = 3200


def periodo(f):
    """'chat-appyon_23-12_00h47_a_17h19.md' → '23-12_00h47_a_17h19'"""
    m = re.search(r'_(\d\d-\d\d[^/]*)\.md$', os.path.basename(f))
    return m.group(1) if m else ''


def faltando(arqs):
    """Os arquivos do mesmo período que estão na pasta e não vieram na chamada."""
    tem = {os.path.basename(a) for a in arqs}
    ps = {periodo(a) for a in arqs} - {''}
    return sorted(b for f in glob.glob(os.path.join(RAIZ, 'HISTORICO-DISCORD', '*.md')) for b in [os.path.basename(f)]
                  if periodo(b) in ps and not b.startswith(FORA) and b not in tem)


def corta(s, teto=TETO):
    return s if len(s) <= teto else s[:teto].rsplit('\n', 1)[0] + '\n(… o resto está na ficha da pessoa)'


def vez(sec):
    """De quem é a vez, pela última seção salva. A volta pode estar numa linha "**Sugerido" dentro do próprio RECEBIDO."""
    s = sec[-1]
    cab = s.split('\n', 1)[0]
    if re.search(r'conversa fech\w+|fechad[ao] dos 2 lados|só reagir|sem mensagem nova', s, re.I):
        return 'FECHADA: não precisa de mensagem nova'
    if re.match(r'## .*(SUGERIDO|ENVIADO)', cab) or re.search(r'(?m)^\s*(- )?\*\*(Sugerid|A volta)', s):
        if re.search(r'só conta (como enviad[ao] )?quando o aluno', s):
            return 'NOSSA MENSAGEM PODE NÃO TER SAÍDO: o aluno ainda não confirmou que mandou'
        return 'da pessoa: a última é a nossa'
    return 'NOSSA: a pessoa respondeu e não há volta salva'


def main():
    a = sys.argv[1:]
    M = json.load(open(MARCA, encoding='utf-8')) if os.path.exists(MARCA) else {}
    if '--lido' in a:
        c = a[a.index('--lido') + 1].strip().lower() if a.index('--lido') + 1 < len(a) else ''
        if not M or c != M['codigo']:
            sys.exit('O código não confere: leia o apareceram.md inteiro, com o Read (as 2 partes estão no meio e no fim).')
        M['lido'] = V.agora_brt().strftime('%Y-%m-%d %H:%M')
        json.dump(M, open(MARCA, 'w', encoding='utf-8'), ensure_ascii=False)
        print('lista lida: o marcador "Discord lido até" pode ir para o commit.')
        return
    saida = '.'
    if '--saida' in a:
        i = a.index('--saida')
        saida = a[i + 1]
        del a[i:i + 2]
    arqs = [f for f in a if not os.path.basename(f).startswith(FORA)]
    if not arqs:
        sys.exit(__doc__)
    fal = faltando(arqs)
    if fal:
        sys.exit('Faltam arquivos desta mesma leitura: ' + ', '.join(fal))
    falas = {}
    for f in arqs:
        dia = ''
        for bl in re.split(r'\n(?=\*\*\d\dh\d\d\s·\s|## \d\d/\d\d)', open(f, encoding='utf-8', errors='ignore').read()):
            if bl.startswith('## '):
                dia = bl[3:8]
                continue
            m = re.match(r'\*\*(\d\dh\d\d)\s·\s([^*]+)\*\*\n(.*)', bl, re.S)
            if m and not V.e_o_aluno(m.group(2)):
                n = re.sub(r'\[[^\]]*\]', '', m.group(2)).strip(' ,')
                falas.setdefault(n, []).append((dia, m.group(1), os.path.basename(f).split('_')[0], ' / '.join(x.strip() for x in m.group(3).splitlines() if x.strip())))
    ct = open(os.path.join(RAIZ, 'CONTATOS-ALUNOS.md'), encoding='utf-8').read()
    pend = open(os.path.join(RAIZ, 'PENDENCIAS-DO-ALUNO.md'), encoding='utf-8').read()
    out = []
    P = out.append
    P('# Quem apareceu na leitura do Discord e já conversa com o aluno\n')
    P('## A. As regras das conversas (o começo do CONTATOS, inteiro)\n')
    P(re.split(r'(?m)^## ', ct, maxsplit=1)[0].strip())
    P('\n## B. As mensagens que faltam sair e as retomadas (o PENDENCIAS)\n')
    P('\n\n'.join(p.strip() for p in re.split(r'(?m)^(?=## )', pend) if re.match(r'## .*(mensage|retomad|convers)', p, re.I)) or '(nenhuma seção de mensagens no PENDENCIAS)')
    com, sem = [], []
    for n, fs in sorted(falas.items(), key=lambda x: -len(x[1])):
        sec = F.secoes([F.norm(n).strip()])
        (com if sec else sem).append((n, fs, sec))
    P(f'\n## C. As {len(com)} pessoas que escreveram e já têm conversa salva\n')
    for n, fs, sec in com:
        rec = next((s for s in reversed(sec) if V.tem_fala(s)), None)
        nossa = next((s for s in reversed(sec) if re.match(r'## .*(SUGERIDO|ENVIADO)', s.split('\n', 1)[0])), None)
        P(f'### {n} ({len(sec)} seções salvas; {len(fs)} mensagem(ns) nesta leitura)')
        rep = F.repetido([F.norm(n).strip()], sec)
        if rep:
            P(f'**NOME REPETIDO:** as conversas com este nome são de {", ".join(rep)}. Conferir qual delas escreveu.')
        P(f'**A vez: {vez(sec)}** ({sec[-1].split(chr(10), 1)[0][3:150].strip()})')
        P('\nO que ela disse nesta leitura:')
        out.extend(f'- {d} {h}, {c}: {t[:900]}' for d, h, c, t in fs)
        if rec:
            P('\nA última conversa com fala dela:\n' + corta(rec.strip()))
        if nossa and nossa is not rec:
            P('\nA última volta nossa:\n' + corta(nossa.strip(), 2200))
        P('')
    P(f'\n## D. As {len(sem)} pessoas sem conversa salva\n')
    alerta, linhas_ct = 0, [(F.norm(l), l.strip()) for l in ct.split('\n') if l.strip() and not l.startswith('```')]
    for n, fs, _ in sem:
        par = F.parecidos(n)
        alerta += bool(par)
        P(f'- {n} ({len(fs)})' + (f': **PODE SER {"; ".join(par)}**; conferir pelo @ antes de tratar como pessoa nova' if par else ''))
        k = F.norm(n).strip()
        cit = [l for x, l in linhas_ct if len(k) >= 4 and ' ' in k and re.search(r'(?<![a-z0-9])' + re.escape(k) + r'(?![a-z0-9])', x)]
        if cit:
            i = F.norm(cit[-1]).find(k)
            P(f'  · citado(a) no CONTATOS {len(cit)} vez(es); a última: … {cit[-1][max(0, i - 90):i + 170]} …')
    cod = hashlib.sha1('\n'.join(out).encode()).hexdigest()[:6]
    ini = next(k for k, l in enumerate(out) if l.startswith('\n## C.'))
    out.insert((ini + len(out)) // 2, f'[CÓDIGO DA LISTA, parte 1 de 2: {cod[:3]}]')
    P(f'\n[CÓDIGO DA LISTA, parte 2 de 2: {cod[3:]}] (rodar quem_apareceu.py --lido <parte1><parte2>)')
    os.makedirs(saida, exist_ok=True)
    arq = os.path.join(saida, 'apareceram.md')
    open(arq, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    os.makedirs(os.path.dirname(MARCA), exist_ok=True)
    json.dump({'codigo': cod, 'arquivos': sorted(os.path.basename(f) for f in arqs), 'lido': ''}, open(MARCA, 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'{len(falas)} pessoas escreveram; {len(com)} já têm conversa: {", ".join(n for n, *_ in com)}.')
    print(f'{len(sem)} sem conversa; {alerta} pode(m) ser alguém conhecido com outro nome.')
    print(f'→ {arq} ({os.path.getsize(arq) // 1000} KB). LER INTEIRO com o Read e rodar --lido <código>.')


if __name__ == '__main__':
    main()
