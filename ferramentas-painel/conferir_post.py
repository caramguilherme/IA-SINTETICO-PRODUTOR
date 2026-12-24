#!/usr/bin/env python3
"""Os textos do post, antes de irem para o aluno (24/12/2026, a trava 2 das 6): a legenda, o comentário fixado e o story das 2 redes. A trava
do link (a 5.5 e a 6.2) morava no painel e parou de rodar em 15/12/2026, quando ele saiu de uso.

Uso: python3 -I ferramentas-painel/conferir_post.py copy-ia/<AAAA-MM-DD>-<base> --postagem AAAA-MM-DD
Lê o POSTAGEM-E-STORY.md da pasta, no formato do nora100: "## Insta", "## Face" e "## Story", com "**Legenda:**" e "**Comentário fixado…:**".
Barra: link que não é igual, letra por letra, ao do FATOS; link na legenda ou no comentário do Insta (5.4, 6.2) ou na legenda do Face; o
comentário do Face sem o link FACE, ou com um texto já usado nas últimas 2 semanas (5.5); pedido de palavra na legenda do Face (5.3);
legenda do Insta fora de 3 a 5 hashtags ou sem mandar para o story (5.2); data com dia nos textos (3.9); story sem o STORYIG, sem o FACE ou
sem o rótulo de IA (6.1, 7.0); story sem 2027 ou falando das cartas (6.1); "luck" na pergunta do Face (5.3). Só avisa: o mesmo pedido de comentário do post anterior (3.7), porque na cópia 100% ele segue o viral.
Passou: grava o POST-CONFERIDO.json; o commit barra o POSTAGEM-E-STORY.md sem ele (trava_envio.py).
"""
import argparse
import datetime
import difflib
import glob
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trava_resposta as T  # noqa: E402

RAIZ = T.RAIZ
MES = 'january|february|march|april|may|june|july|august|september|october|november|december'
DATA = re.compile(rf'(?i)\b(?:{MES})\s+(?:\d{{1,2}}|first|second|third|\w+(?:th|st|nd|rd))\b|\b(?:before|until|this|by)\s+(?:mon|tues|wednes|thurs|fri|satur|sun)day\b|\b\d{{1,2}}/\d{{1,2}}\b')
PALAVRA = re.compile(r'(?i)\b(?:comment|type|write|drop)\s+(?:the (?:word|number)\s+)?["“\']?(?:\d{2,}|amen|yes|claim\w*|i\b|heart)')


def partes(t):
    """{'insta': {'legenda': …, 'comentario': …}, 'face': {…}, 'story': '…'}"""
    S = {}
    for s in re.split(r'(?m)^## ', t)[1:]:
        k = T.norm(s.split('\n', 1)[0]).split()[0].strip('(:')
        S.setdefault(k, s.split('\n', 1)[1] if '\n' in s else '')

    def campo(sec, nome):
        m = re.search(rf'(?ms)^\*\*{nome}[^*]*\*\*[ \t]*(.*?)(?=^\*\*|\Z)', S.get(sec, ''))
        return m.group(1).strip() if m else ''
    return {'insta': {'legenda': campo('insta', 'Legenda'), 'comentario': campo('insta', 'Comentário fixado')},
            'face': {'legenda': campo('face', 'Legenda'), 'comentario': campo('face', 'Comentário fixado')}, 'story': S.get('story', '')}


