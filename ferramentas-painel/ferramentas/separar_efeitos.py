#!/usr/bin/env python3
"""Os efeitos sem a música (15/12/2026; regra 12.4b): o MRX separa o som em 3 partes, a fala, a música e os efeitos.

O pedido do aluno (15/12): "quero que vc entenda onde ta esses sons, quais sons são esses, e salve eles… vc vai analisar os
sons que eu te mandar nas mineraçoes, e baixar eles (riser, e sons do mesmo grupo). musica nao"; e "veja se nao tem alguma
ferramenta mais rapida e melhor, no github".

O modelo: o MRX do MERL ("The Cocktail Fork Problem", ICASSP 2022; https://github.com/merlresearch/cocktail-fork-separation,
licença MIT), na exportação ONNX int8 de https://huggingface.co/audiojs/mrx (31 MB, sha256 abaixo). Roda no onnxruntime, sem
o PyTorch: ~1 min por vídeo de 2:30. A ordem que funciona melhor: 1º o Kim_Vocal_2 tira a voz (o `analisar_audio.py` já faz
e grava o `<nome>-fundo-sem-voz.m4a`), e o MRX, no fundo sem a voz, separa a música dos efeitos. No m04 de 14/12 (a marlowe),
o riser do começo ficou 14 dB acima do resto da parte dos efeitos, e o Whisper não ouve palavra nela.

Uso (python3 -I): separar_efeitos.py ENTRADA SAIDA.wav [--musica SAIDA-MUSICA.wav]
"""
import os, sys, subprocess
import numpy as np

SR, NS, HOP = 44100, (1024, 2048, 8192), 256
MRX = ('audiojs/mrx', 'mrx.int8.onnx')
MRX_SHA = 'd876c92d224f5d8cd2207d528b23369da895a6de71fb24132416fcb16f9f8424'
_S = None


def sessao():
    global _S
    if _S is None:
        import hashlib, onnxruntime as ort
        from huggingface_hub import hf_hub_download
        arq = hf_hub_download(*MRX)
        if hashlib.sha256(open(arq, 'rb').read()).hexdigest() != MRX_SHA:
            raise RuntimeError('o mrx.int8.onnx baixado não é o do audiojs/mrx (sha256 diferente)')
        _S = ort.InferenceSession(arq)
    return _S


def ler(path):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                       capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise RuntimeError(f'o ffmpeg não leu {path}: {r.stderr[-300:]!r}')
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)


def separar(x, bloco=30.0):
    """(música, fala, efeitos) de um áudio mono a 44,1 kHz, em blocos de 30 s com 2 s de sobra de cada lado."""
    import librosa
    s = sessao()
    try:  # o modelo espera -27 LUFS (o separate.py do MERL); sem o pyloudnorm, o RMS a -27 dBFS chega perto
        import pyloudnorm as pyln
        g = 10 ** ((-27 - pyln.Meter(SR).integrated_loudness(x)) / 20)
    except Exception:
        g = 10 ** ((-27 - 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)) / 20)
    if not np.isfinite(g) or g <= 0:
        g = 1.0
    xn = x * g
    out = np.zeros((3, len(x)))
    passo, sobra = int(bloco * SR), int(2 * SR)
    for i0 in range(0, len(x), passo):
        a, b = max(0, i0 - sobra), min(len(x), i0 + passo + sobra)
        seg = xn[a:b]
        Xs = [librosa.stft(seg, n_fft=n, hop_length=HOP, window='hann', center=True, pad_mode='reflect') / np.sqrt(n) for n in NS]
        T = min(X.shape[1] for X in Xs)
        Xs = [X[:, :T] for X in Xs]
        o = s.run(None, {f'mag_{n}': np.abs(X)[None].astype(np.float32) for n, X in zip(NS, Xs)})
        y = np.zeros((3, len(seg)))
        for n, X, M in zip(NS, Xs, o):  # a fonte é a soma, nas 3 resoluções, da iSTFT da máscara vezes o espectro
            for k in range(3):
                y[k] += librosa.istft(M[0, k] * X * np.sqrt(n), hop_length=HOP, window='hann', center=True, length=len(seg))
        out[:, i0:min(len(x), i0 + passo)] = y[:, i0 - a:i0 - a + min(passo, len(x) - i0)]
    return out / g


def main():
    import soundfile as sf
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    x = ler(a[0])
    mus, _, ef = separar(x)
    sf.write(a[1], ef.astype(np.float32), SR)
    if '--musica' in a:
        sf.write(a[a.index('--musica') + 1], mus.astype(np.float32), SR)
    print(f'efeitos: {a[1]} ({len(x) / SR:.1f} s)')


if __name__ == '__main__':
    main()
