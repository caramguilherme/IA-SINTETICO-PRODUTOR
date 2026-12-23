#!/usr/bin/env python3
"""O som de um vídeo, para a mineração (03/12/2026; pedido do aluno: "encontrar alguma ferramenta,
que te faça ouvir e entender os sons de riser, em quais momentos ele entra, e as musicas tocadas").

Eu não ouço o áudio. Este script transforma o som em tempos, nomes e uma imagem que eu leio:
  - a fala: onde começa e onde para (o detector de voz Silero, o mesmo do faster-whisper);
  - os cortes de cena (ffmpeg);
  - os efeitos: o RISER (o som que sobe até um ponto), o IMPACTO (a batida grave), o WHOOSH
    (o "vush" de passagem), o sino, o brilho, o dinheiro etc., com o tempo de cada um e o que
    vem logo depois (a fala, um corte);
  - a MÚSICA: se tem, onde, o volume perto da voz, o tipo (gênero, humor, instrumentos), o
    andamento e o tom;
  - o nome de cada som por 2 modelos de áudio abertos, que rodam aqui (ONNX, sem GPU):
      AST (527 tipos de som do AudioSet, do Google) e CLAP (compara o som com frases em inglês);
  - o efeito mais parecido do nosso pack (`sons/`), para repetir na edição;
  - com --comparar: a mesma música ou o mesmo riser em mais de um vídeo, e a tabela de todos.

O que ele não faz: dizer o NOME da música (isso pede um serviço como o Shazam, que a rede não
libera; o nome está escrito no próprio Reel, embaixo do perfil: vai no campo "Áudio do Reel"
do site "Baixar ou não").

Uso (python3 -I; os vídeos ficam fora do repositório):
  python3 -I ferramentas-painel/ferramentas/analisar_audio.py SAIDA video1.mp4 [video2.mp4 ...]
  python3 -I ferramentas-painel/ferramentas/analisar_audio.py SAIDA --comparar
Saídas em SAIDA/: NOME-som.md (a linha do tempo), NOME-som.jpg (o espectrograma marcado),
NOME-som.json (os dados), sons/NOME-*.m4a (o trecho de cada efeito, para ouvir) e, com
--comparar, COMPARACAO-SOM.md.
1º uso: baixa ~300 MB de modelos do huggingface.co (ficam no cache) e mede o pack (~1 min).
Dependências: pip install librosa scipy soundfile onnxruntime transformers matplotlib
"""
import sys, os, re, json, glob, math, time, subprocess, datetime
import numpy as np
FUSO = datetime.timezone(datetime.timedelta(hours=-3))  # Brasília (o ambiente roda em UTC; o Brasil não tem horário de verão)

os.environ.setdefault('HF_HUB_DISABLE_XET', '1')
os.environ.setdefault('TRANSFORMERS_VERBOSITY', 'error')
os.environ.setdefault('HF_HUB_DISABLE_PROGRESS_BARS', '1')

AQUI = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.join(AQUI, 'sons')
CACHE = os.path.expanduser('~/.cache/nora-som')
os.makedirs(CACHE, exist_ok=True)

SR = 48000          # o CLAP pede 48 kHz
HOP = 480           # 10 ms
FPS = SR / HOP      # 100 quadros de análise por segundo
AST_REPO = 'Xenova/ast-finetuned-audioset-10-10-0.4593'
CLAP_REPO = 'Xenova/larger_clap_general'


# ----------------------------------------------------------------------------- utilidades
def fmt(t):
    """Tempo em português: 2,35 s; 1:12,4."""
    if t is None:
        return '—'
    if t < 60:
        return f'{t:.2f}'.replace('.', ',') + ' s'
    m = int(t // 60)
    return f'{m}:{t - 60 * m:04.1f}'.replace('.', ',')


def num(v, casas=2):
    return f'{v:.{casas}f}'.replace('.', ',')


def ler_audio(path, sr=SR):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(sr),
                        '-f', 'f32le', '-'], capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise RuntimeError(f'o ffmpeg não leu o som de {path}: {r.stderr[-300:]!r}')
    return np.frombuffer(r.stdout, np.float32).copy()


def tem_video(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=codec_type',
                        '-of', 'csv=p=0', path], capture_output=True, text=True)
    return 'video' in r.stdout


def suave(v, seg):
    from scipy.ndimage import uniform_filter1d
    return uniform_filter1d(v, size=max(1, int(round(seg * FPS))), mode='nearest')


def ajuste(t, y):
    """Reta pelos pontos: inclinação, intercepto e R²."""
    if len(t) < 3:
        return 0.0, 0.0, 0.0
    a, b = np.polyfit(t, y, 1)
    yp = a * t + b
    ss = ((y - y.mean()) ** 2).sum()
    r2 = 1 - ((y - yp) ** 2).sum() / ss if ss > 1e-9 else 0.0
    return float(a), float(b), float(r2)


# ----------------------------------------------------------------------------- os modelos
_SESS = {}


def sessao(repo, arq):
    chave = (repo, arq)
    if chave not in _SESS:
        import onnxruntime as ort
        from huggingface_hub import hf_hub_download
        so = ort.SessionOptions()
        so.intra_op_num_threads = int(os.environ.get('NORA_SOM_THREADS', os.cpu_count() or 4))
        so.log_severity_level = 3
        _SESS[chave] = ort.InferenceSession(hf_hub_download(repo, arq), so, providers=['CPUExecutionProvider'])
    return _SESS[chave]


_ROTULOS = None


def rotulos_ast():
    global _ROTULOS
    if _ROTULOS is None:
        from huggingface_hub import hf_hub_download
        c = json.load(open(hf_hub_download(AST_REPO, 'config.json')))
        _ROTULOS = [c['id2label'][str(i)] for i in range(len(c['id2label']))]
    return _ROTULOS


def _kaldi_mel(nbins=128, nfft=512, sr=16000, lo=20.0, hi=8000.0):
    mel = lambda f: 1127.0 * np.log(1.0 + f / 700.0)
    nfb = nfft // 2
    mlo, mhi = mel(lo), mel(hi)
    d = (mhi - mlo) / (nbins + 1)
    b = np.arange(nbins)[:, None]
    esq, cen, dir_ = mlo + b * d, mlo + (b + 1) * d, mlo + (b + 2) * d
    m = mel(sr / nfft * np.arange(nfb))[None, :]
    w = np.maximum(0.0, np.minimum((m - esq) / (cen - esq), (dir_ - m) / (dir_ - cen)))
    return np.pad(w, ((0, 0), (0, 1)))


_MEL_AST = None


def ast_entrada(x16):
    """O fbank do Kaldi (o mesmo do ASTFeatureExtractor), em numpy: 128 bandas, 25/10 ms, 1024 quadros."""
    global _MEL_AST
    if _MEL_AST is None:
        _MEL_AST = _kaldi_mel()
    x = x16.astype(np.float64)
    if len(x) < 400:
        x = np.pad(x, (0, 400 - len(x)))
    n = 1 + (len(x) - 400) // 160
    fr = x[np.arange(400)[None, :] + 160 * np.arange(n)[:, None]]
    fr = fr - fr.mean(1, keepdims=True)
    fr = np.concatenate([fr[:, :1] * 0.03, fr[:, 1:] - 0.97 * fr[:, :-1]], 1)
    fr = fr * (0.5 - 0.5 * np.cos(2 * np.pi * np.arange(400) / 399))
    sp = np.abs(np.fft.rfft(fr, 512)) ** 2
    fb = np.log(np.maximum(sp @ _MEL_AST.T, 1.1920929e-07))
    fb = np.pad(fb, ((0, max(0, 1024 - len(fb))), (0, 0)))[:1024]
    return ((fb + 4.2677393) / (4.5689974 * 2)).astype(np.float32)


def ast(trechos16):
    """Probabilidades (sigmoide) dos 527 rótulos do AudioSet, um vetor por trecho de 16 kHz."""
    s = sessao(AST_REPO, 'onnx/model_quantized.onnx')
    out = []
    for i in range(0, len(trechos16), 8):
        lote = np.stack([ast_entrada(t) for t in trechos16[i:i + 8]])
        lg = s.run(None, {'input_values': lote})[0]
        out.append(1 / (1 + np.exp(-lg)))
    return np.concatenate(out) if out else np.zeros((0, 527), np.float32)


_MEL_CLAP = None


