#!/usr/bin/env python3
"""Prepara os clipes soltos (o app parou, ou o Flow fez uma parte) antes do editar_preset.py (25/12/2026, o nora102). Em cada clipe: corta o que
não é fala e a pausa que sobra, leva a voz ao tom e ao brilho do vídeo de referência (o aluno: "nao parece a voz do video que postei essa
madrugada": o tom estava em 184 Hz contra 196, e variava de 165 a 200 de um clipe para outro), iguala o volume e o ritmo, tira o amarelo dos olhos
(cor_dos_olhos.py) e põe os do Flow no enquadramento dos do Muse. O original não é alterado.
Uso:  python3 preparar_clipes.py <config.json> medir | <1,2,3…>      ("medir" primeiro: transcreve não; calcula o tom e o brilho e grava o voz.json)
config: {"clipes": "<pasta com clip_N.mp4>", "palavras": "<pasta com N.json: {\"words\": [[palavra, ini, fim], …]}>", "saida": "<pasta>",
 "referencia_voz": "<o vídeo postado, sem música>", "flow": [17, 19], "quadro_de_referencia": 16, "velocidade": 1.05, "velocidade_flow": 0.90, "pausa": 0.18, "olhos": false (não mexer nos olhos: já estão na cor),
 "ini": {"7": 1.38}, "fim": {"1": 5.03}, "tira": {"16": [[4.236, 4.819]]}}      ini/fim/tira em segundos do clipe; o "tira" em quadros inteiros (1/24)
Depois: transcrever os prontos de novo e comparar com a fala; olhar os olhos e as emendas; no pedido do editor, "cortar": false."""
import importlib.util, json, os, subprocess, sys
import cv2, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('olhos', os.path.join(AQUI, 'cor_dos_olhos.py')); OLHOS = importlib.util.module_from_spec(_s); _s.loader.exec_module(OLHOS)
SR, FPS, B, ALVO = 48000, 24, [80 * 2 ** (k / 3) for k in range(22)], -12.5


def ff(af, x=None, arq=None):
    e = ['-i', arq, '-vn'] if arq else ['-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-']
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', *e, '-af', af, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], input=None if arq else x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()


def tom(x):
    x = x[::3]; sr = SR / 3; o = []; e = np.array([np.sqrt((x[i:i + 640] ** 2).mean()) for i in range(0, len(x) - 640, 240)]); lim = np.percentile(e, 60) * .5
    for k, i in enumerate(range(0, len(x) - 640, 240)):
        if e[k] < lim: continue
        r = np.fft.irfft(np.abs(np.fft.rfft(x[i:i + 640] * np.hanning(640), 2048)) ** 2)[:400]; r /= r[0] + 1e-12; p = int(np.argmax(r[50:200])) + 50
        if r[p] > .5: o.append(sr / p)
    return float(np.median(o))


