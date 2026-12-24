#!/usr/bin/env python3
"""O som do hook visual (24/12/2026; o aluno escolheu o riser dele com um estalo de dedos no fim, "é a opçao 3", e depois mandou o estalo certo:
"O som do estalo eh esse", o "Finger snap finger patchon reverberation", da TOKU SPACE MUSIC, no TikTok). O riser sobe por 3,6 s, um respiro
de 60 ms, o estalo, e o eco dele some em ECO segundos: o som acaba ali, que é o fim do hook ("fim-do-hook" no pedido da edição).
Sai em ../riser e estalo de dedos (aluno).mp3. Uso: python3 -I montar.py"""
import os, subprocess
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R = 48000; ECO = 0.55; GOLPE = 3.60


def ler(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, 2).copy()


def pico(x, db): return x * (10 ** (db / 20) / np.abs(x).max())


def main():
    r = ler(os.path.join(A, '..', 'riser sound effect (aluno).mp3'))[int(1.7 * R):]; r = pico(r[:int(np.abs(r).max(1).argmax())], -9)
    e = ler(os.path.join(A, 'finger-snap-eco-tiktok-6817171502677362690.m4a')); b = int(np.argmax(np.abs(e).max(1) > np.abs(e).max() * .25)); e = pico(e[max(0, b - int(.008 * R)):], -2)
    g = int(GOLPE * R); r = r[-(g - int(.06 * R)):]; k = int(.004 * R); r[-k:] *= np.linspace(1, 0, k)[:, None]  # o riser acaba 60 ms antes do estalo
    n = int(ECO * R) + int(.008 * R); e = e[:n].copy(); f = int(.35 * R); e[-f:] *= (np.cos(np.linspace(0, np.pi, f)) * .5 + .5)[:, None]
    x = np.zeros((g + int(ECO * R), 2), np.float32); x[:len(r)] = r; x[-n:] += e
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-b:a', '192k', os.path.join(A, '..', 'riser e estalo de dedos (aluno).mp3')], input=x.tobytes(), check=True); print(f'{len(x) / R:.2f} s; o estalo aos {GOLPE:.2f} s; o eco some em {ECO:.2f} s')


main()
