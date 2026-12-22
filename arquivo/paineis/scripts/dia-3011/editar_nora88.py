#!/usr/bin/env python3
"""nora88 (30/11/2026): a cópia do v3 da astróloga, na tela dela, com a abertura da caneta montada em 3 pedaços.
Feito a partir do editar_astro_3011.py (o nora87). O que muda:
- a abertura (o montado começa no T02): o pedaço 1 (o começo do T01 de 17h20, até "Let's write the last"; no Face, o do T23 de 17h20, até
  "Let's write the very last") + o pedaço 2 (o close da caneta caindo e quicando) + o pedaço 3 (o T01 novo: ela vê a caneta no chão, diz "oops",
  abaixa, pega e recomeça; no Face, o T23 novo, sem o "oops" e com o "last magic," repetido pelo Muse, que eu corto). A abertura não passa pelo
  corte de silêncio (a queda e o pegar são silêncio);
- o título “The LAST magic letter / of the year to make / EVERYTHING come true” inteiro desde o 1º quadro (no nora87 a digitação deixou o título
  ilegível nos 2 primeiros segundos), até ~4 s;
- o vídeo inteiro a 1,15x, sem mudar o tom da voz (atempo); no nora87 a Nora falou ~150 palavras por minuto;
- a seta vai no passo 2 (editar_video.py com a spec que este script grava), com o crf 17 medium.
Uso: python3 -I editar_nora88.py <cortado.mp4> <palavras.json> <pasta-dos-clipes> <pasta-saida> insta|face <nome>
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

MONT, PAL, CLIPES, OUT, VER, NOME = sys.argv[1:7]
W, H = 1080, 1920
VEL = 1.15
os.makedirs(OUT, exist_ok=True)
AQUI = os.path.dirname(os.path.abspath(__file__))
C = lambda n: os.path.join(CLIPES, n)

# ---------- a abertura: (arquivo, início, fim, palavras [(texto, início, fim)] no tempo do arquivo) ----------
# os pontos de corte medidos pela energia do áudio (30/11 ~23h30): o "last" do T01 de 17h20 acaba em 1,24 s; o do T23 de 17h20, em 1,38 s;
# no T23 novo, o Muse disse "the last magic, last magic letter": fica "the last" (até 2,38 s) e volta no 2º "magic" (3,51 s), com a energia
# medida de 20 em 20 ms (o 1º corte, de 1,87 a 3,05, comia o "the"). A caneta entra no close aos 0,3 s e para aos ~1,4 s.
CAI = ('cai.mp4', 0.25, 1.45, [])
if VER == 'insta':
    ABERTURA = [('t01v.mp4', 0.0, 1.26, [("Let's", 0.0, 0.36), ('write', 0.36, 0.54), ('the', 0.54, 0.9), ('last', 0.9, 1.24)]),
                CAI,
                ('t01p.mp4', 1.10, 8.75, [('Oops.', 2.6, 3.36), ('Okay,', 4.5, 4.88), ("let's", 5.28, 5.64), ('write', 5.64, 5.84), ('the', 5.84, 6.06),
                                          ('last', 6.06, 6.38), ('magic', 6.38, 6.72), ('letter', 6.72, 7.08), ('of', 7.08, 7.46), ('2026.', 7.46, 8.32)])]
    EXTRA = [(43.46, 46.74)]          # o "Write." solto que o Muse falou depois do T07
    FIM_FALA = 157.68                 # o fim do T22; o T24 (só do Face) fica fora
else:
    ABERTURA = [('t23v.mp4', 0.0, 1.40, [("Let's", 0.0, 0.3), ('write', 0.3, 0.46), ('the', 0.46, 0.68), ('very', 0.68, 0.98), ('last', 0.98, 1.38)]),
                CAI,
                ('t23p.mp4', 0.20, 2.38, [('Okay,', 0.80, 1.18), ("let's", 1.36, 1.46), ('write', 1.62, 1.78), ('the', 1.90, 2.0), ('last', 2.0, 2.30)]),
                ('t23p.mp4', 3.51, 5.55, [('magic', 3.54, 3.80), ('letter', 3.80, 4.18), ('of', 4.18, 4.52), ('2026.', 4.52, 5.32)])]
    # regra 4.1: sem o dinheiro (o T07 com o "Write." solto, o T09 inteiro, o carro do T10) e sem o CTA do story (T21 e T22)
    EXTRA = [(39.80, 46.74), (54.04, 64.60), (66.76, 69.50), (142.52, 159.70)]
    FIM_FALA = 166.64

dur_m = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', MONT], capture_output=True, text=True).stdout)
ws = [w for w in json.load(open(PAL, encoding='utf-8')) if w[1] < FIM_FALA + 0.05]
cortes = []
for w1, w2 in zip(ws, ws[1:]):
    lim = 0.60 if w1[0].endswith(',') else 0.45
    if w2[1] - w1[2] > lim: cortes.append((w1[2] + 0.12, w2[1] - 0.06))
if ws[0][1] > 0.25: cortes.append((0.0, ws[0][1] - 0.10))
cortes += EXTRA
cortes.sort()
cj = []
for a, b in cortes:
    if cj and a <= cj[-1][1]: cj[-1] = (cj[-1][0], max(cj[-1][1], b))
    else: cj.append((a, b))
keep, t = [], 0.0
for a, b in cj:
    if a > t: keep.append((t, a))
    t = max(t, b)
fim_m = min(dur_m, FIM_FALA + 0.6)
if fim_m - t > 0.05: keep.append((t, fim_m))
AB_DUR = sum(b - a for _, a, b, _ in ABERTURA)


def novo(tm):
    acc = AB_DUR
    for a, b in keep:
        if tm < a: return acc
        if tm <= b: return acc + (tm - a)
        acc += b - a
    return acc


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
        words.append([txt, acc + max(0, wa - a), acc + min(b, wb) - a])
    acc += b - a
for i, (a, b) in enumerate(keep):
    partes.append(trecho(len(ABERTURA) + i, MONT, a, b - a))
lst = os.path.join(tmp, 'lista.txt')
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in partes))
base = os.path.join(tmp, 'base.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', base], check=True)
dur_b = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', base], capture_output=True, text=True).stdout)

# ---------- legenda (tempo da base, antes de acelerar) ----------
for w in ws:
    txt, a, b = w[0], w[1], w[2]
    if any(ca <= a and b <= cb + 0.05 for ca, cb in cj): continue
    words.append([txt, novo(a), novo(b)])


def limpa(p):
    return p.strip('.,!?:;"')


chunks, cur = [], []
for k, w in enumerate(words):
    cur.append(w)
    fim_frase = w[0].rstrip()[-1:] in '.!?'
    virg = w[0].rstrip()[-1:] in ',:' and len(cur) >= 3
    prox_fecha = k + 1 < len(words) and words[k + 1][0].rstrip()[-1:] in '.!?,' and len(cur) < 7
    corte_ab = k + 1 < len(words) and words[k + 1][1] - w[2] > 0.8   # 30/11: a queda da caneta separa o "let's write the last" do "oops"
    if fim_frase or virg or corte_ab or (len(cur) >= 6 and not prox_fecha):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
leg = []
for i, c in enumerate(chunks):
    a = c[0][1]; fim = c[-1][2] + 0.35
    if i + 1 < len(chunks): fim = min(fim, chunks[i + 1][0][1]) if chunks[i + 1][0][1] - c[-1][2] < 0.6 else fim
    leg.append((' '.join(limpa(x[0]) for x in c), a, min(fim, dur_b)))

FONTE_LEG = os.path.join(AQUI, '..', '..', '..', '..', 'ferramentas-painel', 'ferramentas', 'fontes', 'InstrumentSans-Medium.ttf')
FONTE_TIT = os.path.join(AQUI, '..', '..', '..', '..', 'ferramentas-painel', 'ferramentas', 'fontes', 'InstrumentSans-SemiBold.ttf')
f_leg = ImageFont.truetype(FONTE_LEG, 46)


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
            dr.text((W / 2, y), ln.lower(), font=f_leg, fill='#F0F02C', anchor='mm', stroke_width=3, stroke_fill='#000000'); y += 58
    return camada(d)


TITULO = ['The LAST magic letter', 'of the year to make', 'EVERYTHING come true']
T_SOME = 4.0 * VEL   # ~4 s no vídeo final


# 30/11 ~23h45 (o aluno: "o texto no inicio dos dois videos nora88 ta cobrindo o rosto da nora"): nos takes abertos da abertura a cabeça dela
# começa a ~18,4% da altura; o título (3 linhas a 15,5%, até ~29%) cobria o rosto. Agora ele cabe inteiro na faixa da parede acima da cabeça,
# entre 7,2% (abaixo do topo do app) e 17,8%, com a letra do tamanho que couber.
TIT_TOPO, TIT_BASE = 0.072, 0.178


def tam_titulo():
    dr = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    for s in range(84, 30, -1):
        f = ImageFont.truetype(FONTE_TIT, s)
        asc, desc = f.getmetrics(); py = s * 0.14
        alt = 2 * s * 1.32 + asc * 1.24 + desc * 0.35 + 2 * py
        if max(dr.textlength(l, font=f) for l in TITULO) <= W * 0.80 and alt <= H * (TIT_BASE - TIT_TOPO): return f, s, alt
    f = ImageFont.truetype(FONTE_TIT, 32); return f, 32, 0


f_tit, s_tit, alt_tit = tam_titulo()


def png_titulo():
    def d(im):
        asc0, _ = f_tit.getmetrics()
        dr = ImageDraw.Draw(im); y = H * TIT_TOPO + (H * (TIT_BASE - TIT_TOPO) - alt_tit) / 2 + asc0 * 0.62 + s_tit * 0.14; passo = s_tit * 1.32
        for ln in TITULO:
            larg = dr.textlength(ln, font=f_tit); px, py = s_tit * 0.28, s_tit * 0.14
            asc, desc = f_tit.getmetrics()
            dr.rounded_rectangle([W / 2 - larg / 2 - px, y - asc * 0.62 - py, W / 2 + larg / 2 + px, y + asc * 0.62 + desc * 0.35 + py],
                                 radius=int(s_tit * 0.22), fill='#FFF2B1')
            dr.text((W / 2 - larg / 2, y), ln, font=f_tit, fill='#FF78A8', anchor='lm')
            y += passo
    return camada(d)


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
final = os.path.join(OUT, NOME + '-legenda' + ('-FACE' if VER == 'face' else '') + '.mp4')
filt = ['[1:v]fps=24,format=rgba,setpts=PTS-STARTPTS[lg]', '[0:v][lg]overlay=0:0:eof_action=pass[ol]',
        f"[ol][2:v]overlay=0:0:enable='lt(t,{T_SOME:.2f})'[ot]", f'[ot]setpts=PTS/{VEL}[vf]', f'[0:a]atempo={VEL}[af]']
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-f', 'concat', '-safe', '0', '-i', lst_leg,
                '-loop', '1', '-framerate', '24', '-t', f'{T_SOME + 0.2:.2f}', '-i', tit,
                '-filter_complex', ';'.join(filt), '-map', '[vf]', '-map', '[af]', '-r', '24', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', final], check=True)
chave = ('tap', 'my') if VER == 'insta' else ('check', 'the')
t_tap = next(w[1] for i, w in enumerate(words) if w[0].lower().startswith(chave[0]) and i + 1 < len(words) and words[i + 1][0].lower().startswith(chave[1]))
json.dump({'abertura': [(a_, b_, c_) for a_, b_, c_, _ in ABERTURA], 'keep': keep, 'cortes': cj, 'legenda': leg, 'vel': VEL,
           't_tap': t_tap / VEL, 'dur_final': dur_b / VEL, 'video': final},
          open(os.path.join(OUT, f'mapa-{VER}.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', final, f'base {dur_b:.2f}s -> {dur_b / VEL:.2f}s', f'{len(leg)} pedaços', f'tap em {t_tap / VEL:.2f}s')
