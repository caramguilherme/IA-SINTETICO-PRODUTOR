#!/usr/bin/env python3
"""A trava do commit da copy (22/12/2026; o aluno: "aprovado a trava da copy").

Roda sozinha pelo hook PreToolUse do Claude Code (.claude/settings.json) antes de todo comando Bash que tenha
"git commit". Barra (exit 2) se um `copy-ia/<AAAA-MM-DD>-…/TAKES-GS-FOCUS-HUB.txt` de 22/12/2026 em diante, novo ou
mudado (git status), não tiver ao lado o `CONFERIDO.json` do `conferir_copy.py` com a impressão daqueles takes exatos
(a copy mudou depois da conferência, ou nunca foi conferida). As pastas de antes de 22/12 ficam como estão.
Desde 24/12/2026 barra também a Ideia visual, num .md de copy-ia, que não esteja num ASSISTIDO.json (o assistir_viral.py: o viral inteiro visto).
Desde 30/12/2026 a copy nova só passa com a leitura obrigatória inteira nas últimas 24 h (o lido_inteiro.py copy).
Desde 23/12/2026 chama também a trava do grupo do WhatsApp (trava_grupo.py commit).
Teste: echo '{"tool_input": {"command": "git commit -m x"}}' | python3 -I ferramentas-painel/trava_copy_commit.py
"""
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DESDE = '2026-12-22'


def main():
    try:
        d = json.load(sys.stdin)
    except Exception:
        return 0
    cmd = (d.get('tool_input') or {}).get('command', '')
    if 'git commit' not in cmd:
        return 0
    try:
        st = subprocess.run(['git', 'status', '--porcelain', '-uall', '--', 'copy-ia'], cwd=RAIZ,
                            capture_output=True, text=True, timeout=20).stdout
    except Exception:
        return 0
    erros = []
    for l in st.splitlines():
        caminho = l[3:].strip().strip('"')
        if ' -> ' in caminho:
            caminho = caminho.split(' -> ', 1)[1]
        v = re.match(r'copy-ia/(\d{4}-\d{2}-\d{2})-[^/]+/.+\.md$', caminho)
        if v and v.group(1) >= '2026-12-24' and l[:2].strip() != 'D':
            s = importlib.util.spec_from_file_location('assistir_viral', os.path.join(RAIZ, 'ferramentas-painel', 'assistir_viral.py'))
            av = importlib.util.module_from_spec(s); s.loader.exec_module(av)
            for x in av.sem_conferir(open(os.path.join(RAIZ, caminho), encoding='utf-8').read()):
                erros.append(f'{caminho}: a Ideia visual "{x[:60]}…" sem o viral inteiro assistido (assistir_viral.py)')
        m = re.match(r'copy-ia/(\d{4}-\d{2}-\d{2})-[^/]+/TAKES-GS-FOCUS-HUB\.txt$', caminho)
        if not m or m.group(1) < DESDE or l[:2].strip() == 'D':
            continue
        arq = os.path.join(RAIZ, caminho)
        sha = hashlib.sha1(open(arq, 'rb').read()).hexdigest()
        conf = os.path.join(os.path.dirname(arq), 'CONFERIDO.json')
        if l[:2].strip() in ('??', 'A'):  # 30/12/2026: copy nova só com a leitura obrigatória provada pelo registro da sessão
            try:
                s = importlib.util.spec_from_file_location('lido_inteiro', os.path.join(RAIZ, 'ferramentas-painel', 'lido_inteiro.py'))
                li = importlib.util.module_from_spec(s); s.loader.exec_module(li)
                falta = li.falta(li.da_copy(), d.get('transcript_path') or '', horas=24)
            except Exception as e:  # a trava que quebra tem de parar o commit, e não deixar passar
                falta = [f'a conferência deu erro ({e!r}); olhar antes do commit']
            erros += [f'A LEITURA OBRIGATÓRIA DA COPY: {x}' for x in falta]
        if not os.path.exists(conf):
            erros.append(f'{caminho}: sem o CONFERIDO.json (rode o conferir_copy.py e leia o "passou")')
            continue
        try:
            marca = json.load(open(conf, encoding='utf-8')).get('takes_sha1')
        except Exception:
            marca = None
        if marca != sha:
            erros.append(f'{caminho}: os takes mudaram depois da conferência (rode o conferir_copy.py de novo)')
    if erros:
        print('TRAVA DO COMMIT DA COPY (22/12/2026):\n- ' + '\n- '.join(erros), file=sys.stderr)
    g = subprocess.run([sys.executable, '-I', os.path.join(RAIZ, 'ferramentas-painel', 'trava_grupo.py'), 'commit'], input=json.dumps(d),
                       capture_output=True, text=True, timeout=25)
    if g.returncode:
        print(g.stderr or 'TRAVA DO GRUPO: a trava_grupo.py deu erro; olhar antes do commit.', file=sys.stderr)
    return 2 if erros or g.returncode else 0


if __name__ == '__main__':
    sys.exit(main())
