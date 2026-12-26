#!/usr/bin/env python3
"""O som do hook visual, do tamanho exato do hook (24/12/2026; o aluno: "no hook visual, o som vai subindo com o riser que temos, e ai quando termina
ele, vem o estalo. mas o som/audio vai aumentando sabe, igual nos riser"; "junto com os outros dois riser"; "tem que acabar exatamente quando acaba").
Os 3 sons dele: o riser lento sobe o hook inteiro, o metálico entra nos últimos 1,8 s e, quando os 2 acabam, vem o estalo; o eco some no fim do hook.
O volume é medido como o celular toca (acima de 250 Hz), contra a voz: começa em COMECO e cresce em linha reta até FIM, e o estalo bate em ESTALO.
Aprovado por ele ouvindo (24/12/2026 ~16h00: "perfeito… é isso mesmo"): não mudar os volumes sem ele pedir. Os números saem de 9 hooks mudos das minerações de 14 e 16/12: neles o som se ouve desde o 1º meio segundo (de -10 a -28 dB da voz) e chega perto dela.
Uso: python3 -I som_do_hook.py <segundos do hook> <saida.wav>      (o editar_preset.py já chama com "som_do_hook": true)"""
import os, subprocess, sys
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(A, 'sons'); R = 48000
VOZ, COMECO, FIM, ESTALO, ECO, VAO = -20.0, -20.0, -4.0, 1.0, 0.55, 0.03


def ler(p, *f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, *f, '-ac', '2', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, 2).copy()


def celular(x, w=0.05):
    from scipy.signal import butter, sosfilt
    y = sosfilt(butter(4, 250, 'hp', fs=R, output='sos'), x.mean(1)); n = int(R * w); return 20 * np.log10(np.sqrt((y[:len(y) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-9)


def rampa(x, a, b):
    """Leva o volume do som a subir em linha reta de a até b (dB contra a voz), sem apagar o desenho dele (corrige a média de 0,6 s)."""
    e = celular(x); k = min(13, max(3, len(e) // 2 * 2 - 1)); m = np.convolve(np.pad(e, k // 2, mode='edge'), np.ones(k) / k, 'valid')[:len(e)]
    alvo = VOZ + np.linspace(a, b, len(e)); g = np.clip(alvo - m, -40, 45); t = (np.arange(len(e)) + .5) * .05 * R
    return x * (10 ** (np.interp(np.arange(len(x)), t, g) / 20))[:, None]


def montar(dur, saida, so_estalo=False, mais=0.0, teto=.89):
    """so_estalo (25/12/2026, o nora102): na cópia que leva as subidas do próprio viral, entra só o estalo do aluno, na mesma hora e volume aprovados.
    mais: quantos dB o estalo sobe acima do aprovado ("o estalo tem que ser maior", 25/12/2026); teto: o pico que cabe na mistura (o que passa é arredondado,
    não cortado, para o golpe não encolher no limitador do vídeo)."""
    n = int(dur * R); sobe = dur - ECO - VAO
    if sobe < 1.5: raise SystemExit(f'hook de {dur:.1f} s: curto demais para o riser e o estalo')
    lento = os.path.join(S, 'riser sound effect (aluno).mp3'); f0 = ler(lento); fim = int(np.abs(f0).max(1).argmax()) / R; ini = 1.7
    v = (fim - ini) / sobe; tempo = []  # estica ou encolhe o trecho que sobe para caber no hook
    while v < .5: tempo.append(.5); v /= .5
    while v > 2: tempo.append(2.0); v /= 2
    tempo.append(v); r1 = ler(lento, '-af', f'atrim={ini}:{fim},asetpts=PTS-STARTPTS,' + ','.join(f'atempo={q:.5f}' for q in tempo))
    m = int(sobe * R); r1 = np.pad(r1, ((max(0, m - len(r1)), 0), (0, 0)))[-m:]; r1 = rampa(r1, COMECO, FIM - 2)
    met = ler(os.path.join(S, 'Riser Metallic Sound Effect shorts (aluno).mp3')); mf = int(np.abs(met).max(1).argmax()) + int(.02 * R); met = met[max(0, mf - int(1.6 * R)):mf]; met = met[-m:]
    r2 = rampa(met, COMECO, FIM - 3); x = np.zeros((n, 2), np.float32); x[:m] += r1.astype(np.float32); x[m - len(r2):m] += r2.astype(np.float32)
    k = int(.12 * R); x[:k] *= np.linspace(0, 1, k)[:, None]; k = int(.006 * R); x[m - k:m] *= np.linspace(1, 0, k)[:, None]
    if so_estalo: x[:] = 0
    e = ler(os.path.join(S, 'estralo', 'finger-snap-eco-tiktok-6817171502677362690.m4a')); b = int(np.argmax(np.abs(e).max(1) > np.abs(e).max() * .25)); p = int(.008 * R)
    e = e[max(0, b - p):][:n - (m + int(VAO * R)) + p].copy(); c = int(.35 * R); e[-c:] *= (np.cos(np.linspace(0, np.pi, c)) * .5 + .5)[:, None]
    alvo = VOZ + ESTALO + mais; e0 = e.copy(); g = alvo - celular(e).max()
    for _ in range(12):  # sobe até o volume pedido, com o pico arredondado no teto
        e = np.tanh(e0 * 10 ** (g / 20) / teto) * teto; f = alvo - celular(e).max()
        if f < .2 or g > 40: break
        g += f * 1.3
    x[n - len(e):] += e
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(R), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', saida], input=x.astype(np.float32).tobytes(), check=True)
    return m / R + VAO


if __name__ == '__main__':
    g = montar(float(sys.argv[1]), sys.argv[2]); x = ler(sys.argv[2]); e = celular(x, .5); print(f'o estalo aos {g:.2f} s; a cada 0,5 s, contra a voz:', [int(round(q - VOZ)) for q in e])
