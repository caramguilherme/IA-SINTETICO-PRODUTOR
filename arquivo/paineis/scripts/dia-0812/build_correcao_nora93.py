# 10/12: as mensagens de correção dos takes do nora93 que o Muse errou (conferidos quadro a quadro; BIBLIOTECA-DE-TAKES.md, "## nora93").
# Parte das 3 mensagens de nora93-sem-central.html (as mesmas regras, a cena e a voz) e troca só a lista de takes e o MOVEMENT de cada um.
import re, html, pathlib
R = pathlib.Path(__file__).resolve().parents[4]
src = (R / 'arquivo/paineis/scripts/dia-0812/nora93-sem-central.html').read_text()
B = [html.unescape(b) for b in re.findall(r'<pre[^>]*>(.*?)</pre>', src, re.S)]
assert len(B) == 3

def partes(b):
    i = b.index('FOR EVERY PROMPT BELOW:'); j = b.index('\n\nPrompt 1 (')
    comum = b[i:j]
    ps = {}
    for m in re.finditer(r'Prompt \d+ \((d0812-oracao-[^)]+)\):\n(.*?)(?=\n\nPrompt \d+ \(|\Z)', b[j:], re.S):
        ps[m.group(1)] = m.group(2).strip()
    return comum, ps

FOOL = ('The Fool (the classic Fool design with a young traveler at the edge of a cliff holding a white rose and a small bundle on a stick, under a '
        'yellow sky)')
TOWER = ('The Tower (the classic Tower design with a gray stone tower on a rocky peak struck by lightning, with no people)')
BASE = ('Throughout the whole clip the camera stays static about one meter in front of her with an unchanged framing; she stays kneeling upright on the '
        'wood floor; ')
FIM = ('; from the end of the final sentence of the take until the clip ends she keeps her lips closed and silent; no zoom and no cuts, each hand has '
       'exactly five fingers.')
NAO_TOCA = ('her hands stay pressed together in prayer at heart height for the WHOLE clip and never move down toward the floor; she never touches, lifts, '
            'turns, slides or moves any card: the three cards stay exactly as they are in the attached image from the first frame to the last, untouched')
MOV = {
    'd0812-oracao-T02-tres-cartas': BASE + NAO_TOCA + ', all three face down; she only lowers her eyes to the cards and raises them back to the lens' + FIM,
    'd0812-oracao-T05-acordar-a-noite': BASE + NAO_TOCA + ': the left card stays face up showing ' + FOOL + ', and the middle and right cards stay face down; '
        'she closes her eyes for a moment, then opens them and looks into the lens' + FIM,
    'd0812-oracao-T06-nada-para-acreditar': BASE + 'her hands stay pressed together in prayer while she speaks. As she says the last words, she lowers only her '
        'right hand to the MIDDLE card, which is face down. The LEFT card is ' + FOOL + ', already face up: she never touches it, and it stays face up in '
        'its place, unchanged, for the whole clip. With her fingertips under the long edge of the middle card, she flips it over in place like turning '
        'the page of a book: its other edge stays on the floor the whole time, the card never rises more than a few centimeters, it is never lifted '
        'toward the camera and it never leaves its spot; it lands face up in the very same middle spot showing ' + TOWER + '. Then her hand goes back '
        'to prayer. At the end: the left card is The Fool face up, the middle card is The Tower face up and the right card is still face down; there is '
        'only one Fool card and one Tower card, no card changes its picture, and the card backs stay plain dark navy blue with a thin gold border' + FIM,
}
LOCK_C = (' The two face-up cards never change: the left card is always ' + FOOL + ' and never turns into another card (never The Magician, never a '
          'knight), and the middle card is always ' + TOWER + '; the right card stays face down; she never touches any card.')
for k in ('d0812-oracao-T07-desejo-acordar', 'd0812-oracao-T08-cta-story', 'd0812-oracao-T10-FACE-1o-comentario', 'd0812-oracao-T09-FACE-comente-amen'):
    MOV[k] = None   # o MOVEMENT do painel + a trava das cartas

GRUPOS = [  # (índice da mensagem de origem, imagem, takes, obrigatório?)
    (0, 'd0812-oracao-IMG (as 3 cartas viradas para baixo)', ['d0812-oracao-T02-tres-cartas'], True),
    (1, 'd0812-oracao-IMG-B (só a 1ª virada, The Fool)', ['d0812-oracao-T05-acordar-a-noite', 'd0812-oracao-T06-nada-para-acreditar'], True),
    (2, 'd0812-oracao-IMG-C (The Fool e The Tower viradas)', ['d0812-oracao-T07-desejo-acordar', 'd0812-oracao-T08-cta-story',
                                                              'd0812-oracao-T10-FACE-1o-comentario', 'd0812-oracao-T09-FACE-comente-amen'], False),
]

