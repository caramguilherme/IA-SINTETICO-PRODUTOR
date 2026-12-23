#!/usr/bin/env python3
"""O que a edição precisa e o que falta neste container (documento do Jean Lucas, parte 2). Só confere, não instala nada:
o que falta vai para o aluno com nome, origem e tamanho, e só entra com o ok dele. Uso: python3 -I checar_edicao.py"""
import importlib.util as iu, os, shutil
A = os.path.dirname(os.path.abspath(__file__)); F = lambda n: os.path.exists(os.path.join(A, 'fontes', n)); M = os.path.join(A, 'musicas')
L = [('ffmpeg e ffprobe', shutil.which('ffmpeg') and shutil.which('ffprobe'), 'obrigatório'), ('numpy', iu.find_spec('numpy'), 'obrigatório'), ('Pillow', iu.find_spec('PIL'), 'obrigatório'),
     ('faster-whisper (transcrição grátis, aqui)', iu.find_spec('faster_whisper'), 'pip, PyPI, ~2 MB, e o modelo small, huggingface.co, ~480 MB'),
     ('opencv-python-headless (achar o rosto, para a legenda não cobrir)', iu.find_spec('cv2'), 'pip, PyPI, ~64 MB'),
     ('assemblyai (transcrição na nuvem, só se o aluno escolher)', iu.find_spec('assemblyai'), 'pip, PyPI, ~0,2 MB, e a chave pelo formulário seguro'),
     ('Inter e Poppins (a legenda de hoje e a caixa)', F('Inter-SemiBold.otf') and F('Poppins-Bold.ttf'), 'no repositório'),
     ('Merriweather (a legenda do joao, o L1)', F('Merriweather.ttf'), 'Google Fonts, licença livre (OFL), 4,6 MB'),
     ('Montserrat (o exemplo do documento)', F('Montserrat.ttf'), 'Google Fonts, licença livre (OFL), 0,7 MB'),
     ('música na pasta musicas/', os.path.isdir(M) and any(x.lower().endswith(('.mp3', '.wav', '.m4a')) for x in os.listdir(M)), 'o aluno manda o arquivo'),
     ('sons (a galeria)', os.path.isdir(os.path.join(A, 'sons', 'galeria-mineracao')), 'no repositório')]
for n, ok, o in L: print('tem  ' if ok else 'FALTA', n, '' if ok else f'| {o}')
