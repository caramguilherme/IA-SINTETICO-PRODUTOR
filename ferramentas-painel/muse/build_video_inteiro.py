#!/usr/bin/env python3
"""A mensagem do vídeo inteiro para o Muse, numa conversa só (17/12/2026; o jeito do Wendell Vieira: a imagem de
referência + a copy em takes de 10 s, a voz americana e a consistência no prompt, e "só pedir pra ele juntar no final e
entregar o vídeo pronto 100%"; o teste N4 (4) da FILA).

Uso:
    python3 -I ferramentas-painel/muse/build_video_inteiro.py <TAKES.txt> <SAIDA.md> "<descrição da cena, em inglês>"

O TAKES.txt é o mesmo do GS Focus Hub (uma fala por linha). A fala de cada clipe sai igual, palavra por palavra; a voz
sai do `ferramentas-painel/voz_consistencia.py` (a mesma de todo vídeo da Nora). O texto vai entre os marcadores
COLAR, para a conferência da regra 1.9b (o `conferir_fatos.py`, com o FONTES ao lado).
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(RAIZ, 'ferramentas-painel'))
import voz_consistencia as VC  # noqa: E402


def montar(takes, cena):
    n = len(takes)
    voz = VC.NORA.replace('VOICE CONSISTENCY (clip {clip} of {total}): ', '')
    linhas = [
        f'I am attaching 1 photo. Make 1 complete talking video of the woman in this photo: {n} clips of 10 seconds each, '
        f'one clip for each line below, in this order. When all {n} clips are ready, join them in order with straight cuts '
        f'into 1 final vertical 9:16 video and send me the final file.',
        '',
        f'If you can only make 6 clips per message, make them in order and I will reply "continue" until all {n} are done; '
        'then join them all into the final video.',
        '',
        'THE SAME IN EVERY CLIP:',
        f'- Start every clip from the attached photo: {cena}',
        '- She sits still and talks straight into the camera. Locked-off camera at her eye level, the same framing as the photo, '
        'her face large and sharp. Only small natural movements: blinking, a slight head tilt, the free hand moving a little.',
        '- She says exactly the line of that clip, word for word, in English. Nothing added, nothing removed, no extra words '
        'before or after, no repeated words. A short natural pause at the start of each clip.',
        '- No text, captions, subtitles, logos, numbers or stickers on screen. No music and no sound effects.',
        '',
        'VOICE (the same in every clip): ' + voz,
        '',
    ]
    for i, t in enumerate(takes, 1):
        linhas.append(f'CLIP {i}: "{t}"')
    return '\n'.join(linhas)


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    takes_arq, saida, cena = sys.argv[1], sys.argv[2], sys.argv[3]
    takes = [l.strip() for l in open(takes_arq, encoding='utf-8') if l.strip()]
    corpo = montar(takes, cena)
    txt = ('# A mensagem do vídeo inteiro para o Muse (gerada por `ferramentas-painel/muse/build_video_inteiro.py`)\n\n'
           f'Os takes: `{os.path.relpath(takes_arq, RAIZ)}` ({len(takes)} falas). Colar só o que está entre os marcadores.\n\n'
           '<!-- COLAR: início -->\n' + corpo + '\n<!-- COLAR: fim -->\n')
    open(saida, 'w', encoding='utf-8').write(txt)
    print(f'{saida}: {len(takes)} clipes, {len(corpo):,} caracteres')


if __name__ == '__main__':
    main()