def clap_entrada(x48):
    """O log-mel do ClapFeatureExtractor (sem fusão, 'repeatpad'), em numpy: (1, 1001, 64)."""
    global _MEL_CLAP
    from transformers.audio_utils import spectrogram, mel_filter_bank, window_function
    if _MEL_CLAP is None:
        _MEL_CLAP = mel_filter_bank(num_frequency_bins=513, num_mel_filters=64, min_frequency=50,
                                    max_frequency=14000, sampling_rate=48000, norm='slaney', mel_scale='slaney')
    N = 480000
    w = x48.astype(np.float64)
    if len(w) > N:
        i0 = (len(w) - N) // 2
        w = w[i0:i0 + N]
    elif 0 < len(w) < N:
        w = np.tile(w, int(N / len(w)))
        w = np.pad(w, (0, N - len(w)))
    elif len(w) == 0:
        w = np.zeros(N)
    lm = spectrogram(w, window_function(1024, 'hann'), frame_length=1024, hop_length=480, power=2.0,
                     mel_filters=_MEL_CLAP, log_mel='dB').T
    return lm[None].astype(np.float32)


def clap_audio(trechos48):
    s = sessao(CLAP_REPO, 'onnx/audio_model_quantized.onnx')
    out = []
    for i in range(0, len(trechos48), 4):
        lote = np.stack([clap_entrada(t) for t in trechos48[i:i + 4]])
        e = s.run(None, {'input_features': lote})[0]
        out.append(e / np.linalg.norm(e, axis=1, keepdims=True))
    return np.concatenate(out) if out else np.zeros((0, 512), np.float32)


_TXT = {}


def clap_textos(frases):
    """Vetores das frases (guardados no cache: o modelo de texto só roda para frase nova)."""
    arq = os.path.join(CACHE, 'clap-textos.json')
    if not _TXT and os.path.exists(arq):
        _TXT.update({k: np.array(v, np.float32) for k, v in json.load(open(arq)).items()})
    novas = [f for f in frases if f not in _TXT]
    if novas:
        from tokenizers import Tokenizer
        from huggingface_hub import hf_hub_download
        tok = Tokenizer.from_file(hf_hub_download(CLAP_REPO, 'tokenizer.json'))
        s = sessao(CLAP_REPO, 'onnx/text_model_quantized.onnx')
        for f in novas:
            ids = np.array([tok.encode(f).ids], np.int64)
            e = s.run(None, {'input_ids': ids})[0][0]
            _TXT[f] = (e / np.linalg.norm(e)).astype(np.float32)
        json.dump({k: v.tolist() for k, v in _TXT.items()}, open(arq, 'w'))
    return np.stack([_TXT[f] for f in frases])


# As frases do CLAP (em inglês, que é a língua dele) e o nome em português.
EVENTOS = [
    ('riser', 'a riser sound effect, a rising whoosh that builds tension'),
    ('riser', 'an ascending cinematic swell building up to a climax'),
    ('whoosh', 'a fast whoosh swoosh transition sound effect'),
    ('impacto', 'a deep cinematic boom impact hit'),
    ('brilho', 'a magical sparkle shimmer chime sound effect'),
    ('sino', 'a bell ringing'),
    ('sino', 'a singing bowl resonating'),
    ('dinheiro', 'coins clinking and a cash register'),
    ('coração', 'a heartbeat'),
    ('relógio', 'a clock ticking'),
    ('clique', 'a camera shutter click'),
    ('papel', 'paper rustling and a page turning'),
    ('água', 'water pouring and splashing'),
    ('fogo', 'fire crackling'),
    ('respiração', 'a woman breathing or sighing'),
    ('fala', 'a woman speaking'),
    ('música', 'background music playing'),
    ('silêncio', 'near silence with quiet room noise'),
]
MUSICAS = [
    ('piano emotivo', 'soft emotional piano music'),
    ('ambiente/drone meditativo', 'ambient drone pad music, calm and meditative'),
    ('coro angelical', 'angelic choir music with heavenly voices'),
    ('orquestra épica', 'epic orchestral cinematic trailer music'),
    ('suspense', 'dark suspenseful tense music'),
    ('lo-fi', 'lo-fi hip hop beat'),
    ('pop cantado', 'an upbeat pop song with a singer'),
    ('violão', 'acoustic guitar music'),
    ('caixinha de música', 'a music box melody, like a lullaby'),
    ('meditação com taças', 'meditation music with singing bowls'),
    ('cordas tristes', 'sad violin and strings music'),
    ('eletrônica', 'electronic dance music with a beat'),
    ('harpa mágica', 'magical harp music'),
    ('sem música', 'a woman talking with no background music'),
]

MUSICA_GRUPOS = {
    'instrumento': [('piano', 'solo piano music'), ('pad de sintetizador', 'a warm ambient synthesizer pad'),
                    ('cordas', 'string orchestra with violins and cellos'), ('coro', 'a choir singing'),
                    ('violão', 'acoustic guitar'), ('harpa', 'harp music'), ('caixinha de música', 'a music box'),
                    ('sinos', 'bells and chimes'), ('bateria', 'drums and percussion'), ('flauta', 'a flute melody')],
    'humor': [('calma', 'calm peaceful relaxing music'), ('misteriosa', 'mysterious magical music'),
              ('tensa', 'tense suspenseful music'), ('triste', 'sad emotional music'),
              ('esperançosa', 'uplifting hopeful inspiring music'), ('épica', 'epic powerful music'),
              ('alegre', 'happy playful music')],
    'batida': [('com batida', 'music with a steady drum beat'), ('sem batida', 'ambient music with no drums')],
    'canto': [('cantada', 'music with a person singing lyrics'), ('instrumental', 'instrumental music without vocals')],
}

PT = {
    'Speech': 'fala', 'Female speech, woman speaking': 'fala de mulher', 'Narration, monologue': 'narração',
    'Music': 'música', 'Musical instrument': 'instrumento', 'Sound effect': 'efeito sonoro',
    'Whoosh, swoosh, swish': 'whoosh', 'Thump, thud': 'baque', 'Boom': 'boom', 'Bang': 'estouro',
    'Explosion': 'explosão', 'Rumble': 'ronco grave', 'Sine wave': 'tom puro', 'Chirp tone': 'tom que sobe',
    'Bell': 'sino', 'Chime': 'carrilhão', 'Wind chime': 'sino de vento', 'Tubular bells': 'sinos tubulares',
    'Singing bowl': 'taça tibetana', 'Gong': 'gongo', 'Glass': 'vidro', 'Coin (dropping)': 'moeda caindo',
    'Cash register': 'caixa registradora', 'Clock': 'relógio', 'Tick-tock': 'tique-taque', 'Tick': 'tique',
    'Heart sounds, heartbeat': 'coração', 'Breathing': 'respiração', 'Sigh': 'suspiro', 'Whispering': 'sussurro',
    'Piano': 'piano', 'Synthesizer': 'sintetizador', 'Choir': 'coro', 'Orchestra': 'orquestra',
    'String section': 'cordas', 'Violin, fiddle': 'violino', 'Harp': 'harpa', 'Acoustic guitar': 'violão',
    'Guitar': 'guitarra/violão', 'Drum kit': 'bateria', 'Drum machine': 'bateria eletrônica', 'Drum': 'tambor',
    'Bass drum': 'bumbo', 'Cymbal': 'prato', 'Pop music': 'pop', 'Hip hop music': 'hip hop',
    'Classical music': 'clássica', 'Electronic music': 'eletrônica', 'Ambient music': 'ambiente',
    'New-age music': 'new age', 'Christian music': 'cristã', 'Gospel music': 'gospel',
    'Background music': 'música de fundo', 'Theme music': 'tema', 'Soundtrack music': 'trilha de filme',
    'Video game music': 'música de game', 'Happy music': 'alegre', 'Sad music': 'triste',
    'Tender music': 'terna', 'Exciting music': 'empolgante', 'Angry music': 'raivosa', 'Scary music': 'de medo',
    'Vocal music': 'cantada', 'Singing': 'canto', 'Silence': 'silêncio', 'Inside, small room': 'sala pequena',
    'Noise': 'ruído', 'White noise': 'ruído branco', 'Pink noise': 'ruído rosa', 'Hum': 'zumbido',
    'Environmental noise': 'ruído ambiente', 'Static': 'chiado', 'Electronic tuner': 'tom eletrônico',
    'Effects unit': 'efeito de pedal', 'Burst, pop': 'estalo', 'Clapping': 'palmas', 'Water': 'água',
    'Pour': 'derramar', 'Fire': 'fogo', 'Crackle': 'crepitar', 'Wind': 'vento', 'Rustle': 'farfalhar',
    'Writing': 'escrita', 'Camera': 'câmera', 'Typing': 'digitação', 'Zipper (clothing)': 'zíper',
    'Wedding music': 'de casamento', 'Christmas music': 'de Natal', 'Music for children': 'infantil',
    'Lullaby': 'canção de ninar', 'Jingle (music)': 'vinheta', 'Electronic dance music': 'eletrônica de pista',
    'Trance music': 'trance', 'House music': 'house', 'Middle Eastern music': 'do Oriente Médio',
    'Music of Bollywood': 'de Bollywood', 'Music of Asia': 'asiática', 'Flute': 'flauta',
    'Harpsichord': 'cravo', 'Electric piano': 'piano elétrico', 'Bowed string instrument': 'cordas de arco',
    'Plucked string instrument': 'cordas dedilhadas', 'Mallet percussion': 'percussão de teclas',
    'Marimba, xylophone': 'marimba', 'Glockenspiel': 'glockenspiel', 'Vibraphone': 'vibrafone',
}

