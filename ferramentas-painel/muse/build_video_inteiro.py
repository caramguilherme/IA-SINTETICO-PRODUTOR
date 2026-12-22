#!/usr/bin/env python3
"""A mensagem do vídeo inteiro para o Muse, depois da ativação do Vinicius B (17/12/2026; o teste N4 (4) da FILA).

O molde é o do `arquivo/paineis/scripts/dia-1112/muse_video_inteiro.py` (o modelo do Vinicius B de 11/12, que lia o painel),
agora lendo o TAKES do GS Focus Hub (os painéis saíram em 15/12), com as lições de 13/12 (o nora99):
  - os takes cheios de fala, sem segundos escritos (o aluno, 14/12: "sim, concordo, pq evita os suspiros e o tempo onde
    a avatar nao fala nada"): a fala inteira em blocos de até MAX_PALAVRAS, cortando no fim de frase ou na vírgula;
  - a ativação do Vinicius B antes, numa conversa nova (`MATERIAIS-MUSE/vinicius-b-video-inteiro-11-12/original/`);
  - o "222" falado como "two, two, two" (a regra 43 da ativação: o gerador fala "two" a mais com o dígito).

Uso:
    python3 -I ferramentas-painel/muse/build_video_inteiro.py <TAKES.txt> <SAIDA.md> <nome-do-first-frame> "<a cena e o objeto, em inglês>"
"""
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(RAIZ, 'ferramentas-painel'))
import voz_consistencia as VC  # noqa: E402

MAX_PALAVRAS = 25  # o aluno, 14/12: ~20 a 26 palavras por take; a ativação: ~23 a 25 palavras em 10 s


def falado(s):
    return re.sub(r'\b2 2 2\b|\b222\b', 'two, two, two', s)


def blocos(linhas):
    """Junta a fala inteira em blocos de até MAX_PALAVRAS, cortando no fim de uma frase (na vírgula só se a frase sozinha
    passa do máximo), para nenhum take ficar curto (a lição do nora99: take curto no tempo parado, o Muse baixa o objeto e
    repete palavras)."""
    texto = ' '.join(linhas)
    partes = []
    for frase in [f.strip() for f in re.split(r'(?<=[.?!])\s+', texto) if f.strip()]:
        if len(frase.split()) <= MAX_PALAVRAS:
            partes.append(frase)  # a frase inteira; a vírgula só quando a frase sozinha passa do máximo
        else:
            partes += [p.strip() for p in re.split(r'(?<=,)\s+', frase) if p.strip()]
    out, cur = [], []
    for p in partes:
        if cur and len(' '.join(cur + [p]).split()) > MAX_PALAVRAS:
            out.append(' '.join(cur))
            cur = []
        cur.append(p)
    if cur:
        if out and len(' '.join(cur).split()) < 10 and len(' '.join([out[-1]] + cur).split()) <= MAX_PALAVRAS + 3:
            out[-1] = ' '.join([out[-1]] + cur)
        else:
            out.append(' '.join(cur))
    return out


def montar(linhas, frame, cena):
    bs = [falado(b) for b in blocos(linhas)]
    total = sum(len(b.split()) for b in bs)
    voz = VC.NORA.replace('VOICE CONSISTENCY (clip {clip} of {total}): ', '')
    L = ['Character: the woman in the attached image.',
         f'First Frame: the attached image ({frame}), the first frame of EVERY take.',
         'Language: American English.',
         f'Output: one complete vertical 9:16 video with all {len(bs)} takes in order, assembled into one file.',
         '',
         '## LOCKS',
         '',
         'SCENE, CHARACTER, HAND & OBJECT LOCK',
         '',
         'Use the attached image as the first frame of every take, never a frame from another take. Keep the woman, the room, '
         'the objects, the light and the framing exactly as in the attached image. Her hands keep the objects exactly as the '
         'first frame shows them: nothing is picked up, put down, thrown, folded, flipped or passed to the other hand, and no '
         'object appears or disappears.',
         '',
         cena,
         '',
         'EYE & GAZE LOCK',
         '',
         'Keep her hazel-brown eyes, the same in every take, never blue or gray, with coordinated pupils, natural blinking and '
         'eye contact with the lens.',
         '',
         'VOICE LOCK (the same in every take; include it verbatim in every take generation)',
         '',
         voz + ' No audible breaths, no sighs.',
         '',
         '## PERFORMANCE DIRECTION',
         '',
         'Start speaking on the first frame of every take. Expression comes from her face, eyebrows, eyes and small head '
         'movements. No prolonged breathing, no sighs, no silence before the first word, no padding. Viewer instructions '
         '(like, save, share, comment, follow) are spoken, never acted out. Numbers and dates are spoken as words exactly as '
         'written.',
         '',
         '## DIALOGUE BLOCKS',
         '',
         f'Total spoken words: {total}. Blocks: {len(bs)}. Only the SPOKEN TEXT is spoken, word for word, each word once.',
         '']
    for i, b in enumerate(bs, 1):
        L += [f'T{i:02d} | {len(b.split())} words' + (f' | continues from T{i - 1:02d}' if i > 1 else ''),
              'SPOKEN TEXT (verbatim, ONLY this is spoken, word for word):',
              f'"{b}"',
              '']
    L += ['## NEGATIVE CONSTRAINTS',
          '',
          'No change of face, hair, clothes, room or objects; no word changed, added, skipped or repeated; no sighs or audible '
          'breaths; no extra fingers; no object appearing, vanishing or changing hands; no zoom, cuts or reframing inside a '
          'take; no music, captions, subtitles or graphics.',
          '',
          '## EXECUTION & DELIVERY',
          '',
          'PROBE TAKE: generate T01 first. If it works, continue on your own through all takes, without asking for my approval '
          'between them. If a take is refused, do not rewrite it: tell me which one and wait. On a weekly or daily video limit '
          'you cannot get past, stop, keep what is done and tell me how many takes were made.',
          '',
          'ASSEMBLY: trim only the head and the tail of each take, keeping every spoken word; no cuts inside a take. Join the '
          'takes in the order above into one file, with one loudness normalization on the final file only.',
          '',
          f'CHECK: transcribe the assembled video and compare every spoken word with the {total} words of the blocks above. '
          'Regenerate only a block whose words came out wrong. Small visual drifts are fine: do not regenerate for them.',
          '',
          f'DELIVERY: one assembled MP4 with the same name as the first frame ({os.path.splitext(frame)[0]}.mp4).']
    return '\n'.join(L), len(bs), total


def main():
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    takes_arq, saida, frame, cena = sys.argv[1:5]
    linhas = [l.strip() for l in open(takes_arq, encoding='utf-8') if l.strip()]
    corpo, n, total = montar(linhas, frame, cena)
    txt = ('# A mensagem do vídeo inteiro para o Muse (gerada por `ferramentas-painel/muse/build_video_inteiro.py`)\n\n'
           f'Os takes: `{os.path.relpath(takes_arq, RAIZ)}` ({len(linhas)} linhas, juntas em {n} blocos, {total} palavras). '
           'Antes, numa conversa nova do Muse, a ativação do Vinicius B e a entrevista (`ATIVACAO-MUSE-RESPOSTAS.md`). '
           'Colar só o que está entre os marcadores.\n\n'
           '<!-- COLAR: início -->\n' + corpo + '\n<!-- COLAR: fim -->\n')
    open(saida, 'w', encoding='utf-8').write(txt)
    print(f'{saida}: {len(linhas)} linhas → {n} blocos, {total} palavras')


if __name__ == '__main__':
    main()
