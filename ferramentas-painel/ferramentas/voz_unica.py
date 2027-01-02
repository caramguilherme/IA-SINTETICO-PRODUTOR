#!/usr/bin/env python3
"""Uma voz só no vídeo inteiro: refaz a fala de CADA cena com a voz da Nora (02/01/2027; o aluno, do perfume: "ja vi varias comentando da voz e eu
ocultei… nao pode acontecer isso"). O Muse inventa a voz de novo a cada clipe; o igualar_voz.py só acertava o tom, e o timbre seguia mudando.
A mesma fala, no mesmo tempo (a boca continua certa), pelo Chatterbox aprovado em 29/12/2026 (os arquivos: `trocar_voz.py baixar <pasta do modelo>`).
  python3 voz_unica.py medir  <video ou wav> <cortes> <modelo>                     a nota de cada cena contra a voz da Nora (1 = a mesma)
  python3 voz_unica.py trocar <video> <cortes> <modelo> <saida.wav> [--cenas 1,2,3] [--partes <pasta>]
  cortes: os segundos em que cada cena nova começa, ou o cortes.txt do cortes_das_cenas.py. Sai com erro se alguma cena ficar fora da RÉGUA.
O `medir` grava `<video>.voz.json` (a soma do arquivo e as cenas fora): o editar_preset.py só roda com ele em dia (a trava da voz).
Para ir mais rápido: 2 processos com --cenas diferentes e a mesma --partes; depois, um `trocar` sem --cenas junta tudo (não refaz o que já está lá)."""
import argparse, hashlib, json, os, subprocess, sys
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import preparar_clipes as P, trocar_voz as T
SR, NORA = 48000, os.path.join(AQUI, 'voz-da-nora.m4a')
REGUA_NORA, REGUA_ENTRE, REGUA_HZ, REGUA_BOCA = .75, .80, 10, 40      # a nota mínima contra a Nora e contra a cena de antes; Hz de distância; ms de atraso da boca
# de onde veio a régua (02/01/2027, 5 cenas do perfume, só de teste): contra a Nora, de 0,63-0,83 para 0,77-0,89; entre si, de 0,71-0,83 para 0,77-0,92. É de poucas cenas: rever no Gêmeos.


class Voz:
    def __init__(s, modelo, decod=False):
        import onnxruntime as o
        so = o.SessionOptions(); so.intra_op_num_threads = int(os.environ.get('FIOS', 2)); cam = lambda n: os.path.join(modelo, n)
        s.E = o.InferenceSession(cam('speech_encoder.onnx'), so, providers=['CPUExecutionProvider']); s.D = o.InferenceSession(cam('conditional_decoder.onnx'), so, providers=['CPUExecutionProvider']) if decod else None
        s.ref = P.ff('anull', arq=NORA); s.R = s.enc(s.ref[:SR * 10]); n = len(s.ref) // 5; s.nora = np.mean([s.nota(s.ref[i * n:(i + 1) * n]) for i in range(5)], 0); s.nora /= np.linalg.norm(s.nora); s.brilho, s.tom = P.brilho(s.ref), P.tom(s.ref)

    def enc(s, x): return s.E.run(None, {'audio_values': T.reamostra(x, SR, 24000)[None]})
    def nota(s, x): v = s.E.run(['speaker_embeddings'], {'audio_values': T.reamostra(x, SR, 24000)[None]})[0][0]; return v / np.linalg.norm(v)

    def refaz(s, x):
        y = T.reamostra(s.D.run(None, {'speech_tokens': np.concatenate([s.R[1], s.enc(x)[1]], 1), 'speaker_embeddings': s.R[2], 'speaker_features': s.R[3]})[0][0], 24000, SR)
        d = T.atraso(T.env(x), T.env(y)); y = y[d:] if d > 0 else np.pad(y, (-d, 0))
        f = s.tom / P.tom(y)
        if abs(f - 1) > .012: y = P.ff(f'rubberband=tempo=1:pitch={f:.4f}:formant=preserved:pitchq=quality:transients=smooth', y)
        g = np.clip(np.convolve(np.pad(s.brilho - P.brilho(y), 1, mode='edge'), [.25, .5, .25], 'valid') * .6, -4, 4); y = P.ff("firequalizer=gain_entry='" + ';'.join(f'entry({b:.0f},{k:.1f})' for b, k in zip(P.B, g)) + "'", y)
        d = T.atraso(T.env(x), T.env(y)); y = y[d:] if d > 0 else np.pad(y, (-d, 0)); y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)].copy(); y *= 10 ** ((P.ALVO - P.nivel(y)) / 20)
        k = 288; y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); return y


