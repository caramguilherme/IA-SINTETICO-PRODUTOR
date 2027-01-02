#!/usr/bin/env python3
"""Mede o tom da voz de cada cena do vídeo do app e leva todas ao mesmo (195 Hz, a voz da Nora), sem mexer no ritmo nem na boca (feito no nora106, 31/12/2026;
virou ferramenta em 01/01/2027, depois de uma pessoa comentar "different voices" no perfume). O app entrega as cenas com a voz de 171 a 225 Hz.
Uso: python3 -I igualar_voz.py <video.mp4> <corte1,corte2,...> <saida.wav> [--alvo 195] [--so-medir] [--hz 184,181,...]
  os cortes são os segundos em que cada cena nova começa (sem o 0 e sem o fim); --hz usa os valores dados no lugar da medida (pyin, ~1 s por cena).
A saída é só o som (wav 48 kHz): juntar com `ffmpeg -i video -i saida.wav -map 0:v -map 1:a -c:v copy`. Conferir "igual" perto de 1 e "desvio" perto de 0 em cada cena."""
import argparse, subprocess
import numpy as np
SR = 48000


def le(p, sr=SR): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vn', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def env(z): return np.array([np.sqrt((z[i:i + 480] ** 2).mean()) for i in range(0, len(z) - 480, 480)])


def hz(s):
    import librosa
    f, _, _ = librosa.pyin(s[::3], fmin=90, fmax=400, sr=SR // 3, frame_length=1024, hop_length=320); return float(np.nanmedian(f))


def main():
    a = argparse.ArgumentParser(); a.add_argument('video'); a.add_argument('cortes'); a.add_argument('saida'); a.add_argument('--alvo', type=float, default=195); a.add_argument('--so-medir', action='store_true'); a.add_argument('--hz'); o = a.parse_args()
    x = le(o.video); y = x.copy(); C = [0.0] + [float(c) for c in o.cortes.split(',') if c] + [len(x) / SR]; H = [float(v) for v in o.hz.split(',')] if o.hz else None
    for i in range(len(C) - 1):
        ini, fim = int(C[i] * SR), min(int(C[i + 1] * SR), len(x)); s = x[ini:fim]; f = H[i] if H else hz(s); r = o.alvo / f
        if o.so_medir or abs(r - 1) < .035: print(f'cena {i + 1}: {f:.0f} Hz' + ('' if o.so_medir else ', fica')); continue
        p = np.concatenate([s, np.zeros(SR // 2, np.float32)])
        t = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'rubberband=pitch={r:.4f}:formant=preserved:pitchq=quality', '-f', 'f32le', '-'], input=p.tobytes(), capture_output=True, check=True).stdout, np.float32)
        e1, e2 = env(s), env(t); k = max(range(-12, 13), key=lambda q: np.corrcoef(e1[20:-20], np.roll(e2, -q)[20:20 + len(e1) - 40])[0, 1]); t = np.roll(t, -k * 480)[:len(s)]; t = np.pad(t, (0, len(s) - len(t)))
        t = t * np.sqrt((s ** 2).mean()) / (np.sqrt((t ** 2).mean()) + 1e-9); n = 480; w = np.linspace(0, 1, n); t[:n] = s[:n] * (1 - w) + t[:n] * w; t[-n:] = t[-n:] * (1 - w) + s[-n:] * w; y[ini:fim] = t
        print(f'cena {i + 1}: {f:.0f} -> {o.alvo:.0f} Hz, desvio {k * 10} ms, igual {np.corrcoef(env(s), env(t))[0, 1]:.3f}')
    if not o.so_medir:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', o.saida], input=np.clip(y, -1, 1).astype(np.float32).tobytes(), check=True); print('ok', o.saida)


if __name__ == '__main__': main()
