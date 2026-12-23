"""Transcreve os áudios (.ogg, .m4a, .mp3, .wav) de uma pasta de DM, em português, pelo faster-whisper large-v3-turbo (até 23/12/2026, o small,
que ouviu "duas vezes" no lugar de "200 views" e "não usa" no lugar de "não muda" nos áudios do Felps de 21/12).

Uso (21/12/2026; o script que transcreveu os áudios das DMs de 20 e 21/12, antes só no scratchpad da sessão):
    python3 -I ferramentas-painel/transcrever_audios_dm.py <pasta dos áudios> <saida.json>
Imprime "arquivo | texto" e grava o JSON. Depois, escrever o TRANSCRICOES-AUDIOS.md da pasta, arrumando entre colchetes
o que o Whisper ouviu torto ("Reidin" = HeyGen; "Muz" = Muse), e marcar com o achar_audios.py --transcritos.
Precisa do faster-whisper (pip install faster-whisper) e do ffmpeg; o modelo baixa do huggingface.co na 1ª vez.
"""
import sys, os, subprocess, glob, json
import numpy as np
from faster_whisper import WhisperModel

if len(sys.argv) < 3:
    sys.exit(__doc__)
pasta, out = sys.argv[1], sys.argv[2]
m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8')
res = {}
arqs = sorted(f for ext in ('ogg', 'm4a', 'mp3', 'wav', 'opus') for f in glob.glob(os.path.join(pasta, f'*.{ext}')))
for f in arqs:
    raw = subprocess.run(['ffmpeg', '-loglevel', 'quiet', '-i', f, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(a, language='pt', beam_size=5, vad_filter=False, condition_on_previous_text=False)
    t = ' '.join(s.text.strip() for s in segs)
    res[os.path.basename(f)] = t
    print(os.path.basename(f), '|', t, flush=True)
json.dump(res, open(out, 'w'), ensure_ascii=False, indent=1)
