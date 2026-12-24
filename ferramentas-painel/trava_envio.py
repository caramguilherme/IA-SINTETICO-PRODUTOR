#!/usr/bin/env python3
"""As travas do envio ao GitHub (24/12/2026; o aluno: "Fazer as 6 travas"). Chamada pela trava_contatos_commit.py (hook PreToolUse)
antes de todo "git commit" e "git push". Olha as linhas novas (o que mudou, os arquivos novos e os commits ainda não enviados) e barra:
4. o envio com o repositório público, ou sem conseguir conferir; e linha nova com chave de API, senha, telefone, CPF ou e-mail;
5. (a 1.3) hora de hoje escrita adiantada em qualquer .md, e entrada nova de diário ou título com a hora longe da do relógio;
3. a leitura nova do Discord sem o contar_leitura.py feito; e a aula ou material novo sem "## O que contar ao aluno" no LEIA.md;
2. o POSTAGEM-E-STORY.md de 24/12/2026 em diante sem o "passou" do conferir_post.py com aquele texto exato.
Um alarme falso da 4 se libera pelo código (o valor nunca é gravado): trava_envio.py --liberar <código> "<motivo>".
Com o repositório público, só sai com a ordem do aluno, e só para o commit do momento: trava_envio.py --ok-do-aluno "<a fala dele>"
(chave, senha, telefone, CPF e e-mail seguem conferidos).
Não pega: dado dentro de imagem, áudio ou PDF.
Teste: python3 -I ferramentas-painel/testes/testar_seis_travas.py
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
FICHAS = os.path.join(AQUI, 'fichas')
LIBERADO = os.path.join(AQUI, 'envio-liberado.json')
OK_ALUNO = os.path.join(RAIZ, '.git', 'envio-ok-do-aluno.json')  # vale só para o HEAD em que foi dado
REPO = 'repos/caramguilherme/ia-sintetico-produtor'
DESDE = '2026-12-24'
EXEMPLOS = {'ferramentas-painel/testar_ler_grupo.py'}  # os telefones de mentira do teste do grupo
SEGREDO = [
    ('telefone', r'\+\d{2}[ .-]?\(?\d{2}\)?[ .-]?9?\d{4}[ .-]?\d{4}\b'),
    ('telefone', r'(?<![\d/.])\(?\d{2}\)? ?9\d{4}[ -]\d{4}\b'),
    ('CPF', r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b'),
    ('senha', r'(?i)\b(?:senha|password)\s*[:=]\s*[^\s`"\'<>(){}]{6,}'),
    ('chave', r'(?i)(?:api[_ -]?key|\bapi\b|chave|token|secret|authorization|bearer|assemblyai)[^\n/]{0,30}?\b(?=[A-Za-z0-9_-]*\d)[A-Za-z0-9_-]{28,}\b'),
    ('chave', r'\b(?:sk-[A-Za-z0-9_-]{20,}|AIza[\w-]{30,}|gh[pousr]_\w{30,}|xox[bp]-[\w-]{20,})'),
    ('e-mail', r'[\w.+-]+@(?!example\.|exemplo\.|anthropic\.|[\w.-]*noreply)[\w-]+\.(?:com|net|org|br|io|me|co|cc|ru)\b'),
]
DE_FORA = re.compile(r'(HISTORICO-DISCORD|TRANSCRICOES|MATERIAIS-DMS-COLADAS|MATERIAIS-GRUPO-WPP-APPYON|arquivo)/')  # a hora ali é de outra pessoa


def git(*a):
    return subprocess.run(['git', '-C', RAIZ, '-c', 'core.quotepath=off', *a], capture_output=True, text=True, errors='ignore', timeout=25).stdout


def agora():
    from zoneinfo import ZoneInfo
    return datetime.datetime.now(ZoneInfo('America/Sao_Paulo')).replace(tzinfo=None)


def do_diff(txt):
    novas, velhas, arq = [], [], ''
    for l in txt.split('\n'):
        if l.startswith('+++ '):
            arq = l[6:]
        elif l.startswith('+'):
            novas.append((arq, l[1:]))
        elif l.startswith('-') and not l.startswith('--- '):
            velhas.append(l[1:])
    return novas, velhas


def mudou():
    """As linhas novas e as tiradas em relação ao último commit, e os arquivos novos."""
    novas, velhas = do_diff(git('diff', 'HEAD', '-U0', '--no-color'))
    arqs = [f for f in git('ls-files', '--others', '--exclude-standard').split('\n') if f]
    for f in arqs:
        p = os.path.join(RAIZ, f)
        if os.path.isfile(p) and os.path.getsize(p) < 3_000_000:
            b = open(p, 'rb').read()
            if b'\0' not in b[:4000]:
                novas += [(f, l) for l in b.decode('utf-8', 'ignore').split('\n')]
    arqs += [f for f in git('diff', 'HEAD', '--name-only', '--diff-filter=A').split('\n') if f]
    return novas, velhas, sorted(set(arqs))


def nome_de_arquivo(v):
    """"d0312-oracao-preta-T09-comentario" não é chave: tem 2 ou mais palavras inteiras entre os hifens."""
    return sum(bool(re.fullmatch(r'[A-Za-z]{4,}', p)) for p in re.split(r'[-_]', re.findall(r'[\w-]+', v)[-1])) >= 2


def esconde(l):
    """O começo da linha para eu achar o lugar, sem nenhum dos valores que a trava procura."""
    for _, p in SEGREDO:
        l = re.sub(p, '[escondido]', l)
    return re.sub(r'[0-9]', 'x', l.strip())[:40]


def segredos(novas):
    lib = json.load(open(LIBERADO, encoding='utf-8')) if os.path.exists(LIBERADO) else {}
    out = []
    for arq, l in novas:
        if arq in EXEMPLOS:
            continue
        for tipo, p in SEGREDO:
            for m in re.finditer(p, l):
                if tipo == 'chave' and nome_de_arquivo(m.group(0)):
                    continue
                cod = hashlib.sha1(m.group(0).encode()).hexdigest()[:10]
                if cod not in lib:
                    out.append(f'{tipo.upper()} em {arq}: a linha que começa por "{esconde(l)}" (código {cod}). Tire do arquivo ou, se for alarme '
                               f'falso, --liberar {cod} "<motivo>"')
    return list(dict.fromkeys(out))[:12]


def horas(novas, velhas, now=None):
    now, out, antes = now or agora(), [], '\n'.join(velhas)
    for arq, l in novas:
        if not arq.endswith('.md') or DE_FORA.match(arq):
            continue
        ini = re.match(r'(?:- )?\*\*\d\d/\d\d/\d{4} ~|#{1,4} .*?\(\d\d/\d\d/\d{4} ~', l)
        for k, m in enumerate(re.finditer(r'(\d\d)/(\d\d)(?:/(\d{4}))? ~(\d{1,2})h(\d\d)', l)):
            if m.group(0) in antes:
                continue
            try:
                t = datetime.datetime(int(m.group(3) or now.year), int(m.group(2)), int(m.group(1)), int(m.group(4)), int(m.group(5)))
            except ValueError:
                out.append(f'{arq}: "{m.group(0)}" não existe')
                continue
            d = (t - now).total_seconds() / 60
            if d > 10 and d < 60 * 24 * 60:
                out.append(f'{arq}: "{m.group(0)}" ainda não aconteceu (agora são {now:%H}h{now:%M}). Se for um compromisso, escreva sem o "~".')
            elif k == 0 and ini and m.start() <= ini.end() and t.date() == now.date() and d < -90 and arq != 'CONTATOS-ALUNOS.md':
                out.append(f'{arq}: a entrada nova diz "{m.group(0)}" e agora são {now:%H}h{now:%M}. Rode o date.')
    return list(dict.fromkeys(out))[:10]


def leitura(now):
    num = lambda t: (re.search(r'Discord lido até \(a (\d+)ª leitura', t) or [0, ''])[1]
    novo = num(open(os.path.join(RAIZ, 'CLAUDE.md'), encoding='utf-8').read())
    if not novo or novo == num(git('show', 'HEAD:CLAUDE.md')):
        return []
    p = os.path.join(FICHAS, '.contar.json')
    m = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
    if m.get('quando') and (now - datetime.datetime.strptime(m['quando'], '%Y-%m-%d %H:%M')).total_seconds() < 86400:
        return []
    return [f'A {novo}ª LEITURA DO DISCORD SEM A LISTA DO QUE CONTAR: rode o contar_leitura.py preparar, preencha cada item e rode o conferir.']


def material(arqs):
    """A aula, o doc e o print novos: o LEIA.md com a seção do que contar; e cada item vai para a resposta (o .a_contar.json)."""
    out, itens = [], []
    tudo = {}
    for d in os.listdir(RAIZ):
        p = os.path.join(RAIZ, d, 'LEIA.md')
        if d.startswith('MATERIAIS-') and os.path.exists(p):
            tudo[d + '/LEIA.md'] = open(p, encoding='utf-8').read()
    secao = lambda t: (re.search(r'(?ms)^## O que contar ao aluno.*?$(.*?)(?=^## |\Z)', t) or ['', ''])[1]
    for f in arqs:
        if re.match(r'MATERIAIS-(?!DMS-COLADAS|GRUPO-WPP)[^/]+/LEIA\.md$', f):
            its = re.findall(r'(?m)^\s*(?:- |\d+\. )\*\*(.+?)\*\*(.*)$', secao(tudo.get(f, '')))
            if not its:
                out.append(f'{f}: falta a seção "## O que contar ao aluno", com um "- **Título:** o que é, se serve ou não e por quê" por item')
            itens += [{'chave': a.strip(' :.'), 'o_que': b.strip(' :')[:160], 'de': f} for a, b in its]
        elif re.match(r'TRANSCRICOES/[^/]*(aula|call|sprint|mentoria|live|podcast)[^/]*\.(md|txt)$', f, re.I) and not any(
                os.path.basename(f) in t and secao(t).strip() for t in tudo.values()):
            out.append(f'{f}: nenhum MATERIAIS-*/LEIA.md com "## O que contar ao aluno" cita esta transcrição')
    if itens and not out:
        p = os.path.join(FICHAS, '.a_contar.json')
        velho = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
        os.makedirs(FICHAS, exist_ok=True)
        json.dump(velho + [i for i in itens if i not in velho], open(p, 'w', encoding='utf-8'), ensure_ascii=False)
    return out


def posts():
    out = []
    for l in git('status', '--porcelain', '-uall', '--', 'copy-ia').splitlines():
        m = re.match(r'copy-ia/(\d{4}-\d\d-\d\d)-[^/]+/POSTAGEM-E-STORY\.md$', l[3:].strip().strip('"'))
        if m and m.group(1) >= DESDE and l[:2].strip() != 'D':
            p = os.path.join(RAIZ, m.group(0))
            c = os.path.join(os.path.dirname(p), 'POST-CONFERIDO.json')
            if not os.path.exists(c) or json.load(open(c, encoding='utf-8')).get('sha1') != hashlib.sha1(open(p, 'rb').read()).hexdigest():
                out.append(f'{m.group(0)}: sem o "passou" do conferir_post.py com este texto exato')
    return out


def conferir(cmd):
    g = [x for x in re.findall(r'\bgit\b[^|;&\n]*?\b(commit|push)\b', cmd)]
    if not g:
        return []
    now = agora()
    erros, novas, velhas = [], [], []
    if 'commit' in g:
        novas, velhas, arqs = mudou()
        erros += horas(novas, velhas, now) + leitura(now) + material(arqs) + posts()
    if 'push' in g:
        ramo = git('rev-parse', '--abbrev-ref', 'HEAD').strip()
        novas = novas + do_diff(git('log', f'origin/{ramo}..HEAD', '-p', '-U0', '--no-color', '--format='))[0]
        try:
            r = subprocess.run(['gh', 'api', REPO, '--jq', '.private'], capture_output=True, text=True, timeout=15).stdout.strip()
        except Exception:
            r = ''
        ok = json.load(open(OK_ALUNO, encoding='utf-8')) if os.path.exists(OK_ALUNO) else {}
        mandou = r == 'false' and ok.get('fala') and ok.get('head') == git('rev-parse', 'HEAD').strip()
        if r != 'true' and not mandou:
            erros.append('O REPOSITÓRIO ESTÁ PÚBLICO: parar o envio e avisar o aluno.' if r == 'false' else 'não consegui conferir se o repositório é privado (o gh não respondeu); tente de novo.')
    return erros + segredos(novas)


if __name__ == '__main__':
    if '--liberar' in sys.argv:
        i = sys.argv.index('--liberar')
        cod, motivo = sys.argv[i + 1], sys.argv[i + 2].strip()
        if not motivo:
            sys.exit('sem motivo')
        d = json.load(open(LIBERADO, encoding='utf-8')) if os.path.exists(LIBERADO) else {}
        d[cod] = motivo
        json.dump(d, open(LIBERADO, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        sys.exit(0)
    if '--ok-do-aluno' in sys.argv:
        fala = ' '.join(sys.argv[sys.argv.index('--ok-do-aluno') + 1:]).strip()
        if not fala:
            sys.exit('sem a fala do aluno')
        json.dump({'head': git('rev-parse', 'HEAD').strip(), 'fala': fala, 'hora': agora().strftime('%d/%m/%Y %Hh%M')},
                  open(OK_ALUNO, 'w', encoding='utf-8'), ensure_ascii=False)
        sys.exit(0)
    try:
        cmd = (json.load(sys.stdin).get('tool_input') or {}).get('command', '')
    except ValueError:
        sys.exit(0)
    erros = conferir(cmd)
    if erros:
        print('TRAVAS DO ENVIO (24/12/2026):\n- ' + '\n- '.join(erros), file=sys.stderr)
        sys.exit(2)
