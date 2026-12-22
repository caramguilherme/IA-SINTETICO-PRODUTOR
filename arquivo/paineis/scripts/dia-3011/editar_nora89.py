#!/usr/bin/env python3
"""nora89 (01/12/2026): a cópia do v2 da astróloga (o sol no caderno), na tela do v2, com a abertura da caneta montada em 3 pedaços.
Feito a partir do editar_nora88.py. O que muda:
- a abertura: o começo do T21 (até "How to manifest five thousand"; no Face, o T22 até "How to make") + o close da caneta caindo + o T01 (ela diz
  "oops", abaixa, pega a caneta e recomeça; no Face, o T17). A abertura não passa pelo corte de silêncio (a queda e o pegar são silêncio);
- o cortado da FusionZ tem os takes na ordem do nome (T02 a T16, depois T18, T19 e T20, os só do Face). O Insta usa do T02 ao T16; o Face usa os
  blocos na ordem dele (T02 a T05, T18, T07, T19, T09 a T12, T15, T20), sem o dinheiro (regra 4.1), sem o CTA do story e sem o "on my profile";
- 2 frases que o Muse falou errado, consertadas com cortes medidos pela energia do áudio e conferidos transcrevendo o resultado (01/12 ~02h45):
  T08 "Right here after that, I write down any other thousand amounts" → sem o "here" e o "thousand"; T10 "One more how it feels. When you're done"
  → sem o "One more how it feels";
- o B1 (o círculo desenhado, 0 a 5,5 s do clipe aprovado) por cima do T05, com a voz do take por baixo; os outros clipes das mãos saíram (decisão do
  aluno, 01/12 ~02h20);
- a tela do v2: o título "IT CAN HAPPEN IN JUST 1 DAY!" em 1 linha, Poppins Bold, branco com sombra preta e brilho amarelo #E9D513, acima da cabeça,
  nos primeiros ~4,5 s; a legenda amarela #E3F332 com contorno preto, em minúsculas; sem o 222 e o 11:11; sem música;
- o vídeo inteiro a 1,15x (atempo, sem mudar o tom); a seta vai no passo 2 (editar_video.py com a spec que este script grava), crf 17 medium.
Uso: python3 -I editar_nora89.py <cortado.mp4> <palavras.json> <pasta-dos-clipes> <pasta-saida> insta|face <nome>
Na pasta dos clipes: t21.mp4, t22.mp4, t01.mp4, t17.mp4, cai.mp4 e b1.mp4 (o d3011-maos-B1-circulo).
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

MONT, PAL, CLIPES, OUT, VER, NOME = sys.argv[1:7]
W, H = 1080, 1920
VEL = 1.15
os.makedirs(OUT, exist_ok=True)
AQUI = os.path.dirname(os.path.abspath(__file__))
C = lambda n: os.path.join(CLIPES, n)

# ---------- a abertura: (arquivo, início, fim, palavras [(texto, início, fim)] no tempo do arquivo) ----------
# pontos medidos pela energia do áudio de 20 em 20 ms (01/12 ~02h45): o "thousand" do T21 acaba em 2,61 s; o "make" do T22, em 1,82 s; a caneta entra
# no close aos 0,2 s e a partir de 1,3 s ela desliza sozinha até os pés (fica fora); no T01 o "oops" é de 0,25 a 0,45 s; no T17, de 1,0 a 1,8 s.
CAI = ('cai.mp4', 0.15, 1.25, [])
if VER == 'insta':
    ABERTURA = [('t21.mp4', 0.0, 2.61, [('How', 0.0, 0.44), ('to', 0.44, 0.62), ('manifest', 0.62, 1.18), ('$5,000', 1.18, 2.60)]),
                CAI,
                ('t01.mp4', 0.0, 9.10, [('Oops.', 0.22, 0.50), ('Okay,', 2.56, 3.16), ('how', 3.88, 4.04), ('to', 4.04, 4.18), ('manifest', 4.18, 4.68),
                                        ('$5,000', 4.68, 5.66), ('in', 5.66, 6.22), ('just', 6.22, 6.46), ('one', 6.46, 6.78), ('day,', 6.78, 7.12),
                                        ('using', 7.12, 7.68), ('only', 7.68, 8.16), ('this', 8.16, 8.46), ('technique.', 8.46, 8.86)])]
    BLOCOS = [(0.0, 107.80)]                      # T02 ao T16
else:
    ABERTURA = [('t22.mp4', 0.0, 1.84, [('How', 0.0, 1.26), ('to', 1.26, 1.54), ('make', 1.54, 1.80)]),
                CAI,
                ('t17.mp4', 0.60, 9.00, [('Oops!', 1.0, 1.8), ('Okay,', 3.62, 4.28), ('how', 4.96, 5.14), ('to', 5.14, 5.34), ('make', 5.34, 5.58),
                                         ('what', 5.58, 5.78), ('you', 5.78, 5.94), ('ask', 5.94, 6.28), ('for', 6.28, 6.60), ('start', 6.60, 7.06),
                                         ('moving', 7.06, 7.42), ('in', 7.42, 7.74), ('just', 7.74, 8.00), ('one', 8.00, 8.42), ('day.', 8.42, 8.76)])]
    # T02-T05 | T18 | T07 | T19 | T09-T12 | T15 | T20 (fora: T06 e T08, com os dólares; T13 e T14, o CTA do story; T16, "on my profile")
    BLOCOS = [(0.0, 27.90), (109.60, 115.64), (36.12, 41.24), (117.38, 120.96), (50.72, 80.02), (94.32, 101.76), (123.80, 130.08)]
EXTRA = [(42.05, 42.37), (44.09, 44.40), (55.90, 57.32)]   # o "here" e o "thousand" do T08; o "One more how it feels" do T10
T05 = (22.40, 27.90)                                        # o B1 (o círculo) vai por cima dele
B1_FIM = 5.50                                               # o B1 aprovado: até 5,5 s (depois a mão sai do quadro)


def junta(ws):
    """o Whisper separa "$5" e ",000": junta numa palavra só."""
    out = []
    for w in ws:
        if out and w[0].startswith(',') and out[-1][0][:1] == '$':
            out[-1] = [out[-1][0] + w[0], out[-1][1], w[2]]
        else:
            out.append(list(w))
    return out


dur_m = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', MONT], capture_output=True, text=True).stdout)
ws_all = junta(json.load(open(PAL, encoding='utf-8')))

# ---------- o que fica de cada bloco, na ordem: os trechos (início, fim) no tempo do cortado ----------
keep = []
for ba, bb in BLOCOS:
    ws = [w for w in ws_all if ba - 0.05 <= w[1] < bb + 0.05]
    cortes = []
    for w1, w2 in zip(ws, ws[1:]):
        lim = 0.60 if w1[0].endswith(',') else 0.45
        if w2[1] - w1[2] > lim: cortes.append((w1[2] + 0.12, w2[1] - 0.06))
    cortes += [(a, b) for a, b in EXTRA if ba <= a < bb]
    cortes.sort()
    cj = []
    for a, b in cortes:
        if cj and a <= cj[-1][1]: cj[-1] = (cj[-1][0], max(cj[-1][1], b))
        else: cj.append((a, b))
    ini = max(ba, ws[0][1] - 0.10) if ws else ba
    fim = min(dur_m, bb + 0.30, (ws[-1][2] + 0.30) if ws else bb)
    t = ini
    for a, b in cj:
        if a > t: keep.append((t, min(a, fim)))
        t = max(t, b)
    if fim - t > 0.05: keep.append((t, fim))
keep = [(a, b) for a, b in keep if b - a > 0.02]
AB_DUR = sum(b - a for _, a, b, _ in ABERTURA)


def novo(tm):
    """o tempo na base (antes de acelerar) de um instante do cortado; None se ele foi cortado."""
    acc = AB_DUR
    for a, b in keep:
        if a <= tm <= b: return acc + (tm - a)
        acc += b - a
    return None


tmp = os.path.join(OUT, f'tmp-{VER}'); os.makedirs(tmp, exist_ok=True)
ENC = ['-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '24',
       '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']


def trecho(n, src, a, d):
    p = os.path.join(tmp, f's{n:02d}.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-i', src, '-t', f'{d:.3f}', '-vf', f'scale={W}:{H},setsar=1,fps=24',
                    '-af', f'afade=t=in:d=0.012,afade=t=out:st={max(0, d - 0.012):.3f}:d=0.012', *ENC, p], check=True)
    return p


partes, words, acc = [], [], 0.0
for k, (arq, a, b, pal) in enumerate(ABERTURA):
    partes.append(trecho(k, C(arq), a, b - a))
    for txt, wa, wb in pal:
        if wb > a and wa < b: words.append([txt, acc + max(0, wa - a), acc + min(b, wb) - a])
    acc += b - a
for i, (a, b) in enumerate(keep):
    partes.append(trecho(len(ABERTURA) + i, MONT, a, b - a))
lst = os.path.join(tmp, 'lista.txt')
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in partes))
base = os.path.join(tmp, 'base.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base], check=True)
dur_b = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', base], capture_output=True, text=True).stdout)

# ---------- as palavras do corpo no tempo da base (as cortadas saem) ----------
for w in ws_all:
    na, nb = novo(w[1]), novo(min(w[2], w[1] + 0.01) if w[2] - w[1] < 0.01 else w[2] - 0.01)
    if na is None or nb is None: continue
    words.append([w[0], na, nb + 0.01])
words.sort(key=lambda x: x[1])


def limpa(p):
    return p.strip('.!?:;"').rstrip(',')


chunks, cur = [], []
for k, w in enumerate(words):
    cur.append(w)
    fim_frase = w[0].rstrip()[-1:] in '.!?'
    virg = w[0].rstrip()[-1:] in ',:' and len(cur) >= 3
    prox_fecha = k + 1 < len(words) and words[k + 1][0].rstrip()[-1:] in '.!?,' and len(cur) < 7
    corte_ab = k + 1 < len(words) and words[k + 1][1] - w[2] > 0.8   # a queda da caneta separa o começo da frase do "oops"
    if fim_frase or virg or corte_ab or (len(cur) >= 6 and not prox_fecha):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
leg = []
for i, c in enumerate(chunks):
    a = c[0][1]; fim = c[-1][2] + 0.35
    if i + 1 < len(chunks): fim = min(fim, chunks[i + 1][0][1]) if chunks[i + 1][0][1] - c[-1][2] < 0.6 else fim
    leg.append((' '.join(limpa(x[0]) for x in c), a, min(fim, dur_b)))

FONTES = os.path.join(AQUI, '..', '..', '..', '..', 'ferramentas-painel', 'ferramentas', 'fontes')
f_leg = ImageFont.truetype(os.path.join(FONTES, 'InstrumentSans-Medium.ttf'), 46)


def camada(desenha):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); desenha(im); return im


def png_leg(txt):
    def d(im):
        dr = ImageDraw.Draw(im); pal = txt.split(); linhas = [txt]
        if dr.textlength(txt, font=f_leg) > W * 0.78:
            ops = []
            for k in range(1, len(pal)):
                l1, l2 = ' '.join(pal[:k]), ' '.join(pal[k:])
                a1, a2 = dr.textlength(l1, font=f_leg), dr.textlength(l2, font=f_leg)
                if max(a1, a2) <= W * 0.78: ops.append((abs(a1 - a2), [l1, l2]))
            if ops: linhas = min(ops)[1]
        y = H * 0.775 - (len(linhas) - 1) * 31
        for ln in linhas:
            dr.text((W / 2, y), ln.lower(), font=f_leg, fill='#E3F332', anchor='mm', stroke_width=3, stroke_fill='#000000'); y += 58
    return camada(d)


# ---------- o título do v2: 1 linha, branco, sombra preta, brilho amarelo; acima da cabeça (nos takes abertos a cabeça começa a ~21% da altura) ----------
TITULO = 'IT CAN HAPPEN IN JUST 1 DAY!'
T_SOME = 4.5 * VEL
Y_TIT = 0.122
f_tit = None
for s in range(80, 30, -1):
    f_tit = ImageFont.truetype(os.path.join(FONTES, 'Poppins-Bold.ttf'), s)
    if ImageDraw.Draw(Image.new('RGBA', (10, 10))).textlength(TITULO, font=f_tit) <= W * 0.84: break


def png_titulo():
    x, y = W / 2, H * Y_TIT
    brilho = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(brilho).text((x, y), TITULO, font=f_tit, fill='#E9D513', anchor='mm', stroke_width=7, stroke_fill='#E9D513')
    brilho = brilho.filter(ImageFilter.GaussianBlur(9))
    sombra = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).text((x + 3, y + 4), TITULO, font=f_tit, fill=(0, 0, 0, 230), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 230))
    sombra = sombra.filter(ImageFilter.GaussianBlur(2))
    im = Image.alpha_composite(brilho, brilho)
    im = Image.alpha_composite(im, sombra)
    ImageDraw.Draw(im).text((x, y), TITULO, font=f_tit, fill='#FFFFFF', anchor='mm')
    return im


tit = os.path.join(tmp, 'titulo.png'); png_titulo().save(tit)
vazio = os.path.join(tmp, 'vazio.png'); Image.new('RGBA', (W, H), (0, 0, 0, 0)).save(vazio)
seq, t0 = [], 0.0
for i, (txt, a, b) in enumerate(sorted(leg, key=lambda x: x[1])):
    a = max(a, t0)
    if b <= a: continue
    if a > t0: seq.append((vazio, a - t0))
    pth = os.path.join(tmp, f'c{i:03d}.png'); png_leg(txt).save(pth); seq.append((pth, b - a)); t0 = b
if dur_b > t0: seq.append((vazio, dur_b - t0))
lst_leg = os.path.join(tmp, 'legenda.txt')
with open(lst_leg, 'w') as f:
    for pth, d in seq: f.write(f"file '{pth}'\nduration {d:.4f}\n")
    f.write(f"file '{seq[-1][0]}'\n")

# ---------- o B1 por cima do T05: termina com o fim do T05; se o T05 for mais curto que o clipe, começa mais tarde no clipe ----------
t5a = novo(next(w[1] for w in ws_all if w[1] >= T05[0] - 0.05))
t5b = novo(max(w[2] for w in ws_all if T05[0] - 0.05 <= w[1] < T05[1] + 0.05) - 0.01) + 0.25
# 01/12 ~03h: o T05 dura mais que os 5,5 s do clipe; cortar o fim do clipe voltava para o rosto no meio do "a circle around it". Agora o clipe cobre
# o T05 inteiro: se o T05 for mais longo, o clipe vai um pouco mais devagar (até 1,35x mais lento; a mão desenhando não denuncia); se for mais curto, começa mais tarde.
dur_t5 = t5b - t5a
if dur_t5 <= B1_FIM: b1_in, fator = B1_FIM - dur_t5, 1.0
else: b1_in, fator = 0.0, min(dur_t5 / B1_FIM, 1.35)
dur5 = (B1_FIM - b1_in) * fator

final = os.path.join(OUT, NOME + '-legenda' + ('-FACE' if VER == 'face' else '') + '.mp4')
filt = [f'[3:v]trim=start={b1_in:.3f}:duration={B1_FIM - b1_in:.3f},setpts=(PTS-STARTPTS)*{fator:.4f}+{t5a:.3f}/TB,scale={W}:{H},setsar=1,fps=24[b1]',
        f"[0:v][b1]overlay=0:0:eof_action=pass:enable='between(t,{t5a:.3f},{t5a + dur5:.3f})'[vb]",
        '[1:v]fps=24,format=rgba,setpts=PTS-STARTPTS[lg]', '[vb][lg]overlay=0:0:eof_action=pass[ol]',
        f"[ol][2:v]overlay=0:0:enable='lt(t,{T_SOME:.2f})'[ot]", f'[ot]setpts=PTS/{VEL}[vf]', f'[0:a]atempo={VEL}[af]']
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-f', 'concat', '-safe', '0', '-i', lst_leg,
                '-loop', '1', '-framerate', '24', '-t', f'{T_SOME + 0.2:.2f}', '-i', tit, '-i', C('b1.mp4'),
                '-filter_complex', ';'.join(filt), '-map', '[vf]', '-map', '[af]', '-r', '24', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', final], check=True)

# a seta: no Insta, do "tap my profile" ao fim do "free reading" (T14); no Face, do "check the first comment" ao fim
if VER == 'insta':
    t_tap = next(w[1] for i, w in enumerate(words) if w[0].lower().startswith('tap') and i + 1 < len(words) and words[i + 1][0].lower().startswith('my'))
    t_fim = next(w[2] for w in words if w[1] > t_tap and w[0].lower().startswith('you.')) + 0.4
else:
    t_tap = next(w[1] for i, w in enumerate(words) if w[0].lower().startswith('check') and i + 1 < len(words) and words[i + 1][0].lower().startswith('the'))
    t_fim = dur_b
json.dump({'abertura': [(a_, b_, c_) for a_, b_, c_, _ in ABERTURA], 'blocos': BLOCOS, 'keep': keep, 'legenda': leg, 'vel': VEL,
           'b1': [t5a / VEL, (t5a + dur5) / VEL, b1_in, fator], 't_tap': t_tap / VEL, 't_fim_seta': min(t_fim, dur_b) / VEL, 'dur_final': dur_b / VEL, 'video': final},
          open(os.path.join(OUT, f'mapa-{VER}.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', final, f'base {dur_b:.2f}s -> {dur_b / VEL:.2f}s', f'{len(leg)} pedaços', f'B1 de {t5a / VEL:.2f} a {(t5a + dur5) / VEL:.2f}s',
      f'seta {t_tap / VEL:.2f} a {min(t_fim, dur_b) / VEL:.2f}s')
