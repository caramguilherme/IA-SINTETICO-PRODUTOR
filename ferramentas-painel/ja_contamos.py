#!/usr/bin/env python3
"""O que NÓS já contamos à pessoa (27/12/2026; o aluno, sobre o limite do Muse repetido na volta: "e falar dos takes do muse dnv? e se eu ja
falei disso com a pessoa?… isso é uma regra/trava que temos ne? ler a conversa toda pra nao fazer pergunta repetida, nem falar de assunto que
ja foi falado e resolvido"; o 2w do CONTATOS). Até aqui o conferir_volta.py só comparava as PERGUNTAS da volta; a linha que conta de novo o
que o aluno já contou passava. O conferir_volta.py chama daqui:

  1. falas_nossas(nome, cv): tudo o que saiu do nosso lado para a pessoa (as mensagens do aluno nos arquivos colados, os textos das SUGERIDO
     e ENVIADO, também os das seções com várias pessoas, e as linhas "Enviado"), com a data;
  2. repete(linha, falas, cv): as falas nossas que já disseram o mesmo que a linha (metade ou mais das palavras de conteúdo, 2 no mínimo) ou
     que já contaram o mesmo caso do aluno (os CASOS abaixo);
  3. o grupo do WhatsApp (28/12/2026; o aluno: "nao precisa repetir pra ele, algo que ja falei no grupo e ele deve ter visto, que foi as
     vendas, os videos terem ido bem etc"; o 2z do CONTATOS): para quem está no QUEM-E-QUEM.md, o que o aluno disse lá depois de a pessoa
     entrar conta como já contado. O erro que criou isto: a volta ao BH Scale, ao Vitor Kretzer e ao Felps com as vendas de novo.

Sozinho, mostra o que cada pessoa já sabe do aluno:  python3 -I ferramentas-painel/ja_contamos.py "<nome>" ["<nome>" ...]
"""
import glob, os, re, sys

# Os casos que o aluno mais conta: cada um é (nome, os padrões que precisam aparecer juntos na mesma linha).
CASOS = [
    ('o limite do Muse', [r'\bmuse\b', r'\b(limit\w*|trav\w*|takes?|semana|acab\w*|libera|13|12)\b']),
    ('as contas do Muse que ele tem', [r'\bmuse\b', r'\b(3|4|tres|quatro)( contas?)?\b|\bcontas?\b']),
    ('ficou sem postar', [r'\b(sem postar|parad[oa]|voltei a postar|voltei tb|hj to voltando|voltei)\b']),
    ('pensa em ir para o HeyGen', [r'\bheygen\b', r'\b(assinar|pensando|ir pro|ir pra|testar|usar)\b']),
    ('os vídeos que andaram no Face', [r'\b(passaram|pegou|pegaram|fez|deu|deram|bateram|foram|ta com|fizeram|k)\b', r'\b(face|fb|videos?)\b', r'\b\d+([.,]\d+)?k\b|\bmil\b']),
    ('as vendas dele', [r'\b(minha|deu|deram|foi|foram|fiz|saiu|sairam|tive|vendi|veio|vieram|fechou)\b', r'\bvendas?\b|\bvendi\b', r'\b(\d+|unica|primeira|segunda)\b']),
    ('copia 100% de vídeo viral', [r'\bcopi\w+\b', r'\b100\b']),
    ('a DM automática dele', [r'\b(dm|msg|automacao)\b', r'\b(liguei|ligar|desliguei|desligada|ligada)\b']),
    ('a Página ou a conta dele que caiu', [r'\b(caiu|cairam|restricao|derrubou)\b', r'\b(minha|meu|aqui|a gente)\b']),
]

# No grupo o aluno conta em pedaços ("Veio mais uma" / "7" / "Chama mais"): para cada caso, o que já basta na fala dele lá.
CASOS_GRUPO = [
    ('as vendas dele', r'\bvei+o+\b|\bvendas?\b|\bnotificacao boa\b|\bprimeira veio\b'),
    ('os vídeos que andaram no Face', r'\b\d+([.,]\d+)?k\b|\bestourou\b|\bbombando\b|\bindo bem\b'),
    ('ficou sem postar', r'\bsem postar\b|\bvoltei\b'),
    ('pensa em ir para o HeyGen', r'\bheygen\b'),
    ('o limite do Muse', r'\bmuse\b'),
    ('a DM automática dele', r'\bdm automatica\b'),
    ('a Página ou a conta dele que caiu', r'\bpagina out\b|\bcaiu\b|\bcairam\b'),
]