MUSICA_IDX = None  # índices dos rótulos de música (gênero, humor, instrumento) no AST


def idx_musica():
    global MUSICA_IDX
    if MUSICA_IDX is None:
        rot = rotulos_ast()
        de_musica = set(range(137, 283))  # do "Music" ao "Scary music" no AudioSet
        de_musica |= {27, 28, 29, 30, 35}  # canto e coro
        de_musica -= {137, 138}            # "Music" e "Musical instrument" vão à parte
        MUSICA_IDX = sorted(i for i in de_musica if i < len(rot))
    return MUSICA_IDX


def pt(rot):
    return PT.get(rot, rot)


# ----------------------------------------------------------------------------- o pack de referência
def pack_refs():
    """Vetores CLAP dos efeitos do nosso pack (sons/), no cache; refeitos se um arquivo mudar."""
    arqs = sorted(glob.glob(os.path.join(PACK, '*.wav')) + glob.glob(os.path.join(PACK, '*.mp3')) +
                  glob.glob(os.path.join(PACK, 'pack-aula19', '*', '*.*')))
    arqs = [a for a in arqs if a.lower().endswith(('.wav', '.mp3', '.flac'))]
    marca = [(os.path.relpath(a, PACK), int(os.path.getmtime(a))) for a in arqs]
    cache = os.path.join(CACHE, 'pack-clap.json')
    if os.path.exists(cache):
        c = json.load(open(cache))
        if c.get('marca') == marca:
            return c['nomes'], np.array(c['vetores'], np.float32), c['familia']
    nomes, trechos, familia = [], [], []
    for a in arqs:
        try:
            x = ler_audio(a)
        except Exception:
            continue
        if len(x) > 10 * SR:  # o "Cinematic Riser" de 84 s: só os primeiros 10 s
            x = x[:10 * SR]
        rel = os.path.relpath(a, PACK)
        low = rel.lower()
        fam = ('riser' if ('rise' in low and 'sunrise' not in low) else 'impacto' if 'impact' in low else
               'whoosh' if ('swoosh' in low or 'woosh' in low or 'whoosh' in low or 'flight' in low or 'flare' in low)
               else 'dinheiro' if ('cash' in low or 'dinheiro' in low) else 'brilho' if 'sparkle' in low else 'outro')
        nomes.append(rel)
        trechos.append(x)
        familia.append(fam)
    vet = clap_audio(trechos)
    json.dump({'marca': marca, 'nomes': nomes, 'vetores': vet.tolist(), 'familia': familia}, open(cache, 'w'))
    return nomes, vet, familia


# ----------------------------------------------------------------------------- a análise de 1 vídeo
def fala_vad(x16):
    from faster_whisper.vad import get_speech_timestamps, VadOptions
    ts = get_speech_timestamps(x16, VadOptions(threshold=0.5, min_speech_duration_ms=200,
                                               min_silence_duration_ms=200, speech_pad_ms=20))
    return [(t['start'] / 16000, t['end'] / 16000) for t in ts]


def cortes_de_cena(path, limiar=0.28):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', path, '-an', '-vf',
                        f"scale=192:-2,select='gt(scene,{limiar})',metadata=print:file=-", '-f', 'null', '-'],
                       capture_output=True, text=True)
    out, t = [], None
    for linha in r.stdout.splitlines():
        m = re.search(r'pts_time:([0-9.]+)', linha)
        if m:
            t = float(m.group(1))
            continue
        m = re.search(r'lavfi\.scene_score=([0-9.]+)', linha)
        if m and t is not None:
            out.append((round(t, 2), round(float(m.group(1)), 2)))
            t = None
    return out


def medidas(x):
    import librosa
    S = np.abs(librosa.stft(x, n_fft=2048, hop_length=HOP, center=True)) ** 2
    f = librosa.fft_frequencies(sr=SR, n_fft=2048)
    eps = 1e-12
    rms = librosa.feature.rms(y=x, frame_length=2048, hop_length=HOP, center=True)[0]
    n = min(S.shape[1], len(rms))
    S, rms = S[:, :n], rms[:n]
    tot = S.sum(0) + eps
    banda = lambda lo, hi: 10 * np.log10(S[(f >= lo) & (f < hi)].sum(0) + eps)
    return dict(
        t=np.arange(n) / FPS,
        L=20 * np.log10(rms + 1e-6),                       # volume em dBFS
        LB=banda(20, 120),                                  # o grave (o impacto)
        HB=banda(3000, 16000),                              # o agudo (o whoosh, o brilho do riser)
        frac_grave=S[(f >= 20) & (f < 120)].sum(0) / tot,   # quanto da energia está no grave
        C=np.log2(np.maximum((f[:, None] * S).sum(0) / tot, 50.0)),  # o brilho (centroide, em oitavas)
        flat=np.exp(np.mean(np.log(S + eps), 0)) / (np.mean(S, 0) + eps),  # 1 = ruído, 0 = tom
    )


def mascara_fala(fala, n):
    m = np.zeros(n, bool)
    for a, b in fala:
        m[int(a * FPS):min(n, int(b * FPS) + 1)] = True
    return m


def achar_impactos(M):
    """A batida grave que salta e cai (no fundo, sem a voz)."""
    from scipy.signal import find_peaks
    LB = suave(M['LB'], 0.03)
    n = len(LB)
    piso = np.percentile(LB, 5)
    base = np.empty(n)
    w0, w1 = int(0.35 * FPS), int(0.05 * FPS)
    for i in range(n):
        j0, j1 = max(0, i - w0), max(1, i - w1)
        base[i] = np.median(LB[j0:j1]) if j1 > j0 else LB[0]
    base = np.maximum(base, piso)  # o começo em silêncio digital não vira impacto (o m17 dava +139 dB)
    salto = LB - base
    topo = np.percentile(LB, 99.5)
    pk, _ = find_peaks(salto, height=12, distance=int(0.25 * FPS))
    fg = suave(M['frac_grave'], 0.05)
    out = []
    for i in pk:
        if LB[i] < topo - 22 or fg[i] < 0.15:
            continue
        j0, j1 = i + int(0.4 * FPS), min(n, i + int(1.2 * FPS))
        cai = LB[i] - np.median(LB[j0:j1]) if j1 > j0 else 6.0
        if cai < 3:  # o som que entra e fica (a música começando) não é impacto
            continue
        ini = i
        while ini > 0 and salto[ini - 1] > 3 and i - ini < int(0.15 * FPS):
            ini -= 1
        out.append(dict(tipo='impacto', ini=float(M['t'][ini]), fim=float(M['t'][min(n - 1, i + int(0.6 * FPS))]),
                        pico=float(M['t'][i]), salto_db=float(salto[i]), grave_pct=float(fg[i] * 100), cai_db=float(cai)))
    if len(out) >= 4:  # batidas de música (4 ou mais, com o mesmo espaço) não são impacto
        ts = np.array([o['pico'] for o in out])
        manter = np.ones(len(out), bool)
        for k in range(len(ts) - 3):
            d = np.diff(ts[k:k + 4])
            if d.max() < 2.5 and d.std() < 0.08 * d.mean():
                manter[k:k + 4] = False
        out = [o for o, mk in zip(out, manter) if mk]
    return out