def brilho(x):
    n = 4096; X = np.array([np.abs(np.fft.rfft(x[i:i + n] * np.hanning(n))) ** 2 for i in range(0, len(x) - n, n // 2)]); en = X.sum(1); X = X[en > np.percentile(en, 45)].mean(0); f = np.fft.rfftfreq(n, 1 / SR)
    d = np.array([10 * np.log10(X[(f >= a / 2 ** (1 / 6)) & (f < a * 2 ** (1 / 6))].mean() + 1e-12) for a in B]); return d - d[(np.array(B) > 200) & (np.array(B) < 3000)].mean()


def nivel(v): n = SR // 50; e = 20 * np.log10(np.sqrt((v[:len(v) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-6); return np.percentile(e[e > -60], 90)


class Clipes:
    def __init__(s, c): s.c = c; s.flow = set(c.get('flow', [])); s.vj = os.path.join(c['saida'], 'voz.json'); os.makedirs(c['saida'], exist_ok=True)
    def vel(s, i): return s.c.get('velocidade_flow', .9) if i in s.flow else s.c.get('velocidade', 1.05)
    def arq(s, i): return os.path.join(s.c['clipes'], f'clip_{i}.mp4')

    def segs(s, i):
        W = json.load(open(os.path.join(s.c['palavras'], f'{i}.json')))['words']; P = s.c.get('pausa', .18); g = lambda k, d: s.c.get(k, {}).get(str(i), d)
        a, b, c = g('ini', max(0, W[0][1] - .10)), g('fim', W[-1][2] + .12), [tuple(x) for x in g('tira', [])]
        for u, w in zip(W, W[1:]):
            x, y = u[2], w[1]
            if y - x > .34 and x >= a and not any(p < y and q > x for p, q in c) and y - x - P > .04: c.append((x + P * .55, y - P * .45))
        o, t = [], a
        for p, q in sorted(c):
            if q <= a or p >= b: continue
            o.append((t, p)); t = q
        o.append((t, b)); d = sum(q - p for p, q in o); o[-1] = (o[-1][0], o[-1][1] + (np.ceil(d * FPS - 1e-6) / FPS - d)); return o

    def fala(s, i):
        x = ff('highpass=f=70' + (',afftdn=nr=8:nf=-52' if i in s.flow else ''), arq=s.arq(i)); L = []
        for p, q in s.segs(i):
            n = int(round(q * SR)) - int(round(p * SR)); y = x[int(round(p * SR)):][:n]; y = np.pad(y, (0, n - len(y))).copy(); f = int(.006 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); L.append(y)
        return np.concatenate(L)

    def muda(s, i, y, pitch, eq=None):
        return ff(f'rubberband=tempo={s.vel(i)}:pitch={pitch:.4f}:formant=preserved:pitchq=quality:transients=smooth' + (",firequalizer=gain_entry='" + ';'.join(f'entry({b:.0f},{g})' for b, g in zip(B, eq)) + "'" if eq else ''), y)

    def medir(s):
        n = sorted(int(f[5:-4]) for f in os.listdir(s.c['clipes']) if f.startswith('clip_') and f.endswith('.mp4')); r = ff('anull', arq=s.c['referencia_voz']); R, alvo = brilho(r), tom(r[:SR * 60]); pit, L = {}, {True: [], False: []}
        for i in n:
            y = s.fala(i); t = tom(y); pit[i] = min(1.2, max(.97, (alvo / t) ** .95)); z = s.muda(i, y, pit[i]); L[i in s.flow].append(brilho(z)); print(f'clip {i}: tom {t:.0f} -> {tom(z):.0f} Hz (a referência, {alvo:.0f})', flush=True)
        q = lambda k: np.clip(np.convolve(np.pad(R - np.mean(L[k], 0), 1, mode='edge'), [.25, .5, .25], 'valid') * .85, -6, 6).round(1).tolist() if L[k] else None
        json.dump({'pitch': pit, 'muse': q(False), 'flow': q(True)}, open(s.vj, 'w'))

    def quadros(s, i):
        c = cv2.VideoCapture(s.arq(i)); o = []
        while True:
            r, f = c.read()
            if not r: return o
            o.append(cv2.resize(f, (1080, 1920), interpolation=cv2.INTER_LANCZOS4))

    def alinha(s, ref, img):
        """o fundo (o teto, os móveis e a mesa) do Flow em cima do fundo do Muse; o meio, onde ela se mexe, fica de fora"""
        g = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (ref, img)]; m = np.zeros_like(g[0]); m[:921] = 255; m[518:, 194:864] = 0; m[1651:] = 255; o = cv2.ORB_create(6000); k, d = zip(*[o.detectAndCompute(x, m) for x in g])
        M = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, True).match(d[1], d[0]), key=lambda x: x.distance)[:700]; T, inl = cv2.estimateAffinePartial2D(np.float32([k[1][x.queryIdx].pt for x in M]), np.float32([k[0][x.trainIdx].pt for x in M]), ransacReprojThreshold=4)
        return T if inl.sum() > 60 and .9 < np.hypot(T[0, 0], T[1, 0]) < 1.12 else None

    def fazer(s, i, ref):
        V = json.load(open(s.vj)); F = s.quadros(i); S = s.segs(i); v = s.vel(i); n = round(sum(q - p for p, q in S) / v * FPS); T = s.alinha(ref, F[0]) if i in s.flow else None; O = None if i in s.flow or not s.c.get('olhos', True) else OLHOS.centros(F)[0]
        y = s.muda(i, s.fala(i), V['pitch'][str(i)], V['flow' if i in s.flow else 'muse']); y *= 10 ** ((ALVO - nivel(y)) / 20); m = int(n / FPS * SR); y = np.pad(y, (0, max(0, m - len(y))))[:m]; w = os.path.join(s.c['saida'], f'{i}.f32'); y.astype(np.float32).tofile(w)
        pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', w, '-af', 'alimiter=limit=0.89:level=false', '-c:v', 'libx264', '-crf', '12',
                               '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-threads', '2', '-c:a', 'pcm_s16le', '-shortest', os.path.join(s.c['saida'], f'clip_{i:02}.mov')], stdin=subprocess.PIPE); lim = np.cumsum([0] + [q - p for p, q in S])
        for k in range(n):
            t = (k + .5) / FPS * v; j = min(np.searchsorted(lim, t, 'right') - 1, len(S) - 1); q = min(max(int((S[j][0] + t - lim[j]) * FPS), 0), len(F) - 1); f = F[q] if O is None else OLHOS.corrigir(F[q], O[q])
            pr.stdin.write((f if T is None else cv2.warpAffine(f, T, (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)).tobytes())
        pr.stdin.close(); pr.wait(); os.remove(w); print(f'clip {i}: {n / FPS:.2f} s' + ('' if T is None else ', no quadro do Muse') + ('' if i in s.flow or O is not None or not s.c.get('olhos', True) else ', AVISO: não achei os olhos'), flush=True)


if __name__ == '__main__':
    C = Clipes(json.load(open(sys.argv[1], encoding='utf-8')))
    if sys.argv[2] == 'medir': C.medir()
    else: r = C.quadros(C.c['quadro_de_referencia'])[0] if C.flow else None; [C.fazer(int(i), r) for i in sys.argv[2].split(',')]
