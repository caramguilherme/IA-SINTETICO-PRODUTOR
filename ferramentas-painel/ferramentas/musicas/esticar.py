#!/usr/bin/env python3
"""Estica uma música que acaba (ou some) antes do vídeo, emendando nela mesma (25/12/2026, o nora101: a parte cheia da Horizons vai de ~30 a ~150 s
e o vídeo tem 2:21; sem isso ela sumia no CTA). Uso: python3 -I esticar.py <musica.mp3> <de> <até> <segundos que o vídeo pede> <saida.wav>
<de> e <até> = o trecho cheio dela. Acha o ponto em que o acorde é o mais parecido com o do fim do trecho e cruza os dois por 4 s."""
import subprocess, sys
import numpy as np

SR, X = 48000, 4.0


def acorde(m, t, n=X):
    """as 12 notas (a força de cada uma) no pedaço que começa em t."""
    y = m[int(t * SR):int((t + n) * SR):6]; f = np.fft.rfftfreq(len(y), 6 / SR); e = np.abs(np.fft.rfft(y * np.hanning(len(y)))); ok = (f > 80) & (f < 2000)
    c = np.bincount(np.round(12 * np.log2(f[ok] / 440)).astype(int) % 12, weights=e[ok], minlength=12); return c / (np.linalg.norm(c) + 1e-9)


def main(arq, de, ate, pede, sai):
    de, ate, pede = float(de), float(ate), float(pede)
    v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', arq, '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout, np.int16).reshape(-1, 2).astype(np.float32) / 32768
    m = v.mean(1); out = v[int(de * SR):int(ate * SR)].copy(); N = int(X * SR); r = np.linspace(0, 1, N)[:, None]; fim = ate
    while len(out) < pede * SR:
        alvo = acorde(m, fim - X); cand = np.arange(de, ate - 45, .25)
        if not len(cand): sys.exit('o trecho cheio é curto demais para emendar (menos de 45 s): escolher outra música')
        s = max(cand, key=lambda t: float(acorde(m, t) @ alvo)); b = v[int(s * SR):int(ate * SR)]
        db = 20 * np.log10(np.sqrt((out[-N:] ** 2).mean()) / (np.sqrt((b[:N] ** 2).mean()) + 1e-9)); print(f'emenda aos {len(out) / SR - X:.1f} s do vídeo: volta para o segundo {s:.2f} da música (acorde {float(acorde(m, s) @ alvo):.3f} de 1; volume {db:+.1f} dB de diferença)')
        out = np.concatenate([out[:-N], out[-N:] * np.sqrt(1 - r) + b[:N] * np.sqrt(r), b[N:]])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ac', '2', '-ar', str(SR), '-i', '-', sai], input=(np.clip(out[:int(pede * SR)], -1, 1) * 32767).astype(np.int16).tobytes(), check=True); print('ok', sai, f'{pede:.0f} s')


if __name__ == '__main__': main(*sys.argv[1:6]) if len(sys.argv) >= 6 else sys.exit(__doc__)
