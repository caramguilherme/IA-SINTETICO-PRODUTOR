#!/usr/bin/env python3
"""O mesmo som? (15/12/2026; regra 12.4b): compara 2 recortes pelo próprio som, para a galeria não guardar 2 vezes o mesmo efeito.

O pedido do aluno (15/12): "veja se os sons que tem nos videos, se ja nao sao usados em outros videos, se sim, ai vc nao precisa
salvar todos pq ja temos o original na galeria… agr se for um som novo, que nao temos, ai vc salva."

O CLAP do `analisar_audio.py` diz se 2 sons são "do mesmo tipo" (2 risers diferentes dão 0,9); aqui a pergunta é outra: é o
mesmo arquivo de som? A 1ª tentativa (15/12), pelo espectro, dava 1,00 a impactos diferentes (todos têm a batida e a queda);
a medida que ficou é a correlação das ondas, amostra por amostra, no melhor deslocamento. O limite (IGUAL) foi calibrado com a galeria em 15/12 (o
`--calibrar` mostra os pares).

Uso (python3 -I): som_igual.py A B  ·  som_igual.py --calibrar PASTA_DA_GALERIA
"""
import os, sys, glob, subprocess
import numpy as np

SR = 22050
IGUAL = 0.80  # calibrado em 15/12 (o docstring do --calibrar)
_CACHE = {}


def onda(arq):
    """A onda do som (mono, 22 kHz, de 150 Hz a 8 kHz: sem o grave da música e sem o chiado)."""
    if arq in _CACHE:
        return _CACHE[arq]
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', arq, '-vn', '-af', 'highpass=f=150,lowpass=f=8000',
                          '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    _CACHE[arq] = np.frombuffer(raw, np.float32).astype(np.float64)
    return _CACHE[arq]


def similaridade(a, b, max_lag=0.4):
    """A correlação das 2 ondas no melhor deslocamento (até 0,4 s), normalizada pela energia do trecho em comum: perto de 1 só
    quando é a mesma gravação (o mesmo arquivo de efeito); 2 impactos ou 2 risers diferentes, mesmo parecidos ao ouvido, ficam
    baixos, porque as ondas não batem amostra por amostra."""
    x, y = onda(a), onda(b)
    if len(x) < SR * 0.1 or len(y) < SR * 0.1:
        return 0.0
    n = 1 << int(np.ceil(np.log2(len(x) + len(y))))
    c = np.fft.irfft(np.fft.rfft(x, n) * np.conj(np.fft.rfft(y, n)), n)
    lag = int(max_lag * SR)
    lags = np.r_[np.arange(0, min(lag, len(x)) + 1), np.arange(-min(lag, len(y)), 0)]
    melhor = 0.0
    cx, cy = np.r_[0, np.cumsum(x * x)], np.r_[0, np.cumsum(y * y)]
    for d in lags:  # d > 0: x adiantado d amostras em relação a y
        i0, j0 = (d, 0) if d >= 0 else (0, -d)
        m = min(len(x) - i0, len(y) - j0)
        if m < SR * 0.1:
            continue
        ex, ey = cx[i0 + m] - cx[i0], cy[j0 + m] - cy[j0]
        v = c[d % n] / (np.sqrt(ex * ey) + 1e-12)
        melhor = max(melhor, float(v))
    return melhor


def tipo(arq):
    """O tipo do efeito pelo nome do arquivo da galeria (2026-12-14-m04-riser-0,0s.m4a → riser)."""
    p = os.path.basename(arq).rsplit('.', 1)[0].split('-')
    return '-'.join(p[4:-1]) if len(p) > 5 else ''


def igual_na_galeria(novo, galeria, mesmo_tipo=True):
    """O arquivo da galeria que é o mesmo som do novo (o mais parecido acima do IGUAL), ou None."""
    melhor, s_m = None, IGUAL
    for g in sorted(glob.glob(os.path.join(galeria, '*', '*.m4a'))):
        if os.path.abspath(g) == os.path.abspath(novo) or (mesmo_tipo and tipo(g) != tipo(novo)):
            continue
        s = similaridade(novo, g)
        if s >= s_m:
            melhor, s_m = g, s
    return (melhor, s_m) if melhor else (None, 0.0)


def main():
    a = sys.argv[1:]
    if a and a[0] == '--calibrar':
        arqs = sorted(glob.glob(os.path.join(a[1], '*', '*.m4a')))
        pares = []
        for i in range(len(arqs)):
            for j in range(i + 1, len(arqs)):
                if tipo(arqs[i]) == tipo(arqs[j]):
                    pares.append((similaridade(arqs[i], arqs[j]), os.path.basename(arqs[i]), os.path.basename(arqs[j])))
        for s, x, y in sorted(pares, reverse=True):
            print(f'{s:.3f}  {x}  {y}')
        return
    if len(a) != 2:
        sys.exit(__doc__)
    print(f'{similaridade(a[0], a[1]):.3f}')


if __name__ == '__main__':
    main()