def achar_risers(M, ancoras):
    """O som que sobe em linha reta (volume e brilho) até um ponto: no fundo, então vale também por baixo da fala."""
    t, n = M['t'], len(M['t'])
    Ls, HBs, Cs = suave(M['L'], 0.15), suave(M['HB'], 0.15), suave(M['C'], 0.15)
    piso = np.percentile(M['L'], 5)
    achados = []
    for e in sorted(set(round(a, 2) for a in ancoras)):
        ie = int(round(e * FPS))
        if ie < int(0.5 * FPS) or ie >= n:
            continue
        melhor = None
        for d in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 8.0):
            i0 = ie - int(d * FPS)
            if i0 < 0:
                break
            seg = slice(i0, ie)
            tt = t[seg]
            a, _, r2 = ajuste(tt, Ls[seg])
            ah, _, _ = ajuste(tt, HBs[seg])
            ac, _, r2c = ajuste(tt, Cs[seg])
            subida = a * d
            ok_vol = a >= 2.5 and subida >= 6 and r2 >= 0.5 and (ah > 1.5 or ac > 0.1)
            ok_tom = ac * d >= 0.8 and r2c >= 0.5 and Ls[seg].max() > piso + 15
            if not (ok_vol or ok_tom):
                continue
            nota = max(subida, 0) * max(r2, 0.01) + (ac * d * 6 * r2c if ok_tom else 0)
            if melhor is None or nota >= melhor['nota'] * 0.9:
                melhor = dict(tipo='riser', ini=float(t[i0]), fim=float(e), dur=d, subida_db=float(subida),
                              r2=float(r2), brilho_oit=float(ac * d), nota=float(nota))
        if melhor:
            achados.append(melhor)
    achados.sort(key=lambda r: -r['nota'])
    final = []
    for r in achados:
        if all(r['fim'] <= o['ini'] + 0.1 or r['ini'] >= o['fim'] - 0.1 for o in final):
            final.append(r)
    return sorted(final, key=lambda r: r['ini'])


def achar_whooshes(M):
    from scipy.signal import find_peaks
    HB = suave(M['HB'], 0.05)
    pk, pr = find_peaks(HB, prominence=8, width=(0.1 * FPS, 1.6 * FPS), rel_height=0.5)
    out = []
    for k, i in enumerate(pk):
        l, r = int(pr['left_ips'][k]), int(pr['right_ips'][k]) + 1
        if np.median(M['flat'][l:r]) < 0.05:
            continue
        out.append(dict(tipo='whoosh', ini=float(M['t'][l]), fim=float(M['t'][min(r, len(M['t']) - 1)]),
                        pico=float(M['t'][i]), prom_db=float(pr['prominences'][k])))
    return out


KIM = ('aaatmy/uvr-mdx-net-onnx', 'Kim_Vocal_2.onnx')
KIM_SHA = 'ce74ef3b6a6024ce44211a07be9cf8bc6d87728cc852a68ab34eb8e58cde9c8b'  # o arquivo oficial do UVR (MIT)


def ler_estereo(path):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', path, '-vn', '-ac', '2', '-ar', '44100',
                        '-f', 'f32le', '-'], capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise RuntimeError(f'o ffmpeg não leu o som de {path}: {r.stderr[-300:]!r}')
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).T.copy()


