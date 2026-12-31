"""Mineração em lotes: baixa só os vídeos NOVOS de uma pasta pública do Drive,
tira o áudio, transcreve (faster-whisper "small"), monta uma folha de quadros por vídeo e,
desde 03/12/2026, analisa o som de cada um (o riser, o impacto, o whoosh, o sino, a música:
`ferramentas-painel/ferramentas/analisar_audio.py`, ~1,5 min por vídeo), com a comparação
entre os vídeos em TRABALHO/som/COMPARACAO-SOM.md; desde 04/12/2026 (regra 12.4b, com trava), roda também o
`ferramentas-painel/ferramentas/galeria_sons.py`: os efeitos fora da fala recortados sem a voz para a galeria
(`sons/galeria-mineracao/<DATA>/` e o GALERIA.md) e o mapa de onde cada um entra (`som/ONDE-ENTRAM-OS-SONS.md`).

Uso (rodar com python3 -I; os arquivos baixados ficam fora do repositório):
  HF_HUB_DISABLE_XET=1 python3 -I ferramentas-painel/mineracao/minerar.py PASTA_ID TRABALHO REGISTRO.tsv [--sem-som]
          [--mineracao referencias-virais/<AAAA-MM-DD>-mineracao]
- --mineracao: a pasta da mineração no repositório; o mapa dos sons vai para <ela>/som/ e a DATA da galeria sai do nome dela
  (sem ela, o mapa fica em TRABALHO/som/ e a DATA é a de hoje: copiar o mapa para a pasta da mineração depois).

- PASTA_ID: o id da pasta do Drive (a parte depois de /folders/).
  Desde 31/12/2026, também uma pasta daqui, com os vídeos do baixar_reels.py.
- TRABALHO: uma pasta no scratchpad (os vídeos leves, os .wav, os .json e as folhas).
- REGISTRO.tsv: o registro do repositório (n, id do Drive, nome do arquivo, lote). Quem já está
  nele não é baixado de novo; os novos continuam a numeração (m59, m60…).
"""
import sys, os, re, html, json, subprocess, datetime, shutil

def sh(args, **kw):
    return subprocess.run(args, capture_output=True, text=True, **kw)

def listar(pasta):
    if os.path.isdir(pasta):  # 31/12/2026: os vídeos já baixados pelo baixar_reels.py, numa pasta daqui
        return [(os.path.join(os.path.abspath(pasta), a), a) for a in sorted(os.listdir(pasta)) if a.endswith('.mp4')]
    r = sh(['curl', '-sS', '-L', f'https://drive.google.com/embeddedfolderview?id={pasta}'])
    ents = re.findall(r'id="entry-([A-Za-z0-9_-]+)".*?flip-entry-title">([^<]*)', r.stdout, re.S)
    return [(i, html.unescape(t)) for i, t in ents]

def do_aluno(novos, usados):
    """O número da lista que o aluno pôs no nome ("… 05.mp4" ou "05 ….mp4"), se TODOS tiverem um, sem repetir (24/12/2026)."""
    ns = [(re.search(r'(?:^|[\s_-])(\d{1,2})\.\w{2,4}$', nome.strip()) or re.match(r'(\d{1,2})(?=[\s_.-])', nome.strip())) for _, _, nome in novos]
    if not all(ns):
        return novos
    ns = [f'{int(m.group(1)):02d}' for m in ns]
    if len(set(ns)) != len(ns) or set(ns) & set(usados):
        return novos
    return sorted((n, i, nome) for n, (_, i, nome) in zip(ns, novos))

def baixar(i, n, w):
    v = os.path.join(w, f'_m{n}.mp4')
    if os.path.isfile(i):
        shutil.copy(i, v)
    for _ in range(0 if os.path.isfile(i) else 3):
        if sh(['curl', '-sS', '-L', '-o', v, f'https://drive.usercontent.google.com/download?id={i}&export=download&confirm=t']).returncode == 0:
            break
    sh(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', v, '-vn', '-ac', '1', '-ar', '16000', os.path.join(w, f'm{n}.wav')])
    # o vídeo leve fica COM o som (desde 03/12): a análise do som (o riser, a música) roda nele
    sh(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', v, '-vf', 'scale=-2:960', '-c:v', 'libx264', '-crf', '28', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', os.path.join(w, f'm{n}-leve.mp4')])
    d = sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v]).stdout.strip()
    os.remove(v)
    return float(d or 0)

def transcrever(ns, w):
    import wave
    import numpy as np
    from faster_whisper import WhisperModel
    m = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4)
    for n in ns:
        wav = os.path.join(w, f'm{n}.wav')
        f = wave.open(wav)
        a = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        segs, info = m.transcribe(a, vad_filter=True, beam_size=1)
        segs = [{'ini': round(s.start, 2), 'fim': round(s.end, 2), 'texto': s.text.strip()} for s in segs]
        json.dump({'lang': info.language, 'segs': segs}, open(os.path.join(w, f'm{n}.json'), 'w'), ensure_ascii=False, indent=1)
        print('transcrito', n, info.language, flush=True)

