#!/usr/bin/env python3
"""O que a edição precisa e o que falta neste container (documento do Jean Lucas, parte 2). Só confere, não instala nada:
o que falta vai para o aluno com nome, origem e tamanho, e só entra com o ok dele. Uso: python3 -I checar_edicao.py"""
import importlib.util as iu, os, shutil
A = os.path.dirname(os.path.abspath(__file__)); F = lambda n: os.path.exists(os.path.join(A, 'fontes', n)); M = os.path.join(A, 'musicas')
def _cv():
    try:
        import cv2; return hasattr(cv2, 'CascadeClassifier')
    except ImportError: return False


L = [('ffmpeg e ffprobe', shutil.which('ffmpeg') and shutil.which('ffprobe'), 'obrigatório'), ('numpy', iu.find_spec('numpy'), 'obrigatório'), ('Pillow', iu.find_spec('PIL'), 'obrigatório'),
     ('faster-whisper (transcrição grátis, aqui)', iu.find_spec('faster_whisper'), 'pip, PyPI, ~2 MB, e o modelo small, huggingface.co, ~480 MB'),
     ('os 2 modelos da transcrição grátis (o editor roda sem internet: têm de estar baixados)', all(os.path.isdir(os.path.expanduser('~/.cache/huggingface/hub/models--' + m)) for m in ('Systran--faster-whisper-small', 'mobiuslabsgmbh--faster-whisper-large-v3-turbo')), 'huggingface.co, 2 GB, ~10 s: python3 -c "from huggingface_hub import snapshot_download as d; d(\'Systran/faster-whisper-small\'); d(\'mobiuslabsgmbh/faster-whisper-large-v3-turbo\')"'),
     ('opencv-python-headless (achar o rosto, para a legenda não cobrir)', _cv(), 'APROVADO: pip install "opencv-python-headless==4.14.0.94" (PyPI, 62 MB; a versão 5 não traz o detector)'),
     ('assemblyai (a transcrição escolhida pelo aluno, 23/12/2026)', iu.find_spec('assemblyai'), 'APROVADO: pip install assemblyai (PyPI, 0,2 MB); a chave, só pelo formulário seguro'),
     ('Inter e Poppins (os números e a caixa)', F('Inter-SemiBold.otf') and F('Poppins-Bold.ttf'), 'no repositório'),
     ('Merriweather (a legenda B, a de hoje)', F('Merriweather.ttf'), 'no repositório'),
     ('Montserrat (só o exemplo do documento; não é usada)', F('Montserrat.ttf'), 'Google Fonts, licença livre (OFL), 0,7 MB'),
     ('música na pasta musicas/', os.path.isdir(M) and any(x.lower().endswith(('.mp3', '.wav', '.m4a')) for x in os.listdir(M)), 'o aluno manda o arquivo'),
     ('sons (a galeria)', os.path.isdir(os.path.join(A, 'sons', 'galeria-mineracao')), 'no repositório')]
for n, ok, o in L: print('tem  ' if ok else 'FALTA', n, '' if ok else f'| {o}')
