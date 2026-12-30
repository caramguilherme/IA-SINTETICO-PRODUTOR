#!/usr/bin/env python3
"""A trava da leitura de verdade (30/12/2026; o aluno: "nao existe essa de nada me obrigava, precisa ter algo que te obrigue sim").

O código escondido no arquivo prova pouco: dá para achar só ele, e ele passa de uma conversa para a outra no resumo da compactação. Aqui a prova é
o registro da sessão: cada linha do arquivo tem de ter aparecido para mim (no Read ou na saída de um comando). O que faltar, a trava diz quais linhas são.
- Conversa, assunto e Discord de um aluno (conferir_volta.py): lidos depois da última compactação, porque ela apaga o que eu li.
- Copy nova (trava_copy_commit.py): os documentos de COPY, nas últimas 24 h (1 vez vale para as copies do dia).
- Sessão nova (trava_resposta.py): os documentos de SESSAO, antes da 1ª resposta ao aluno.
- Edição (editar_preset.py): o documento de EDICAO, nas últimas 24 h.
Uso: python3 -I ferramentas-painel/lido_inteiro.py copy | edicao | sessao | <arquivo> [<arquivo> ...]
"""
import datetime, glob, json, os, re, sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
NUM = re.compile(r'^\s*\d+(?:\t|→)')
COPY = ['REGRAS-DA-NORA.md', 'MATERIAIS-MANIFESTATION-OFICIAL/PESQUISA-TAROT-MANIFESTATION.md', 'FILA-DE-IDEIAS-E-TESTES.md#★ A PÁGINA DE HOJE', 'LICOES-ATIVAS.md',
        'CLONE-ATIVO.md', 'AULAS-COPY-KOBATA-MISSAO-3.md', 'MATERIAIS-AULA-27-11-IORHAN/LEIA.md',
        'MATERIAIS-AULA-27-11-IORHAN/prompts-estrutura-invisivel-modelagem-variacoes-doc.txt']
# A sessão nova (a troca de conta): o item 6 do CLAUDE.md. '#^' = do começo até a 1ª seção; '#-2' = as 2 últimas seções.
SESSAO = ['PASSAGEM-DE-CONTA.md', 'PENDENCIAS-DO-ALUNO.md', 'REGRAS-DA-NORA.md', 'FATOS-DO-ALUNO.md#HOJE', 'CONTATOS-ALUNOS.md#^', 'COMUNIDADE-E-ESTRATEGIA.md#-2']
SESSAO_DESDE = '2026-12-30T11:50'  # a que já estava aberta fica fora
EDICAO = ['.claude/skills/editar-video-nora/referencias/instrucao-jean-lucas.md']


def da_copy():
    novas = sorted(glob.glob(os.path.join(RAIZ, 'referencias-virais', '*-mineracao')))
    return COPY + ([os.path.relpath(os.path.join(novas[-1], n), RAIZ) for n in ('RECEITA-DA-MAIORIA.md', 'LEIA.md') if os.path.exists(os.path.join(novas[-1], n))] if novas else [])


def sessao():
    t = glob.glob(os.path.expanduser('~/.claude/projects/*/' + (os.environ.get('CLAUDE_CODE_SESSION_ID') or 'x') + '.jsonl')) or glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl'))
    return max(t, key=os.path.getmtime) if t else ''


def vistas(transcript, horas=None, agora=None):
    """As linhas que apareceram para mim: com horas=None, só desde a última compactação; com horas=N, nas últimas N horas."""
    corte = ((agora or datetime.datetime.now(datetime.timezone.utc)) - datetime.timedelta(hours=horas)).strftime('%Y-%m-%dT%H:%M:%S') if horas else ''
    v = set()
    for l in open(transcript, encoding='utf-8', errors='replace'):
        if not horas and '"compact_boundary"' in l[:3000] and '"subtype":"compact_boundary"' in l.replace('": "', '":"')[:3000]:
            v = set()
            continue
        if '"tool_result"' not in l:
            continue
        try:
            o = json.loads(l)
        except ValueError:
            continue
        if horas and (o.get('timestamp') or '') < corte:
            continue
        m = o.get('message') or {}
        for b in m.get('content') or [] if isinstance(m.get('content'), list) else []:
            if isinstance(b, dict) and b.get('type') == 'tool_result':
                c = b.get('content') or ''
                c = c if isinstance(c, str) else '\n'.join(x.get('text', '') for x in c if isinstance(x, dict))
                for x in c.split('\n'):
                    v.add(NUM.sub('', x).strip())
                    v.add(x.strip())
    return v


