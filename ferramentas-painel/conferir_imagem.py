#!/usr/bin/env python3
"""A trava da imagem da Nora (24/12/2026; o aluno: "isso ta salvo nas regras/travas? a questao da imagem base, videos, cenario e avatar realista,
iluminaçao natural, entre outros pontos"; a 9.8 do REGRAS-DA-NORA.md). Nenhuma imagem da Nora é aprovada sem os 10 pontos olhados e respondidos.
  1. python3 -I conferir_imagem.py preparar <imagem da Nora> [--viral <print do viral>]
       monta a folha: a imagem inteira, o rosto e as mãos de perto, os 4 cantos do fundo, a foto da Nora v5 e o print do viral, com um código escrito
  2. abrir a folha com o Read e olhar ponto por ponto
  3. python3 -I conferir_imagem.py fechar --codigo <o da folha> --item "1=ok" --item "2=ok" … --item "10=problema: <o quê e onde>"
       os 10, cada um "ok", "não tem" (com o motivo) ou "problema: <o quê>"; com problema, sai REPROVADA e o que pedir de novo
A trava_resposta.py não deixa sair "pode usar essa imagem" sem uma APROVADA dos últimos 30 minutos.
O que ela NÃO garante: que o meu olho acertou. As medidas (detalhe da pele, nitidez do fundo) só apontam onde olhar."""
import argparse, datetime, hashlib, json, os, secrets, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); FICHAS = os.environ.get('FICHAS_DIR') or os.path.join(RAIZ, 'ferramentas-painel', 'fichas')
REG = os.path.join(FICHAS, '.imagens.json'); NORA = os.path.join(RAIZ, 'MATERIAIS-NORA-V5', 'nora-v5b-foto.png')
PADRAO = os.path.join(RAIZ, 'copy-ia', '2026-12-25-chave-no-limao', 'imagem-nora.webp')  # a que o aluno aprovou como o alvo (a 9.9): "é isso que eu quero"
ITENS = ['a mesma Nora: rosto, olhos castanhos, sardas, loiro com a raiz escura, idade de ~40 (contra a foto v5b)',
         'as mãos: 5 dedos, unhas e articulações certas, o braço ligado ao corpo; as tatuagens no lugar, se o braço aparece',
         'a pele de verdade: poros finos e as sardas da folha, em pontinhos; sem pele lisa nem filtro, e sem casca, mancha, ruga ou vermelho a mais',
         'quase sem maquiagem, o cabelo menos arrumado, com fios soltos',
         'a luz natural, do próprio lugar (na cópia, a do viral); sem brilho de estúdio, sem halo',
         'o fundo nítido, sem desfoque de retrato, com cara de lugar usado',
         'o cenário igual ao do viral (na cópia): parede, móveis, objetos e onde cada um está',
         'a roupa igual à do viral (na cópia): peça, cor, gola e manga; o tecido amassa de verdade',
         'a pose, o enquadramento e o objeto iguais aos do viral, na mão certa e no tamanho certo',
         'sem texto da tela do viral, sem nada da outra pessoa, sem brilho ou estrela de IA, vertical 9:16']


def le(): return json.load(open(REG, encoding='utf-8')) if os.path.exists(REG) else []