def separar(x):
    """A voz e o fundo (a música e os efeitos), pelo Kim_Vocal_2 (o MDX-Net do UVR, em ONNX), 44,1 kHz estéreo."""
    import librosa, hashlib
    marca = os.path.join(CACHE, 'kim-ok')
    if not os.path.exists(marca):
        from huggingface_hub import hf_hub_download
        if hashlib.sha256(open(hf_hub_download(*KIM), 'rb').read()).hexdigest() != KIM_SHA:
            raise RuntimeError('o Kim_Vocal_2.onnx baixado não é o oficial do UVR (sha256 diferente)')
        open(marca, 'w').write(KIM_SHA)
    s = sessao(*KIM)
    n_fft, hop, dim_f, dim_t = 7680, 1024, 3072, 256
    chunk = hop * (dim_t - 1)
    trim = n_fft // 2
    gen = chunk - 2 * trim
    N = x.shape[1]
    pad = gen - N % gen
    mix = np.concatenate([np.zeros((2, trim), np.float32), x, np.zeros((2, pad + trim), np.float32)], 1)
    partes = []
    for i in range(0, N + pad, gen):
        S = librosa.stft(mix[:, i:i + chunk], n_fft=n_fft, hop_length=hop, window='hann', center=True, pad_mode='reflect')
        ent = np.stack([S[0].real, S[0].imag, S[1].real, S[1].imag])[:, :dim_f][None].astype(np.float32)
        o = s.run(None, {'input': ent})[0][0]
        Z = np.zeros((2, n_fft // 2 + 1, dim_t), np.complex64)
        Z[0, :dim_f] = o[0] + 1j * o[1]
        Z[1, :dim_f] = o[2] + 1j * o[3]
        partes.append(librosa.istft(Z, n_fft=n_fft, hop_length=hop, window='hann', center=True, length=chunk)[:, trim:-trim])
    voz = (np.concatenate(partes, 1)[:, :N] * 1.009).astype(np.float32)
    return voz, (x - voz).astype(np.float32)


def tom_e_andamento(y22):
    import librosa
    maior = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
    menor = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
    notas = ['Dó', 'Dó#', 'Ré', 'Mi♭', 'Mi', 'Fá', 'Fá#', 'Sol', 'Lá♭', 'Lá', 'Si♭', 'Si']
    ch = librosa.feature.chroma_cqt(y=y22, sr=22050, hop_length=512).mean(1)
    sc = []
    for k in range(12):
        sc.append((np.corrcoef(np.roll(maior, k), ch)[0, 1], f'{notas[k]} maior'))
        sc.append((np.corrcoef(np.roll(menor, k), ch)[0, 1], f'{notas[k]} menor'))
    sc.sort(reverse=True)
    oenv = librosa.onset.onset_strength(y=y22, sr=22050, hop_length=512)
    tempo = librosa.feature.tempo(onset_envelope=oenv, sr=22050, hop_length=512)[0]
    ac = librosa.autocorrelate(oenv - oenv.mean())
    ac = ac / (ac[0] + 1e-9)
    lag = int(round(60 / max(tempo, 1) * 22050 / 512))
    pulso = float(ac[lag]) if 0 < lag < len(ac) else 0.0
    return dict(tom=sc[0][1], tom_conf=float(sc[0][0] - sc[1][0]), tom_r=float(sc[0][0]),
                bpm=float(tempo), pulso=pulso)


def croma(y22):
    import librosa
    c = librosa.feature.chroma_cens(y=y22, sr=22050, hop_length=2048)  # ~10,8 por segundo
    k = int(round(22050 / 2048 / 2))  # média para 2 por segundo
    n = c.shape[1] // k
    return c[:, :n * k].reshape(12, n, k).mean(2)


def janelas(dur, passo, larg, ini=0.0, fim=None):
    fim = dur if fim is None else min(fim, dur)
    c = ini + larg / 2
    out = []
    while c - larg / 2 < fim - 0.05:
        out.append((max(0.0, c - larg / 2), min(dur, c + larg / 2)))
        c += passo
    return out


ESCALA_CLAP = 30  # os cossenos do CLAP ficam entre ~0 e 0,3; x30 dá probabilidades legíveis (x100 dava 1,00 e 0,00)


def familias(va, txt, nomes):
    """Probabilidade de cada família: o maior cosseno das frases dela, softmax entre as famílias."""
    sims = va @ txt.T
    fams = list(dict.fromkeys(nomes))
    out = []
    for row in sims:
        m = np.array([max(row[k] for k, n in enumerate(nomes) if n == f) for f in fams]) * ESCALA_CLAP
        p = np.exp(m - m.max())
        p /= p.sum()
        out.append(dict(sorted(((f, float(v)) for f, v in zip(fams, p)), key=lambda kv: -kv[1])))
    return out


SFX = ('brilho', 'sino', 'dinheiro', 'clique', 'papel', 'água', 'fogo', 'relógio', 'coração', 'impacto', 'whoosh', 'riser')
AST_SFX = ('Sound effect', 'Whoosh, swoosh, swish', 'Chirp tone', 'Sine wave', 'Rumble')
AST_GOLPE = ('Boom', 'Thump, thud', 'Bang', 'Explosion', 'Drum', 'Bass drum', 'Sound effect', 'Rumble')
NOME_FAM = {'clique': 'ESTALO', 'brilho': 'BRILHO', 'sino': 'SINO', 'dinheiro': 'DINHEIRO', 'papel': 'PAPEL',
            'água': 'ÁGUA', 'fogo': 'FOGO', 'relógio': 'RELÓGIO', 'coração': 'CORAÇÃO', 'impacto': 'IMPACTO',
            'whoosh': 'WHOOSH', 'riser': 'RISER'}


def nomear(c, fm, a):
    """O nome do efeito, pelo sinal (o tipo do candidato) e pelos 2 modelos; None = não é efeito."""
    topo, ptopo = next(iter(fm.items()))
    sfx_ast = sum(a.get(k, 0) for k in AST_SFX)
    tipo = c['tipo']
    if tipo == 'riser':
        # o sinal forte decide quando os modelos se dividem (no m17 e no m19 o fim do riser tinha um estalo)
        forte = ((c['subida_db'] >= 12 and c['r2'] >= 0.7 and c['dur'] >= 1.0) or
                 (c['brilho_oit'] >= 2.0 and c['subida_db'] >= 6 and c['r2'] >= 0.5))
        if topo == 'riser' or fm.get('riser', 0) >= 0.25 or (sfx_ast >= 0.2 and topo not in SFX):
            return 'RISER'
        if forte:
            return 'RISER'
        if topo == 'música' or a.get('Music', 0) >= 0.5:
            return 'SUBIDA DA MÚSICA'
        if topo in SFX and ptopo >= 0.4:
            return NOME_FAM[topo]
        if topo in ('fala', 'respiração', 'silêncio'):
            return None
        return 'SOM QUE SOBE'
    if tipo == 'impacto':
        golpe = sum(a.get(k, 0) for k in AST_GOLPE)
        if topo == 'impacto' or fm.get('impacto', 0) >= 0.2 or golpe >= 0.15:
            return 'IMPACTO'
        if topo in SFX and topo not in ('riser', 'whoosh') and ptopo >= 0.45:
            return NOME_FAM[topo]
        return None
    if tipo == 'whoosh':
        if topo == 'whoosh' or fm.get('whoosh', 0) >= 0.2 or a.get('Whoosh, swoosh, swish', 0) >= 0.1:
            return 'WHOOSH'
        if topo in SFX and topo != 'riser' and ptopo >= 0.4:
            return NOME_FAM[topo]
        return None
    if topo in SFX and topo != 'riser' and ptopo >= 0.45:  # 'som': um ataque forte fora da fala
        return NOME_FAM[topo]
    return None


def ataques_fora_da_fala(y22, fala, ja, dur, maximo=8):
    """Os ataques mais fortes do fundo fora da fala (o sino, o estalo, a moeda), para os modelos dizerem o que são."""
    import librosa
    oenv = librosa.onset.onset_strength(y=y22, sr=22050, hop_length=512)
    ons = librosa.onset.onset_detect(onset_envelope=oenv, sr=22050, hop_length=512, backtrack=True, units='frames')
    if len(ons) == 0:
        return []
    forca = oenv[np.minimum(ons + 2, len(oenv) - 1)]
    corte = np.percentile(oenv, 90)
    inis = [a for a, _ in fala]
    out = []
    for k in np.argsort(-forca):
        t = float(librosa.frames_to_time(ons[k], sr=22050, hop_length=512))
        if forca[k] < corte or len(out) >= maximo:
            break
        if any(a - 0.15 <= t <= b for a, b in fala):
            continue
        if any(o['ini'] - 0.3 <= t <= o['fim'] + 0.1 for o in ja + out):
            continue
        prox = min([a for a in inis if a > t] + [dur])
        out.append(dict(tipo='som', ini=t, fim=min(t + 1.2, prox), pico=t))
    return out


def nivel_musica(voz44, fundo44, fala):
    """O volume do fundo (a música e os efeitos) contra o da voz, com os 2 separados: nos quadros com a voz presente."""
    import librosa
    hop = 441  # 10 ms
    ev = librosa.feature.rms(y=voz44, frame_length=2048, hop_length=hop)[0]
    ef = librosa.feature.rms(y=fundo44, frame_length=2048, hop_length=hop)[0]
    t = np.arange(len(ev)) * hop / 44100
    m = np.zeros(len(ev), bool)
    for a, b in fala:
        m[(t >= a) & (t <= b)] = True
    r = dict(fundo_dbfs=round(float(np.median(20 * np.log10(ef + 1e-7))), 1))
    if m.sum() >= 50:
        vdb = 20 * np.log10(ev[m] + 1e-7)
        fdb = 20 * np.log10(ef[m] + 1e-7)
        presente = vdb > np.median(vdb) - 10
        r['voz_dbfs'] = round(float(np.median(vdb[presente])), 1)
        r['db_fundo_vs_voz'] = round(float(np.median(fdb[presente] - vdb[presente])), 1)
    return r, 20 * np.log10(ev + 1e-7)


def classificar(trechos48, trechos16, txt_ev, ev_nomes):
    """Para cada trecho: as famílias do CLAP e o AST."""
    if not trechos48:
        return [], np.zeros((0, 527)), np.zeros((0, 512))
    va = clap_audio(trechos48)
    return familias(va, txt_ev, ev_nomes), ast(trechos16), va


def analisar(path, saida):
    import warnings
    warnings.filterwarnings('ignore')
    from scipy.signal import resample_poly, find_peaks
    t0 = time.time()
    nome = re.sub(r'-leve$', '', os.path.splitext(os.path.basename(path))[0])  # o m19-leve.mp4 da mineração vira m19
    x2 = ler_estereo(path)
    voz2, fundo2 = separar(x2)
    xm, vm, fm = x2.mean(0), voz2.mean(0), fundo2.mean(0)
    f48 = resample_poly(fm, 160, 147).astype(np.float32)
    f16 = resample_poly(fm, 160, 441).astype(np.float32)
    v16 = resample_poly(vm, 160, 441).astype(np.float32)
    f22 = resample_poly(fm, 1, 2).astype(np.float32)
    dur = x2.shape[1] / 44100
    fala = fala_vad(v16)
    cortes = cortes_de_cena(path) if tem_video(path) else []
    M = medidas(f48)
    n = len(M['t'])
    fala_m = mascara_fala(fala, n)
    rot = rotulos_ast()

    # 1) os efeitos candidatos, pelo sinal do fundo (a voz já saiu)
    impactos = achar_impactos(M)
    pk, _ = find_peaks(suave(M['L'], 0.15), prominence=5)
    ancoras = [a for a, _ in fala] + [round(a - 0.1, 2) for a, _ in fala] + [c for c, _ in cortes]
    ancoras += [i['pico'] for i in impactos] + [float(M['t'][i]) for i in pk]
    risers = achar_risers(M, ancoras)
    whooshes = [w for w in achar_whooshes(M) if not any(r['ini'] - 0.05 <= w['pico'] <= r['fim'] + 0.05 for r in risers)]
    cand = risers + impactos + whooshes
    cand += ataques_fora_da_fala(f22, fala, cand, dur)

    # 2) a confirmação e o nome, pelos 2 modelos (o riser sem o fim, onde costuma cair um estalo)
    ev_nomes = [a for a, _ in EVENTOS]
    txt_ev = clap_textos([b for _, b in EVENTOS])
    janela = lambda c: (max(0.0, c['ini'] - 0.05), min(dur, c['fim'] - 0.08 if c['tipo'] == 'riser' else c['fim'] + 0.15))
    tr48 = [f48[int(a * SR):int(b * SR)] for a, b in map(janela, cand)]
    tr16 = [f16[int(a * 16000):int(b * 16000)] for a, b in map(janela, cand)]
    fams, pa, va = classificar(tr48, tr16, txt_ev, ev_nomes)
    ris = [c for c in cand if c['tipo'] == 'riser']
    fim_fams = familias(clap_audio([f48[int(max(0, c['fim'] - 0.1) * SR):int(min(dur, c['fim'] + 0.3) * SR)] for c in ris]),
                        txt_ev, ev_nomes) if ris else []
    fim_de = {id(c): f for c, f in zip(ris, fim_fams)}
    nomes_pack, vet_pack, fam_pack = pack_refs()
    efeitos = []
    for c, fmm, p, v in zip(cand, fams, pa, va):
        ast_top = [(rot[i], float(p[i])) for i in np.argsort(-p)[:6] if p[i] >= 0.05]
        nm = nomear(c, fmm, dict(ast_top))
        if nm is None:
            continue
        c['nome'] = nm
        c['clap'] = {k: round(vv, 2) for k, vv in list(fmm.items())[:4]}
        c['ast'] = [(k, round(vv, 2)) for k, vv in ast_top]
        c['vetor'] = [round(float(z), 4) for z in v]
        if id(c) in fim_de:
            tf, pf = next(iter(fim_de[id(c)].items()))
            if tf in ('clique', 'impacto', 'brilho', 'sino', 'whoosh') and pf >= 0.4:
                c['termina_com'] = NOME_FAM[tf].lower()
        fam = {'RISER': 'riser', 'SUBIDA DA MÚSICA': 'riser', 'SOM QUE SOBE': 'riser', 'IMPACTO': 'impacto',
               'WHOOSH': 'whoosh', 'DINHEIRO': 'dinheiro', 'BRILHO': 'brilho'}.get(nm)
        cand_pack = [k for k, f in enumerate(fam_pack) if f == fam] if fam else []
        if cand_pack:
            sims = vet_pack[cand_pack] @ v
            j = int(np.argmax(sims))
            c['pack'] = (nomes_pack[cand_pack[j]], round(float(sims[j]), 2))
        prox_fala = next((a for a, _ in fala if a >= c['fim'] - 0.25), None)
        c['fala_depois'] = None if prox_fala is None else round(prox_fala - c['fim'], 2)
        c['durante_fala'] = bool(fala_m[min(n - 1, int((c['ini'] + c['fim']) / 2 * FPS))])
        perto = [ct for ct, _ in cortes if abs(ct - c['fim']) <= 0.35 or c['ini'] - 0.1 <= ct <= c['fim'] + 0.1]
        c['corte'] = perto[0] if perto else None
        c['antes_da_fala'] = bool(fala and c['ini'] < fala[0][0])
        efeitos.append(c)
    efeitos.sort(key=lambda e: e['ini'])

    # 3) o que o AST ouve no fundo: o começo (segundo a segundo, 12 s) e o vídeo todo em janelas de 10 s (a música)
    jc = janelas(dur, 1.0, 1.0, 0, 12)
    jt = janelas(dur, 10.0, 10.0)
    pa_c = ast([f16[int(a * 16000):int(b * 16000)] for a, b in jc])
    pa_t = ast([f16[int(a * 16000):int(b * 16000)] for a, b in jt])
    i_mus = rot.index('Music')
    p_mus = pa_t[:, i_mus] if len(pa_t) else np.zeros(0)
    tem_mus_ast = float(np.mean(p_mus >= 0.3)) if len(p_mus) else 0.0
    trechos_mus = []
    for (a, b), p in zip(jt, p_mus):
        if p >= 0.3:
            if trechos_mus and a <= trechos_mus[-1][1] + 0.01:
                trechos_mus[-1][1] = b
            else:
                trechos_mus.append([a, b])
    mus_ast = []
    if len(pa_t):
        media = pa_t[p_mus >= 0.3].mean(0) if (p_mus >= 0.3).any() else pa_t.mean(0)
        mus_ast = [(rot[i], float(media[i])) for i in sorted(idx_musica(), key=lambda i: -media[i])[:6] if media[i] >= 0.03]

    # 4) a música: o fundo separado (o tipo, o tom, o andamento, a comparação) e o volume contra a voz
    nivel, Lvoz = nivel_musica(vm, fm, fala)
    musica = dict(fracao_ast=round(tem_mus_ast, 2), trechos=[[round(a, 1), round(b, 1)] for a, b in trechos_mus],
                  ast=[(k, round(v, 3)) for k, v in mus_ast], p_10s=[round(float(p), 2) for p in p_mus], **nivel)
    musica['tem'] = bool(tem_mus_ast >= 0.25 and nivel['fundo_dbfs'] > -60)
    if musica['tem']:
        vmus = clap_audio([f48[int(a * SR):int(b * SR)] for a, b in jt])
        txt_m = clap_textos([b for _, b in MUSICAS])
        s = vmus @ txt_m.T * ESCALA_CLAP
        p = np.exp(s - s.max(1, keepdims=True))
        p /= p.sum(1, keepdims=True)
        pm = p.mean(0)
        musica['clap'] = [(MUSICAS[i][0], round(float(pm[i]), 2)) for i in np.argsort(-pm)[:5]]
        for g, itens in MUSICA_GRUPOS.items():
            tg = clap_textos([b for _, b in itens])
            sg = vmus @ tg.T * ESCALA_CLAP
            pg = np.exp(sg - sg.max(1, keepdims=True))
            pg = (pg / pg.sum(1, keepdims=True)).mean(0)
            musica['g_' + g] = [(itens[i][0], round(float(pg[i]), 2)) for i in np.argsort(-pg)[:3]]
        musica.update(tom_e_andamento(f22))
        musica['croma'] = np.round(croma(f22), 3).tolist()
        mv = vmus.mean(0)
        musica['vetor'] = [round(float(z), 4) for z in mv / np.linalg.norm(mv)]

    # o sino, o gongo, o estalo que o AST ouve no começo (segundo a segundo) viram efeito, se nada foi marcado ali
    AST_EVENTO = {'Gong': 'SINO', 'Singing bowl': 'SINO', 'Bell': 'SINO', 'Chime': 'SINO', 'Wind chime': 'SINO',
                  'Tubular bells': 'SINO', 'Church bell': 'SINO', 'Jingle bell': 'SINO', 'Finger snapping': 'ESTALO',
                  'Clapping': 'ESTALO', 'Whoosh, swoosh, swish': 'WHOOSH', 'Boom': 'IMPACTO', 'Thump, thud': 'IMPACTO',
                  'Coin (dropping)': 'DINHEIRO', 'Cash register': 'DINHEIRO', 'Tick-tock': 'RELÓGIO', 'Clock': 'RELÓGIO',
                  'Heart sounds, heartbeat': 'CORAÇÃO', 'Glass': 'BRILHO', 'Fire': 'FOGO', 'Crackle': 'FOGO', 'Pour': 'ÁGUA'}
    for (a, b), p in zip(jc, pa_c):
        for i in np.argsort(-p)[:8]:
            nm = AST_EVENTO.get(rot[i])
            if nm and p[i] >= 0.15 and not any(e['ini'] - 0.2 <= a + 0.5 <= e['fim'] + 0.2 for e in efeitos):
                ult = efeitos[-1] if efeitos and efeitos[-1].get('tipo') == 'ast' and efeitos[-1]['nome'] == nm and efeitos[-1]['fim'] >= a - 0.01 else None
                if ult:
                    ult['fim'] = float(b)
                    ult['ast'] = sorted(set(map(tuple, ult['ast'])) | {(rot[i], round(float(p[i]), 2))}, key=lambda kv: -kv[1])[:4]
                else:
                    efeitos.append(dict(tipo='ast', nome=nm, ini=float(a), fim=float(b), pico=float(a), clap={},
                                        ast=[(rot[i], round(float(p[i]), 2))], fala_depois=None, corte=None,
                                        antes_da_fala=bool(fala and a < fala[0][0]),
                                        durante_fala=bool(fala_m[min(n - 1, int((a + b) / 2 * FPS))])))
                break
    efeitos.sort(key=lambda e: e['ini'])
    for e in efeitos:
        if e['tipo'] == 'ast':
            prox_fala = next((fa for fa, _ in fala if fa >= e['fim'] - 0.25), None)
            e['fala_depois'] = None if prox_fala is None else round(prox_fala - e['fim'], 2)
            perto = [ct for ct, _ in cortes if e['ini'] - 0.35 <= ct <= e['fim'] + 0.1]
            e['corte'] = perto[0] if perto else None

    comeco = []
    excl = ('Speech', 'Female speech, woman speaking', 'Male speech, man speaking', 'Narration, monologue', 'Music',
            'Conversation', 'Speech synthesizer', 'Child speech, kid speaking')
    for (a, b), p in zip(jc, pa_c):
        top = [(rot[i], float(p[i])) for i in np.argsort(-p)[:10] if p[i] >= 0.08 and rot[i] not in excl]
        meio = min(n - 1, int((a + b) / 2 * FPS))
        comeco.append(dict(ini=round(a, 2), fim=round(b, 2), fala=bool(fala_m[meio]),
                           musica=round(float(p[i_mus]), 2), outros=[(k, round(v, 2)) for k, v in top[:4]]))

    os.makedirs(os.path.join(saida, 'sons'), exist_ok=True)
    arq_fundo = os.path.join(saida, 'sons', f'{nome}-fundo-sem-voz.m4a')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', '44100', '-ac', '2', '-i', '-',
                    '-c:a', 'aac', '-b:a', '160k', arq_fundo], input=fundo2.T.astype(np.float32).tobytes())
    dados = dict(arquivo=os.path.basename(path), nome=nome, duracao=round(dur, 2),
                 fala=[[round(a, 2), round(b, 2)] for a, b in fala], cortes=cortes, efeitos=efeitos, musica=musica,
                 comeco=comeco, analisado=datetime.datetime.now(FUSO).strftime('%d/%m/%Y %H:%M'),
                 segundos=round(time.time() - t0, 1), fundo_sem_voz=os.path.relpath(arq_fundo, saida),
                 ast_musica_t=[[round(a, 1), round(b, 1), round(float(p), 2)] for (a, b), p in zip(jt, p_mus)])
    json.dump(dados, open(os.path.join(saida, f'{nome}-som.json'), 'w'), ensure_ascii=False)
    escrever_md(dados, os.path.join(saida, f'{nome}-som.md'))
    desenhar(f48, M, Lvoz, dados, os.path.join(saida, f'{nome}-som.jpg'))
    recortar(path, dados, os.path.join(saida, 'sons'))
    return dados


