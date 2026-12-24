#!/usr/bin/env python3
"""A trava de assistir o viral inteiro (24/12/2026 ~19h55; o aluno: "pq so olhou 36 quadros e nao olhou tudo? se vamos copiar o video, vc tem que
assistir o video todo ne… cade a trava pra ter barrado isso?"). O erro: a Ideia visual das letras do nome saiu de 36 quadros, dizendo que ele
desviava o olho e mexia pouco a cabeça; no vídeo inteiro, o olho nunca sai da câmera, o rosto é bem expressivo e a mão levanta aos 128 s.
  1. python3 -I assistir_viral.py preparar <vídeo> --saida <pasta de rascunho>
       o vídeo todo em folhas, 1 quadro por segundo e 1 logo depois de cada corte, com o segundo escrito e um código em cada folha; e o movimento
       do vídeo inteiro medido a 5 quadros por segundo: cada hora em que algo se mexe fora do normal
  2. abrir TODAS as folhas com o Read
  3. python3 -I assistir_viral.py fechar <pasta da copy> --codigos <os das folhas, juntos, na ordem> --visual <a Ideia visual em .txt>
       --item "<nome>=<o que ele faz, com o segundo ou 'o vídeo todo'>" (os 10) --evento "<segundo>=<o que é>" (cada um medido)
       --frase "<n>=igual: <o item>" ou "<n>=de propósito: <por que fica diferente do viral>" (cada frase da Ideia visual)
     grava o ASSISTIDO.json na pasta da copy, com a Ideia visual conferida.
A trava_resposta.py não deixa sair uma Ideia visual que não esteja num ASSISTIDO.json, igual; a trava_copy_commit.py, nem salvar no git.
O que ela NÃO garante: que o meu olho acertou; o que muda entre um segundo e o outro sem se mexer muito (só a medida pega); e o tom da voz, que eu não ouço."""
import argparse, datetime, glob, hashlib, json, os, re, secrets, subprocess, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); FICHAS = os.path.join(RAIZ, 'ferramentas-painel', 'fichas'); REG = os.path.join(FICHAS, '.virais.json')
ITENS = {'maos': 'onde cada mão fica e cada gesto', 'olhar': 'para a câmera, para baixo ou para o lado, e quando', 'rosto': 'a expressão: a testa, a sobrancelha, a boca, sério ou sorrindo',
         'cabeca': 'parada, inclina, chega perto', 'corpo': 'a pose, sentado ou em pé, se muda', 'objetos': 'cada objeto, onde está e se mexe', 'camera': 'parada, na mão, zoom, cortes',
         'lugar': 'o cenário e a luz, se mudam', 'roupa': 'peça por peça, com brinco, colar e óculos', 'tela': 'cada texto, número, emoji e seta, com o segundo'}
W, H, FPS = 180, 320, 5
TEMPO = re.compile(r'\d+([.,]\d+)? ?s\b|v[ií]deo todo|nunca|sempre')
norma = lambda t: re.sub(r'\s+', ' ', t).strip()
marca = lambda t: hashlib.sha256(norma(t).encode()).hexdigest()


def le(): return json.load(open(REG, encoding='utf-8')) if os.path.exists(REG) else []


def frases(t): return [x.strip() for x in re.split(r'(?<=[.;])\s+', norma(t)) if x.strip()]


