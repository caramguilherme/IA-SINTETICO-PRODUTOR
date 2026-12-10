#!/usr/bin/env python3
"""O hook do nora92 (09/12/2026): os 5 clipes do Muse (1 a 1,5 s de cada) + os sons do m13 da mineração de 05/12 nos tempos ajustados aos 5 planos.
Uso: python3 -I montar_hook_nora92.py <pasta dos clipes d0812-pendulo-HOOK*.mp4> <pasta de saída>
Sai o nora92-hook-INSTA (final no cofre com o dinheiro, com o texto do topo) e o nora92-hook-FACE (final na capela, sem texto).
O corte em J (a voz do T01 no último plano) entra na edição final, com o montado."""
import sys, os, subprocess, json
import numpy as np
from PIL import Image
R = '/home/user/IA-SINTETICO-PRODUTOR/ferramentas-painel/ferramentas'
sys.path.insert(0, R)
import estilos_video as EST
DL, OUT = sys.argv[1], sys.argv[2]
G = R + '/sons/galeria-mineracao/2026-12-05/'
W, H = 1080, 1920
# planos: (clipe, ini, fim) em quadros de 24 fps
PL = [('HOOK1', 120, 156), ('HOOK2', 12, 42), ('HOOK3', 12, 42), ('HOOK4', 39, 72), ('HOOK5', 60, 96)]
def janelas_db(arq, hp=250, sr=16000, w=0.05):
    af = ['-af', f'highpass=f={hp}'] if hp else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', arq, '-vn'] + af + ['-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(float) / 32768; n = int(sr * w)
    return np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + n] ** 2)) + 1e-9) for i in range(0, len(a) - n, n)]), w
# referência da voz da Nora (o montado do aq09, a mesma voz do Muse), como no editar_video.py
e, _ = janelas_db('/tmp/claude-0/s/283680491018/scratchpad/aq09/noraaq09-montado.mp4')
REF = float(np.percentile(e[e > -60], 90))
def montar(ultimo, nome, topo):
    pl = PL[:-1] + [(ultimo, 60, 96)]
    cuts, t = [], 0.0
    ins, fc = [], []
    for i, (c, a, b) in enumerate(pl):
        ins += ['-i', f'{DL}/d0812-pendulo-{c}.mp4']
        fc.append(f'[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,scale=1084:1920,crop=1080:1920,setsar=1[v{i}]')
        fc.append(f'[{i}:a]atrim={a/24:.4f}:{b/24:.4f},asetpts=PTS-STARTPTS,aresample=48000[a{i}]')
        cuts.append(t); t += (b - a) / 24
    dur = t
    fc.append(''.join(f'[v{i}]' for i in range(len(pl))) + f'concat=n={len(pl)}:v=1:a=0[vc]')
    fc.append(''.join(f'[a{i}]' for i in range(len(pl))) + f'concat=n={len(pl)}:v=0:a=1[ac]')
    # os sons do m13, com o pico no tempo do hook (os tempos do m13 ajustados aos 5 planos)
    sons = [('2026-12-05-m13-impacto-0,1s.m4a', 0.05, -2), ('2026-12-05-m13-subida-da-musica-0,4s.m4a', cuts[1], -11),
            ('2026-12-05-m13-coracao-2,0s.m4a', cuts[1] + 0.6, -11), ('2026-12-05-m13-riser-3,8s.m4a', cuts[4] - 0.08, -3),
            ('2026-12-05-m13-impacto-4,5s.m4a', cuts[3], -4), ('2026-12-05-m13-impacto-5,4s.m4a', cuts[4], -8),
            ('2026-12-05-m13-whoosh-5,8s.m4a', dur - 0.15, -8),
            (R + '/sons/riser-nora.wav', cuts[4] - 0.05, 8)]  # o riser do m13 é fraco (a extração tem 0,6 s audível): o riser do pack, o escolhido pelo aluno em 12/11, sobe do corredor até a porta abrir
    labs, rel = ['[ac]'], []
    k0 = len(pl)
    for j, (arq, pico, db) in enumerate(sons):
        A = arq if arq.startswith('/') else G + arq
        assert not ('riser' in A.lower() and '(aluno)' not in A), f'regra 12.4a: o riser {A} não é um dos 2 do aluno'
        ins += ['-i', A]
        ec, w = janelas_db(A, hp=0); pk = int(ec.argmax()) * w; mxc = float(ec.max())
        mx = float(janelas_db(A)[0].max())
        ganho = min(REF + db - mx, -3 - mxc)
        ini = pico - pk
        cad = f'atrim=start={max(0, -ini):.3f},asetpts=PTS-STARTPTS,adelay={int(max(0, ini) * 1000)}:all=1,aresample=48000'
        fc.append(f'[{k0 + j}:a]{cad},volume={ganho:.1f}dB[s{j}]'); labs.append(f'[s{j}]')
        rel.append(f'{os.path.basename(arq)}: pico em {pico:.2f} s, {db} dB da voz (ganho {ganho:.1f} dB)')
    fc.append(''.join(labs) + f'amix=inputs={len(labs)}:normalize=0:duration=first,atrim=0:{dur:.4f},alimiter=limit=0.89[aout]')
    vlab = '[vc]'
    if topo:
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        im = EST.desenhar_caixa(im, topo, EST.tema(None), 2.3, 0.09)
        im.save(f'{OUT}/topo.png'); ins += ['-i', f'{OUT}/topo.png']
        fc.append(f'[vc][{k0 + len(sons)}:v]overlay=0:0[vt]'); vlab = '[vt]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fc), '-map', vlab, '-map', '[aout]',
                    '-r', '24', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                    f'{OUT}/{nome}.mp4'], check=True)
    return dict(nome=nome, dur=round(dur, 3), cortes=[round(c, 3) for c in cuts], ref_voz=round(REF, 1), sons=rel)
os.makedirs(OUT, exist_ok=True)
rel = [montar('HOOK5', 'nora92-hook-INSTA', ['ONE SECRET IS HIDING', 'UNDER YOUR BED.', '[SAY NOTHING.]']),
       montar('HOOK5-FACE', 'nora92-hook-FACE', None)]
json.dump(rel, open(f'{OUT}/relatorio.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(rel, ensure_ascii=False, indent=1))