# ----------------------------------------------------------------------------- as saídas
def volume_musica(m):
    """O volume do fundo (a música e os efeitos) perto da voz, medido com os 2 separados."""
    if m.get('db_fundo_vs_voz') is not None:
        d = -m['db_fundo_vs_voz']
        return f'{num(d, 0)} dB abaixo da voz' if d >= 0 else f'{num(-d, 0)} dB acima da voz'
    return 'volume não medido (sem fala)'


def resumo_linha(d):
    """Uma linha para a tabela da mineração."""
    partes = []
    f0 = d['fala'][0][0] if d['fala'] else None
    baixo = sum(1 for e in d['efeitos'] if e.get('durante_fala'))
    for e in [e for e in d['efeitos'] if not e.get('durante_fala')]:
        if e['tipo'] == 'riser':
            fim = f' → fala em {fmt(e["fim"] + e["fala_depois"])}' if e.get('fala_depois') is not None and e['fala_depois'] <= 0.6 else ''
            partes.append(f'{e["nome"].lower()} {fmt(e["ini"])}–{fmt(e["fim"])}{fim}')
        else:
            partes.append(f'{e["nome"].lower()} {fmt(e.get("pico", e["ini"]))}')
    if baixo:
        partes.append(f'{baixo} som(ns) por baixo da fala')
    m = d['musica']
    if m.get('tem'):
        tipo = m['clap'][0][0] if m.get('clap') else '?'
        partes.append(f'música: {tipo}, {volume_musica(m)}')
    else:
        partes.append('sem música')
    return (f'fala em {fmt(f0)}' if f0 is not None else 'sem fala') + ('; ' + '; '.join(partes) if partes else '')


