#!/usr/bin/env python3
"""nora93 (10/12/2026): junta o hook (montar_hook_nora93.py) na frente da fala já editada, com a voz do T01 POR CIMA do hook
(o aluno: "Voz no hook"; a leitura do nora92: 41% aos 3 s e 7% aos 8 s, a queda inteira no hook mudo).
O corte em J longo: os J quadros do T01 (o T01 inteiro) saem da imagem da fala e o som dele começa J quadros antes do fim do hook;
o vídeo corta do hook direto para ela no T02. Os sons do hook baixam (DUCK dB) a partir de 0,15 s antes da voz, para não brigar com ela;
o impacto do corte para a fala entra baixo (IMP dB), por baixo da 1ª palavra do T02.
O vídeo é juntado em quadros exatos e o áudio misturado à parte (a boca no som, como no cortar_sincronizado.py).
Uso: python3 -I juntar_hook_nora93.py <hook.mp4> <fala.mp4> <saida.mp4> <quadros_J> [duck_dB=-9] [impact_dB=-14]
"""
import subprocess, sys
HOOK, FALA, OUT = sys.argv[1:4]
JQ = int(sys.argv[4])
DUCK = float(sys.argv[5]) if len(sys.argv) > 5 else -9.0
IMP = float(sys.argv[6]) if len(sys.argv) > 6 else -14.0
FPS = 24
IMPACT = '/home/user/IA-SINTETICO-PRODUTOR/ferramentas-painel/ferramentas/sons/impact-nora.wav'


def dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True).stdout)


def quadros(f):
    out = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries',
                          'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout
    return int(out.strip())


hd = quadros(HOOK) / FPS
atraso = hd - JQ / FPS
g = 10 ** (DUCK / 20)
d0 = max(atraso - 0.15, 0)
vol = f"volume='if(lt(t,{d0:.3f}),1,if(lt(t,{atraso:.3f}),1-(1-{g:.4f})*(t-{d0:.3f})/0.15,{g:.4f}))':eval=frame"
filt = (f'[0:v]fps={FPS},setsar=1,setpts=PTS-STARTPTS[hv];'
        f'[1:v]fps={FPS},setsar=1,trim=start_frame={JQ},setpts=PTS-STARTPTS[fv];'
        f'[hv][fv]concat=n=2:v=1:a=0[v];'
        f'[0:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{hd:.4f},asetpts=PTS-STARTPTS,{vol}[ha];'
        f'[1:a]aformat=sample_rates=48000:channel_layouts=stereo,asetpts=PTS-STARTPTS,adelay={int(round(atraso * 1000))}:all=1[fa];'
        f'[2:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={IMP}dB,adelay={int(round(hd * 1000))}:all=1[ia];'
        f'[ha][fa][ia]amix=inputs=3:normalize=0:duration=longest,alimiter=limit=0.95[a]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', HOOK, '-i', FALA, '-i', IMPACT, '-filter_complex', filt, '-map', '[v]', '-map', '[a]',
                '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{hd + dur(FALA) - JQ / FPS:.3f}', OUT], check=True)
print('ok', OUT, f'hook {hd:.3f}s', f'a voz começa em {atraso:.3f}s', f'final {dur(OUT):.2f}s')
