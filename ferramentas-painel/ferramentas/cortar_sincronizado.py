#!/usr/bin/env python3
"""Cortar e juntar trechos de um vídeo SEM tirar a boca do som (04/12/2026).

O problema (o aluno, 04/12, no noraaq01: "o take do muse sai perfeito, mas quando chega sua versão, fica bem pior"):
desde 17/11 os editores cortavam cada trecho num .mp4 com vídeo e áudio AAC e juntavam com o concat "-c copy".
A cada trecho, o vídeo é arredondado para quadros inteiros (1/24 s = 41,7 ms) e o AAC para blocos de 1024 amostras
(21,3 ms), e o concat empurra o trecho seguinte pela duração maior: o som vai saindo do lugar a cada corte e soma.
No teste com flash e bip (6 trechos, como o Insta do aq01), o som foi de −37 ms a +41 ms; com mais cortes, piora.

O conserto: cada corte cai num quadro do vídeo original; o vídeo de cada trecho sai com o número exato de quadros, e o
áudio sai em WAV (sem perda e sem blocos), com o número exato de amostras (2.000 por quadro a 48 kHz e 24 fps). Os
vídeos se juntam com "-c copy", os WAVs se juntam amostra por amostra, e o AAC é feito uma vez só, no fim.

Uso (em Python): from cortar_sincronizado import alinhar, montar_base
  keep = [alinhar(MONT, a, b) for a, b in keep]   # antes de calcular os tempos da legenda
  durs = montar_base([{"src": MONT, "a": a, "b": b, "vf": ",crop=…"}, …], saida.mp4, W, H, pasta)
Teste com flash e bip (6 e 20 trechos, o montado começando o vídeo em 0,083 s como o do CapCut): o som fica a 0 a 1 ms
do quadro em todos os trechos, também depois da legenda e do editar_video.py (antes: até ±250 ms com 20 trechos).
"""
import os, json, subprocess

FPS = 24
SR = 48000
POR_QUADRO = SR // FPS  # 2.000 amostras por quadro


def _sonda(arq):
    """O start_time do vídeo (no montado do CapCut, o vídeo começa em ~0,083 s e o áudio em 0)."""
    o = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,start_time',
                                            '-of', 'json', arq]))
    return next((float(s.get('start_time') or 0) for s in o['streams'] if s['codec_type'] == 'video'), 0.0)


_VS = {}


def alinhar(src, a, b):
    """(a, b) no tempo do arquivo -> (a, b) caindo em quadros do vídeo original (o corte nunca fica no meio de um quadro)."""
    vs = _VS.setdefault(src, _sonda(src))
    fa = max(0, round((a - vs) * FPS))
    fb = max(fa + 1, round((b - vs) * FPS))
    return vs + fa / FPS, vs + fb / FPS


def _quadros(arq):
    o = subprocess.check_output(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                                 'stream=nb_read_packets', '-of', 'csv=p=0', arq]).decode().strip()
    return int(o.split(',')[0])


def _trecho(it, W, H, pasta, n):
    """Um trecho: N quadros de vídeo e N × 2.000 amostras de áudio (WAV), começando no mesmo instante do original."""
    a, b = alinhar(it['src'], it['a'], it['b'])
    nq = round((b - a) * FPS)
    pv = os.path.join(pasta, f'v{n:02d}.mp4')
    pa = os.path.join(pasta, f'a{n:02d}.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.4f}', '-i', it['src'], '-an', '-frames:v', str(nq),
                    '-vf', f'fps={FPS},scale={W}:{H},setsar=1{it.get("vf", "")}', '-c:v', 'libx264', '-crf', '14',
                    '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS), pv], check=True)
    nq = _quadros(pv)  # no fim do arquivo pode vir 1 quadro a menos: o áudio acompanha o que saiu
    d = nq / FPS
    af = f'aresample={SR},apad,atrim=end_sample={nq * POR_QUADRO}'
    if it.get('fade', True):
        af += f',afade=t=in:d=0.012,afade=t=out:st={max(0, d - 0.012):.4f}:d=0.012'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.4f}', '-i', it['src'], '-vn', '-af', af, '-ac', '2',
                    '-ar', str(SR), '-c:a', 'pcm_s16le', pa], check=True)
    return pv, pa, d


def montar_base(itens, saida, W, H, pasta):
    """itens: [{"src", "a", "b", "vf" (opcional), "fade" (opcional, True)}]. Devolve a duração de cada item no final."""
    os.makedirs(pasta, exist_ok=True)
    vids, auds, durs = [], [], []
    for n, it in enumerate(itens):
        v, a_, d = _trecho(it, W, H, pasta, n)
        vids.append(v); auds.append(a_); durs.append(d)
    lv = os.path.join(pasta, 'lista-v.txt'); la = os.path.join(pasta, 'lista-a.txt')
    open(lv, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in vids))
    open(la, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in auds))
    bv = os.path.join(pasta, 'base-v.mp4'); ba = os.path.join(pasta, 'base-a.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lv, '-c', 'copy', bv], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', la, '-c', 'copy', ba], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', bv, '-i', ba, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', saida], check=True)
    return durs


if __name__ == '__main__':
    import sys
    # teste: python3 -I cortar_sincronizado.py src.mp4 saida.mp4 "0.1-2.52,2.8-6.02"
    src, out, lista = sys.argv[1], sys.argv[2], sys.argv[3]
    its = [dict(src=src, a=float(p.split('-')[0]), b=float(p.split('-')[1])) for p in lista.split(',')]
    print(round(sum(montar_base(its, out, 360, 640, out + '-tmp')), 3))
