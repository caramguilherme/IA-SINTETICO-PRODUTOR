#!/usr/bin/env python3
"""O que NÓS já contamos à pessoa (27/12/2026; o aluno, sobre o limite do Muse repetido na volta: "e falar dos takes do muse dnv? e se eu ja
falei disso com a pessoa?… isso é uma regra/trava que temos ne? ler a conversa toda pra nao fazer pergunta repetida, nem falar de assunto que
ja foi falado e resolvido"; o 2w do CONTATOS). Até aqui o conferir_volta.py só comparava as PERGUNTAS da volta; a linha que conta de novo o
que o aluno já contou passava. O conferir_volta.py chama daqui:

  1. falas_nossas(nome, cv): tudo o que saiu do nosso lado para a pessoa (as mensagens do aluno nos arquivos colados, os textos das SUGERIDO
     e ENVIADO, também os das seções com várias pessoas, e as linhas "Enviado"), com a data;
  2. repete(linha, falas, cv): as falas nossas que já disseram o mesmo que a linha (metade ou mais das palavras de conteúdo, 2 no mínimo) ou
     que já contaram o mesmo caso do aluno (os CASOS abaixo).

Sozinho, mostra o que cada pessoa já sabe do aluno:  python3 -I ferramentas-painel/ja_contamos.py "<nome>" ["<nome>" ...]
"""
import glob, os, re, sys

# Os casos que o aluno mais conta: cada um é (nome, os padrões que precisam aparecer juntos na mesma linha).
CASOS = [
    ('o limite do Muse', [r'\bmuse\b', r'\b(limit\w*|trav\w*|takes?|semana|acab\w*|libera|13|12)\b']),
    ('as contas do Muse que ele tem', [r'\bmuse\b', r'\b(3|4|tres|quatro)( contas?)?\b|\bcontas?\b']),
    ('ficou sem postar', [r'\b(sem postar|parad[oa]|voltei a postar|voltei tb|hj to voltando|voltei)\b']),
    ('pensa em ir para o HeyGen', [r'\bheygen\b', r'\b(assinar|pensando|ir pro|ir pra|testar|usar)\b']),
    ('os vídeos que andaram no Face', [r'\b(passaram|pegou|pegaram|fez|deu|ta com|fizeram|k)\b', r'\bface\b', r'\b\d+([.,]\d+)?k\b|\bmil\b']),
    ('as vendas dele', [r'\b(minha|deu|foi|fiz|saiu|tive|vendi|veio)\b', r'\bvendas?\b|\bvendi\b', r'\b(\d+|unica|primeira|segunda)\b']),
    ('copia 100% de vídeo viral', [r'\bcopi\w+\b', r'\b100\b']),
    ('a DM automática dele', [r'\b(dm|msg|automacao)\b', r'\b(liguei|ligar|desliguei|desligada|ligada)\b']),
    ('a Página ou a conta dele que caiu', [r'\b(caiu|cairam|restricao|derrubou)\b', r'\b(minha|meu|aqui|a gente)\b']),
]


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
        iguais = [c for c in casos(f, cv) if c in meus]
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