def linhas(arquivo):
    """[(número, linha)] do arquivo, ou só da seção depois do #."""
    cam, _, sec = arquivo.partition('#')
    ls = open(cam if os.path.isabs(cam) else os.path.join(RAIZ, cam), encoding='utf-8-sig').read().split('\n')
    a, b = 0, len(ls)
    if sec == '^':
        b = next((i for i, l in enumerate(ls) if l.startswith('## ')), len(ls))
    elif re.fullmatch(r'-\d+', sec):
        a = ([0] * 9 + [i for i, l in enumerate(ls) if l.startswith('## ')])[int(sec)]
    elif sec:
        a = next((i for i, l in enumerate(ls) if l.startswith('## ') and sec in l), 0)
        b = next((i for i in range(a + 1, len(ls)) if ls[i].startswith('## ')), len(ls))
    return [(i + 1, ls[i].strip()) for i in range(a, b) if ls[i].strip()]


def faixas(ns):
    f = []
    for n in ns:
        if f and n - f[-1][1] <= 3:
            f[-1][1] = n
        else:
            f.append([n, n])
    return ', '.join(f'{a} a {b}' if a != b else str(a) for a, b in f[:8]) + (f' e mais {len(f) - 8} pedaços' if len(f) > 8 else '')


def falta(arquivos, transcript='', horas=None, agora=None):
    """[] se tudo foi lido; senão, uma frase por arquivo com as linhas que faltam. Sem o registro da sessão, reprova: não há prova."""
    t = transcript or sessao()
    if not t or not os.path.exists(t):
        return ['não achei o registro da sessão, e sem ele não há prova da leitura']
    v, out = vistas(t, horas, agora), []
    for a in arquivos:
        ls = linhas(a)
        fora = [n for n, l in ls if l not in v]
        if fora:
            out.append(f'{a}: faltam {len(fora)} de {len(ls)} linhas ({faixas(fora)})')
    return out


def sessao_nova(transcript, cwd=''):
    """O que falta ler numa sessão nova, antes da 1ª resposta (30/12/2026; o aluno: "entao resolve"). As conversas dos agentes têm as próprias regras."""
    if '/agentes/' in cwd + '/':
        return []
    marca = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.sessao-lida.json')
    nome = os.path.basename(transcript)
    try:
        lidas = json.load(open(marca, encoding='utf-8'))
    except Exception:
        lidas = []
    if nome in lidas:
        return []
    ini = ''
    with open(transcript, encoding='utf-8', errors='replace') as g:
        for l in g:
            if m := re.search(r'"timestamp":\s*"([^"]+)"', l):
                ini = m[1]
                break
    f = falta(SESSAO, transcript, horas=24 * 365) if ini >= SESSAO_DESDE else []
    if not f:
        os.makedirs(os.path.dirname(marca), exist_ok=True)
        json.dump(lidas + [nome], open(marca, 'w', encoding='utf-8'))
    return f


if __name__ == '__main__':
    a = sys.argv[1:] or sys.exit(__doc__)
    q, h = (da_copy(), 24) if a[0] == 'copy' else (SESSAO, 24 * 365) if a[0] == 'sessao' else (EDICAO, 24) if a[0] == 'edicao' else (a, None)
    r = falta(q, horas=h)
    print('\n'.join('- ' + x for x in r) if r else f'LIDO INTEIRO: {len(q)} arquivo(s)')
    sys.exit(1 if r else 0)
