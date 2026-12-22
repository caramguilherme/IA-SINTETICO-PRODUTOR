#!/usr/bin/env python3
"""nora92 e noraaq01 (04/12/2026), a partir do editar_simples_2311.py, na edição avulsa numa outra conta (PASSAGEM-DE-CONTA.md, 0-AGORA).
Mudanças:
  - a troca de plano por segmento (a aula 2 do sprint): cada trecho que fica entre 2 cortes alterna entre o plano aberto e o
    fechado (~112%, recorte do config); como todo corte (de silêncio, de suspiro, de take) troca o plano, o pulo da boca some;
  - os números fixos vêm do config (posição e texto do painel), sem o "11:11✨" fixo do editar_simples;
  - o "tap my profile picture" é opcional (o aquecimento não manda para o story: sem seta);
  - o fim de palavra e os suspiros vêm marcados à mão no palavras.json e no cortes-extra (a música destes montados é alta
    demais para o varrer_cortes.py, que estendia a fala para dentro dos suspiros: REGRAS 10.14c).
Uso: python3 -I editar_0412.py <montado.mp4> <palavras.json> <pasta-saida> <nome> <cortes-extra.json> <config.json>
config: {"fixos": [{"t": "11:11", "x": 0.22, "y": 0.23, "tam": 46}], "plano": [964, 1714, 58, 100], "plano_ini": 0}
  (cada número pode ter "ini" e "fim", em segundos do vídeo final; sem eles, o vídeo todo; desde 13/12, "cor" e "brilho": um ✨ de cada lado)
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', '..', '..', '..', 'ferramentas-painel', 'ferramentas'))
import variacao_face as VF  # noqa: E402
import cortar_sincronizado as CS  # noqa: E402  (04/12: a boca no som)
import achar_cta as AC  # noqa: E402  (06/12: o começo do CTA, onde a seta entra, também na copy da outra IA)

MONT, PAL, OUT, NOME, EXTRA_F, CONF_F = sys.argv[1:7]
HOOK_LIMPO, VER = 'none', 'insta'
EXTRA = json.load(open(EXTRA_F))
CONF = json.load(open(CONF_F))
W, H = 1080, 1920
FIM_HOOK = 0.0        # o montado já começa no T01
FONTE = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
dur_m = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', MONT],
                             capture_output=True, text=True).stdout)
ws = json.load(open(PAL, encoding='utf-8'))
cortes = []
for w1, w2 in zip(ws, ws[1:]):  # silêncio longo entre palavras (a pausa de vírgula fica um pouco maior)
    lim = 0.60 if w1[0].endswith(',') else 0.45
    if w2[1] - w1[2] > lim: cortes.append((w1[2] + 0.12, w2[1] - 0.06))
if ws and ws[0][1] > 0.25: cortes.append((0.0, ws[0][1] - 0.10))  # silêncio antes da 1ª palavra


def _voz_no_corte(cortes):
    """13/12 (nora99, o aluno: "pq acontece esses erros de corte do silencio?"): o Whisper marcou o "Something" do T14 0,3 s
    tarde e o corte do silêncio comeu o "Some" (virou "thing"). Agora cada corte de silêncio é conferido na energia do áudio
    (quadros de 20 ms): um trecho de voz seguido (3 quadros ou mais acima de -20 dB) a até 0,4 s do fim do corte é o começo da
    palavra seguinte, e o corte termina 0,06 s antes dele; a até 0,4 s do começo do corte, é o fim da palavra anterior, e o corte
    começa 0,06 s depois. Voz no meio do corte (respiração, suspiro) segue cortada (10.14). O cortes-extra não passa por aqui."""
    import numpy as np, tempfile, wave
    wav = os.path.join(tempfile.mkdtemp(), 'a.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', MONT, '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', wav], check=True)
    w = wave.open(wav); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    db = lambda s: 20 * np.log10(np.sqrt((x[int(s * sr):int((s + 0.02) * sr)] ** 2).mean()) + 1e-9)
    novos = []
    for a, b in cortes:
        qs = [(s, db(s) > -20) for s in np.arange(a, b, 0.02)]
        runs, ini = [], None
        for s, alto in qs + [(b, False)]:
            if alto and ini is None: ini = s
            if not alto and ini is not None:
                if s - ini >= 0.06: runs.append((ini, s))
                ini = None
        a2, b2 = a, b
        for r0, r1 in runs:
            if b - r1 <= 0.4: b2 = min(b2, r0 - 0.06)
            elif r0 - a <= 0.4: a2 = max(a2, r1 + 0.06)
        if (a2, b2) != (a, b): print(f'trava: voz no corte {a:.2f}-{b:.2f}; fica {a2:.2f}-{b2:.2f}')
        if b2 - a2 > 0.1: novos.append((a2, b2))
    return novos


cortes = _voz_no_corte(cortes)
cortes += [tuple(c) for c in EXTRA]
cortes.sort()
# junta cortes sobrepostos
cj = []
for a, b in cortes:
    if cj and a <= cj[-1][1]: cj[-1] = (cj[-1][0], max(cj[-1][1], b))
    else: cj.append((a, b))
# trechos que ficam (tempo do montado)
keep, t = [], FIM_HOOK
for a, b in cj:
    if a > t: keep.append((t, a))
    t = max(t, b)
# o fim: o Muse segue mexendo o corpo, a boca e suspirando depois da última palavra; fica só ~0,6 s depois dela
fim_m = min(dur_m, ws[-1][2] + 0.6) if ws else dur_m
if fim_m - t > 0.05: keep.append((t, fim_m))  # 26/11: o corte extra pode ir até o fim (o take só do Face no fim do montado)
# 04/12 (o aluno, no noraaq01: "o take do muse sai perfeito, mas quando chega sua versão, fica bem pior"): cada corte cai num
# quadro inteiro do montado, e a base sai pelo cortar_sincronizado.py (vídeo com quadros exatos + áudio em WAV, juntados à parte).
keep = [CS.alinhar(MONT, a, b) for a, b in keep]


def novo(tm):
    """tempo do montado -> tempo do vídeo final (o hook dura FIM_HOOK - V0 no Insta e o do arquivo limpo no Face)."""
    acc = HOOK_DUR
    for a, b in keep:
        if tm < a: return acc
        if tm <= b: return acc + (tm - a)
        acc += b - a
    return acc


# ---------- base (sem texto): um arquivo por trecho e o concat sem recodificar ----------
# (17/11: cortar os 21 trechos num filtro só, com trim, estourou a memória: cada trim guarda os quadros)
tmp = os.path.join(OUT, f'tmp-{VER}'); os.makedirs(tmp, exist_ok=True)
ENC = ['-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '24',
       '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2']


# 04/12: o trecho() antigo (vídeo e AAC por trecho, juntados com concat -c copy) tirava o som da boca a cada corte
# (no teste com flash e bip, até +138 ms com 13 cortes); a base sai agora do cortar_sincronizado.py.


REUSA = os.environ.get('REUSAR_BASE') and os.path.exists(os.path.join(tmp, 'base.mp4'))
SEM_HOOK = HOOK_LIMPO == 'none'
base = os.path.join(tmp, 'base.mp4')
itens = []
if not SEM_HOOK:
    hd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', HOOK_LIMPO],
                              capture_output=True, text=True).stdout)
    itens.append(dict(src=HOOK_LIMPO, a=0.0, b=hd, vf=f',fade=t=out:st={hd - 0.15:.3f}:d=0.15:color=white'))
PW, PH, PX, PY = CONF.get('plano', [964, 1714, 58, 100])
for i, (a, b) in enumerate(keep):
    fechado = (i + CONF.get('plano_ini', 0)) % 2 == 1  # 04/12: troca de plano a cada corte (aberto, fechado, aberto…)
    fl = f',crop={PW}:{PH}:{PX}:{PY},scale={W}:{H},setsar=1' if fechado else ''
    itens.append(dict(src=MONT, a=a, b=b, vf=fl))
if not REUSA:
    durs = CS.montar_base(itens, base, W, H, os.path.join(tmp, 'partes'))
    HOOK_DUR = 0.0 if SEM_HOOK else durs[0]
else:
    HOOK_DUR = 0.0 if SEM_HOOK else (lambda ab: ab[1] - ab[0])(CS.alinhar(HOOK_LIMPO, 0.0, hd))
dur_b = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', base],
                             capture_output=True, text=True).stdout)

# ---------- legenda (pedaços da fala, como a automática do Instagram) ----------
def limpa(p):
    q = p.strip('.,!?:;"')
    if len(q) == 1 and q.isupper() and p.rstrip().endswith(','):  # as letras do nome (nora73): "A, J, M," ficam com a vírgula
        return q + ','
    return {'1111': '11:11', '11.11': '11:11', '11-11': '11:11'}.get(q, q)

words = []
for i, w in enumerate(ws):
    txt, a, b = w[0], w[1], w[2]
    if a < FIM_HOOK: continue
    if any(ca <= a and b <= cb + 0.05 for ca, cb in cj): continue  # palavra cortada
    if txt in ('St.', 'St'): txt = 'Saint'  # 02/12 (nora90): o "St." do Whisper fechava o pedaço e ficava 0,3 s sozinho na tela
    if words and txt[:1] in '.:-' and txt[1:2].isdigit() and words[-1][0].isdigit():  # "10" ".10," -> "10:10," ("11" "-11" também)
        words[-1] = [words[-1][0] + ':' + txt[1:], words[-1][1], novo(b)]; continue
    words.append([txt, novo(a), novo(b)])
chunks, cur = [], []
for k, w in enumerate(words):
    cur.append(w)
    fim_frase = w[0].rstrip()[-1:] in '.!?'
    virg = w[0].rstrip()[-1:] in ',:' and len(cur) >= 3
    prox_fecha = k + 1 < len(words) and words[k + 1][0].rstrip()[-1:] in '.!?,' and len(cur) < 7  # não deixa 1 palavra sozinha
    if fim_frase or virg or (len(cur) >= 6 and not prox_fecha):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
leg = []
for i, c in enumerate(chunks):
    a = c[0][1]; fim = c[-1][2] + 0.35
    if i + 1 < len(chunks): fim = min(fim, chunks[i + 1][0][1]) if chunks[i + 1][0][1] - c[-1][2] < 0.6 else fim
    leg.append((' '.join(limpa(x[0]) for x in c), a, min(fim, dur_b)))

f_leg = ImageFont.truetype(FONTE, 50)
f_num = ImageFont.truetype(FONTE, 46)


def camada(desenha):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    desenha(im)
    return im


def texto_sombra(im, xy, txt, f, anchor='mm', stroke=2, contorno=110, cor='#FFFFFF'):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.text((xy[0] + 2, xy[1] + 3), txt, font=f, fill=(0, 0, 0, 170), anchor=anchor, stroke_width=max(0, stroke - 2), stroke_fill=(0, 0, 0, 170))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)))
    ImageDraw.Draw(im).text(xy, txt, font=f, fill=cor, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, contorno))


# 02/12 (a aula 2 do sprint: "legenda legível, na altura dos olhos… no meiozinho da tela"; aprovado pelo aluno, 02/12 ~03h: "sair sempre a
# legenda no meio da tela, com a letra branca. se nao der pra ler, coloca o contorno preto grosso, ate ficar legivel"): no meio da tela a
# legenda passa em cima da roupa clara, e o contorno fino sumia no branco. O padrão agora é o contorno preto de 4 px, quase opaco;
# LEGFINO=1 volta ao contorno fino de 18/11 (só para refazer vídeo antigo).
LEG_STROKE, LEG_CONT = (2, 110) if os.environ.get('LEGFINO') == '1' else (4, 235)


def png_leg(txt):
    def d(im):
        dr = ImageDraw.Draw(im)
        pal = txt.split(); linhas = [txt]
        if dr.textlength(txt, font=f_leg) > W * 0.78:
            # 23/11: as 2 linhas equilibradas (no nora75 sobrou 1 palavra sozinha embaixo: "dreamed / of", "faith and / money")
            ops = []
            for k in range(1, len(pal)):
                l1, l2 = ' '.join(pal[:k]), ' '.join(pal[k:])
                a1, a2 = dr.textlength(l1, font=f_leg), dr.textlength(l2, font=f_leg)
                if max(a1, a2) <= W * 0.78: ops.append((abs(a1 - a2), [l1, l2]))
            if ops: linhas = min(ops)[1]
        # 02/12: o padrão é o meio da tela (0,52; a aula 2 do sprint e o ok do aluno); até 01/12 era 0,775 (o terço de baixo)
        y = H * float(os.environ.get('YLEG', '0.52')) - (len(linhas) - 1) * 31  # 26/11: YLEG muda a altura quando um objeto cobre a faixa (nora80, a ametista)
        for ln in linhas:
            texto_sombra(im, (W / 2, y), ln, f_leg, stroke=LEG_STROKE, contorno=LEG_CONT); y += 62
    return camada(d)


def png_222():
    x = W * (0.20 if VER == 'face' else 0.80)
    return camada(lambda im: texto_sombra(im, (x, H * 0.17), '222', f_num))


def png_seta():
    def d(im):
        dr = ImageDraw.Draw(im)
        cx, y0, y1 = W * 0.105, H * 0.755, H * 0.875
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
        for g in (ds, dr):
            cor = (0, 0, 0, 90) if g is ds else (229, 23, 43, 255)
            o = 3 if g is ds else 0
            g.line([(cx + o, y0 + o), (cx + o, y1 - 30 + o)], fill=cor, width=13)
            g.polygon([(cx - 34 + o, y1 - 48 + o), (cx + 34 + o, y1 - 48 + o), (cx + o, y1 + o)], fill=cor)
            if g is ds: im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)))
    return camada(d)


# o começo do CTA, onde a seta entra (achar_cta.py): o "tap my profile picture" (5.1), o "Check the first comment" (o Face, desde
# 24/11) ou, desde 06/12, o CTA da copy da outra IA ("The second part…", "Your first card already knows…", "The next part…",
# "The rest of this message…"); o aquecimento não tem nenhum: None, sem seta
t_tap = AC.achar_cta(words)
t_g = next(w[2] for w in words if w[0].rstrip()[-1:] in '.!?')  # o fim da 1ª frase (o gancho)
f_1111 = ImageFont.truetype(FONTE, 44)
f_emo = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)


def png_1111(x_pct=0.18, y_pct=0.16):
    def d(im):
        dr = ImageDraw.Draw(im)
        tw = dr.textlength('11:11', font=f_1111); ew = 44
        x0 = W * x_pct - (tw + 8 + ew) / 2; y = H * y_pct
        texto_sombra(im, (x0, y), '11:11', f_1111, anchor='lm')
        e = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), '\u2728', font=f_emo, embedded_color=True)
        e = e.crop(e.getbbox()).resize((ew, ew), Image.LANCZOS)
        im.alpha_composite(e, (int(x0 + tw + 8), int(y - ew / 2)))
    return camada(d)


# 24/11 (nora77): com a bandeira no quadro do alto à esquerda, o 11:11 vai para o alto à direita (X1111=0.82)
def png_num(t, x, y, tam, cor='#FFFFFF', brilho=False):
    """13/12 (nora99, a cópia do m06): "cor" muda a cor do número e "brilho" põe um ✨ de cada lado (o ✨11:11✨ amarelo do m06)."""
    f = ImageFont.truetype(FONTE, tam)

    def d(im):
        texto_sombra(im, (W * x, H * y), t, f, cor=cor)
        if brilho:
            tw = ImageDraw.Draw(im).textlength(t, font=f); ew = int(tam * 1.0)
            e = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), '\u2728', font=f_emo, embedded_color=True)
            e = e.crop(e.getbbox()).resize((ew, ew), Image.LANCZOS)
            for ex in (W * x - tw / 2 - 8 - ew, W * x + tw / 2 + 8):
                im.alpha_composite(e, (int(ex), int(H * y - ew / 2)))
    return camada(d)


# 04/12: os números do painel (texto, x e y em fração da tela), o vídeo todo; com "ini" e "fim" (segundos do vídeo final),
# só naquele trecho (o m01, copiado no nora92 e no aq02: o 777 de 0 a ~9,5 s e o 11:11 de ~14 s em diante)
fixos = [(png_num(n['t'], n['x'], n['y'], n.get('tam', 46), n.get('cor', '#FFFFFF'), n.get('brilho', False)), float(n.get('ini', 0.0)), min(float(n.get('fim', dur_b)), dur_b))
         for n in CONF.get('fixos', [])]
args = ['ffmpeg', '-v', 'error', '-y', '-i', base]
filt, ult = [], '0:v'
if VER == 'face':
    filt.append(f'[0:v]{VF.filtro_variacao()}[vx]'); ult = 'vx'
# a legenda inteira numa camada só (concat de PNGs com a duração de cada pedaço; vazio transparente entre eles):
# com ~85 camadas separadas o render passava de 10 min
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
args += ['-f', 'concat', '-safe', '0', '-i', lst_leg]
filt.append('[1:v]fps=24,format=rgba,setpts=PTS-STARTPTS[lg]')
filt.append(f'[{ult}][lg]overlay=0:0:eof_action=pass[ol]'); ult = 'ol'
lista = []
for i, (im, a, b) in enumerate(fixos):
    pth = os.path.join(tmp, f'f{i:02d}.png'); im.save(pth); lista.append((pth, a, b))
for i, (pth, a, b) in enumerate(lista):
    args += ['-loop', '1', '-framerate', '24', '-t', f'{min(b + 0.1, dur_b):.3f}', '-i', pth]
    filt.append(f"[{ult}][{i + 2}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[o{i}]"); ult = f'o{i}'
final = os.path.join(OUT, NOME + '-legenda' + ('-FACE' if VER == 'face' else '') + '.mp4')
if VER == 'face':
    filt.append(f'[{ult}]setpts=PTS/{VF.VEL}[vf];[0:a]atempo={VF.VEL}[af]'); vm, am, extra = '[vf]', '[af]', VF.LIMPA
else:
    vm, am, extra = f'[{ult}]', '0:a', []
args += ['-filter_complex', ';'.join(filt), '-map', vm, '-map', am, '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast',
         '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', *extra, '-movflags', '+faststart', '-shortest', final]
subprocess.run(args, check=True)
vel = VF.VEL if VER == 'face' else 1.0
json.dump({'keep': keep, 'cortes': cj, 'legenda': leg, 't_tap': t_tap and t_tap / vel, 't_gancho': t_g / vel, 'hook_dur': HOOK_DUR / vel, 'dur_final': dur_b / vel, 'video': final},
          open(os.path.join(OUT, f'mapa-{VER}.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', final, f'base {dur_b:.2f}s', f'{len(leg)} pedaços de legenda', f'gancho até {t_g:.2f}s', 'tap em', t_tap and round(t_tap, 2), f'{len(keep)} trechos (planos)')
