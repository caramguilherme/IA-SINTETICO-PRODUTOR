#!/usr/bin/env python3
"""Qual das músicas do aluno (a pasta musicas/) toca em cada vídeo da mineração (24/12/2026). É a ideia do Shazam: os pares de picos do
espectro, que resistem à voz por cima. Uso:  python3 -I que_musica.py video1.mp4 [video2.mp4 …]     (antes: musicas/baixar.py)
Abaixo de MINIMO coincidências = nenhuma das nossas. Não acha a música com a velocidade ou o tom mudado.
Medido em 24/12/2026 em 30 virais (14 e 16/12): os 7 achados deram de 27 a 240; os outros 23, no máximo 6; a música posta a -18 dB
embaixo da fala do nora100 (o controle), 74.

--parecida (o aluno, 24/12/2026: "se for uma musica diferente, que a gente nao tem, ai vai ser algo parecido"): no vídeo com nenhuma das nossas,
tira a voz (o separador do analisar_audio.py, ~15 s por vídeo) e compara o timbre do fundo, nas pausas da fala, com o de cada música: as 3 mais
próximas, com a distância em dB (até PERTO, parecida). O teste: PARECIDA_TESTE no musicas/LEIA.md."""
import collections, concurrent.futures as cf, glob, importlib.util, os, pickle, subprocess, sys, tempfile
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R, MINIMO, PERTO = 11025, 15, 8.0; C = os.path.expanduser('~/.cache/nora-som/que-musica'); os.makedirs(C, exist_ok=True)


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


FAIXAS = [100 * 2 ** (i / 3) for i in range(15)]                       # de 100 Hz a 3,2 kHz, em terços de oitava
INICIO = {'02': 36, '12': 15, '13': 40}                                # as que demoram a entrar (o "musica_ini" do LEIA.md)


def timbre(x, voz=None):
    from scipy.signal import stft
    F, _, Z = stft(x, 44100, nperseg=8192, noverlap=4096); P = np.abs(Z) ** 2; E = np.array([P[(F >= a) & (F < a * 2 ** (1 / 3))].sum(0) for a in FAIXAS])
    if voz is not None: v = (np.abs(stft(voz, 44100, nperseg=8192, noverlap=4096)[2]) ** 2).sum(0); E = E[:, v < np.percentile(v, 35)]
    L = 10 * np.log10(np.median(E, 1) + 1e-12); return L - L.mean()


def timbre_musica(arq):
    n = os.path.basename(arq); p = os.path.join(C, f'timbre-{n}-{os.path.getsize(arq)}.npy')
    if not os.path.exists(p):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(INICIO.get(n[:2], 0)), '-t', '60', '-i', arq, '-ac', '1', '-ar', '44100', '-f', 'f32le', '-'], capture_output=True).stdout
        np.save(p, timbre(np.frombuffer(raw, dtype=np.float32)))
    return n, np.load(p)


def parecidas(arq):
    s = importlib.util.spec_from_file_location('aa', os.path.join(A, 'analisar_audio.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, 'x.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '15', '-t', '16', '-i', arq, '-vn', '-ar', '44100', '-ac', '2', w]); v, f = [np.asarray(z, float) for z in m.separar(m.ler_estereo(w))[:2]]
    um = lambda z: z.mean(0) if z.shape[0] <= 2 else z.mean(1); v, f = um(v), um(f); db = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
    if db(f) < db(v) - 38: return 'quase sem música'
    t = timbre(f, v); r = sorted((float(np.sqrt(((t - b) ** 2).mean())), n) for n, b in map(timbre_musica, lista()))[:3]
    return ('parecida: ' if r[0][0] <= PERTO else 'nenhuma bem parecida; as mais próximas: ') + ', '.join(f'{n} ({x:.1f})' for x, n in r)


def lista(): return sorted(x for x in glob.glob(os.path.join(A, 'musicas', '*')) if x.lower().endswith(('.mp3', '.m4a', '.wav')))


def main():
    par = '--parecida' in sys.argv; vs = [a for a in sys.argv[1:] if a != '--parecida']
    M = lista()
    if not M: sys.exit('a pasta musicas/ está vazia: rodar o musicas/baixar.py')
    with cf.ProcessPoolExecutor(4) as ex:
        mus = list(ex.map(musica, M)); conta = collections.Counter()
        for v, hv in ex.map(video, vs):
            r = []
            for nome, hm in mus:
                c = collections.Counter((b - a) // 2 for h, tv in hv.items() if h in hm for a in tv for b in hm[h]); r.append((c.most_common(1)[0] if c else (0, 0), nome))
            (q, n), nome = max(((x[1], x[0]), y) for x, y in r) if r else ((0, 0), '')
            if q >= MINIMO: conta[nome] += 1; print(f'{os.path.basename(v)}: {nome} ({q} coincidências)', flush=True)
            else: print(f'{os.path.basename(v)}: nenhuma das nossas' + (f'; {parecidas(v)}' if par else ''), flush=True)
    print('\nAs que mais aparecem:', '; '.join(f'{n} em {k}' for n, k in conta.most_common()) or 'nenhuma')


if __name__ == '__main__': main()
