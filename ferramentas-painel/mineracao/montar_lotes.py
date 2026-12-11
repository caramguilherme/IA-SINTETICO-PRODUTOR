#!/usr/bin/env python3
"""Divide a lista de perfis do aluno em lotes e grava um prompt da extensão por lote.

Uso: python3 -I montar_lotes.py perfis.txt <pasta-de-saida> [--por 20]
perfis.txt: um perfil por linha (com ou sem @, ou o link do perfil); linhas repetidas saem.
Cada lote vira <pasta>/PROMPT-LOTE-NN.md, só com o texto para colar (o do PROMPT-EXTENSAO-CHROME.md,
conferido pela 1.9b), com o NN do lote e a lista no lugar do [COLE AQUI OS PERFIS].
"""
import pathlib, re, sys

AQUI = pathlib.Path(__file__).resolve().parent
args = sys.argv[1:]
por = 20
if '--por' in args:
    i = args.index('--por'); por = int(args[i + 1]); del args[i:i + 2]
lista, saida = pathlib.Path(args[0]), pathlib.Path(args[1])
modelo = (AQUI / 'PROMPT-EXTENSAO-CHROME.md').read_text()
ini, fim = '<!-- COLAR: início -->\n', '<!-- COLAR: fim -->'
texto = modelo[modelo.index(ini) + len(ini):modelo.index(fim)].rstrip('\n')
assert texto.count('[COLE AQUI OS PERFIS]') == 1 and texto.count('mineracao-lote-NN.md') == 1
perfis, vistos = [], set()
for linha in lista.read_text(encoding='utf-8').splitlines():
    s = linha.strip()
    m = re.search(r'instagram\.com/([A-Za-z0-9._]+)', s)
    s = (m.group(1) if m else s).lstrip('@').strip().strip('/')
    if not s or not re.fullmatch(r'[A-Za-z0-9._]+', s) or s.lower() in vistos:
        continue
    vistos.add(s.lower()); perfis.append(s)
saida.mkdir(parents=True, exist_ok=True)
lotes = [perfis[i:i + por] for i in range(0, len(perfis), por)]
for n, lote in enumerate(lotes, 1):
    nn = f'{n:02d}'
    t = texto.replace('[COLE AQUI OS PERFIS]', '\n'.join(lote)).replace('mineracao-lote-NN.md', f'mineracao-lote-{nn}.md')
    t = t.replace('Tarefa: juntar', f'Lote {nn} de {len(lotes):02d}. Tarefa: juntar', 1)
    (saida / f'PROMPT-LOTE-{nn}.md').write_text(t + '\n', encoding='utf-8')
print(f'{len(perfis)} perfis em {len(lotes)} lotes de até {por}: {saida}/PROMPT-LOTE-01.md ...')