def sem_link(t):
    return re.sub(r'[^a-z0-9 ]', '', T.norm(T.LINK.sub('', t))).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pasta')
    ap.add_argument('--postagem', required=True)
    a = ap.parse_args()
    arq = os.path.join(a.pasta, 'POSTAGEM-E-STORY.md')
    t = open(arq, encoding='utf-8').read()
    dia = datetime.date.fromisoformat(a.postagem)
    certos = T.links_certos()
    face = next(u for u in certos if 'utm_content=FACE' in u and u.endswith('&aff=dl7zx6ks'))
    p, e, avisos = partes(t), [], []
    ig, fb = p['insta'], p['face']
    for n, x in (('a legenda do Insta', ig['legenda']), ('o comentário do Insta', ig['comentario']), ('a legenda do Face', fb['legenda']), ('o comentário do Face', fb['comentario']), ('o story', p['story'])):
        if not x:
            e.append(f'falta {n}')
    for u in {x.rstrip('.,;:') for x in T.LINK.findall(t)}:
        if T.do_funil(u) and u not in certos:
            e.append(f'o link "{u}" não é igual ao do FATOS (5.5)')
    for n, x, r in (('a legenda do Insta', ig['legenda'], '6.2'), ('o comentário do Insta', ig['comentario'], '5.4'), ('a legenda do Face', fb['legenda'], '6.2')):
        if re.search(r'(?i)https?://|www\.|auraly|bit\.ly|linktr', x):
            e.append(f'{n} tem link ({r})')
    us = [x.rstrip('.,;:') for x in T.LINK.findall(fb['comentario'])]
    if fb['comentario'] and us != [face]:
        e.append('o comentário do Face tem de levar o link FACE inteiro, uma vez só (5.5)')
    if fb['comentario'] and not fb['comentario'].rstrip().endswith(face):
        e.append('o comentário do Face tem de terminar no link FACE (5.5)')
    if PALAVRA.search(fb['legenda']):
        e.append(f'a legenda do Face pede palavra: "{PALAVRA.search(fb["legenda"]).group(0)}" (5.3)')
    if fb['legenda'] and 'comment' not in fb['legenda'].lower():
        e.append('a legenda do Face não aponta para o 1º comentário (5.3)')
    if ig['legenda'] and 'story' not in ig['legenda'].lower() and 'stories' not in ig['legenda'].lower():
        e.append('a legenda do Insta não manda para o story (5.2)')
    nh = len(re.findall(r'#\w+', ig['legenda']))
    if ig['legenda'] and not 3 <= nh <= 5:
        e.append(f'a legenda do Insta tem {nh} hashtags (de 3 a 5, a 5.2)')
    for n, x in (('a legenda do Insta', ig['legenda']), ('o comentário do Insta', ig['comentario']), ('a legenda do Face', fb['legenda']), ('o comentário do Face', fb['comentario'])):
        m = DATA.search(T.LINK.sub('', x))
        if m:
            e.append(f'{n} tem data com prazo: "{m.group(0)}" (3.9)')
    if p['story']:
        for w, r in (('STORYIG', '6.2'), ('FACE', '6.2')):
            if w not in p['story']:
                e.append(f'o story não diz o link {w} ({r})')
        if not re.search(r'(?i)r[óo]tulo de IA', p['story']):
            e.append('o story não lembra do rótulo de IA (7.0)')
        m = re.search(r'(?ms)^\*\*O texto[^*]*\*\*(.*?)(?=\*\*O adesivo|^\*\*|\Z)', p['story'])
        tx = m.group(1) if m else ''
        if '2027' not in tx:
            e.append('o texto do story não fala de 2027, que é a promessa do quiz (6.1)')
        if re.search(r'(?i)\bcards?\b', tx):
            e.append('o texto do story fala das cartas: só 2027 (6.1)')
    if re.search(r'(?i)\bluck\b', fb['legenda']) and re.search(r'(?i)\b(?:money|love)\b', fb['legenda']):
        e.append('a pergunta da legenda do Face tem "luck", que o quiz não tem: money, love, peace or purpose (5.3)')
    ant = []
    for f in glob.glob(os.path.join(RAIZ, 'copy-ia', '*', 'POSTAGEM-E-STORY.md')):
        if os.path.realpath(f) == os.path.realpath(arq):
            continue
        d = datetime.date.fromisoformat(os.path.basename(os.path.dirname(f))[:10])
        o = partes(open(f, encoding='utf-8').read())
        ant.append((d, o, os.path.basename(os.path.dirname(f))))
        if abs((dia - d).days) <= 14 and sem_link(fb['comentario']) and difflib.SequenceMatcher(None, sem_link(fb['comentario']), sem_link(o['face']['comentario'])).ratio() >= .85:
            e.append(f'o texto do comentário do Face é o mesmo de {os.path.basename(os.path.dirname(f))}, a menos de 2 semanas (5.5)')
    if ant:
        d, o, n = max(ant, key=lambda x: x[0])
        x, y = PALAVRA.search(ig['legenda']), PALAVRA.search(o['insta']['legenda'])
        if x and y and x.group(0).lower() == y.group(0).lower():
            avisos.append(f'o pedido de comentário do Insta ("{x.group(0)}") é o mesmo do {n} (3.7); na cópia 100% ele segue o viral, então só confira')
    for x in avisos:
        print('AVISO: ' + x)
    if e:
        print('TRAVA DO POST: os textos não vão para o aluno assim.\n- ' + '\n- '.join(e))
        return 1
    json.dump({'sha1': hashlib.sha1(open(arq, 'rb').read()).hexdigest(), 'postagem': a.postagem}, open(os.path.join(a.pasta, 'POST-CONFERIDO.json'), 'w', encoding='utf-8'), indent=1)
    print('passou: os links letra por letra, as legendas, os comentários e o story. POST-CONFERIDO.json gravado.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
