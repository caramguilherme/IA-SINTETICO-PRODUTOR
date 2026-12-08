# Lê as transcrições das minerações de 16/11 a 05/12 e devolve (fonte, id, lingua, texto) de cada vídeo.
import re, json, pathlib, sys
import pathlib as _pl; AQUI = str(_pl.Path(__file__).resolve().parent) + '/'   # o min.json fica nesta pasta
R = _pl.Path(__file__).resolve().parents[3] / 'TRANSCRICOES'
ARQ = [('16/11-aluno', '2026-11-16-virais-aluno-selos-e-letras.md'),
       ('17/11-claire', '2026-11-17-claire-mayaus-6-videos.md'),
       ('20/11-aluno', '2026-11-20-virais-aluno-7-videos.md'),
       ('23/11', '2026-11-23-mineracao-58-videos.md'),
       ('26/11', '2026-11-26-mineracao-14-videos.md'),
       ('29/11', '2026-11-29-mineracao-19-videos.md'),
       ('03/12', '2026-12-03-mineracao-8-videos.md'),
       ('05/12', '2026-12-05-mineracao-hooks-26-videos.md')]
out = []
for fonte, nome in ARQ:
    t = (R / nome).read_text()
    partes = re.split(r'\n(?=## )', t)
    for p in partes:
        if not p.startswith('## '):
            continue
        cab, _, corpo = p.partition('\n')
        if 'Os textos que não são fala' in cab:
            continue
        vid = cab[3:].split(' ')[0].rstrip(':')
        lang = 'es' if re.search(r'\bes\b|espanhol', cab) else 'en'
        corpo = re.sub(r'\[[^\]]*\]', ' ', corpo)
        corpo = re.sub(r'^\s*[-*>].*?:\s', ' ', corpo, flags=re.M)
        out.append(dict(fonte=fonte, vid=vid, cab=cab[3:][:120], lang=lang, texto=corpo.strip()))
json.dump(out, open(AQUI + 'min.json', 'w'), ensure_ascii=False, indent=0)
for o in out:
    print(o['fonte'], o['vid'], o['lang'], len(o['texto'].split()), '|', o['cab'][:70])
print(len(out))
