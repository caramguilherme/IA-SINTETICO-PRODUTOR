#!/usr/bin/env python3
"""Qual das músicas do aluno (a pasta musicas/) toca em cada vídeo da mineração (24/12/2026). É a ideia do Shazam: os pares de picos do
espectro, que resistem à voz por cima. Uso:  python3 -I que_musica.py video1.mp4 [video2.mp4 …]     (antes: musicas/baixar.py)
Abaixo de MINIMO coincidências = nenhuma das nossas. Não acha a música com a velocidade ou o tom mudado.
Medido em 24/12/2026 em 30 virais (14 e 16/12): os 7 achados deram de 27 a 240; os outros 23, no máximo 6; a música posta a -18 dB
embaixo da fala do nora100 (o controle), 74."""
import collections, concurrent.futures as cf, glob, os, pickle, subprocess, sys
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R, MINIMO = 11025, 15; C = os.path.expanduser('~/.cache/nora-som/que-musica'); os.makedirs(C, exist_ok=True)


def marcas(arq, dens, seg):
    from scipy.ndimage import maximum_filter
    from scipy.signal import stft
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-t', str(seg), '-i', arq, '-vn', '-ac', '1', '-ar', str(R), '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768; d = collections.defaultdict(list)
    if len(x) < 4096: return dict(d)
    M = 20 * np.log10(np.abs(stft(x, R, nperseg=2048, noverlap=2048 - 256)[2]) + 1e-7)[8:460]
    f, t = np.where((maximum_filter(M, size=(21, 15)) == M) & (M > -85)); s = M[f, t]; g = (t * 256 / R).astype(int); p = []
    for k in np.unique(g): i = np.where(g == k)[0]; i = i[np.argsort(-s[i])[:dens]]; p += list(zip(t[i].tolist(), f[i].tolist()))
    p.sort()
    for i, (a, fa) in enumerate(p):
        n = 0
        for b, fb in p[i + 1:]:
            if b - a < 2: continue
            if b - a > 90 or n >= 8: break
            d[(fa, fb, b - a)].append(a); n += 1
    return dict(d)


def musica(arq):
    p = os.path.join(C, f'{os.path.basename(arq)}-{os.path.getsize(arq)}.pkl')
    if not os.path.exists(p): pickle.dump(marcas(arq, 30, 300), open(p, 'wb'))
    return os.path.basename(arq), pickle.load(open(p, 'rb'))


def video(arq): return arq, marcas(arq, 40, 240)


def main():
    M = sorted(x for x in glob.glob(os.path.join(A, 'musicas', '*')) if x.lower().endswith(('.mp3', '.m4a', '.wav')))
    if not M: sys.exit('a pasta musicas/ está vazia: rodar o musicas/baixar.py')
    with cf.ProcessPoolExecutor(4) as ex:
        mus = list(ex.map(musica, M)); conta = collections.Counter()
        for v, hv in ex.map(video, sys.argv[1:]):
            r = []
            for nome, hm in mus:
                c = collections.Counter((b - a) // 2 for h, tv in hv.items() if h in hm for a in tv for b in hm[h]); r.append((c.most_common(1)[0] if c else (0, 0), nome))
            (q, n), nome = max(((x[1], x[0]), y) for x, y in r) if r else ((0, 0), '')
            if q >= MINIMO: conta[nome] += 1; print(f'{os.path.basename(v)}: {nome} ({q} coincidências)', flush=True)
            else: print(f'{os.path.basename(v)}: nenhuma das nossas', flush=True)
    print('\nAs que mais aparecem:', '; '.join(f'{n} em {k}' for n, k in conta.most_common()) or 'nenhuma')


if __name__ == '__main__': main()