def medir(video):
    import numpy as np
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-vf', f'fps={FPS},scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE).stdout
    F = np.frombuffer(r, np.uint8).reshape(-1, H, W).astype('float32'); d = np.abs(np.diff(F, axis=0)).mean((1, 2)); cortes = [i + 1 for i in range(len(d)) if d[i] > 25]
    ev = []
    for a, b in zip([0] + cortes, cortes + [len(F)]):
        if b - a < 2 * FPS: continue
        G = F[a:b]; ref = np.median(G, axis=0); D = np.abs(G - ref); gh, gw = H // 8, W // 6; E = D.reshape(b - a, 8, gh, 6, gw).mean((2, 4)); lim = np.maximum(7, 3 * np.median(E, axis=0)); fora = E > lim
        i = 0
        while i < b - a:
            if fora[i].sum() >= 1:
                j = i
                while j < b - a and fora[j].sum() >= 1: j += 1
                if j - i >= 2:
                    s = (np.where(fora[i:j], E[i:j] / lim, 0)).max(0); y, x = np.unravel_index(s.argmax(), s.shape)
                    ev.append((float(s.max()), round((a + i) / FPS, 1), round((a + j) / FPS, 1), ('no alto', 'no meio', 'embaixo')[min(2, y * 3 // 8)] + (', à esquerda' if x < 2 else ', à direita' if x > 3 else ', no centro')))
                i = j
            i += 1
    return len(F) / FPS, [c / FPS for c in cortes], sorted(sorted(ev, reverse=True)[:12], key=lambda e: e[1])


def preparar(a):
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(a.saida, exist_ok=True); dur, cortes, ev = medir(a.video); ts = sorted({round(t, 1) for t in list(range(int(dur) + 1)) + [c + .1 for c in cortes] if t < dur - .05})
    ft = ImageFont.load_default(26); q = []
    for t in ts:
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', a.video, '-frames:v', '1', '-vf', 'scale=260:-2', '-f', 'image2pipe', '-c:v', 'png', '-'], stdout=subprocess.PIPE).stdout
        if r:
            import io
            q.append((t, Image.open(io.BytesIO(r)).convert('RGB')))
    n = 28; folhas = [q[i:i + n] for i in range(0, len(q), n)]; cods, arqs = [], []
    for k, fo in enumerate(folhas, 1):
        w, h = fo[0][1].size; S = Image.new('RGB', (7 * w, 4 * (h + 34) + 44), 'white'); d = ImageDraw.Draw(S); c = secrets.token_hex(1); cods.append(c); d.text((8, 6), f'folha {k} de {len(folhas)}   codigo {c}', fill='black', font=ft)
        for i, (t, im) in enumerate(fo): x, y = i % 7 * w, i // 7 * (h + 34) + 44; S.paste(im, (x, y + 34)); d.text((x + 6, y + 2), f'{t:g} s', fill='red', font=ft)
        p = os.path.join(a.saida, f'assistir-{k:02}.png'); S.save(p); arqs.append(p)
    r = le(); r.append({'video': os.path.basename(a.video), 'sha256': hashlib.sha256(open(a.video, 'rb').read()).hexdigest(), 'dur': dur, 'quadros': len(q), 'medidos': int(dur * FPS), 'cortes': cortes, 'codigos': ''.join(cods), 'eventos': [e[1] for e in ev]})
    os.makedirs(FICHAS, exist_ok=True); json.dump(r[-40:], open(REG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{dur:.0f} s, {len(q)} quadros em {len(folhas)} folhas, {len(cortes)} corte(s){": " + ", ".join(f"{c:g} s" for c in cortes) if cortes else ""}. Abrir TODAS com o Read:'); [print('  ' + p) for p in arqs]
    print('O que se mexe fora do normal (medido no vídeo inteiro); cada um pede um --evento:' if ev else 'Nada se mexe fora do normal.'); [print(f'  {i:g} a {f:g} s, {o} ({s:.1f}x)') for s, i, f, o in ev]
    print('Os 10 itens:'); [print(f'  {k}: {v}') for k, v in ITENS.items()]


def par(x, nome):
    k, i, v = x.partition('='); v = v.strip()
    if not i or len(v) < 12: sys.exit(f'TRAVA: --{nome} "{x}": falta dizer o que é (12 letras ou mais).')
    return k.strip().lower().rstrip('s ') if nome == 'evento' else k.strip().lower(), v


def fechar(a):
    e = next((x for x in reversed(le()) if x['codigos'] == a.codigos.strip().lower().replace(' ', '')), None)
    if not e: sys.exit('TRAVA: os códigos não batem. Abrir TODAS as folhas com o Read e juntar o código de cada uma, na ordem.')
    it = dict(par(x, 'item') for x in a.item); ev = dict(par(x, 'evento') for x in a.evento); fr = dict(par(x, 'frase') for x in a.frase); erros = []
    for k, v in ITENS.items():
        if k not in it: erros.append(f'falta o item "{k}": {v}')
        elif not TEMPO.search(it[k]): erros.append(f'o item "{k}" sem o segundo (nem "o vídeo todo")')
    for t in e['eventos']:
        if not any(abs(float(k.replace(',', '.')) - t) <= .3 for k in ev if re.fullmatch(r'[\d.,]+', k)): erros.append(f'falta dizer o que se mexe aos {t:g} s (--evento)')
    vis = norma(open(a.visual, encoding='utf-8').read()); F = frases(vis)
    for i, f in enumerate(F, 1):
        v = fr.get(str(i), ''); m = re.match(r'igual: ?(.*)', v)
        if not (m and any(k in m.group(1) for k in ITENS)) and not re.match(r'de prop[oó]sito: ?\S.{12,}', v): erros.append(f'a frase {i} da Ideia visual sem a conferência contra o viral: "{f}"')
    if erros: sys.exit('TRAVA:\n- ' + '\n- '.join(erros))
    json.dump({'video': e['video'], 'sha256': e['sha256'], 'duracao_s': e['dur'], 'quadros_olhados': e['quadros'], 'quadros_medidos': e['medidos'], 'itens': it, 'eventos': ev, 'visual': vis, 'visual_marca': marca(vis),
               'frases': {f: fr[str(i)] for i, f in enumerate(F, 1)}, 'quando': datetime.datetime.now().timestamp()}, open(os.path.join(a.pasta, 'ASSISTIDO.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'ASSISTIDO: {e["video"]} inteiro ({e["dur"]:.0f} s, {e["quadros"]} quadros olhados e {e["medidos"]} medidos), {len(F)} frases da Ideia visual conferidas.')
    dif = [f'{F[int(k) - 1]} → {v}' for k, v in fr.items() if v.startswith('de prop')]; print('Diferente do viral de propósito (dizer ao aluno): ' + ('; '.join(dif) if dif else 'nada'))


def visuais(texto):
    """Os blocos ``` que são uma Ideia visual: começam por "Every take" ou vêm até 3 linhas depois de "Ideia visual"."""
    out, L, i = [], texto.split('\n'), 0
    while i < len(L):
        if L[i].strip().startswith('```'):
            j = next((k for k in range(i + 1, len(L)) if L[k].strip().startswith('```')), len(L)); b = '\n'.join(L[i + 1:j]).strip()
            if re.match(r'every take\b', b, re.I) or re.search(r'ideia visual', '\n'.join(L[max(0, i - 3):i]), re.I) and len(b.split()) > 12: out.append(b)
            i = j
        i += 1
    return out


def sem_conferir(texto):
    """As Ideias visuais do texto que não estão em nenhum ASSISTIDO.json, iguais."""
    ok = set()
    for f in glob.glob(os.path.join(RAIZ, 'copy-ia', '*', 'ASSISTIDO.json')):
        try: ok.add(json.load(open(f, encoding='utf-8'))['visual_marca'])
        except (ValueError, KeyError): pass
    return [v for v in visuais(texto) if marca(v) not in ok]


if __name__ == '__main__':
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest='c', required=True); q = s.add_parser('preparar'); q.add_argument('video'); q.add_argument('--saida', required=True)
    q = s.add_parser('fechar'); q.add_argument('pasta'); q.add_argument('--codigos', required=True); q.add_argument('--visual', required=True); [q.add_argument('--' + n, action='append', default=[]) for n in ('item', 'evento', 'frase')]
    o = p.parse_args(); {'preparar': preparar, 'fechar': fechar}[o.c](o)
