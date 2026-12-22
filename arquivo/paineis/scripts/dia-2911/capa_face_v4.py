"""A capa nova da Página do Face (29/11/2026; a avatar nova). Corta a imagem gerada pelo aluno
(2000x1125) em 1640x624 e põe o texto da capa de 04/11 na parede vazia, em marrom-escuro.
Uso (raiz do repositório): python3 -I arquivo/paineis/scripts/dia-2911/capa_face_v4.py [saida.jpg]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[4]
ORIG = RAIZ / 'ferramentas-painel/imagens-fixas/nora-capa-face-v4-original.webp'
SAIDA = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / 'ferramentas-painel/imagens-fixas/nora-capa-face-v4-1640x624.jpg'
FONTES = RAIZ / 'ferramentas-painel/ferramentas/fontes'
W, H = 1640, 624
Y0 = 270  # topo do corte no original (2000 de largura): pega a vela, o diário, a xícara e o vaso; corta só a ponta do capim

im = Image.open(ORIG).convert('RGB')
alt = round(im.width * H / W)                     # 761 px do original
im = im.crop((0, Y0, im.width, Y0 + alt)).resize((W, H), Image.LANCZOS)
d = ImageDraw.Draw(im)

titulo = 'If this found you, it was meant to.'
f1 = ImageFont.truetype(str(FONTES / 'Cormorant-SemiBoldItalic.ttf'), 52)
f2 = ImageFont.truetype(str(FONTES / 'Poppins-Medium.ttf'), 18)
fe = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
COR1, COR2 = (74, 56, 40), (138, 104, 60)
CX = 625          # centro do texto: na parede vazia, entre a faixa que o celular mostra (~16% a 84%, x 262 a 1378) e o eucalipto (x ~950)
Y_T, Y_S = 128, 200

w1 = d.textlength(titulo, font=f1)
d.text((CX - w1 / 2, Y_T), titulo, font=f1, fill=COR1)

partes = [('MANIFESTATION', f2), ('  ✦  ', fe), ('LOVE, ABUNDANCE & NEW BEGINNINGS', f2)]
esp = 1.4  # espaço entre as letras
def larg(t, f): return sum(d.textlength(c, font=f) + esp for c in t) - esp
total = sum(larg(t, f) for t, f in partes)
x = CX - total / 2
for t, f in partes:
    for c in t:
        d.text((x, Y_S + (1 if f is fe else 0)), c, font=f, fill=COR2)
        x += d.textlength(c, font=f) + esp

im.save(SAIDA, quality=92)
print(SAIDA, im.size, 'texto de', round(CX - max(w1, total) / 2), 'a', round(CX + max(w1, total) / 2), 'px')
