#!/usr/bin/env python3
"""Põe as cenas do vídeo do app na ordem da copy (01/01/2027, para o nora107: no app, as cenas foram fora de ordem, para as falas do CTA saírem no Muse).
Uso: python3 -I ordenar_cenas.py <app.mp4> <corte1,corte2,...> <ordem> <saida.mp4>
  cortes: os segundos em que cada cena nova começa no app (sem o 0 e sem o fim). ordem: o número do take da COPY que está em cada posição do app
  (no nora107: 1,24,25,20,21,19,18,22,11,12,10,8,16,17,15,5,7,2,14,23,4,3,9,6,13). Recodifica imagem e som juntos (o `concat -c copy` tira o som da boca)."""
import json, subprocess, sys


def main(app, cortes, ordem, sai):
    p = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate:format=duration', '-of', 'json', app])); D = float(p['format']['duration']); F = p['streams'][0]['r_frame_rate']
    C = [0.0] + [float(c) for c in cortes.split(',') if c] + [D]; O = [int(n) for n in ordem.split(',')]; n = len(C) - 1
    if len(O) != n or sorted(O) != list(range(1, n + 1)): sys.exit(f'PAROU: {n} cenas pelos cortes e {len(O)} na ordem; a ordem tem de ter cada número de 1 a {n}, uma vez')
    P = [O.index(t) for t in range(1, n + 1)]; f = ''
    for j, i in enumerate(P): f += f'[0:v]trim={C[i]:.4f}:{C[i + 1]:.4f},setpts=PTS-STARTPTS[v{j}];[0:a]atrim={C[i]:.4f}:{C[i + 1]:.4f},asetpts=PTS-STARTPTS[a{j}];'
    f += ''.join(f'[v{j}][a{j}]' for j in range(n)) + f'concat=n={n}:v=1:a=1[v][a]'
    subprocess.run(['nice', '-n', '5', 'ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', app, '-filter_complex', f, '-map', '[v]', '-map', '[a]', '-r', F, '-c:v', 'libx264', '-crf', '13', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le' if sai.endswith('.mov') else 'aac', '-b:a', '256k', sai], check=True)
    t = 0
    for j, i in enumerate(P): print(f'take {j + 1}: estava em {C[i]:.2f} s, agora começa em {t:.2f} s'); t += C[i + 1] - C[i]
    print('ok', sai, round(t, 2), 's')


if __name__ == '__main__': main(*sys.argv[1:5])
