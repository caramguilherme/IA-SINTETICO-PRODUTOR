#!/usr/bin/env python3
"""O QA obrigatório antes de entregar o vídeo (documento do Jean Lucas, parte 5: "sem isso o vídeo não é entregue").
Uso:  python3 -I qa_video.py <final.mp4> <copy.txt> <pasta> [--emendas 3.2,8.4]
Reprova sozinho: fala que falta, fala repetida ou sobrando contra a copy, pico acima de 0 dB, 3 min ou mais, tela fora de 1080x1920, tela
preta, imagem congelada, som e imagem de tamanhos diferentes, buraco sem fala. Faz a tira de quadros do vídeo todo e a tira das emendas.
O que é FRACO e eu confiro com os olhos nas 2 tiras (o documento manda dizer): a mesma pessoa em todos os quadros, "TAKE N" ou texto
queimado no vídeo original, a legenda e a seta no lugar e sem cobrir o rosto, a boca com o som. Só entrego depois de abrir as 2 tiras."""
import argparse, difflib, json, os, re, subprocess, sys, tempfile
import numpy as np

DIG = {w: str(i) for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve'.split())}


def norm(t):
    out = []
    for x in re.findall(r"[a-z0-9']+", t.lower().replace('’', "'").replace('-', ' ')):
        x = DIG.get(x, x).replace("'", '')
        if x.isdigit(): out += list(x)
        elif x: out.append(re.sub(r'(?<=\d)(st|nd|rd|th)$', '', x))
    return out


def assemblyai(v):
    """as palavras com o tempo, pela AssemblyAI (escolha do aluno, 23/12/2026; US$ 0,21 por hora de áudio). A chave está no formulário seguro
    do ambiente: o proxy põe no pedido, e aqui nunca aparece. Não manda a copy: a grafia certa entra depois, na legenda."""
    import json, time, urllib.request as U
    flac = subprocess.run(['ffmpeg', '-v', 'error', '-f', 's16le', '-ar', '16000', '-ac', '1', '-i', '-', '-f', 'flac', '-'], input=(np.clip(v, -1, 1) * 32767).astype(np.int16).tobytes(), capture_output=True, check=True).stdout
    def ped(rota, dado=None, tipo='application/json'): return json.load(U.urlopen(U.Request('https://api.assemblyai.com/v2/' + rota, data=dado, headers={'Content-Type': tipo}), timeout=90))
    j = ped('transcript', json.dumps({'audio_url': ped('upload', flac, 'application/octet-stream')['upload_url'], 'language_code': 'en_us', 'speech_models': ['assemblyai-stt-3-7'], 'disfluencies': True}).encode()); t0 = time.time()
    while j['status'] not in ('completed', 'error'):
        if time.time() - t0 > 300: raise TimeoutError('a AssemblyAI passou de 5 min')
        time.sleep(2); j = ped('transcript/' + j['id'])
    if j['status'] == 'error': raise RuntimeError(j.get('error'))
    return [[w['text'], w['start'] / 1000, w['end'] / 1000] for w in j['words']]


def transcrever(v, modelo='assemblyai', dica=None):
    """dica = a copy, só para a LEGENDA e só no modelo grátis (acerta a grafia e as palavras fracas). No QA, nunca: com a copy na mão, o
    transcritor 'ouve' a palavra que devia estar lá. Se a AssemblyAI falhar, vai a grátis, e o aviso sai na tela para eu contar ao aluno."""
    if modelo == 'assemblyai':
        try: return encaixar(v, assemblyai(v))
        except Exception as e: print(f'AVISO: a AssemblyAI não respondeu ({e}); usei a transcrição grátis (contar ao aluno)'); modelo = 'mobiuslabsgmbh/faster-whisper-large-v3-turbo' if dica else 'small'
    os.environ.setdefault('HF_HUB_OFFLINE', '1')
    from faster_whisper import WhisperModel
    seg, _ = WhisperModel(modelo, device='cpu', compute_type='int8').transcribe(v, language='en', word_timestamps=True, beam_size=5, initial_prompt=dica[:700] if dica else None, condition_on_previous_text=bool(dica))
    return encaixar(v, [[w.word.strip(), round(float(w.start), 2), round(float(w.end), 2)] for s in seg for w in s.words])


def encaixar(v, ws, sr=16000):
    """o transcritor começa a palavra dentro da pausa de antes dela (até 0,3 s cedo: "begging" e "who's" no nora100, 23/12/2026). Aqui, a
    palavra que tem uma pausa de 0,1 s ou mais logo no começo passa a começar quando a voz volta; a que termina numa pausa acaba nela."""
    n = sr // 100; e = np.array([np.sqrt((v[i:i + 2 * n] ** 2).mean()) for i in range(0, max(1, len(v) - 2 * n), n)]); lim = np.percentile(e, 90) * 10 ** (-20 / 20)
    m = np.concatenate([[0], (e < lim).astype(int), [0]]); d = np.diff(m); ps = [(a / 100 + .01, b / 100 + .01) for a, b in zip(np.where(d == 1)[0], np.where(d == -1)[0]) if b - a >= 10]
    out = []
    for w, i, f in ws:
        for a, b in ps:
            if a - i <= .2 and i < b < f and (f - b) >= max(.06, a - i): i = b
            elif i < a < f <= b + .05 and a - i > .08: f = a
        out.append([w, round(float(i), 3), round(float(max(f, i + .05)), 3)])
    return out


def falas(copy, ws):
    """(reprova, olhar): a fala do vídeo contra a copy, palavra por palavra, e a frase repetida colada."""
    A, B, T = [], [], []
    for i, l in enumerate(copy): A += [(x, i + 1) for x in norm(l)]
    for w, a, b in ws:
        for x in norm(w): B.append(x); T.append(a)
    a = [x for x, _ in A]; ruim, olhar = [], []; t = lambda k: f'{T[min(k, len(T) - 1)]:.1f} s' if T else '0 s'
    for op, i, j, k, l in difflib.SequenceMatcher(None, a, B, autojunk=False).get_opcodes():
        if op == 'equal': continue
        txt = f'take {A[min(i, len(A) - 1)][1]}, {t(k)}: na copy "{" ".join(a[i:j])}", no vídeo "{" ".join(B[k:l])}"'
        junto = difflib.SequenceMatcher(None, ''.join(a[i:j]), ''.join(B[k:l])).ratio()
        (ruim if (j - i >= 3 or l - k >= 3) and junto < .6 else olhar).append(txt)
    for n in (6, 5, 4, 3):
        for k in range(len(B) - 2 * n + 1):
            if B[k:k + n] == B[k + n:k + 2 * n] and ' '.join(B[k:k + n] * 2) not in ' '.join(a) and not any(f'"{" ".join(B[k:k + n])}"' in r for r in ruim): ruim.append(f'{t(k)}: a frase repetida colada "{" ".join(B[k:k + n])}"')
    return ruim, olhar


def rostos(arq, passo=1.0, ini=0.0):
    """[(y do alto, y da boca, y do queixo, x da esquerda, x da direita)] em fração da tela, 1 quadro por segundo, pelo opencv 4 (o detector
    que vem dentro do pacote; a versão 5 não traz). None = sem o opencv: conferir com os olhos. É conferência fraca: erra em rosto de
    lado ou tampado pela mão, por isso só conta o que se repete."""
    try:
        import cv2; cv2.CascadeClassifier
    except (ImportError, AttributeError): return None
    D = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'); W, H = 360, 640
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{ini:.3f}', '-i', arq, '-vf', f'fps={1 / passo},scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    Q = np.frombuffer(raw, dtype=np.uint8).reshape(-1, H, W); out = []
    for q in Q:
        r = D.detectMultiScale(q, 1.08, 6, minSize=(70, 70))
        if len(r): x, y, w, h = max(r, key=lambda k: k[2] * k[3]); out.append((y / H, (y + .84 * h) / H, (y + 1.02 * h) / H, x / W, (x + w) / W))
    if len(out) >= 3:  # a mão fechada às vezes passa por rosto (nora100, 23/12/2026): sai o que destoa do lugar e do tamanho de sempre
        q = np.array(out); m = np.median(q, 0); alt = q[:, 2] - q[:, 0]; ok = (np.abs(alt / np.median(alt) - 1) < .35) & (np.abs(q[:, 0] - m[0]) < .1) & (np.abs(q[:, 3] - m[3]) < .15)
        if ok.mean() >= .6: out = [tuple(float(x) for x in k) for k, b in zip(out, ok) if b]
    return out, len(Q)


def tira(arq, tempos, saida, col=8, larg=200):
    from PIL import Image, ImageDraw
    d = tempfile.mkdtemp(); q = []
    for n, t in enumerate(tempos):
        p = os.path.join(d, f'{n}.jpg'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{max(0, t):.3f}', '-i', arq, '-frames:v', '1', '-vf', f'scale={larg}:-2', p])
        if os.path.exists(p): im = Image.open(p).convert('RGB'); ImageDraw.Draw(im).text((5, 3), f'{t:.1f}s', fill='#FFEE00', stroke_width=2, stroke_fill='#000000'); q.append(im)
    if not q: return None
    h = q[0].height; F = Image.new('RGB', (col * larg, h * -(-len(q) // col)), '#222222')
    for n, im in enumerate(q): F.paste(im, (n % col * larg, n // col * h))
    F.save(saida, quality=88); return saida


def conferir(arq, copy, pasta, emendas=(), modelo='assemblyai'):
    os.makedirs(pasta, exist_ok=True); nome = os.path.splitext(os.path.basename(arq))[0]; ruim = []
    st = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,duration,start_time:format=duration', '-of', 'json', arq]))
    vi = next((s for s in st['streams'] if s['codec_type'] == 'video'), None); au = next((s for s in st['streams'] if s['codec_type'] == 'audio'), None); dur = float(st['format']['duration'])
    if not vi or not au: print('REPROVOU: falta a imagem ou o som'); return 1
    if (vi['width'], vi['height']) != (1080, 1920): ruim.append(f'a tela é {vi["width"]}x{vi["height"]}, não 1080x1920')
    if dur >= 180: ruim.append(f'{dur:.0f} s: passa de 3 min (regra 12.6)')
    if abs(float(vi['duration']) - float(au['duration'])) > .15 or abs(float(vi.get('start_time') or 0) - float(au.get('start_time') or 0)) > .06: ruim.append(f'o som ({float(au["duration"]):.2f} s) e a imagem ({float(vi["duration"]):.2f} s) não têm o mesmo tamanho')
    log = subprocess.run(['ffmpeg', '-hide_banner', '-i', arq, '-vf', 'scale=270:-2,blackdetect=d=0.08:pix_th=0.08,freezedetect=n=0.0005:d=1.2', '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'], capture_output=True, text=True).stderr
    pico = max([float(x) for x in re.findall(r'Peak:\s+(-?[0-9.]+) dBFS', log)] or [99]); lufs = (re.findall(r'I:\s+(-?[0-9.]+) LUFS', log) or ['?'])[-1]
    if pico > 0: ruim.append(f'o som estoura: pico de {pico:+.1f} dB')
    ruim += [f'tela preta em {float(x):.1f} s' for x in re.findall(r'black_start:([0-9.]+)', log)] + [f'imagem congelada a partir de {float(x):.1f} s' for x in re.findall(r'freeze_start: ([0-9.]+)', log)]
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', arq, '-vn', '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    ws = transcrever(np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768, modelo); r, olhar = falas([l.strip() for l in open(copy, encoding='utf-8') if l.strip()], ws); ruim += r
    for x in list(olhar):  # a palavra que some ao lado de um corte é o corte que comeu, até prova em contrário (25/12/2026, "now", "that", "yet")
        if (m := re.search(r', ([0-9.]+) s: na copy "([^"]+)", no vídeo ""', x)) and any(abs(float(m.group(1)) - e) < .6 for e in emendas): olhar.remove(x); ruim.append(f'a palavra "{m.group(2)}" sumiu ao lado de um corte ({m.group(1)} s): ouvir')
    ruim += [f'{a[2]:.1f} s: {b[1] - a[2]:.1f} s sem fala' for a, b in zip(ws, ws[1:]) if b[1] - a[2] > 1.2]
    if ws and dur - ws[-1][2] > 1.5: ruim.append(f'{dur - ws[-1][2]:.1f} s sem fala no fim')
    open(os.path.join(pasta, nome + '-fala.txt'), 'w', encoding='utf-8').write(' '.join(w[0] for w in ws) + '\n')
    passo = max(2.0, dur / 80); t1 = tira(arq, np.arange(.3, dur, passo), os.path.join(pasta, nome + '-tira.jpg')); t2 = tira(arq, [t + d for t in list(emendas)[:48] for d in (-.06, .06)], os.path.join(pasta, nome + '-emendas.jpg')) if len(emendas) else None
    print(f'QA de {os.path.basename(arq)}: {dur:.1f} s, pico {pico:+.1f} dB, volume {lufs} LUFS, {len(ws)} palavras, {len(emendas)} emendas')
    for x in olhar: print('  olhar (diferença pequena, pode ser o transcritor):', x)
    for x in ruim: print('  REPROVOU:', x)
    print('  abrir com os olhos:', t1, t2 or '(sem emendas)', '| ler inteira:', os.path.join(pasta, nome + '-fala.txt'))
    print('REPROVADO: não entregar' if ruim else 'PASSOU no que a máquina mede; falta abrir as tiras e ler a fala')
    return 1 if ruim else 0


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('video'); ap.add_argument('copy'); ap.add_argument('pasta'); ap.add_argument('--emendas', default=''); ap.add_argument('--modelo', default='assemblyai'); o = ap.parse_args()
    sys.exit(conferir(o.video, o.copy, o.pasta, [float(x) for x in o.emendas.split(',') if x], o.modelo))
