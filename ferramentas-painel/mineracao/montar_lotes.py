#!/usr/bin/env python3
"""Divide a lista de perfis do aluno em lotes e grava um prompt da extensão por lote.

Uso: python3 -I montar_lotes.py perfis.txt <pasta-de-saida> [--por 20 | --unico]
--unico (24/12/2026, o aluno: "vai ser um prompt só, com todos os perfis"): um PROMPT-UNICO.md com a lista inteira, que manda a
extensão salvar um arquivo a cada 25 perfis (mineracao-lote-01.md, 02…): se ela parar no meio, o que já foi feito está salvo.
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
unico = '--unico' in args
args = [a for a in args if a != '--unico']
lista, saida = pathlib.Path(args[0]), pathlib.Path(args[1])
modelo = (AQUI / 'PROMPT-EXTENSAO-CHROME.md').read_text()
ini, fim = '<!-- COLAR: início -->\n', '<!-- COLAR: fim -->'
texto = modelo[modelo.index(ini) + len(ini):modelo.index(fim)].rstrip('\n')
assert texto.count('[COLE AQUI OS PERFIS]') == 1 and texto.count('mineracao-lote-NN.md') == 1
base_fontes = (AQUI / 'PROMPT-EXTENSAO-CHROME-FONTES.md').read_text()
perfis, vistos = [], set()
for linha in lista.read_text(encoding='utf-8').splitlines():
    s = linha.strip()
    m = re.search(r'instagram\.com/([A-Za-z0-9._]+)', s)
    s = (m.group(1) if m else s).lstrip('@').strip().strip('/')
    if not s or not re.fullmatch(r'[A-Za-z0-9._]+', s) or s.lower() in vistos:
        continue
    vistos.add(s.lower()); perfis.append(s)
saida.mkdir(parents=True, exist_ok=True)
PARTE = 25  # quantos perfis por arquivo no prompt único
if unico: por = max(1, len(perfis))
lotes = [perfis[i:i + por] for i in range(0, len(perfis), por)]
TROCAS = [  # do prompt em lotes para o único: (o texto do modelo, o texto novo)
    ('pare na hora, entregue a tabela do que já fez e diga em que perfil parou.',
     'pare na hora, entregue o arquivo com o que já fez e diga em que perfil parou.'),
    ('No fim, entregue tudo num arquivo markdown chamado mineracao-lote-NN.md, com uma tabela de texto',
     f'A cada {PARTE} perfis, entregue um arquivo markdown e siga para os próximos sem esperar resposta: mineracao-lote-01.md com os {PARTE} primeiros perfis, '
     f'mineracao-lote-02.md com os {PARTE} seguintes, e assim até o último perfil da lista. Cada arquivo traz só os perfis dele. '
     'Se a conversa parar no meio, eu escrevo "continue": siga do primeiro perfil que ainda não está em nenhum arquivo entregue, sem repetir os outros. '
     'Cada arquivo tem uma tabela de texto'),
]
if unico:
    f, t = base_fontes, texto
    for a, b in TROCAS:
        assert t.count(a) == 1 and f.count(a) == 1, a
        t, f = t.replace(a, b), f.replace(a, b)
    a = 'Tarefa: juntar os números dos Reels recentes de uma lista de perfis do Instagram. Só leitura.'
    b = b_tarefa = f'{a} São {len(perfis)} perfis, todos nesta conversa.'
    t, f = t.replace(a, b, 1), f.replace(f'doc: {a}', f'doc: {b}', 1)
    a = ' (um por linha; se a lista estiver vazia, abra o meu perfil, clique em "Seguindo" e use os 20 primeiros):'
    t, f = t.replace(a, ' (um por linha):', 1), f.replace(a, ' (um por linha):', 1)
    f = f.replace('doc: [COLE AQUI OS PERFIS]\n', ''.join(f'doc: {h}\n' for h in perfis) + f'fonte: {lista.as_posix()}\n' + ''.join(f'trecho: {h}\n' for h in perfis)
                  )
    conta = f'fonte: {lista.as_posix()}\nocorrencias: {lista.as_posix()} || (?m)^[A-Za-z0-9._]+$ = {len(perfis)}\n'
    f = f.replace(f'doc: {b_tarefa}\n', f'doc: {b_tarefa}\n{conta}', 1)
    x = 'conta;seguidores;normal_12;link'
    f = f.replace(f'doc: {x}', f'fonte: {AQUI.name}/montar_lotes.py\ntrecho: PARTE = {PARTE}  # quantos perfis por arquivo no prompt único\ndoc: {x}'.replace(AQUI.name, 'ferramentas-painel/mineracao'), 1)
    f = f.replace('o lote de 20 é meu.', 'e, em 24/12/2026: "vai ser um prompt só, com todos os perfis"; o arquivo a cada 25 é meu, para não perder tudo se a conversa parar.')
    t = t.replace('[COLE AQUI OS PERFIS]', '\n'.join(perfis))
    (saida / 'PROMPT-UNICO.md').write_text('<!-- COLAR: início -->\n' + t + '\n<!-- COLAR: fim -->\n', encoding='utf-8')
    (saida / 'PROMPT-UNICO-FONTES.md').write_text(f, encoding='utf-8')
    print(f'{len(perfis)} perfis num prompt só, {-(-len(perfis) // PARTE)} arquivos de volta: {saida}/PROMPT-UNICO.md'); sys.exit()
for n, lote in enumerate(lotes, 1):
    nn = f'{n:02d}'
    t = texto.replace('[COLE AQUI OS PERFIS]', '\n'.join(lote)).replace('mineracao-lote-NN.md', f'mineracao-lote-{nn}.md')
    t = t.replace('Tarefa: juntar', f'Lote {nn} de {len(lotes):02d}. Tarefa: juntar', 1)
    (saida / f'PROMPT-LOTE-{nn}.md').write_text('<!-- COLAR: início -->\n' + t + '\n<!-- COLAR: fim -->\n', encoding='utf-8')
    # o arquivo de conferência da 1.9b de cada lote: o do modelo, com o lote e a lista
    f = base_fontes.replace('pedido: Tarefa: || FIM', 'pedido: Lote || FIM')
    f = f.replace('doc: Tarefa: juntar', f'doc: Lote {nn} de {len(lotes):02d}. Tarefa: juntar', 1)
    f = f.replace('pedido: o aluno, 11/12 ~17h55: "entrar em cada perfil',
                  f'pedido: Lote {nn} de {len(lotes):02d} (o número deste lote e o total de lotes)\npedido: o aluno, 11/12 ~17h55: "entrar em cada perfil', 1)
    f = f.replace('doc: [COLE AQUI OS PERFIS]\n', ''.join(f'doc: {h}\n' for h in lote)
                  + f'fonte: {lista.as_posix()}\n' + ''.join(f'trecho: {h}\n' for h in lote))
    f = f.replace('mineracao-lote-NN.md', f'mineracao-lote-{nn}.md')
    f = f.replace('com uma tabela de texto', 'com uma tabela de texto', 1)
    (saida / f'PROMPT-LOTE-{nn}-FONTES.md').write_text(f, encoding='utf-8')
print(f'{len(perfis)} perfis em {len(lotes)} lotes de até {por}: {saida}/PROMPT-LOTE-01.md ...')
