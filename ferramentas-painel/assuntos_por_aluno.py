#!/usr/bin/env python3
"""A tabela única dos assuntos prioritários: quem já falou e quem falta, por assunto (27/12/2026; o aluno: "e os assuntos prioritarios? esta
tudo att? nao quero que fique nada de fora"). Junta 2 fontes: a ficha de cada pessoa (as falas dela nas conversas salvas) e a linha do assunto
no "O QUE FALTA, POR ASSUNTO" do COMUNIDADE. "Já falou" quer dizer que tocou no assunto, não que respondeu tudo: ler a ficha antes de perguntar.
Uso: python3 ferramentas-painel/assuntos_por_aluno.py            (grava o ASSUNTOS-POR-ALUNO.md; ~1 min)
As pessoas: ferramentas-painel/alunos-nomes.json; aluno novo com DM entra lá. Rodar depois de salvar um lote de conversas."""
import contextlib, datetime, importlib.util, io, json, os, re, sys, tempfile
from multiprocessing import Pool
from zoneinfo import ZoneInfo
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(A); sys.dont_write_bytecode = True; sys.path.insert(0, A)
import ficha_aluno as F
PESSOAS = json.load(open(os.path.join(A, 'alunos-nomes.json'), encoding='utf-8')); FORA = ('2n',)


def um(k):
    d = tempfile.mkdtemp(); F.PASTA = d; F.MARCAS = os.path.join(d, 'm.json'); sys.argv = ['x'] + PESSOAS[k]; b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): F.main()
    except SystemExit: pass
    t = b.getvalue() + ''.join(open(os.path.join(d, x), encoding='utf-8').read() for x in os.listdir(d) if x.endswith('.md'))
    d = {m.group(2): m.group(1) == 'já tocou' for m in re.finditer(r'(já tocou|NADA AINDA(?: NA DM)?) \(\d+\) · (2n|9b|\d{1,2})\.', t)}
    # 30/12/2026: "NADA AINDA NA DM" = nunca perguntado na DM, mas a pessoa já falou disso no Discord ou no grupo: ler o trecho na ficha antes
    d['fora'] = set(re.findall(r'NADA AINDA NA DM \(\d+\) · (2n|9b|\d{1,2})\.', t))
    return k, d


if __name__ == '__main__':
    com_dm = lambda k: any(re.search(r'(?im)^(## recebid|\s*- \*\*recebid)', s) for s in map(str, F.secoes(PESSOAS[k])))  # só quem já respondeu numa conversa nossa
    todas = len(PESSOAS); PESSOAS = {k: v for k, v in PESSOAS.items() if com_dm(k)}; print(todas, 'nomes;', len(PESSOAS), 'com conversa')
    with Pool(4) as p: D = dict(p.imap_unordered(um, sorted(PESSOAS)))
    com = open(os.path.join(R, 'COMUNIDADE-E-ESTRATEGIA.md'), encoding='utf-8').read(); i = com.index('- **O QUE FALTA, POR ASSUNTO'); com = com[i:com.index('- **O GRUPO DO WHATSAPP, A 5ª', i)]
    it = {m.group(1): F.norm(m.group(2)) for m in re.finditer(r'\n  (\d{1,2})\. (.*?)(?=\n  \d{1,2}\. |\n  - \*\*Outras|\Z)', com, re.S)}
    # quem está na lista de "falta perguntar", "esperando" ou "sem resposta" da linha não conta como quem já falou (27/12/2026: o 15 dava 53 no lugar de ~24)
    it = {n: re.sub(r'(esperando|sem resposta|puxar de novo)[^;.]*[;.]', ' ', re.split(r'quem falta|falta perguntar|faltam?:|a perguntar|\bprimeiro:', s)[0]) for n, s in it.items()}
    vazios = [k for k in D if len(D[k]) < 2]; O = []
    for nome, _ in F.ASSUNTOS:
        n, tit = nome.split('. ', 1)
        if n in FORA: continue
        sim, nao = [], []
        for k in sorted(D, key=str.lower):
            q = PESSOAS[k][0]; cita = n not in ('9', '9b') and len(F.norm(q)) > 3 and re.search(r'\b' + re.escape(F.norm(q)) + r'\b', it.get(n, ''))
            (sim if D[k].get(n) or cita else nao).append(q + (' (já falou no Discord ou no grupo)' if not (D[k].get(n) or cita) and n in D[k].get('fora', ()) else ''))
        O.append((nome.startswith(F.PRIORIDADE), n, tit, sim, nao))
    import foco; ordem = lambda x: (foco.posicao(x[1]) or 9, not x[0], len(x[3])); marca = lambda n, e: f'{foco.posicao(n)}º do foco · ' if foco.posicao(n) else '★ ' if e else ''
    H = datetime.datetime.now(ZoneInfo('America/Sao_Paulo')).strftime('%d/%m/%Y ~%Hh%M')
    L = [f'# Os assuntos, por aluno: quem já falou e quem falta ({H})', '', f'Feito pelo `ferramentas-painel/assuntos_por_aluno.py`, das conversas salvas de {len(D)} alunos com DM. **"Já falou" = tocou no assunto, não que respondeu tudo:** o que cada um disse está no "O QUE FALTA, POR ASSUNTO" do `COMUNIDADE-E-ESTRATEGIA.md` e na ficha da pessoa. Uma pergunta por volta. **Quem está com "(já falou no Discord ou no grupo)" não respondeu na DM, mas o trecho está na ficha: ler antes de perguntar.**', '', '| Assunto | Já falaram | Faltam |', '|---|---|---|']
    L += [f'| {marca(n, e)}{n}. {t.split(" (")[0]} | {len(s)} | {len(f)} |' for e, n, t, s, f in sorted(O, key=ordem)]
    for e, n, t, s, f in sorted(O, key=ordem): L += ['', f'## {marca(n, e)}{n}. {t}', f'**Já falaram ({len(s)}):** {", ".join(s) or "ninguém"}.', f'**Faltam ({len(f)}):** {", ".join(f) or "ninguém"}.']
    open(os.path.join(R, 'ASSUNTOS-POR-ALUNO.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print(len(D), 'alunos;', 'sem leitura:', vazios, '| já falou fora da DM:', sum(x.count('(já falou no Discord') for _, _, _, _, f in O for x in f), 'casos')
