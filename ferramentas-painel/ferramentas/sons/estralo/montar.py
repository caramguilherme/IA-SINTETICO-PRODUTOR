#!/usr/bin/env python3
"""Os sons do estralo (24/12/2026; o aluno: "preciso do som com o estralo no fim, que foi falado"). Monta os 3 daqui a partir dos originais:
1 = o "fingertips" sozinho; 2 = o riser do aluno que termina no "fingertips"; 3 = o riser do aluno que termina num estalo de dedos de verdade.
Uso: python3 -I montar.py <fingertips.mp3 original> <estalo-de-dedos.mp3 original>"""
import os, subprocess, sys
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R = 48000


def ler(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, 2).copy()


def pico(x, db): return x * (10 ** (db / 20) / np.abs(x).max())


def grava(nome, x): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-b:a', '192k', os.path.join(A, nome)], input=x.astype(np.float32).tobytes(), check=True); print(nome, f'{len(x) / R:.1f} s')


def some(x, t): n = int(t * R); x = x.copy(); x[-n:] *= np.linspace(1, 0, n)[:, None] ** 2; return x


def batida(x):  # o 1º momento em que o som passa de -12 dB do pico
    return int(np.argmax(np.abs(x).max(1) > np.abs(x).max() * .25))


def junta(riser, golpe, pausa):
    fim = int(np.abs(riser).max(1).argmax()); r = pico(riser[:fim], -9); k = int(.004 * R); r[-k:] *= np.linspace(1, 0, k)[:, None]
    b = batida(golpe); ini = max(0, b - int(.01 * R)); g = pico(golpe[ini:], -2); s = np.zeros((int(pausa * R), 2), np.float32); return np.concatenate([r, s, g])


def main():
    f, d = ler(sys.argv[1])[:int(4.95 * R)], ler(sys.argv[2]); ris = ler(os.path.join(A, '..', 'riser sound effect (aluno).mp3'))
    ris = ris[int(1.7 * R):]; grava('1-fingertips.mp3', some(pico(f, -2), .8)); grava('2-riser-e-fingertips.mp3', some(junta(ris, f[:int(3.0 * R)], 0), 1.2)); grava('3-riser-e-estalo-de-dedos.mp3', junta(ris, np.concatenate([d, np.zeros((R // 3, 2), np.float32)]), .06))


main()