def no_grupo(nome, cv):
    """[(data, fala, casos)] do que o aluno disse no grupo do WhatsApp depois de a pessoa entrar nele; [] se ela não está no QUEM-E-QUEM.md."""
    base = os.path.join(cv.RAIZ, 'MATERIAIS-GRUPO-WPP-APPYON')
    n, desde = cv.norm(nome).strip(), None
    for l in open(os.path.join(base, 'QUEM-E-QUEM.md'), encoding='utf-8'):
        c = [x.strip() for x in l.split('|')]
        if len(c) >= 5 and 'aluno' not in c[2] and cv.norm(re.sub(r'\(.*?\)|\[.*?\]', '', c[2])).strip() == n:
            m = re.search(r'(?:entrou|adicionad[oa]|pôs)\b.*?(\d{2})/(\d{2})/(\d{4})', c[3]) or re.search(r'(\d{2})/(\d{2})/(\d{4}).*?\bpôs\b', c[3])
            desde = m.group(3) + m.group(2) + m.group(1) if m else ''
    if desde is None:
        return []
    falas = []
    for f in sorted(glob.glob(os.path.join(base, '*', 'conversa.md'))):
        dia, dele = '', False
        for l in open(f, encoding='utf-8'):
            md, ma = re.match(r'## (\d{2})/(\d{2})/(\d{4})', l), re.match(r'\*\*(\d{2}h\d{2}) · (.+?)\*\*', l)
            if md:
                dia, dele = md.group(3) + md.group(2) + md.group(1), False
            elif ma:
                hora, dele = ma.group(1), ma.group(2).startswith('Guilherme')
            elif dele and dia >= desde and l.startswith('[M'):
                s = re.sub(r'^\[M\d+\]\s*', '', l.strip())
                falas.append((f'{dia[6:]}/{dia[4:6]} {hora}, no grupo', s, [c for c, p in CASOS_GRUPO if re.search(p, cv.norm(s))]))
    return falas


def casos(l, cv):
    n = re.sub(r'(\d) (\d+k?\b)', r'\1.\2', re.sub(r'\s+', ' ', cv.norm(l)))
    return [nome for nome, pads in CASOS if all(re.search(p, n) for p in pads)]


def _blocos(sec, nome, cv, no_titulo):
    """Os textos de uma seção SUGERIDO ou ENVIADO que são para a pessoa: numa seção com várias, o que vem depois do nome dela."""
    from ficha_aluno import casa
    n, dono, dentro, saida = cv.norm(nome).strip(), None, False, []
    for l in sec.split('\n')[1:]:
        if l.startswith('```'):
            dentro = not dentro
        elif dentro:
            if (dono if dono is not None else no_titulo) and l.strip() and not l.strip().startswith('>>'):
                saida.append(l.strip())
        else:
            m = re.match(r'(?:- )?\*\*(?:\d+\.\s*)(?:(?:DM )?(?:ao|à|a|para o|para a) )?([^(:,*]+)', l) or re.match(r'- \*\*(?:Sugerido|Enviado) (?:ao|à|a) ([^(:,*]+)', l)
            if m:
                dono = casa(n, cv.norm(m.group(1)), titulo=True)
            if no_titulo and re.match(r'- \*\*(Enviad|Na versão do aluno)', l.strip()):
                saida.append(re.sub(r'^- \*\*[^*]*\*\*:?\s*', '', l.strip()))
    return saida


