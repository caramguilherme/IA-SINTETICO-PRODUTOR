#!/usr/bin/env python3
"""Acha, numa conversa do Discord copiada e colada, as mensagens que vieram sem texto (20/12/2026; o aluno: "quando eu
mando uma conversa copiada e colada, vc consegue saber os momentos que tem o audio? que é geralmente onde nao vem a msg
da pessoa, mas vem o nome e horario").

Uso:  python3 -I ferramentas-painel/achar_audios.py conversa.txt

No copiar e colar do Discord, cada mensagem vem com o cabeçalho "Nome — 14:53" (ou "— ontem às 14:53", "— 17/12/2026
14:53"), às vezes com "[MVM]", e o texto embaixo. Um cabeçalho sem texto até o próximo é quase sempre um ÁUDIO (pode ser
também uma imagem, figurinha ou GIF, que também não vêm no texto). Uma linha só com a duração ("0:43") também é áudio.
Sai a lista com o nome e a hora de cada um, para o aluno baixar só esses e me mandar.
"""
import re
import sys

CAB = re.compile(r'^\s*(?:\d+\.\s*)?(?P<nome>[^\n—]{1,60}?)\s*(?:\[[^\]]*\])?\s*,?\s*—\s*(?P<hora>(?:ontem|hoje)?(?: às)?\s*\d{1,2}/\d{1,2}/\d{2,4}\s+\d{1,2}:\d{2}|(?:ontem|hoje)?(?: às)?\s*\d{1,2}:\d{2})\s*$', re.I)
DURACAO = re.compile(r'^\s*\d{1,2}:\d{2}\s*$')


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    L = open(sys.argv[1], encoding='utf-8').read().split('\n')
    cabs = [(i, CAB.match(l)) for i, l in enumerate(L)]
    cabs = [(i, m) for i, m in cabs if m]
    achados = []
    for k, (i, m) in enumerate(cabs):
        fim = cabs[k + 1][0] if k + 1 < len(cabs) else len(L)
        corpo = [l for l in L[i + 1:fim] if l.strip()]
        quem, hora = m.group('nome').strip(), m.group('hora').strip()
        if not corpo:
            achados.append((i + 1, quem, hora, 'sem texto: áudio (ou imagem, figurinha, GIF)'))
        elif all(DURACAO.match(l) for l in corpo):
            achados.append((i + 1, quem, hora, f'só a duração ({corpo[0].strip()}): áudio'))
    print(f'{len(cabs)} mensagens com cabeçalho; {len(achados)} sem texto:')
    for ln, quem, hora, o_que in achados:
        print(f'  linha {ln}: {quem}, {hora}: {o_que}')
    if not cabs:
        print('Nenhum cabeçalho "Nome — hora" achado: o texto colado veio em outro formato; ler à mão.')


if __name__ == '__main__':
    main()
