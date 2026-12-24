#!/usr/bin/env python3
"""A trava do aviso, automática (20/12/2026; o aluno: "e como eu sei que vc vai seguir a regra? o que da pra fazer pra
isso ser corrigido? criar outra trava?").

Roda sozinha pelo hook Stop do Claude Code (.claude/settings.json), no fim de cada resposta minha. Lê, no transcript, o
que eu escrevi ao aluno nesta resposta; se tiver palavra de aviso ("não pode", "cuidado", "risco", "evite", "não
recomendo", "fica de fora", "nunca"…) e o conferir_aviso.py NÃO tiver rodado nos últimos 30 minutos, a resposta não
termina (exit 2) e eu recebo a ordem de rodar o conferir_aviso.py e ler o que ele achar antes de manter o aviso.
A marca de "rodou" é gravada pelo próprio conferir_aviso.py em ferramentas-painel/fichas/.ultimo_aviso.

Desde 23/12/2026 chama também a trava do grupo do WhatsApp (trava_grupo.py resposta), antes da do aviso.
Teste: echo '{"transcript_path": "<arquivo .jsonl>"}' | python3 -I ferramentas-painel/trava_aviso_hook.py
"""
import json
import os
import re
import subprocess
import sys
import time
import unicodedata

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
MARCA = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.ultimo_aviso')
JANELA = 30 * 60
AVISO = re.compile(r'\b(nao pode|nao podem|cuidado|risco|riscos|arriscad[oa]|evite|evitem|evitar|nao recomendo|'
                   r'nao recomendaria|fica de fora|ficam de fora|nunca|perigos[oa])\b')


def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def texto_da_resposta(caminho):
    """O texto que escrevi depois da última mensagem do aluno (sem os resultados de ferramenta)."""
    partes = []
    for linha in open(caminho, encoding='utf-8', errors='ignore'):
        try:
            e = json.loads(linha)
        except ValueError:
            continue
        msg = e.get('message') or {}
        papel = msg.get('role') or e.get('type')
        cont = msg.get('content')
        if papel == 'user':
            de_verdade = isinstance(cont, str) or (isinstance(cont, list) and any(
                isinstance(b, dict) and b.get('type') == 'text' for b in cont))
            if de_verdade and not e.get('isMeta'):
                partes = []
        elif papel == 'assistant' and isinstance(cont, list):
            partes += [b.get('text', '') for b in cont if isinstance(b, dict) and b.get('type') == 'text']
    return '\n'.join(partes)


def main():
    try:
        dados = json.load(sys.stdin)
    except ValueError:
        sys.exit(0)
    caminho = dados.get('transcript_path') or ''
    if not os.path.exists(caminho):
        sys.exit(0)
    g = subprocess.run([sys.executable, '-I', os.path.join(RAIZ, 'ferramentas-painel', 'trava_grupo.py'), 'resposta'], input=json.dumps(dados),
                       capture_output=True, text=True, timeout=25)
    if g.returncode == 2:
        print(g.stderr, file=sys.stderr)
        sys.exit(2)
    # as travas da resposta (24/12/2026; o aluno: "Fazer as 6 travas"): a busca antes de perguntar ou sugerir, o link e o que falta contar
    try:
        import importlib.util
        s = importlib.util.spec_from_file_location('trava_resposta', os.path.join(RAIZ, 'ferramentas-painel', 'trava_resposta.py'))
        tr = importlib.util.module_from_spec(s)
        s.loader.exec_module(tr)
        erro = tr.conferir(dados)
    except Exception as e:
        erro = '' if dados.get('stop_hook_active') else f'a trava_resposta.py deu erro ({type(e).__name__}: {e}): consertar'
    if erro:
        print(erro, file=sys.stderr)
        sys.exit(2)
    txt = norm(texto_da_resposta(caminho))
    achados = sorted(set(m.group(0) for m in AVISO.finditer(txt)))
    if not achados:
        sys.exit(0)
    if os.path.exists(MARCA) and time.time() - os.path.getmtime(MARCA) < JANELA:
        sys.exit(0)
    print('TRAVA DO AVISO (item 0b do CLAUDE.md): a resposta tem palavra de aviso (' + ', '.join(achados) + ') e o '
          'conferir_aviso.py não rodou nos últimos 30 minutos. Antes de terminar: rode '
          'python3 -I ferramentas-painel/conferir_aviso.py <2 ou mais termos do assunto>, leia o que ele acha (as decisões '
          'do aluno, os professores no Discord, as aulas) e, se um professor ou o aluno liberou o ponto, tire o aviso da '
          'resposta; se ninguém disse nada, diga que é opinião sua, sem fonte. Se a palavra só aparece citando o aluno ou '
          'uma regra, rode assim mesmo com os termos do assunto e siga.', file=sys.stderr)
    sys.exit(2)


if __name__ == '__main__':
    main()
