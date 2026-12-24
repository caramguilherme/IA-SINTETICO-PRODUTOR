#!/usr/bin/env python3
"""O que contar ao aluno de cada leitura do Discord (24/12/2026, a trava 3 das 6; o aluno, em 23/12: "Você não comentou nada comigo…
Eu pedi para você falar tudo para mim").

  python3 -I ferramentas-painel/contar_leitura.py preparar HISTORICO-DISCORD/*_<período>.md
      acha tudo o que chegou de documento, link, prompt, configuração, print, mensagem longa e resposta ao aluno, e escreve o
      HISTORICO-DISCORD/CONTAR_<período>.md, com uma linha por item. No fim de cada linha, depois da seta, eu escrevo um destes:
        CONTA: <o que é, se serve ou não para a Nora e por quê>       (vai para a resposta; documento, link e prompt são sempre CONTA)
        JÁ SEI: <onde já está no projeto>        NADA: <por que não vale contar>
  python3 -I ferramentas-painel/contar_leitura.py conferir HISTORICO-DISCORD/CONTAR_<período>.md
      para se um item ficou sem resposta ou sumiu. Passou: o commit da leitura é liberado e os CONTA ficam pendentes até aparecerem,
      um por um, na resposta ao aluno (a trava_resposta.py).
"""
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import conferir_volta as V  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHAS = os.path.join(RAIZ, 'ferramentas-painel', 'fichas')
FORA = ('resumo-', 'PROMPT-', 'PARA-A-', 'LEIA', 'CONTAR_')
SEMPRE = ('documento', 'link', 'prompt')


def itens(arqs):
    out = []
    for f in sorted(arqs):
        dia = ''
        for bl in re.split(r'\n(?=\*\*\d\dh\d\d\s·\s|## \d\d/\d\d)', open(f, encoding='utf-8', errors='ignore').read()):
            if bl.startswith('## '):
                dia = bl[3:8]
                continue
            m = re.match(r'\*\*(\d\dh\d\d)\s·\s([^*]+)\*\*\n(.*)', bl, re.S)
            if not m or V.e_o_aluno(m.group(2)):
                continue
            h, a, t = m.group(1), re.sub(r'\[[^\]]*\]', '', m.group(2)).strip(' ,'), m.group(3)
            corpo = '\n'.join(l for l in t.split('\n') if not l.startswith('>')).strip()
            dela = '\n'.join(l for l in corpo.split('\n') if not l.startswith('Imagem:'))
            tp = []
            if re.search(r'(?im)^anexo:|\.(pdf|docx?|zip|xlsx?|txt)\b', corpo):
                tp.append('documento')
            if re.search(r'https?://(?!tenor\.|\S*giphy|media\.)', dela):
                tp.append('link')
            if len(dela) >= 250 and re.search(r'(?i)\bprompt|passo a passo|configura|tutorial', dela):
                tp.append('prompt')
            if re.search(r'(?m)^Imagem:', corpo):
                tp.append('print')
            if len(dela) >= 400 and 'prompt' not in tp:
                tp.append('mensagem longa')
            if any(V.e_o_aluno(x) or 'guilherme [mvm]' in x.lower() for x in re.findall(r'(?m)^>.*?@([^\n:]{3,30})', t)):
                tp.append('resposta ao aluno')
            if tp:
                out.append({'onde': os.path.basename(f).split('_')[0], 'quando': f'{dia} {h}', 'quem': a, 'tipos': tp, 'trecho': re.sub(r'\s+', ' ', corpo)[:170]})
    return out


def cabeca(k, i):
    return f'- **C{k:02d}** · {i["onde"]} · {i["quando"]} · {i["quem"]} · {", ".join(i["tipos"])} · "{i["trecho"].replace("→", "-")}" → '


def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ('preparar', 'conferir'):
        sys.exit(__doc__)
    if a[0] == 'preparar':
        arqs = [f for f in a[1:] if not os.path.basename(f).startswith(FORA)]
        m = re.search(r'_(\d\d-\d\d[^/]*)\.md$', arqs[0]) if arqs else None
        if not m:
            sys.exit('não achei os .md da leitura')
        dest = os.path.join(RAIZ, 'HISTORICO-DISCORD', f'CONTAR_{m.group(1)}.md')
        if os.path.exists(dest):
            sys.exit(f'{dest} já existe: preencha e rode o conferir')
        its = itens(arqs)
        open(dest, 'w', encoding='utf-8').write('# O que contar ao aluno desta leitura\n\nArquivos: ' + ', '.join(sorted(os.path.basename(f) for f in arqs)) + '\n\n'
                                                + '\n'.join(cabeca(k, i) for k, i in enumerate(its, 1)) + '\n')
        print(f'{len(its)} itens → {dest}')
        return
    t = open(a[1], encoding='utf-8').read()
    arqs = [os.path.join(RAIZ, 'HISTORICO-DISCORD', x.strip()) for x in re.search(r'(?m)^Arquivos: (.*)$', t).group(1).split(',')]
    its, erros, contar = itens(arqs), [], []
    for k, i in enumerate(its, 1):
        cab = cabeca(k, i)
        l = next((x for x in t.split('\n') if x.startswith(cab.rstrip())), None)
        if l is None:
            erros.append(f'C{k:02d} ({i["quem"]}, {i["quando"]}) sumiu ou mudou')
            continue
        r = l[len(cab.rstrip()):].strip()
        m = re.match(r'(CONTA|JÁ SEI|NADA): (.{20,})$', r)
        if not m:
            erros.append(f'C{k:02d} ({i["quem"]}, {i["quando"]}; {", ".join(i["tipos"])}): falta "CONTA:", "JÁ SEI:" ou "NADA:" com o porquê')
        elif m.group(1) != 'CONTA' and set(i['tipos']) & set(SEMPRE):
            erros.append(f'C{k:02d} ({i["quem"]}): {", ".join(i["tipos"])} é sempre CONTA, também quando não serve (o aluno, 23/12)')
        elif m.group(1) == 'CONTA':
            contar.append({'chave': i['quem'], 'o_que': m.group(2)[:160], 'de': os.path.basename(a[1])})
    if erros:
        sys.exit('FALTA:\n- ' + '\n- '.join(erros))
    os.makedirs(FICHAS, exist_ok=True)
    p = os.path.join(FICHAS, '.a_contar.json')
    velho = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else []
    if contar:
        json.dump(velho + [c for c in contar if c not in velho], open(p, 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump({'quando': V.agora_brt().strftime('%Y-%m-%d %H:%M'), 'arquivo': os.path.basename(a[1])}, open(os.path.join(FICHAS, '.contar.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'PASSOU: {len(its)} itens. NA RESPOSTA AO ALUNO, contar {len(contar)}:')
    for c in contar:
        print(f'- {c["chave"]}: {c["o_que"]}')


if __name__ == '__main__':
    main()
