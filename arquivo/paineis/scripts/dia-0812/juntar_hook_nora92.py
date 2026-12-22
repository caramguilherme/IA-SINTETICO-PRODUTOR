#!/usr/bin/env python3
"""nora92 (09/12/2026): junta o hook (montar_hook_nora92.py) na frente da fala já editada (editar_0412.py + editar_video.py).
Modos:
  j     o corte em J (o Insta e a B do Face): a voz do T01 entra ainda no último plano do hook. Os primeiros J quadros da
        imagem da fala saem e o som da fala começa J quadros antes do fim do hook, então a boca segue no som.
  seco  a A do Face: o hook inteiro, mudo de voz (só os sons dele), e a fala logo depois.
O vídeo é juntado em quadros exatos e o áudio misturado à parte (como no cortar_sincronizado.py: a boca no som).
Uso: python3 -I juntar_hook_nora92.py <hook.mp4> <fala.mp4> <saida.mp4> <j|seco> [quadros_J=18]
"""
import subprocess, sys

HOOK, FALA, OUT, MODO = sys.argv[1:5]
JQ = int(sys.argv[5]) if len(sys.argv) > 5 else 18
FPS = 24


def dur(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True).stdout)


def quadros(f):
    out = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries',
                          'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout
    return int(out.strip())


nh = quadros(HOOK)
hd = nh / FPS
j = JQ if MODO == 'j' else 0
atraso = hd - j / FPS  # onde a voz da fala começa no vídeo final
filt = (f'[0:v]fps={FPS},setsar=1,setpts=PTS-STARTPTS[hv];'
        f'[1:v]fps={FPS},setsar=1,trim=start_frame={j},setpts=PTS-STARTPTS[fv];'
        f'[hv][fv]concat=n=2:v=1:a=0[v];'
        f'[0:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{hd:.4f},asetpts=PTS-STARTPTS[ha];'
        f'[1:a]aformat=sample_rates=48000:channel_layouts=stereo,asetpts=PTS-STARTPTS,adelay={int(round(atraso * 1000))}:all=1[fa];'
        f'[ha][fa]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.95[a]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', HOOK, '-i', FALA, '-filter_complex', filt, '-map', '[v]', '-map', '[a]',
                '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', OUT], check=True)
print('ok', OUT, f'modo {MODO}', f'hook {hd:.3f}s', f'a voz começa em {atraso + 0.0:.3f}s', f'final {dur(OUT):.2f}s')