def escrever_md(d, arq):
    f0 = d['fala'][0][0] if d['fala'] else None
    L = [f'# O som do {d["nome"]} (analisar_audio.py, {d["analisado"]})', '',
         f'Arquivo `{d["arquivo"]}` · {fmt(d["duracao"])} · a fala começa em {fmt(f0) if f0 is not None else "— (sem fala)"} · '
         f'{len(d["fala"])} trecho(s) de fala · {len(d["cortes"])} corte(s) de cena'
         + (f' (o 1º em {fmt(d["cortes"][0][0])})' if d['cortes'] else '') + '.', '',
         f'**Resumo:** {resumo_linha(d)}.', '']
    antes = [e for e in d['efeitos'] if e.get('antes_da_fala')]
    if f0 is not None and f0 > 0.4:
        L.append(f'**Antes da fala (0 a {fmt(f0)}):** ' + (', '.join(f'{e["nome"].lower()} em {fmt(e["ini"])}' for e in antes) or 'nenhum efeito')
                 + '; ver a tabela do começo, abaixo, para o que mais toca.')
        L.append('')
    fora = [e for e in d['efeitos'] if not e.get('durante_fala')]
    baixo = [e for e in d['efeitos'] if e.get('durante_fala')]
    for titulo, lista in (('## Os efeitos fora da fala (o gancho, as pausas, os cortes)', fora),
                          ('## Por baixo da fala (confirmar ouvindo: podem ser da própria música)', baixo)):
        L.append(titulo)
        if not lista:
            L += ['Nenhum.', '']
            continue
        L += ['| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |',
              '|---|---|---|---|---|---|']
        for e in lista:
            if e['tipo'] == 'riser':
                quando = f'{fmt(e["ini"])} a {fmt(e["fim"])}'
                sinal = f'sobe {num(e["subida_db"], 0)} dB em {num(e["dur"], 2)} s; brilho {"+" if e["brilho_oit"] >= 0 else ""}{num(e["brilho_oit"], 1)} oitava'
                if e.get('termina_com'):
                    sinal += f'; termina com {e["termina_com"]}'
            elif e['tipo'] == 'impacto':
                quando = fmt(e['pico'])
                sinal = f'grave +{num(e["salto_db"], 0)} dB; {num(e["grave_pct"], 0)}% da energia abaixo de 120 Hz'
            elif e['tipo'] == 'whoosh':
                quando = f'{fmt(e["ini"])} a {fmt(e["fim"])}'
                sinal = f'agudo +{num(e["prom_db"], 0)} dB'
            elif e['tipo'] == 'ast':
                quando = f'{fmt(e["ini"])} a {fmt(e["fim"])}'
                sinal = 'ouvido pelo AST na janela de 1 s (sem marca no sinal)'
            else:
                quando = fmt(e['ini'])
                sinal = 'ataque forte fora da fala'
            mod = ('CLAP: ' + ', '.join(f'{k} {num(v)}' for k, v in e['clap'].items()) + ' · ' if e['clap'] else '') + 'AST: ' + (', '.join(f'{pt(k)} {num(v)}' for k, v in e['ast'][:4]) or '—')
            dep = []
            if e.get('fala_depois') is not None and e['fala_depois'] <= 1.5:
                dep.append('a fala junto' if abs(e['fala_depois']) < 0.03 else f'a fala {num(e["fala_depois"], 2)} s depois')
            if e.get('corte') is not None:
                dep.append(f'corte de cena em {fmt(e["corte"])}')
            pk = f'`{e["pack"][0]}` ({num(e["pack"][1])})' if e.get('pack') else '—'
            L.append(f'| {quando} | **{e["nome"]}** | {sinal} | {mod} | {"; ".join(dep) or "—"} | {pk} |')
        L.append('')
    m = d['musica']
    L += ['', '## A música']
    p10 = ' · '.join(num(p, 1) for p in m.get('p_10s', []))
    if m.get('tem'):
        onde = ', '.join(f'{fmt(a)} a {fmt(b)}' for a, b in m['trechos']) or 'baixa, sem trecho claro'
        L.append(f'- **Tem música:** sim; o AST ouve música em {num(m["fracao_ast"] * 100, 0)}% das janelas de 10 s (onde: {onde}; a chance a cada 10 s: {p10}).')
        L.append(f'- **O volume:** {volume_musica(m)}.')
    else:
        L.append(f'- **Tem música:** não; o AST ouve música em {num(m["fracao_ast"] * 100, 0)}% das janelas de 10 s (a chance a cada 10 s: {p10}).')
    if m.get('ast'):
        L.append('- **Tipo (AST):** ' + ', '.join(f'{pt(k)} {num(v)}' for k, v in m['ast']))
    if m.get('clap'):
        L.append('- **Tipo (CLAP, no fundo sem a voz):** ' + ', '.join(f'{k} {num(v)}' for k, v in m['clap']))
    partes_g = []
    for g, rot_g in (('instrumento', 'instrumentos'), ('humor', 'humor'), ('batida', 'batida'), ('canto', 'voz cantada')):
        if m.get('g_' + g):
            itens = m['g_' + g][:2] if g in ('instrumento', 'humor') else m['g_' + g][:1]
            partes_g.append(f'{rot_g}: ' + ', '.join(f'{k} {num(v)}' for k, v in itens))
    if partes_g:
        L.append('- **Por partes (CLAP):** ' + '; '.join(partes_g) + '.')
    if m.get('tom'):
        conf = 'boa' if m['tom_conf'] > 0.08 and m['tom_r'] > 0.6 else 'baixa'
        pulso = 'batida clara' if m['pulso'] > 0.3 else 'sem batida clara: o número pode estar errado'
        L.append(f'- **Andamento e tom (estimados):** ~{num(m["bpm"], 0)} BPM ({pulso}); {m["tom"]} (confiança {conf}).')
    L.append('- **O nome da música:** não sai daqui; está escrito no Reel, embaixo do perfil (o campo "Áudio do Reel" do site). '
             f'O fundo sem a voz está em `{d.get("fundo_sem_voz", "sons/")}`: tocando ele perto do celular, o Shazam costuma achar.')
    L += ['', '## O começo, segundo a segundo (o que o AST ouve no fundo, sem a voz)',
          '| Trecho | Fala? | Música (AST) | Outros sons |', '|---|---|---|---|']
    for c in d['comeco']:
        L.append(f'| {fmt(c["ini"])}–{fmt(c["fim"])} | {"sim" if c["fala"] else "não"} | {num(c["musica"])} | '
                 + (', '.join(f'{pt(k)} {num(v)}' for k, v in c['outros']) or '—') + ' |')
    L += ['', '**Como ler:** a voz e o fundo são separados antes (o Kim_Vocal_2, o modelo do UVR); os efeitos e a música são medidos no fundo, então valem também por baixo da fala. O riser é achado pelo sinal (o volume e o brilho subindo em linha reta até um ponto) e confirmado pelos 2 modelos; '
          '"SOM QUE SOBE" é quando o sinal sobe e os modelos não dizem que é riser; "SUBIDA DA MÚSICA", quando dizem que é a música crescendo. '
          'Os números dos modelos vão de 0 a 1. O AST e o CLAP foram treinados com milhões de sons rotulados e erram; '
          'por isso vão junto o sinal, a imagem (`.jpg`) e o trecho de cada efeito em `sons/`, para ouvir.']
    open(arq, 'w').write('\n'.join(L) + '\n')


