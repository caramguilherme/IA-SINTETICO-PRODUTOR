#!/usr/bin/env python3
"""As 2 travas automáticas da leitura do grupo do WhatsApp (23/12/2026; o aluno: "cria regras, travas, tudo que vc puder,
nao quero que vc cometa erros em nenhuma leitura do grupo de networking da appyon").

  trava_grupo.py commit     antes de todo "git commit": barra (exit 2) o LEIA.md de uma leitura sem o "PASSOU" do
                            ler_grupo.py com aquele conteúdo exato; telefone, login ou senha em qualquer arquivo da pasta;
                            e imagem que não foi liberada. O trabalho no meio (inventário e notas, sem o LEIA.md) sai.
  trava_grupo.py resposta   no fim de cada resposta: com uma leitura aberta, a resposta que fala do grupo só termina se
                            levar a linha "Placar da leitura: …" de agora (o que já foi lido e o que falta).

São chamadas pela trava_copy_commit.py e pela trava_aviso_hook.py, que já estão no .claude/settings.json.
"""
import importlib.util
import json
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))


def modulo(nome):
    s = importlib.util.spec_from_file_location(nome, os.path.join(AQUI, nome + '.py'))
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def leituras(g):
    if not os.path.isdir(g.BASE):
        return []
    return [os.path.join(g.BASE, d) for d in sorted(os.listdir(g.BASE)) if os.path.exists(os.path.join(g.BASE, d, 'inventario.json'))]


def commit(dados):
    if 'git commit' not in (dados.get('tool_input') or {}).get('command', ''):
        return ''
    g = modulo('ler_grupo')
    st = subprocess.run(['git', '-c', 'core.quotepath=off', 'status', '--porcelain', '-uall', '--', 'MATERIAIS-GRUPO-WPP-APPYON'], cwd=g.RAIZ,
                        capture_output=True, text=True, timeout=20).stdout
    if not st.strip():
        return ''
    erros = []
    for l in st.splitlines():
        if '/midia/' in l and l[:2].strip() != 'D':
            erros.append(f'{l[3:]}: a pasta midia/ (os originais, com os telefones) não vai para o git')
    for P in leituras(g):
        d = os.path.basename(P)
        if f'MATERIAIS-GRUPO-WPP-APPYON/{d}/' not in st:
            continue
        erros += [f'{d}: {x}' for x in g.vazou(P, g.abre(P))[:8]]
        if os.path.exists(os.path.join(P, 'LEIA.md')) and not g.fechada(P):
            erros.append(f'{d}/LEIA.md: sem o "PASSOU" do ler_grupo.py conferir (ou mudou depois dele). {g.placar(P)}')
    return ('TRAVA DO GRUPO DO WHATSAPP (23/12/2026):\n- ' + '\n- '.join(erros[:20])) if erros else ''


def resposta(dados):
    g = modulo('ler_grupo')
    abertas = [P for P in leituras(g) if not g.fechada(P)]
    if not abertas or not os.path.exists(dados.get('transcript_path') or ''):
        return ''
    t = modulo('trava_aviso_hook').texto_da_resposta(dados['transcript_path'])
    if not re.search(r'\bgrupo\b|whats|\bwpp\b', t, re.I):
        return ''
    pl = [g.placar(P) for P in abertas]
    if any(x in t.replace('*', '') for x in pl):
        return ''
    return ('TRAVA DO GRUPO DO WHATSAPP: a leitura de ' + ', '.join(os.path.basename(P) for P in abertas) + ' está aberta (sem o "PASSOU"). A resposta que '
            'fala do grupo leva a linha abaixo, igual, e não diz que li tudo:\n' + '\n'.join(pl))


if __name__ == '__main__':
    try:
        dados = json.load(sys.stdin)
    except ValueError:
        sys.exit(0)
    erro = {'commit': commit, 'resposta': resposta}[sys.argv[1]](dados)
    if erro:
        print(erro, file=sys.stderr)
        sys.exit(2)