def falas_nossas(nome, cv, sugestao=''):
    """[(data, fala)] de tudo o que já dissemos à pessoa. A versão anterior desta mesma volta (metade ou mais das linhas iguais) fica fora."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from ficha_aluno import casa
    n = cv.norm(nome).strip()
    atual = {cv.norm(l).strip() for l in sugestao.split('\n') if l.strip()}
    falas = []
    txt = open(os.path.join(cv.RAIZ, 'CONTATOS-ALUNOS.md'), encoding='utf-8').read()
    for sec in re.split(r'(?m)^(?=## )', txt):
        cab = sec.split('\n', 1)[0]
        if not re.match(r'## .*(SUGERIDO|ENVIADO|RECEBIDO)', cab):
            if cab.startswith('## NÃO ENVIADAS') and casa(n, cv.norm(sec[:600]), titulo=False):
                falas = [f for f in falas if f[2] != 'lista']
            continue
        no_titulo = casa(n, cv.norm(cab), titulo=True)
        if not no_titulo and n not in cv.norm(sec):
            continue
        d = re.search(r'(\d{2}/\d{2})/\d{4}', cab)
        achadas = _blocos(sec, nome, cv, no_titulo)
        if 'RECEBIDO' in cab:
            # o bloco com o cabeçalho do Discord é a conversa (só as mensagens do aluno); o sem cabeçalho é a volta que eu sugeri ali mesmo
            achadas = []
            for bloco in re.findall(r'```\n(.*?)```', sec, re.S) if no_titulo else []:
                if any(cv.CAB_CLAUDE.match(x.strip()) or cv.CAB_COLADO.match(x.strip()) for x in bloco.split('\n')):
                    achadas += [s for _, s in cv.falas_do_texto(bloco, nome, nossas=True)]
                else:
                    achadas += [x.strip() for x in bloco.split('\n') if x.strip() and not x.strip().startswith('>>')]
            achadas += [re.sub(r'^- \*\*[^*]*\*\*:?\s*', '', l.strip()) for l in sec.split('\n') if no_titulo and re.match(r'- \*\*Enviad', l.strip())]
        iguais = [l for l in achadas if cv.norm(l).strip() in atual]
        if atual and len(iguais) * 2 >= len(atual):
            continue
        falas += [(d.group(1) if d else '', l, 'dm' if no_titulo else 'lista') for l in achadas]
    slug = re.sub(r'[^a-z0-9]+', '-', n).strip('-')
    nomes = [slug] + [x for x in slug.split('-') if '-' in slug and len(x) >= 4]
    pad = re.compile(r'(^|[-_/])(' + '|'.join(re.escape(x) for x in nomes) + r')([-_./]|$)')
    for f in sorted(glob.glob(os.path.join(cv.RAIZ, 'MATERIAIS-DMS-COLADAS', '**', '*.*'), recursive=True)):
        if f.endswith(('.md', '.txt')) and 'prompt' not in f.lower() and pad.search(os.path.basename(f).lower()):
            tx = open(f, encoding='utf-8', errors='ignore').read()
            if cv.falas_do_texto(tx, nome):  # a conversa é mesmo com ela
                falas += [((re.search(r'\d{1,2}/\d{1,2}', h) or [''])[0], s, 'dm') for h, s in cv.falas_do_texto(tx, nome, nossas=True)]
    falas += [(d, l, 'grupo') for d, l, _ in no_grupo(nome, cv)]
    vistas, unicas = set(), []
    for d, l, _ in falas:
        k = cv.norm(l).strip()
        if k and k not in vistas:
            vistas.add(k); unicas.append((d, l))
    return unicas


def repete(l, falas, cv):
    """[(por que, data, fala)] das nossas falas que já disseram o que a linha diz."""
    rz, meus, achados = cv.raizes(l), casos(l, cv), []
    for d, f in falas:
        cf = [c for c, p in CASOS_GRUPO if re.search(p, cv.norm(f))] if d.endswith('no grupo') else casos(f, cv)
        iguais = [c for c in cf if c in meus]
        hit = [r for r in rz if cv.tem_raiz(r, cv.norm(f))]
        if iguais:
            achados.append((iguais[0], d, f))
        elif len(hit) >= 2 and len(hit) * 2 >= len(rz):
            achados.append(('as mesmas palavras: ' + ', '.join(hit), d, f))
    return achados


if __name__ == '__main__':
    import importlib.util
    s = importlib.util.spec_from_file_location('conferir_volta', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'conferir_volta.py'))
    cv = importlib.util.module_from_spec(s); s.loader.exec_module(cv)
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for nome in sys.argv[1:]:
        falas = falas_nossas(nome, cv)
        print(f'\n{nome}: {len(falas)} falas nossas')
        for c, _ in CASOS:
            ds = [(d, f) for d, f in falas if c in casos(f, cv)]
            if ds:
                print(f'  {c}: {len(ds)}x, a última em {ds[-1][0]}: "{ds[-1][1][:130]}"')