def soma(a): return hashlib.sha256(open(a, 'rb').read()).hexdigest()


def trava(entradas):
    """o que falta para editar: cada vídeo de entrada medido, do jeito que está agora, e sem cena fora da régua"""
    o = []
    for e in entradas:
        j = e + '.voz.json'; d = json.load(open(j)) if os.path.exists(j) else None
        if not d: o.append(f'{os.path.basename(e)}: a voz não foi medida (voz_unica.py medir)')
        elif d['soma'] != soma(e): o.append(f'{os.path.basename(e)}: mudou depois da medida da voz; medir de novo')
        elif d['fora']: o.append(f'{os.path.basename(e)}: a voz muda nas cenas {d["fora"]} (voz_unica.py trocar)')
    return o


def medir(v, x, C, antes=None):
    N = len(C) - 1; S = [x[int(C[i] * SR):int(C[i + 1] * SR)] for i in range(N)]; e = np.array([v.nota(s) for s in S]); M = e @ e.T; fora = []
    for i in range(N):
        n, hz = float(e[i] @ v.nora), P.tom(S[i]); viz = float(M[i - 1, i]) if i else 1; at = 0 if antes is None else T.atraso(T.env(antes[int(C[i] * SR):int(C[i + 1] * SR)]), T.env(S[i])) / 48
        r = [t for c, t in ((n < REGUA_NORA, 'não é a voz da Nora'), (viz < REGUA_ENTRE, 'muda da cena de antes'), (abs(hz - v.tom) > REGUA_HZ, 'tom fora'), (abs(at) > REGUA_BOCA, 'boca fora')) if c]; fora += [i + 1] * bool(r)
        print(f'cena {i + 1:2}: Nora {n:.2f}, cena de antes {viz:.2f}, {hz:.0f} Hz' + ('' if antes is None else f', boca {at:.0f} ms') + (f'   <- {", ".join(r)}' if r else ''))
    print(f'nota contra a Nora: de {min(e @ v.nora):.2f} a {max(e @ v.nora):.2f}; a pior entre 2 cenas: {M.min():.2f}'); print('FORA DA RÉGUA: cenas ' + ', '.join(map(str, fora)) if fora else 'UMA VOZ SÓ: todas as cenas dentro da régua'); return fora


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument('modo', choices=['medir', 'trocar']); a.add_argument('video'); a.add_argument('cortes'); a.add_argument('modelo'); a.add_argument('saida', nargs='?'); a.add_argument('--cenas'); a.add_argument('--partes'); o = a.parse_args()
    x = P.ff('anull', arq=o.video); C = [0.0] + [float(c) for c in (open(o.cortes).read() if os.path.exists(o.cortes) else o.cortes).split(',') if c.strip()] + [len(x) / SR]
    if o.modo == 'medir':
        f = medir(Voz(o.modelo), x, C); json.dump({'soma': soma(o.video), 'fora': f, 'cenas': len(C) - 1}, open(o.video + '.voz.json', 'w')); sys.exit(1 if f else 0)
    v, pasta = None, o.partes or o.saida + '-partes'; os.makedirs(pasta, exist_ok=True); arq = lambda i: os.path.join(pasta, f'{i}.f32')
    for i in [int(c) for c in o.cenas.split(',')] if o.cenas else range(1, len(C)):
        if os.path.exists(arq(i)): continue
        v = v or Voz(o.modelo, True); y = v.refaz(x[int(C[i - 1] * SR):int(C[i] * SR)]); y.astype(np.float32).tofile(arq(i) + '.tmp'); os.replace(arq(i) + '.tmp', arq(i)); print('cena', i, 'pronta', flush=True)
    if o.cenas: return
    y = np.zeros_like(x)
    for i in range(1, len(C)): a0 = int(C[i - 1] * SR); z = np.fromfile(arq(i), np.float32); y[a0:a0 + len(z)] = z
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'alimiter=limit=0.89:level=false', '-c:a', 'pcm_s16le', o.saida], input=y.tobytes(), check=True); print('ok', o.saida)
    sys.exit(1 if medir(Voz(o.modelo), P.ff('anull', arq=o.saida), C, x) else 0)


if __name__ == '__main__': main()