def folha(n, w, d):
    from PIL import Image, ImageDraw, ImageFont
    fw, fh = 216, 384
    try:
        fonte = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
    except Exception:
        fonte = ImageFont.load_default()
    v = os.path.join(w, f'm{n}-leve.mp4')
    ts = [0.1, 1, 2, 3, 5] + [d * 0.2, d * 0.4, d * 0.6, d * 0.8, max(d - 3, 0)]
    im = Image.new('RGB', (fw * 5, fh * 2 + 40), 'white'); dr = ImageDraw.Draw(im)
    for k, t in enumerate(ts):
        q = os.path.join(w, f'_q{n}_{k}.jpg')
        sh(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', f'{min(t, max(d - 0.1, 0)):.2f}', '-i', v, '-frames:v', '1', '-vf', f'scale={fw}:{fh}', q])
        x, y = (k % 5) * fw, 40 + (k // 5) * fh
        if os.path.exists(q):
            im.paste(Image.open(q), (x, y)); os.remove(q)
        dr.rectangle([x, y, x + 62, y + 22], fill='black'); dr.text((x + 3, y + 2), f'{t:.0f}s', fill='yellow', font=fonte)
    dr.text((5, 10), f'm{n}  ({d:.0f} s)', fill='black', font=fonte)
    im.save(os.path.join(w, f'folha-m{n}.jpg'), quality=80)

def analisar_som(ns, w):
    """O som de cada vídeo novo e a comparação de todos os do TRABALHO (analisar_audio.py)."""
    aqui = os.path.dirname(os.path.abspath(__file__))
    ana = os.path.join(aqui, '..', 'ferramentas', 'analisar_audio.py')
    som = os.path.join(w, 'som')
    env = dict(os.environ, NORA_SOM_THREADS='2')  # 2 análises juntas, com 2 núcleos cada (~30% mais rápido que 1 a 1)
    for k in range(0, len(ns), 2):
        ps = [(n, subprocess.Popen([sys.executable, '-I', ana, som, os.path.join(w, f'm{n}-leve.mp4')], env=env,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)) for n in ns[k:k + 2]]
        for n, pr in ps:
            out, err = pr.communicate()
            linha = [l for l in out.splitlines() if l.strip()]
            print('som', n, linha[-1] if linha else err[-300:], flush=True)
    subprocess.run([sys.executable, '-I', ana, som, '--comparar'])


def galeria(w, mineracao):
    """Regra 12.4b (04/12/2026): a galeria dos sons e o mapa de onde eles entram (galeria_sons.py), sobre TODOS os vídeos do TRABALHO."""
    from zoneinfo import ZoneInfo
    aqui = os.path.dirname(os.path.abspath(__file__))
    data = os.path.basename(mineracao.rstrip('/'))[:10] if mineracao else datetime.datetime.now(ZoneInfo('America/Sao_Paulo')).strftime('%Y-%m-%d')
    args = [sys.executable, '-I', os.path.join(aqui, '..', 'ferramentas', 'galeria_sons.py'), w, data] + (['--mineracao', mineracao] if mineracao else [])
    subprocess.run(args)


def musicas(w, mineracao):
    """24/12/2026: qual das músicas do aluno (ferramentas/musicas/) toca em cada vídeo; a da cópia 100% entra igual na edição; sem nenhuma das nossas, as mais parecidas (~15 s por vídeo)."""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ferramentas')
    subprocess.run([sys.executable, '-I', os.path.join(f, 'musicas', 'baixar.py')], stdout=subprocess.DEVNULL)
    vs = sorted(os.path.join(w, a) for a in os.listdir(w) if re.fullmatch(r'm\d+-leve\.mp4', a))
    r = subprocess.run([sys.executable, '-I', os.path.join(f, 'que_musica.py'), '--parecida'] + vs, capture_output=True, text=True); print(r.stdout or r.stderr[-300:], flush=True)
    d = os.path.join(mineracao, 'som') if mineracao else os.path.join(w, 'som'); os.makedirs(d, exist_ok=True)
    if r.stdout: open(os.path.join(d, 'MUSICAS.md'), 'w', encoding='utf-8').write('# Qual das nossas músicas toca em cada vídeo (que_musica.py)\n\n' + ''.join(f'- {l}\n' for l in r.stdout.splitlines() if l.strip()))


def main():
    sem_som = '--sem-som' in sys.argv
    mineracao = sys.argv[sys.argv.index('--mineracao') + 1] if '--mineracao' in sys.argv else None
    pasta, w, reg = [a for a in sys.argv[1:] if a not in ('--sem-som', '--mineracao', mineracao)][:3]
    os.makedirs(w, exist_ok=True)
    feitos = {}
    if os.path.exists(reg):
        for l in open(reg):
            p = l.rstrip('\n').split('\t')
            if len(p) >= 3 and p[0] != 'n':
                feitos[p[1]] = p
    prox = max([int(p[0]) for p in feitos.values()] + [0]) + 1
    from zoneinfo import ZoneInfo
    lote = datetime.datetime.now(ZoneInfo('America/Sao_Paulo')).strftime('%d/%m %H:%M')
    novos = []
    for i, nome in listar(pasta):
        if i not in feitos and nome not in feitos:
            novos.append((f'{prox:02d}', i, nome)); prox += 1
    novos = do_aluno(novos, [p[0] for p in feitos.values()])
    print(len(novos), 'novos', flush=True)
    if not novos:
        return
    durs = {}
    for n, i, nome in novos:
        durs[n] = baixar(i, n, w); print('baixado', n, nome, f'{durs[n]:.0f}s', flush=True)
    transcrever([n for n, _, _ in novos], w)
    for n, _, _ in novos:
        folha(n, w, durs[n])
    if not sem_som:
        analisar_som([n for n, _, _ in novos], w)
        galeria(w, mineracao)
        musicas(w, mineracao)
    novo_reg = not os.path.exists(reg)
    with open(reg, 'a') as f:
        if novo_reg:
            f.write('n\tid_drive\tarquivo\tlote\tduracao_s\n')
        for n, i, nome in novos:
            f.write(f'{n}\t{i if not os.path.isfile(i) else nome}\t{nome}\t{lote}\t{durs[n]:.0f}\n')
    print('FIM', flush=True)

if __name__ == '__main__':
    main()
