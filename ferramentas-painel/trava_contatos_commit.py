#!/usr/bin/env python3
"""As 2 travas do commit do CONTATOS (21/12/2026; o aluno: "Pôr as duas travas", sobre os 2 furos do pente fino:
salvar a SUGERIDO antes de o conferir_volta.py passar, e as horas dos títulos escritas de cabeça).

Roda sozinha pelo hook PreToolUse do Claude Code (.claude/settings.json) antes de todo comando Bash que tenha
"git commit". Olha o que mudou no CONTATOS-ALUNOS.md em relação ao último commit (git diff HEAD) e barra (exit 2) se:
1. um bloco de texto (``` … ```) logo depois de uma linha "- **Sugerido…" não tiver a marca do "passou" do
   conferir_volta.py com aquele texto exato (ferramentas-painel/fichas/.passou.json);
2. um título "## … (dd/mm/aaaa ~HHhMM…" novo tiver a data de hoje e a hora longe da do relógio (mais de 10 min no
   futuro ou mais de 90 min no passado, horário de Brasília), ou uma data no futuro.
Teste: echo '{"tool_input": {"command": "git commit -m x"}}' | python3 -I ferramentas-painel/trava_contatos_commit.py
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
MARCA = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.passou.json')


def agora():
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo('America/Sao_Paulo')).replace(tzinfo=None)
    except Exception:
        return datetime.datetime.utcnow() - datetime.timedelta(hours=3)


def main():
    try:
        d = json.load(sys.stdin)
    except Exception:
        return 0
    cmd = (d.get('tool_input') or {}).get('command', '')
    # as travas do envio (24/12/2026; o aluno: "Fazer as 6 travas"): o privado, as chaves, a hora, o que contar, os textos do post
    try:
        import importlib.util
        s = importlib.util.spec_from_file_location('trava_envio', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'trava_envio.py'))
        te = importlib.util.module_from_spec(s)
        s.loader.exec_module(te)
        envio = te.conferir(cmd)
    except Exception as e:
        envio = [f'a trava_envio.py deu erro ({type(e).__name__}: {e}): consertar antes do envio']
    if envio:
        print('TRAVAS DO ENVIO (24/12/2026):\n- ' + '\n- '.join(envio), file=sys.stderr)
    if 'git commit' not in cmd:
        return 2 if envio else 0
    diff = subprocess.run(['git', '-C', RAIZ, 'diff', 'HEAD', '-U0', '--', 'CONTATOS-ALUNOS.md'],
                          capture_output=True, text=True).stdout
    novas = [l[1:] for l in diff.split('\n') if l.startswith('+') and not l.startswith('+++')]
    erros = []
    feitas = json.load(open(MARCA)) if os.path.exists(MARCA) else {}
    # 1. as SUGERIDO sem o "passou"
    i = 0
    while i < len(novas):
        if re.match(r'\s*- \*\*Sugerido', novas[i]) and i + 1 < len(novas) and novas[i + 1].startswith('```'):
            j = i + 2
            bloco = []
            while j < len(novas) and not novas[j].startswith('```'):
                if not novas[j].startswith('>>'):  # a marca da mensagem respondida (o 2v)
                    bloco.append(novas[j].rstrip())
                j += 1
            imp = hashlib.sha256('\n'.join(bloco).strip().encode()).hexdigest()
            if imp not in feitas:
                erros.append('SUGERIDO SEM O "PASSOU": o bloco que começa por "' + (bloco[0] if bloco else '')[:70] +
                             '" não passou no conferir_volta.py com este texto exato. Rode o conferir_volta.py com ele e só salve depois de ler "passou".')
            i = j
        i += 1
    # 1b. assunto guardado para a call (28/12/2026, o 2x): a pergunta sai na DM, para a resposta ficar salva
    for l in novas:
        if re.match(r'\s*- \*\*(Para|Perguntar na|Ficam? para) (a )?call\b', l):
            erros.append(f'ASSUNTO DEIXADO PRA CALL (o 2x): "{l[:90]}". Ponha em "- **Próximas perguntas, na DM:**".')
    # 2. a hora dos títulos
    now = agora()
    for l in novas:
        m = re.match(r'## .*?\((\d{2})/(\d{2})/(\d{4})[^)]*?~?\s*(\d{1,2})h(\d{2})', l)
        if not m:
            m2 = re.match(r'## .*?\((\d{2})/(\d{2})/(\d{4})', l)
            if m2:
                dt = datetime.date(int(m2.group(3)), int(m2.group(2)), int(m2.group(1)))
                if dt > now.date():
                    erros.append(f'TÍTULO COM DATA NO FUTURO: "{l[:100]}"')
            continue
        dd, mm, aa, hh, mi = (int(x) for x in m.groups())
        try:
            t = datetime.datetime(aa, mm, dd, hh, mi)
        except ValueError:
            continue
        if t.date() > now.date():
            erros.append(f'TÍTULO COM DATA NO FUTURO: "{l[:100]}"')
        elif t.date() == now.date():
            dif = (t - now).total_seconds() / 60
            if dif > 10 or dif < -90:
                erros.append(f'HORA DO TÍTULO LONGE DO RELÓGIO ({now:%H}h{now:%M} em Brasília): "{l[:100]}". Rode o date e use a hora certa.')
    # 3. a leitura do Discord sem a lista de quem apareceu (24/12/2026; o aluno aprovou ler a ficha no lugar do CONTATOS inteiro
    # "com as 3 proteções"): o número da leitura no "Discord lido até" do CLAUDE.md só muda com o quem_apareceu.py feito e lido.
    num = lambda t: (re.search(r'Discord lido até \(a (\d+)ª leitura', t) or [0, ''])[1]
    try:
        novo = num(open(os.path.join(RAIZ, 'CLAUDE.md'), encoding='utf-8').read())
        velho = num(subprocess.run(['git', '-C', RAIZ, 'show', 'HEAD:CLAUDE.md'], capture_output=True, text=True).stdout)
        if novo and novo != velho:
            ap = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.apareceram.json')
            m = json.load(open(ap, encoding='utf-8')) if os.path.exists(ap) else {}
            recente = m.get('lido') and (now - datetime.datetime.strptime(m['lido'], '%Y-%m-%d %H:%M')).total_seconds() < 86400
            if not recente:
                erros.append(f'A {novo}ª LEITURA DO DISCORD SEM A LISTA DE QUEM APARECEU: rode o quem_apareceu.py com os .md desta leitura, leia o '
                             'apareceram.md inteiro e rode o --lido <código>.')
    except Exception as e:
        erros.append(f'não consegui conferir a lista de quem apareceu na leitura ({e})')
    if erros:
        print('TRAVA DO COMMIT DO CONTATOS (21/12/2026):\n- ' + '\n- '.join(erros), file=sys.stderr)
        return 2
    return 2 if envio else 0


if __name__ == '__main__':
    sys.exit(main())
