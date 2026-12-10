#!/usr/bin/env python3
"""O hook do nora93 (10/12/2026): os 5 clipes do Muse (o ar-condicionado que chove notas sobre São Miguel; 1 a 1,5 s de cada) + os sons da linha do nora93
no ONDE-ENTRAM-OS-SONS da mineração de 03/12: o riser do 1º quadro ao fim, um whoosh em cada corte, o som da ação de cada clipe (o do Muse) e o som que sobe
do m02 no último segundo (db −3). Só no Insta (o Face do nora93 vai sem o hook). O impacto no corte para a fala e o corte em J entram na junção com o montado.
Uso: python3 -I montar_hook_nora93.py <pasta dos clipes d0812-oracao-HOOK*.mp4> <pasta de saída> <montado para a referência da voz>"""
import sys, os, subprocess, json
import numpy as np
from PIL import Image
R = '/home/user/IA-SINTETICO-PRODUTOR/ferramentas-painel/ferramentas'
sys.path.insert(0, R)
import estilos_video as EST
DL, OUT = sys.argv[1], sys.argv[2]
G = R + '/sons/'
W, H = 1080, 1920
# planos: (clipe, ini, fim) em quadros de 24 fps
# HOOK1 a tampa subindo (2,5 a 4 s; depois ela tira a tampa inteira); HOOK2 a grade puxada e as notas caindo; HOOK3 as notas caindo do aparelho (o começo, ainda cheio);
# HOOK4 as notas pousando em volta do círculo; HOOK5 ela ergue o rosto e abre os olhos
PL = [('HOOK1', 60, 96), ('HOOK2', 18, 54), ('HOOK3', 3, 33), ('HOOK4', 12, 42), ('HOOK5', 60, 96)]
def janelas_db(arq, hp=250, sr=16000, w=0.05):
    af = ['-af', f'highpass=f={hp}'] if hp else []
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', arq, '-vn'] + af + ['-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(float) / 32768; n = int(sr * w)
    return np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + n] ** 2)) + 1e-9) for i in range(0, len(a) - n, n)]), w
# referência da voz da Nora (o montado do aq09, a mesma voz do Muse), como no editar_video.py
e, _ = janelas_db(sys.argv[3])
REF = float(np.percentile(e[e > -60], 90))
def montar(ultimo, nome, topo):
    pl = PL
    cuts, t = [], 0.0
    ins, fc = [], []
    for i, (c, a, b) in enumerate(pl):
        ins += ['-i', f'{DL}/d0812-oracao-{c}.mp4']
        fc.append(f'[{i}:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,scale=1084:1920,crop=1080:1920,setsar=1[v{i}]')
        fc.append(f'[{i}:a]atrim={a/24:.4f}:{b/24:.4f},asetpts=PTS-STARTPTS,aresample=48000[a{i}]')
        cuts.append(t); t += (b - a) / 24
    dur = t
    fc.append(''.join(f'[v{i}]' for i in range(len(pl))) + f'concat=n={len(pl)}:v=1:a=0[vc]')
    fc.append(''.join(f'[a{i}]' for i in range(len(pl))) + f'concat=n={len(pl)}:v=0:a=1[ac]')
    # os sons do m13, com o pico no tempo do hook (os tempos do m13 ajustados aos 5 planos)
    # os 2 risers do aluno (os de outubro; 10/12: "vc nao ta usando o som do riser certo"): o lento sobe pelo hook e termina no corte para a fala;
    # o metálico marca a revelação, a chuva de notas (o corte para o plano 3)
    sons = [(R + '/sons/riser sound effect (aluno).mp3', dur - 0.1, 4), (R + '/sons/Riser Metallic Sound Effect shorts (aluno).mp3', cuts[2], 0)]
    sons += [(R + '/sons/whoosh-nora.wav', c, -8) for c in cuts[1:]]
    sons += [(R + '/sons/galeria-mineracao/2026-12-03/2026-12-03-m02-som-que-sobe-4,4s.m4a', dur - 0.15, -3)]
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
        # a caixa muda de altura com o plano, para nunca cobrir o rosto dela: a 30% nos planos 1 e 2 (o rosto embaixo, no 2), a 47% no 3 e no 4
        # (no 3, a cabeça dela está a ~30%); sai no plano 5, em que o rosto sobe ao meio da tela
        for k, (y, a, b) in enumerate([(0.30, 0, cuts[2]), (0.47, cuts[2], cuts[4])]):
            im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            im = EST.desenhar_caixa(im, topo, EST.tema(None), 2.3, y)
            im.save(f'{OUT}/topo{k}.png'); ins += ['-i', f'{OUT}/topo{k}.png']
            fc.append(f"{vlab}[{k0 + len(sons) + k}:v]overlay=0:0:enable='between(t,{a:.3f},{b - 0.001:.3f})'[vt{k}]"); vlab = f'[vt{k}]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fc), '-map', vlab, '-map', '[aout]',
                    '-r', '24', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                    f'{OUT}/{nome}.mp4'], check=True)
    return dict(nome=nome, dur=round(dur, 3), cortes=[round(c, 3) for c in cuts], ref_voz=round(REF, 1), sons=rel)
os.makedirs(OUT, exist_ok=True)
# 10/12 ~15h30: o topo é o do Muse (o documento 20; o painel), e não o da 4ª resposta da outra IA (o 1º hook saiu com o antigo; erro meu)
rel = [montar(None, 'nora93-hook-INSTA', ["DON'T TELL ANYONE", '[WHAT FELL TODAY.]'])]
json.dump(rel, open(f'{OUT}/relatorio.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(rel, ensure_ascii=False, indent=1))
