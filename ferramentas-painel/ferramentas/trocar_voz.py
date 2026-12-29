#!/usr/bin/env python3
"""Refaz a fala dos clipes com a voz da Nora de um vídeo já postado (29/12/2026, o nora104; o aluno, da amostra com o tom igualado: "nao achei a voz
igual a da nora, ta um pouco diferente sim"). Serve quando os clipes vêm de outro gerador (o Flow no lugar do Muse): igualar o tom e o brilho não
basta. É o Chatterbox (Resemble AI, licença MIT), na versão ONNX do Hugging Face, ~1,1 GB, aprovado por ele em 29/12/2026 ("Baixar o conversor").
A mesma fala, no mesmo tempo: a boca continua certa (medido: 0 a 20 ms). A entonação continua a do clipe. Eu não ouço: quem aprova é o aluno.

Ordem: 1. o preparar_clipes.py deixa os clipes prontos (corte, ritmo, imagem). 2. este refaz só o som deles:
  python3 trocar_voz.py baixar  <pasta do modelo>
  python3 trocar_voz.py trocar  <config.json> 1,2,3     (~1 min para ligar e ~3 s de conta por segundo de fala; rodar em segundo plano)
config: {"modelo": "<pasta>", "fala": "<pasta com N.f32: a fala do clipe no ritmo final, 48 kHz, mono, sem tom nem brilho mexidos>", "prontos": "<pasta do preparar_clipes.py>",
 "saida": "<pasta nova>", "referencia": ["<clipe da Nora sem música>", ...] (10 s ao todo), "brilho": ["<os clipes da Nora>", ...], "tom": 195}
Depois: transcrever as cenas e comparar com a copy; ouvir é com o aluno, na amostra."""
import hashlib, importlib.util, json, os, subprocess, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location('P', os.path.join(AQUI, 'preparar_clipes.py')); P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)
URL = 'https://huggingface.co/onnx-community/chatterbox-ONNX/resolve/main/onnx/'
SOMA = {'speech_encoder.onnx': '8f1c8a0f89b77bf9cd5dd8f2e034eb2c79dc00fe70d41196b28c257643b00ccb', 'speech_encoder.onnx_data': '04431dcef6325c54b02de2219845888b464bcd1f1ac2f8839c2fecd1ed2ef294',
        'conditional_decoder.onnx': '1656d0d31332bae1854839959a3139300ebb67c178651dfa3f8c5fbfa5351351', 'conditional_decoder.onnx_data': '51d58345a272747665ec9d5bb61e01835258a940e321a288582ac4c18cf01b5a'}


def soma(a):
    h = hashlib.sha256()
    with open(a, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''): h.update(b)
    return h.hexdigest()


def baixar(d):
    os.makedirs(d, exist_ok=True)
    for n, s in SOMA.items():
        a = os.path.join(d, n)
        if not (os.path.exists(a) and soma(a) == s): subprocess.run(['curl', '-sS', '-L', '--fail', '-o', a, URL + n], check=True)
        if soma(a) != s: sys.exit(f'PAROU: {n} não é o arquivo conferido em 29/12/2026 (a soma não bate)')
        print('ok', n, flush=True)


def reamostra(x, de, para):
    from math import gcd; from scipy.signal import resample_poly
    g = gcd(de, para); return resample_poly(x, para // g, de // g).astype(np.float32)


def env(x): e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, 'same')[::240]); return np.log(e + 1e-3)


def atraso(a, b, m=60):
    k = min(len(a), len(b)); a = a[:k] - a[:k].mean(); b = b[:k] - b[:k].mean(); return (int(np.argmax([(a[max(0, -d):k - max(0, d)] * b[max(0, d):k - max(0, -d)]).sum() for d in range(-m, m + 1)])) - m) * 240


def trocar(c, ids):
    import onnxruntime as o
    so = o.SessionOptions(); so.intra_op_num_threads = 3; t = time.time(); cam = lambda n: os.path.join(c['modelo'], n)
    E = o.InferenceSession(cam('speech_encoder.onnx'), providers=['CPUExecutionProvider']); D = o.InferenceSession(cam('conditional_decoder.onnx'), so, providers=['CPUExecutionProvider']); print(f'ligado em {time.time() - t:.0f} s', flush=True)
    enc = lambda x: E.run(None, {'audio_values': reamostra(x, 48000, 24000)[None]}); R = enc(np.concatenate([P.ff('anull', arq=a) for a in c['referencia']])[:480000]); alvo = np.mean([P.brilho(P.ff('anull', arq=a)) for a in c['brilho']], 0); os.makedirs(c['saida'], exist_ok=True); T = c.get('tom', 195)
    for i in ids:
        x = np.fromfile(os.path.join(c['fala'], f'{i}.f32'), np.float32); y = reamostra(D.run(None, {'speech_tokens': np.concatenate([R[1], enc(x)[1]], 1), 'speaker_embeddings': R[2], 'speaker_features': R[3]})[0][0], 24000, 48000)
        d = atraso(env(x), env(y)); y = y[d:] if d > 0 else np.pad(y, (-d, 0))
        for _ in range(2):
            f = T / P.tom(y)
            if abs(f - 1) > .012: y = P.ff(f'rubberband=tempo=1:pitch={f:.4f}:formant=preserved:pitchq=quality:transients=smooth', y)
        g = np.clip(np.convolve(np.pad(alvo - P.brilho(y), 1, mode='edge'), [.25, .5, .25], 'valid') * .6, -4, 4); y = P.ff("firequalizer=gain_entry='" + ';'.join(f'entry({b:.0f},{k:.1f})' for b, k in zip(P.B, g)) + "'", y); y *= 10 ** ((P.ALVO - P.nivel(y)) / 20)
        m = os.path.join(c['prontos'], f'clip_{i:02}.mov'); L = len(P.ff('anull', arq=m)); y = np.pad(y, (0, max(0, L - len(y))))[:L].copy(); k = 288; y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); w = os.path.join(c['saida'], f'{i}.f32'); y.astype(np.float32).tofile(w)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', m, '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'alimiter=limit=0.89:level=false', '-c:a', 'pcm_s16le', os.path.join(c['saida'], f'clip_{i:02}.mov')], check=True); os.remove(w)
        print(f'clip {i}: tom {P.tom(y):.0f} Hz, atraso {atraso(env(x), env(y)) / 48:.0f} ms', flush=True)


if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    if sys.argv[1] == 'baixar': baixar(sys.argv[2])
    else: trocar(json.load(open(sys.argv[2], encoding='utf-8')), [int(i) for i in sys.argv[3].split(',')])