def desenhar(x, M, Lvoz, d, arq):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import librosa
    mel = librosa.power_to_db(librosa.feature.melspectrogram(y=x, sr=SR, n_fft=2048, hop_length=HOP, n_mels=96, fmax=16000), ref=np.max)
    dur = d['duracao']
    cores = {'RISER': '#ff9f1c', 'SUBIDA DA MÚSICA': '#ffd166', 'SOM QUE SOBE': '#ffd166', 'IMPACTO': '#ef233c', 'WHOOSH': '#2ec4b6', 'SINO': '#fee440', 'ESTALO': '#f15bb5', 'BRILHO': '#9bf6ff', 'DINHEIRO': '#06d6a0'}
    fig, eixos = plt.subplots(2, 1, figsize=(16, 9), gridspec_kw={'height_ratios': [1.2, 1]})
    for ax, (a, b) in zip(eixos, [(0, min(15, dur)), (0, dur)]):
        i0, i1 = int(a * FPS), int(b * FPS)
        ax.imshow(mel[:, i0:i1], origin='lower', aspect='auto', extent=[a, b, 0, 96], cmap='magma', vmin=-80, vmax=0)
        for fa, fb in d['fala']:
            if fb >= a and fa <= b:
                ax.axvspan(max(fa, a), min(fb, b), ymin=0.95, ymax=1.0, color='#80ed99', alpha=0.9)
        for c, _ in d['cortes']:
            if a <= c <= b:
                ax.axvline(c, color='white', ls='--', lw=0.8, alpha=0.8)
        for e in d['efeitos']:
            cor = cores.get(e['nome'], '#c77dff')
            if e['tipo'] in ('impacto', 'som'):
                ax.axvline(e.get('pico', e['ini']), color=cor, lw=2.2)
                xe = e.get('pico', e['ini'])
            else:
                ax.axvspan(e['ini'], e['fim'], ymin=0, ymax=0.93, color=cor, alpha=0.28)
                xe = e['ini']
            if a <= xe <= b:
                ax.text(xe, 84, e['nome'], color=cor, fontsize=9, fontweight='bold', rotation=90, va='top')
        t = M['t'][i0:i1]
        ax2 = ax.twinx()
        ax2.plot(t, suave(M['L'], 0.05)[i0:i1], color='white', lw=0.7, alpha=0.8)
        lv = suave(Lvoz, 0.05)[i0:i1]
        ax2.plot(t[:len(lv)], lv[:len(t)], color='#80ed99', lw=0.6, alpha=0.7)
        ax2.set_ylim(-90, 5)
        ax2.set_ylabel('volume (dBFS)', color='white', fontsize=8)
        if b - a > 20 and d.get('ast_musica_t'):
            xs = [(p[0] + p[1]) / 2 for p in d['ast_musica_t']]
            ys = [-90 + 95 * p[2] for p in d['ast_musica_t']]
            ax2.plot(xs, ys, color='#4cc9f0', lw=1.6, label='música (AST, 0 a 1)')
            ax2.legend(loc='upper right', fontsize=8)
        ax.set_xlim(a, b)
        ax.set_yticks([0, 32, 64, 96])
        ax.set_ylabel('frequência (grave → agudo)', fontsize=8)
        ax.set_xlabel('segundos', fontsize=8)
    eixos[0].set_title(f'{d["nome"]}: o FUNDO sem a voz, 15 primeiros segundos (faixa verde = fala; tracejado = corte; branco = volume do fundo; verde = volume da voz)', fontsize=10)
    eixos[1].set_title('o vídeo todo (azul = a chance de ter música, pelo AST)', fontsize=10)
    fig.tight_layout()
    fig.savefig(arq, dpi=90, pil_kwargs={'quality': 82})
    plt.close(fig)


def recortar(path, d, pasta):
    os.makedirs(pasta, exist_ok=True)
    for e in d['efeitos']:
        a = max(0.0, e['ini'] - 0.4)
        b = min(d['duracao'], e['fim'] + 0.8)
        nome = f'{d["nome"]}-{e["nome"].split(" ")[0].lower()}-{num(e.get("pico", e["ini"]), 1)}s.m4a'
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{a:.2f}', '-to', f'{b:.2f}', '-i', path,
                        '-vn', '-c:a', 'aac', '-b:a', '160k', os.path.join(pasta, nome)])


# ----------------------------------------------------------------------------- a comparação entre vídeos
def mesma_musica(A, B, minimo=16):
    A = np.array(A)
    B = np.array(B)
    A = A / (np.linalg.norm(A, axis=0, keepdims=True) + 1e-9)
    B = B / (np.linalg.norm(B, axis=0, keepdims=True) + 1e-9)
    S = A.T @ B
    na, nb = S.shape
    vals = []
    for k in range(-(na - minimo), nb - minimo + 1):
        dg = np.diagonal(S, offset=k)
        if len(dg) >= minimo:
            vals.append((float(dg.mean()), k))
    if not vals:
        return 0.0, 0.0, 0
    v = np.array([a for a, _ in vals])
    best = max(vals)
    z = (best[0] - np.median(v)) / (v.std() + 1e-6)
    return best[0], float(z), best[1]


def comparar(saida):
    ds = [json.load(open(a)) for a in sorted(glob.glob(os.path.join(saida, '*-som.json')))]
    L = [f'# O som da mineração, comparado ({datetime.datetime.now(FUSO).strftime("%d/%m/%Y %H:%M")}; {len(ds)} vídeos)', '',
         '## Vídeo a vídeo', '| Vídeo | Duração | O som |', '|---|---|---|']
    for d in ds:
        L.append(f'| {d["nome"]} | {fmt(d["duracao"])} | {resumo_linha(d)} |')
    L += ['', '## A mesma música em mais de um vídeo (pela harmonia do fundo, sem a voz)']
    achou = False
    for i in range(len(ds)):
        for j in range(i + 1, len(ds)):
            a, b = ds[i]['musica'], ds[j]['musica']
            if not (a.get('croma') and b.get('croma')):
                continue
            s, z, lag = mesma_musica(a['croma'], b['croma'])
            if s >= 0.85 and z >= 4:
                achou = True
                L.append(f'- **{ds[i]["nome"]} e {ds[j]["nome"]}:** a mesma música, provável (semelhança {num(s)}, destaque {num(z, 1)}; '
                         f'deslocada {num(lag / 2, 1)} s).')
    if not achou:
        L.append('- Nenhum par com a mesma música.')
    L += ['', '## O mesmo efeito em mais de um vídeo (pelo vetor do CLAP)']
    achou = False
    evs = [(d['nome'], e) for d in ds for e in d['efeitos'] if e.get('vetor')]
    for i in range(len(evs)):
        for j in range(i + 1, len(evs)):
            (na, ea), (nb, eb) = evs[i], evs[j]
            if na == nb or ea['nome'] != eb['nome']:
                continue
            s = float(np.dot(ea['vetor'], eb['vetor']))
            if s >= 0.9:
                achou = True
                L.append(f'- **{ea["nome"].lower()}** do {na} ({fmt(ea["ini"])}) e do {nb} ({fmt(eb["ini"])}): muito parecidos ({num(s)}).')
    if not achou:
        L.append('- Nenhum efeito repetido entre os vídeos.')
    ris = sum(1 for d in ds if any(e['nome'] == 'RISER' for e in d['efeitos']))
    mus = sum(1 for d in ds if d['musica'].get('tem'))
    L += ['', '## As contas', f'- Com riser: {ris} de {len(ds)}.', f'- Com música: {mus} de {len(ds)}.']
    tipos = {}
    for d in ds:
        if d['musica'].get('clap'):
            k = d['musica']['clap'][0][0]
            tipos[k] = tipos.get(k, 0) + 1
    if tipos:
        L.append('- O tipo de música mais comum (CLAP): ' + ', '.join(f'{k} ({v})' for k, v in sorted(tipos.items(), key=lambda kv: -kv[1])) + '.')
    arq = os.path.join(saida, 'COMPARACAO-SOM.md')
    open(arq, 'w').write('\n'.join(L) + '\n')
    print(arq)


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    saida = sys.argv[1]
    if sys.argv[2] == '--comparar':
        comparar(saida)
        sys.exit(0)
    for p in sys.argv[2:]:
        try:
            d = analisar(p, saida)
            print(f'{d["nome"]} ({d["segundos"]} s): {resumo_linha(d)}', flush=True)
        except Exception as ex:
            import traceback
            traceback.print_exc()
            print(f'ERRO em {p}: {ex}', flush=True)