def grava(x): os.makedirs(FICHAS, exist_ok=True); json.dump(x[-40:], open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def preparar(a):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(a.imagem).convert('RGB'); W, H = im.size; cod = secrets.token_hex(2); g = lambda x: np.asarray(x.convert('L'), float)
    rosto = None
    try:
        import cv2
        c = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades, 'haarcascade_frontalface_default.xml')); f = c.detectMultiScale(np.asarray(im.convert('L')), 1.1, 5, minSize=(W // 8, W // 8)); rosto = max(f, key=lambda r: r[2]) if len(f) else None
    except Exception: pass
    x, y, w = (int(rosto[0]), int(rosto[1]), int(rosto[2])) if rosto is not None else (W // 4, H // 6, W // 2)
    corta = lambda q, b: q.crop((max(0, b[0]), max(0, b[1]), min(q.width, b[2]), min(q.height, b[3]))); alt = 900
    T = [('a imagem', im), ('o rosto' + ('' if rosto is not None else ' (não achei; o meio)'), corta(im, (x - w // 6, y - w // 4, x + w + w // 6, y + w + w // 4))), ('metade de baixo (mãos)', im.crop((0, H // 2, W, H)))]
    k = W // 3; cantos = Image.new('RGB', (2 * k + 10, 2 * k + 10), 'white'); [cantos.paste(im.crop((p, q, p + k, q + k)), (i * (k + 10), j * (k + 10))) for i, p in enumerate((0, W - k)) for j, q in enumerate((0, H // 2 - k // 2))]; T += [('o fundo (4 pedaços)', cantos), ('a Nora v5b', Image.open(NORA).convert('RGB'))]
    if os.path.exists(PADRAO) and hashlib.sha256(open(PADRAO, 'rb').read()).digest() != hashlib.sha256(open(a.imagem, 'rb').read()).digest(): T.append(('o padrão (25/12)', Image.open(PADRAO).convert('RGB')))
    if a.viral: T.append(('o viral', Image.open(a.viral).convert('RGB')))
    T = [(n, t.resize((max(1, int(t.width * alt / t.height)), alt))) for n, t in T]; S = Image.new('RGB', (sum(t.width + 12 for _, t in T), alt + 60), 'white'); d = ImageDraw.Draw(S); ft = ImageFont.truetype(os.path.join(RAIZ, 'ferramentas-painel', 'ferramentas', 'fontes', 'InstrumentSans-SemiBold.ttf'), 24); px = 0
    for i, (n, t) in enumerate(T): S.paste(t, (px, 50)); d.text((px + 6, 10), n + (f'   codigo {cod}' if i == 0 else ''), fill='black', font=ft); px += t.width + 12
    out = os.path.join(a.saida or os.path.dirname(os.path.abspath(a.imagem)), f'conferir-{os.path.splitext(os.path.basename(a.imagem))[0]}.png'); S.save(out)
    lap = lambda q: float((np.abs(4 * q[1:-1, 1:-1] - q[:-2, 1:-1] - q[2:, 1:-1] - q[1:-1, :-2] - q[1:-1, 2:])).mean()); norma = lambda q: g(q.resize((400, 400)))
    N = Image.open(NORA).convert('RGB'); pele, base = lap(norma(corta(im, (x + w // 6, y + w // 2, x + w // 2, y + w * 5 // 6)))), lap(norma(N.crop((257, 480, 380, 603)))); fundo = max(lap(norma(im.crop((p, q, p + k, q + k)))) for p in (0, W - k) for q in (0, H // 2 - k // 2))
    r = le(); r.append({'imagem': os.path.basename(a.imagem), 'sha256': hashlib.sha256(open(a.imagem, 'rb').read()).hexdigest(), 'codigo': cod, 'viral': bool(a.viral), 'estado': 'por olhar', 'quando': datetime.datetime.now().timestamp()}); grava(r)
    print(f'folha: {out}\n{W}x{H} ({"9:16" if abs(W / H - 9 / 16) < .02 else "NÃO é 9:16"}); detalhe da pele {pele:.1f} (a foto v5b: {base:.1f}){" · LISA? olhar o 3" if pele < base * .5 else ""}; o ponto mais nítido do fundo {fundo:.1f}{" · DESFOCADO? olhar o 6" if fundo < 2 else ""}\nOs 10 pontos:')
    for i, t in enumerate(ITENS, 1): print(f'  {i}. {t}')


def fechar(a):
    r = le(); e = next((x for x in reversed(r) if x['codigo'] == a.codigo.strip().lower()), None)
    if not e: sys.exit('TRAVA: esse código não é de nenhuma folha. Abrir a folha com o Read e ler o código escrito nela.')
    d = {}
    for i in a.item:
        n, _, v = i.partition('='); v = v.strip()
        if not n.strip().isdigit() or not 1 <= int(n) <= 10 or not (v == 'ok' or v.startswith('problema:') and len(v) > 14 or v.startswith('não tem') and len(v) > 14): sys.exit(f'TRAVA: "{i}". O formato: "<1 a 10>=ok", "=não tem: <por que não se aplica>" ou "=problema: <o quê e onde>".')
        d[int(n)] = v
    if falta := [i for i in range(1, 11) if i not in d]: sys.exit('TRAVA: sem resposta para ' + '; '.join(f'{i}. {ITENS[i - 1]}' for i in falta))
    if e['viral'] and any(d[i].startswith('não tem') for i in (5, 7, 8, 9)): sys.exit('TRAVA: na cópia de um viral, a luz, o cenário, a roupa e a pose sempre se conferem.')
    ruins = [i for i in d if d[i].startswith('problema')]; e.update(estado='reprovada' if ruins else 'aprovada', itens={str(k): v for k, v in sorted(d.items())}, quando=datetime.datetime.now().timestamp()); grava(r)
    print(('REPROVADA: ' + '; '.join(f'{i}. {d[i][10:]}' for i in ruins) + '. Dizer ao aluno o que saiu errado e o que pedir de novo no Flow.') if ruins else f'APROVADA: {e["imagem"]}, os 10 pontos olhados.')


def recente(minutos=30):
    """A última conferência fechada nos últimos minutos ('aprovada', 'reprovada') ou None; para a trava_resposta.py."""
    t = datetime.datetime.now().timestamp() - minutos * 60; x = [e for e in le() if e['estado'] != 'por olhar' and e['quando'] >= t]; return x[-1]['estado'] if x else None


if __name__ == '__main__':
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest='c', required=True); q = s.add_parser('preparar'); q.add_argument('imagem'); q.add_argument('--viral'); q.add_argument('--saida'); q = s.add_parser('fechar'); q.add_argument('--codigo', required=True); q.add_argument('--item', action='append', default=[]); o = p.parse_args(); {'preparar': preparar, 'fechar': fechar}[o.c](o)