def msg(gi):
    o, img, ks, _ = GRUPOS[gi]
    comum, ps = partes(B[o])
    nomes = list(ps)
    sel = [k for k in nomes if any(k.startswith(x) for x in ks)]
    assert len(sel) == len(ks), (ks, nomes)
    cab = ('Follow everything exactly: the spoken dialogue word for word, the voice, the movement, the camera, the audio and the continuity. These are '
           'NEW versions of clips that came out wrong, so follow the MOVEMENT of each Prompt exactly. Generate each "Prompt N" as one separate vertical 9:16 '
           'video clip of 10 seconds or less, in order, without asking for my approval between them, using the attached image as the first frame of '
           'every clip (never a frame from another clip). Apply our permanent rules and NORA_VOICE_LOCK. Name each clip with exactly this file name: '
           + ', '.join(f'Prompt {i} = {k}' for i, k in enumerate(sel, 1)) + '. Each clip says only the words of its own Prompt, once. No sighs, no '
           'audible breaths between sentences, no breathy sounds before the first word: she starts speaking on the first frame. Her lips are perfectly '
           'synced to every word.\n\n')
    corpo = []
    for i, k in enumerate(sel, 1):
        p = ps[k]
        m = re.search(r'MOVEMENT: .*?(?=\nVOICE CONSISTENCY)', p, re.S)
        novo = MOV[k] if MOV[k] else (m.group(0)[len('MOVEMENT: '):].rstrip() + LOCK_C)
        p = p[:m.start()] + 'MOVEMENT: ' + novo + p[m.end():]
        p = re.sub(r'\(clip \d+ of \d+\)', f'(clip {i} of {len(sel)})', p)
        corpo.append(f'Prompt {i} ({k}):\n{p}')
    comum = comum.replace('real breathing, natural micro-pauses', 'natural micro-pauses that stay completely silent (no sighs, no audible breaths, no breathy sounds before, between or after the sentences)')
    assert 'breathing' not in comum
    return img, cab + comum + '\n\n' + '\n\n'.join(corpo)

secs = []
for gi, (o, img, ks, obrig) in enumerate(GRUPOS):
    im, t = msg(gi)
    tit = ('OBRIGATÓRIO' if obrig else 'OPCIONAL') + f' · anexe a {im} · ' + ', '.join(k.split('-')[2] for k in ks)
    secs.append((tit, t))
H = ['<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
     '<title>nora93: correção dos takes</title><style>body{font-family:system-ui,sans-serif;max-width:860px;margin:24px auto;padding:0 16px;color:#1d1d1f;'
     'line-height:1.5}h1{font-size:22px}h2{font-size:17px;margin-top:28px}pre{white-space:pre-wrap;background:#f5f5f7;border:1px solid #ddd;border-radius:8px;'
     'padding:12px;font-size:12.5px;max-height:340px;overflow:auto}button{font-size:15px;padding:8px 14px;border-radius:8px;border:1px solid #888;'
     'background:#fff;cursor:pointer}.op{color:#555}</style></head><body><h1>nora93: os takes para gerar de novo no Muse</h1>',
     '<p>Na mesma conversa da Nora no Muse: anexe a imagem, cole a mensagem inteira (o botão copia) e envie. Uma mensagem por imagem. Os clipes saem com o '
     'mesmo nome: substitua os errados. Me mande os novos antes de montar.</p>']
for i, (tit, t) in enumerate(secs):
    H.append(f'<h2{" class=op" if tit.startswith("OPC") else ""}>{html.escape(tit)}</h2><button onclick="navigator.clipboard.writeText('
             f'document.getElementById(\'m{i}\').innerText);this.innerText=\'Copiado\'">Copiar mensagem</button><pre id="m{i}">{html.escape(t)}</pre>')
H.append('</body></html>')
out = R / 'arquivo/paineis/scripts/dia-0812/nora93-correcao-takes.html'
out.write_text('\n'.join(H))
for w in ('touches the statue', 'real breathing'):
    assert all(w not in t for _, t in secs), w
print('ok', out, [len(t) for _, t in secs])
