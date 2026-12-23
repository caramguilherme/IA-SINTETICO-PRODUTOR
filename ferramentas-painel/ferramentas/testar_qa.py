#!/usr/bin/env python3
"""Planta um erro de cada tipo num vídeo pronto e confere se o qa_video.py reprova (e se o vídeo bom passa).
Uso: python3 -I testar_qa.py <final bom.mp4> <copy.txt> <pasta de trabalho> [1 erro só: rep, falta, pico, preto, gelo, curto, t720, buraco]   (usa só os 30 primeiros segundos, em 4 de cada vez)"""
import concurrent.futures as cf, os, re, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); V, COPY, D = sys.argv[1:4]; os.makedirs(D, exist_ok=True); sys.path.insert(0, AQUI)
import numpy as np
import qa_video as Q
ff = lambda *a: subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True); X = ['-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '23', '-c:a', 'aac', '-t', '45']
raw = subprocess.run(['ffmpeg', '-v', 'error', '-t', '45', '-i', V, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
ws = Q.transcrever(np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768)
fins = [w for w in ws if w[0][-1:] in '.!?' and w[2] < 32]; T = round(fins[-1][2] + .1, 2)  # corta no fim de uma frase
linhas = [l.strip() for l in open(COPY, encoding='utf-8') if l.strip()]; quer = sum(len(Q.norm(w[0])) for w in ws if w[2] <= T + .05); pal = []
for l in linhas: pal += l.split()
ac, n = 0, 0
for w in pal:
    if ac >= quer: break
    ac += len(Q.norm(w)); n += 1
c = os.path.join(D, 'copy.txt'); open(c, 'w', encoding='utf-8').write(' '.join(pal[:n]) + '\n')
b = os.path.join(D, 'bom.mp4'); ff('-t', str(T), '-i', V, *X, b); p = lambda n: os.path.join(D, n + '.mp4')
f1, f2 = fins[0], fins[1] if len(fins) > 1 else fins[0]; A, B = f1[2] + .05, f2[2] + .05
seg = lambda pr: ';'.join(f'[0:v]trim={i}:{j},setpts=PTS-STARTPTS[v{k}];[0:a]atrim={i}:{j},asetpts=PTS-STARTPTS[a{k}]' for k, (i, j) in enumerate(pr)) + ';' + ''.join(f'[v{k}][a{k}]' for k in range(len(pr))) + f'concat=n={len(pr)}:v=1:a=1[v][a]'
junta = lambda n, pr: ff('-i', b, '-filter_complex', seg(pr), '-map', '[v]', '-map', '[a]', *X, p(n))
E = {'frase repetida colada': ('rep', lambda n: junta(n, [(0, B), (A, B), (B, T)])), 'frase que falta': ('falta', lambda n: junta(n, [(0, A), (B, T)])),
     'som estourado': ('pico', lambda n: ff('-i', b, '-af', 'volume=14dB', '-c:v', 'copy', '-c:a', 'pcm_s16le', '-f', 'mov', p(n))),
     'tela preta': ('preto', lambda n: ff('-i', b, '-vf', "drawbox=c=black:t=fill:enable='between(t,5,5.3)'", *X, p(n))),
     'imagem congelada': ('gelo', lambda n: ff('-i', b, '-filter_complex', "[0:v]loop=loop=60:size=1:start=120,setpts=N/24/TB[v]", '-map', '[v]', '-map', '0:a', *X, '-t', str(T), p(n))),
     'som mais curto que a imagem': ('curto', lambda n: ff('-i', b, '-af', f'atrim=0:{T - 1:.2f}', *X, p(n))),
     'tela de 720': ('t720', lambda n: ff('-i', b, '-vf', 'scale=720:1280', *X, p(n))),
     'buraco sem fala': ('buraco', lambda n: ff('-i', b, '-i', V, '-filter_complex', f"[1:v]null[v];[0:a]asplit[x][y];[x]atrim=0:{A}[p];[y]atrim={A},asetpts=PTS-STARTPTS[q];aevalsrc=0:d=1.8:s=48000:c=stereo[z];[p][z][q]concat=n=3:v=0:a=1[a]", '-map', '[v]', '-map', '[a]', *X, '-t', str(T + 1.8), p(n)))}
SO = sys.argv[4] if len(sys.argv) > 4 else None  # o nome de 1 erro só, para refazer depressa
E = {q: x for q, x in E.items() if SO in (None, x[0])}
for _, (n, f) in E.items(): f(n)
def roda(n):
    r = subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'qa_video.py'), b if n == 'bom' else p(n), c, os.path.join(D, 'r-' + n)], capture_output=True, text=True); return n, r.returncode, r.stdout + r.stderr[-300:]
with cf.ThreadPoolExecutor(3) as ex: R = {n: (k, s) for n, k, s in ex.map(roda, ['bom'] + [n for n, _ in E.values()])}
ok = R['bom'][0] == 0; print('o vídeo bom:', 'passa' if ok else 'REPROVADO À TOA\n' + R['bom'][1])
for q, (n, _) in E.items():
    k, s = R[n]; ok &= k != 0; print(f'{q}:', 'PEGOU, ' + '; '.join(x.strip()[:110] for x in re.findall(r'REPROVOU: (.*)', s)[:2]) if k else 'PASSOU SEM VER\n' + s)
print('TUDO PEGO' if ok else 'FALHOU'); sys.exit(0 if ok else 1)
