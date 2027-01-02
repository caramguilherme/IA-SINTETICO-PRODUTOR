#!/usr/bin/env python3
"""A edição inteira por código, no jeito do documento do Jean Lucas (o aluno, 23/12/2026 ~19h30: "quero usar tudo que está no documento").
O passo a passo e o que é decisão do aluno: .claude/skills/editar-video-nora/SKILL.md. O documento original: a pasta referencias/ da skill.

Uso:  python3 -I editar_preset.py <pedido.json> [--amostra 0-10] [--fontes <pasta>]
pedido.json:
{
 "nome": "nora101",
 "entradas": ["…/V01-FINAL.mp4"],              os takes na ordem (número primeiro, depois a letra: 6, 6A, 6B) ou o vídeo do app
 "hook": "…/hook-visual.mp4",                   o hook mudo do Flow (H2, 23/12/2026): entra inteiro antes da fala, com o som dele (o ASMR), sem corte
                                               de silêncio e sem música por cima; "musica_no_hook": true se o viral tem música ali; "hook_db": -6 = o volume contra a voz
 "copy": "copy-ia/<data>-<base>/TAKES-….txt",  o texto exato, uma linha por take
 "preset": "nora",                             presets/<nome>.json
 "mudar": {"caixa": {"altura": 0.15}},         só o que este vídeo muda no preset (a tela do viral copiado)
 "caixa": ["SOMEONE IN [HEAVEN]", "IS BESIDE YOU"],   [ ] = a palavra em destaque; sem a chave, sem caixa
 "numeros": [{"t": "222", "x": 0.83, "y": 0.23, "ini": 0, "fim": 999}],
 "textos": [{"linhas": ["be careful", "this only works once..."], "y": 0.215, "ini": 0, "fim": "hook", "tamanho": 80}],   o texto fixo do viral, branco com
                                               contorno preto (25/12/2026, o limão); "ini"/"fim" em segundos, "hook" (o fim do hook) ou "cta"
 "clarao": true,                               o clarão branco na virada do hook para a fala (~0,2 s), se o viral tiver
 "mudar": {"seta": {"borda": "#FFFFFF", "pula": {"cada": 0.6, "altura": 0.029}}} = a seta de figurinha que pula, se o viral tiver
 "cta_frase": "so open my stories",            onde a seta entra; sem ela, o achar_cta.py; "seta": false para não ter
 "som_do_hook": true (ou "estalo" = só o estalo dele, quando as subidas vêm do viral; "estalo_mais": 5 = o estalo 5 dB acima do aprovado em 24/12),                              os 3 sons do aluno no hook (24/12/2026, a 12.4a): os 2 risers subindo o hook inteiro e o estalo no fim dele
 "sons": [...], "sons_de": "…",                iguais aos do editar_video.py (regra 12.4b), ou "sem_sons": "<motivo>"
    a voz: cada entrada precisa do <video>.voz.json do voz_unica.py (uma voz só em todas as cenas), ou "sem_voz_unica": "<motivo>"
 "musica": "…/musica.mp3",                     ou "sem_musica": "<motivo>"; "musica_ini": 18 = começar a música no segundo 18 dela (a que demora a entrar); "musica_db": -12 = o volume da música, no lugar dos -15 de sempre
 "cortar": true, "palavra_certa": [{"era": "2222", "fica": "222", "ini": 100.28}], a legenda da palavra que um "cortes_a_mao" mudou
 "saida": "<pasta>"
}
O que faz, na ordem do documento (parte 5): confere os takes contra a copy → transcreve por palavra → corta os silêncios e mede no
áudio (reprovou = não renderiza) → aplica o preset → mistura voz, sons e música sem passar de 0 dB → chama o qa_video.py no final
(reprovou = o vídeo não é entregue). Os originais nunca são alterados. Um vídeo por vez, em prioridade baixa.
"""
import argparse, difflib, importlib.util, json, os, re, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))


def _mod(nome):
    s = importlib.util.spec_from_file_location(nome, os.path.join(AQUI, nome + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m


CS, EV, AC, QA = _mod('cortar_sincronizado'), _mod('editar_video'), _mod('achar_cta'), _mod('qa_video')
SR = 16000


def som(arq):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', arq, '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768


def acertar_relogio(arq, pasta):
    """O som e a imagem no mesmo relógio (25/12/2026, o nora101). O vídeo do app é feito de clipes colados, e o som de cada um passa uns
    10 ms do fim da imagem: contando as amostras, o som do arquivo inteiro fica maior que o vídeo (0,23 s no fim, com 24 clipes). A
    transcrição e o silêncio eram medidos nessa conta e o corte era feito na hora marcada no arquivo: 3 palavras ("now", "that", "yet")
    foram cortadas, e o QA deixou passar como "pode ser o transcritor". Aqui o som sai com a hora marcada, amostra por amostra."""
    os.makedirs(pasta, exist_ok=True); sai = os.path.join(pasta, os.path.basename(arq))
    dur = lambda q: float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', q, '-show_entries', 'stream=duration', '-of', 'csv=p=0', arq]).decode().strip().split(',')[0])
    d, da = dur('v:0'), dur('a:0'); sobra = max(0.0, da - d)  # o som que continua depois da última imagem (29/12/2026, o nora104: 0,11 s no fim do último clipe): não é atraso, é rabo; sai
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', arq, '-map', '0:v:0', '-map', '0:a:0', '-c:v', 'copy', '-af', 'aresample=48000:async=1:min_hard_comp=0.004:first_pts=0' + (f',atrim=end={d:.4f}' if sobra > .02 else ''), '-c:a', 'pcm_s16le', '-f', 'mov', sai], check=True)
    antes, depois = len(som(arq)) / SR - da, len(som(sai)) / SR - min(d, da)
    if abs(antes) > .03: print(f'{os.path.basename(arq)}: o som passava {antes * 1000:+.0f} ms da hora marcada; acertado para {depois * 1000:+.0f} ms')
    if sobra > .02:
        r = som(arq)[-int(sobra * SR):]; nv = 20 * np.log10(np.sqrt((r ** 2).mean()) + 1e-9); print(f'{os.path.basename(arq)}: {sobra * 1000:.0f} ms de som depois da última imagem ({nv:.0f} dB), cortados')
        if sobra > .3 or nv > -36: sys.exit(f'{os.path.basename(arq)}: o som que sobra depois da última imagem é longo demais ou tem voz: ouvir antes de cortar')
    if abs(depois) > .06: sys.exit(f'{os.path.basename(arq)}: o som e a imagem não fecham ({depois * 1000:+.0f} ms) nem depois do acerto: não dá para cortar com segurança')
    return sai


def conferir_base(base, keep, durs):
    """a trava do corte (25/12/2026): o som de cada pedaço da base tem de ser o do original, no mesmo instante."""
    y, t, ruins, orig = som(base), 0.0, [], {}
    for (e, a, b), d in zip(keep, durs):
        if e not in orig: orig[e] = som(e)
        x = orig[e]
        n = int(min(b - a, d) * SR); u, w = x[int(a * SR):int(a * SR) + n], y[int(t * SR):int(t * SR) + n]; n = min(len(u), len(w)); u, w = u[:n], w[:n]
        if n > 1600 and np.sqrt((u ** 2).mean()) > .003:
            c = max(float(np.dot(u[80:-80], w[80 + k:len(w) - 80 + k])) / (float(np.linalg.norm(u[80:-80]) * np.linalg.norm(w[80 + k:len(w) - 80 + k])) + 1e-9) for k in range(-32, 33, 4))
            if c < .85: ruins.append(f'{t:.1f} s do vídeo: o som não é o do original aos {a:.2f} s (igual só {c:.0%})')
        t += d
    return ruins


def ordem(arq):
    """número primeiro, depois a letra: 6, 6A, 6B (documento, parte 4)."""
    m = re.search(r'(\d+)\s*([A-Za-z]?)(?=[^A-Za-z0-9]|$)', os.path.splitext(os.path.basename(arq))[0])
    return (int(m.group(1)), m.group(2).upper()) if m else (10 ** 6, os.path.basename(arq))


def silencios(v, c):
    """os trechos calados como a FusionZ corta: o som abaixo do limiar por N s ou mais; sobra a margem de cada lado."""
    alto = np.where(np.abs(v) >= 10 ** (c['limiar_db'] / 20))[0]
    if not len(alto): return []
    L, M, out = len(v) / SR, c['margem'], []
    lim = np.concatenate([[-1], alto, [len(v)]]); g = np.diff(lim)
    for i in np.where(g / SR >= c['so_a_partir_de'])[0]:
        a, b = (lim[i] + 1) / SR, lim[i + 1] / SR
        a2, b2 = a + (M if a > 0.001 else 0), b - (M if b < L - 0.001 else 0)
        if b2 - a2 > 0.05: out.append((a2, b2))
    return out


def medir_cortes(v, cortes, palavras):
    """'medir no áudio que nenhuma palavra ficou cortada' (documento, parte 5): em cada corte, a voz que ainda soa dentro do que sai,
    e a palavra transcrita que começa e termina dentro dele."""
    db = lambda a, b: 20 * np.log10(np.sqrt((v[int(a * SR):max(int(b * SR), int(a * SR) + 160)] ** 2).mean()) + 1e-9)
    ruins = []
    for a, b in cortes:
        for q, (x, y) in {'fim da palavra': (a, min(a + .08, b)), 'começo da palavra': (max(b - .08, a), b)}.items():
            if (x > 0.001 and q.startswith('fim') or y < len(v) / SR - .001 and q.startswith('com')) and db(x, y) > -36:
                ruins.append(f'{a:.2f}-{b:.2f} s: ainda há voz no {q} ({db(x, y):.0f} dB)')
        for w, i, f in palavras:
            if i >= a - .02 and f <= b + .02 and f - i > .12 and db(i, f) > -36: ruins.append(f'{a:.2f}-{b:.2f} s: a palavra "{w}" está dentro do corte')
    return ruins


def pela_copy(copy, ws):
    """a legenda com a grafia, a maiúscula e a pontuação da copy, onde a fala bate com ela (documento, parte 5: corrigir os erros
    da transcrição na legenda). Onde não bate, fica o que foi falado: datas e palavras ditas valem."""
    orig = [w for l in copy for w in l.split()]; A = [(x, i) for i, w in enumerate(orig) for x in QA.norm(w)]; B = [(x, i) for i, w in enumerate(ws) for x in QA.norm(w[0])]
    par = {}
    for a, b, n in difflib.SequenceMatcher(None, [x for x, _ in A], [x for x, _ in B], autojunk=False).get_matching_blocks():
        for k in range(n): par.setdefault(B[b + k][1], set()).add(A[a + k][1])
    usos = {}
    for i, s in par.items():
        for x in s: usos[x] = usos.get(x, 0) + 1
    for i, s in par.items():
        x = next(iter(s))
        if len(s) == 1 and usos[x] == 1 and QA.norm(orig[x]) == QA.norm(ws[i][0]): ws[i][0] = orig[x]


def fonte(c, extra):
    for p in [os.path.join(AQUI, 'fontes', c['fonte'])] + ([os.path.join(extra, c['fonte'])] if extra else []):
        if os.path.exists(p):
            f = ImageFont.truetype(p, c['tamanho'])
            if c.get('eixos'): f.set_variation_by_axes(c['eixos'])  # fonte variável: os eixos na ordem do get_variation_axes()
            return f
    sys.exit(f'a fonte {c["fonte"]} não está em ferramentas/fontes: pedir o ok do aluno (nome, origem, tamanho) antes de baixar')


def camada(W, H): return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def letra(W, H, linhas, f, c, y0, passo, falada=None, ate=None):
    """linhas: [[palavra, …], …]; o texto com contorno, sombra e, se tiver, o degradê (cor em cima, cor_embaixo embaixo)."""
    im = camada(W, H); d0 = ImageDraw.Draw(im); esp = d0.textlength(' ', font=f); n = 0; pos = []
    for k, ln in enumerate(linhas):
        x = W / 2 - (sum(d0.textlength(p, font=f) for p in ln) + esp * (len(ln) - 1)) / 2
        for p in ln: pos.append((x, y0 + k * passo, p, n)); x += d0.textlength(p, font=f) + esp; n += 1
    if ate is not None: pos = [q for q in pos if q[3] <= ate]  # as que ainda não foram ditas ficam de fora, com o lugar guardado
    s = int(c.get('sombra') or 0); cont = int(c.get('contorno') or 0)
    if s:
        sh = camada(W, H); ds = ImageDraw.Draw(sh)
        for x, y, p, _ in pos: ds.text((x + s * .8, y + s), p, font=f, fill=(0, 0, 0, 200), anchor='lm', stroke_width=max(0, cont - 2), stroke_fill=(0, 0, 0, 200))
        for _ in range(int(c.get('sombra_vezes', 1))): im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(s)))
    d = ImageDraw.Draw(im)
    if c.get('cor_embaixo'):
        m = Image.new('L', (W, H), 0); dm = ImageDraw.Draw(m); g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
        a, b = EV.EST.hexrgb(c['cor']), EV.EST.hexrgb(c['cor_embaixo']); h = f.size
        for k in range(len(linhas)):
            for t in range(-h, h):
                r = min(1, max(0, (t + h * .35) / (h * .75))); dg.line([(0, y0 + k * passo + t), (W, y0 + k * passo + t)], fill=tuple(int(a[i] + (b[i] - a[i]) * r) for i in range(3)) + (255,)) if abs(t) <= passo / 2 else None
        for x, y, p, _ in pos: dm.text((x, y), p, font=f, fill=255, anchor='lm')
        im.paste(g, (0, 0), m)
    else:
        for x, y, p, i in pos: d.text((x, y), p, font=f, fill=c['palavra_falada'] if falada == i and c.get('palavra_falada') else c['cor'], anchor='lm', stroke_width=cont, stroke_fill=c.get('cor_contorno', '#000000'))
    return im


def quebra(txt, f, larg):
    d = ImageDraw.Draw(Image.new('L', (1, 1))); p = txt.split(); m = lambda q: d.textlength(' '.join(q), font=f)
    if m(p) <= larg or len(p) < 2: return [p]
    ops = [(max(m(p[:k]), m(p[k:])), k) for k in range(1, len(p))]; k = min(ops)[1]
    return [p[:k], p[k:]]


def png_caixa(W, H, linhas, c, extra):
    f = fonte(c, extra); im = camada(W, H); d = ImageDraw.Draw(im); lh = int(c['tamanho'] * 1.42); px, py = 34, 24
    segs = [[(t, i % 2) for i, t in enumerate(re.split(r'\[|\]', l)) if t] for l in linhas]; larg = [sum(d.textlength(t, font=f) for t, _ in l) for l in segs]
    bw, bh = max(larg) + 2 * px, lh * len(segs) + 2 * py; x0, y0 = W / 2 - bw / 2, H * c['altura'] - bh / 2
    if bw > W * .88: print(f'AVISO: a caixa ocupa {bw / W:.0%} da largura; quebrar a linha ou diminuir a letra')
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=c['raio'], fill=c['fundo'])
    for k, l in enumerate(segs):
        x = W / 2 - larg[k] / 2
        for t, dest in l: d.text((x, y0 + py + lh * k + lh / 2), t, font=f, fill=c['destaque'] if dest else c['cor'], anchor='lm'); x += d.textlength(t, font=f)
    return im


EMOJI = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'


def png_numero(W, H, x, c, f):
    """o número fixo na tela, com o emoji colorido se o viral tiver ("11:11 ✨", 25/12/2026): a letra não tem emoji, e ele sairia como um quadrado."""
    m = re.match(r'(.*?)\s*([\u2600-\u27bf\U0001f300-\U0001faff]\ufe0f?)$', x['t']); im = camada(W, H)
    q = letra(W, H, [[m.group(1) if m else x['t']]], f, dict(c, sombra=3), H * x['y'], 60); dx = 0
    if m:
        if not os.path.exists(EMOJI): sys.exit('falta a fonte dos emojis (NotoColorEmoji): tirar o emoji do número ou pedir o ok do aluno para baixar')
        e = Image.new('RGBA', (136, 136), (0, 0, 0, 0)); ImageDraw.Draw(e).text((0, 0), m.group(2)[0], font=ImageFont.truetype(EMOJI, 109), embedded_color=True)
        h = int(f.size * 1.02); e = e.crop(e.getbbox()); e = e.resize((max(1, round(e.width * h / e.height)), h), Image.LANCZOS); lt = f.getlength(m.group(1)); vao = f.size * .26
        q.alpha_composite(e, (int(W / 2 + lt / 2 + vao), int(H * x['y'] - h / 2 - f.size * .02))); dx = -(vao + e.width) / 2  # o par inteiro centrado no "x"
    im.alpha_composite(q.transform(q.size, Image.AFFINE, (1, 0, W / 2 - W * x['x'] - dx, 0, 1, 0)))
    return im


def png_seta(W, H, c):
    im = camada(W, H); cx, y0, y1 = W * c['x'], H * c['de'], H * c['ate']
    if c.get('borda'):  # a seta de figurinha (a haste que alarga em cima, com a borda clara), como na mineração de 24/12/2026
        h = y1 - y0; l = h * .32; pts = [(cx - l * .42, y0), (cx + l * .42, y0), (cx + l * .27, y1 - h * .36), (cx + l, y1 - h * .36), (cx, y1), (cx - l, y1 - h * .36), (cx - l * .27, y1 - h * .36)]
        S = 3; g = Image.new('RGBA', (W, int(h * 1.3)), (0, 0, 0, 0)).resize((W * S, int(h * 1.3) * S)); d = ImageDraw.Draw(g); oy = y0 - h * .15; q = [(a * S, (b - oy) * S) for a, b in pts]
        for cor, b in ((EV.EST.hexrgb(c['borda']) + (255,), h * .10), (EV.EST.hexrgb(c['cor']) + (255,), h * .035)):
            d.polygon(q, fill=cor); d.line(q + [q[0], q[1]], fill=cor, width=int(b * S), joint='curve'); [d.ellipse((a - b * S / 2, e - b * S / 2, a + b * S / 2, e + b * S / 2), fill=cor) for a, e in q]
        im.alpha_composite(g.resize((W, int(h * 1.3)), Image.LANCZOS), (0, int(oy)))
        return im
    for o, cor in ((4, (0, 0, 0, 110)), (0, EV.EST.hexrgb(c['cor']) + (255,))):
        g = camada(W, H); d = ImageDraw.Draw(g); d.line([(cx + o, y0 + o), (cx + o, y1 - 40 + o)], fill=cor, width=22)
        d.polygon([(cx - 52 + o, y1 - 70 + o), (cx + 52 + o, y1 - 70 + o), (cx + o, y1 + o)], fill=cor)
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(3)) if o else g)
    return im


# palavra que não pode ficar no fim de um bloco (a frase quebra depois dela) e a que gosta de começar um
NAO_FIM = set("a an the my your his her our their this that these those to of in on at for from with by and or but if because so as into over before after when while who who's i you i'm you're it's he she we they is are was were be will i'll you'll don't doesn't not no every most very about going able didn't can't won't could would have there's that's it's".split())
NAO_COMECO = set("up me it one out away".split())
BOM_COMECO = set("and or but because before after when while who who's that to for from with in on at if so begging".split())


def juntar_numero(ws):
    """"two two two" (ou "2 2 2") é o 222 que ela pede no comentário: vira uma palavra só na legenda, igual ao que a pessoa tem de escrever."""
    D = {x: str(i) for i, x in enumerate('zero one two three four five six seven eight nine'.split())}; d = lambda w: (lambda x: D.get(x, x if x.isdigit() and len(x) == 1 else None))(w[0].strip('.,!?:;"').lower())
    out, i = [], 0
    while i < len(ws):
        j = i
        while j < len(ws) and d(ws[j]) is not None and d(ws[j]) == d(ws[i]): j += 1
        if j - i >= 3: out.append([d(ws[i]) * (j - i) + re.sub(r'^.*?([.,!?:;]*)$', r'\1', ws[j - 1][0]), ws[i][1], ws[j - 1][2]]); i = j
        else: out.append(ws[i]); i += 1
    return out


def blocos(ws, n):
    """até n palavras por bloco, quebrando onde a frase quebra: a pontuação e a pausa mandam; "the", "to", "your" não ficam soltas no fim."""
    ws = juntar_numero(ws); lw = lambda k: ws[k][0].strip('.,!?:;"').lower(); fr, cur = [], []
    for i, w in enumerate(ws):
        cur.append(i)
        if w[0].rstrip()[-1:] in '.!?' or (i + 1 < len(ws) and ws[i + 1][1] - w[2] > .45) or i == len(ws) - 1: fr.append(cur); cur = []
    out = []
    for f in fr:
        best = {0: (0.0, None)}
        for j in range(1, len(f) + 1):
            ops = []
            for k in range(max(0, j - n), j):
                m = j - k; c = best[k][0] + 1 + (n - m) ** 2 * .12 + (1.2 if m == 1 and len(f) > 1 else 0)
                if j < len(f):
                    p = ws[f[j - 1]][0].rstrip()[-1:] in ',:;'; pausa = ws[f[j]][1] - ws[f[j - 1]][2]
                    c += -1.5 if p else (2.0 if lw(f[j - 1]) in NAO_FIM else 0) - (.6 if lw(f[j]) in BOM_COMECO else 0) + (1.2 if lw(f[j]) in NAO_COMECO else 0) - min(1.5, max(0, pausa - .08) * 6)
                c += 1.5 * sum(ws[f[q]][0].rstrip()[-1:] in ',:;' for q in range(k, j - 1)); ops.append((c, k))
            best[j] = min(ops)
        j, cs = len(f), []
        while j: k = best[j][1]; cs.append([ws[x] for x in f[k:j]]); j = k
        out += cs[::-1]
    return out


def main():
    os.nice(10)
    ap = argparse.ArgumentParser(); ap.add_argument('pedido'); ap.add_argument('--amostra'); ap.add_argument('--fontes'); ap.add_argument('--modelo', default='assemblyai'); o = ap.parse_args()
    sys.path.insert(0, os.path.dirname(AQUI))  # 30/12/2026: o documento da edição lido inteiro antes, pela prova do registro da sessão
    import lido_inteiro
    if f := lido_inteiro.falta(lido_inteiro.EDICAO, horas=24):
        sys.exit('TRAVA DA LEITURA DA EDIÇÃO: leia inteiro com o Read e rode de novo. ' + '; '.join(f))
    P = json.load(open(o.pedido, encoding='utf-8')); C = json.load(open(os.path.join(AQUI, 'presets', P.get('preset', 'nora') + '.json'), encoding='utf-8'))
    for k, v in P.get('mudar', {}).items(): C[k].update(v)
    W, H = C['tela']['largura'], C['tela']['altura']; out = P['saida']; tmp = os.path.join(out, 'trabalho'); os.makedirs(tmp, exist_ok=True)
    sufixo = '-amostra' if o.amostra else '-final'; final = os.path.join(out, P['nome'] + sufixo + '.mp4')
    if not P.get('musica') and not P.get('sem_musica'): sys.exit('falta a música: "musica": "<arquivo>" ou "sem_musica": "<motivo>" (desde 23/12/2026 a música entra aqui, não no CapCut)')
    EV.checar_sons_sempre(dict(P, saida=final))
    ent = P['entradas'] if len(P['entradas']) == 1 else sorted(P['entradas'], key=ordem)
    if x := [e for e in ent if 'hook' in os.path.basename(e).lower()]: sys.exit(f'{os.path.basename(x[0])}: o hook mudo vai em "hook", não em "entradas" (ali ele perderia o som baixo e iria para o fim)')
    if not P.get('sem_voz_unica'):  # 02/01/2027: a voz mudando de cena para cena no perfume ("nao pode acontecer isso")
        import voz_unica
        if f := voz_unica.trava(ent): sys.exit('TRAVA DA VOZ: ' + '; '.join(f) + '. Ou "sem_voz_unica": "<motivo e quem aceitou>"')
    copy = [l.strip() for l in open(P['copy'], encoding='utf-8') if l.strip()]
    # 1 e 2: os takes, a transcrição por palavra e a comparação com a copy
    keep, ws, ruins, base_t = [], [], [], 0.0
    ent = [acertar_relogio(e, os.path.join(tmp, 'relogio')) for e in ent]
    if P.get('hook'):  # 24/12/2026: inteiro e no começo; o corte de silêncio comeria o ASMR, que é baixo
        hv = som(P['hook']); a, b = CS.alinhar(P['hook'], 0.0, len(hv) / SR); keep.append((P['hook'], a, b)); base_t = b - a
        if (x := np.abs(hv).max(initial=0)) < 10 ** (-45 / 20): ruins.append('o hook veio sem som: gerar de novo pedindo o som da ação (ASMR), ou "aceito"')
        if len(f := QA.transcrever(hv, o.modelo) if x >= 10 ** (-45 / 20) else []) >= 2: print(f'olhar: parece ter fala no hook ("{" ".join(w[0] for w in f)[:80]}"): ouvir, ele tem de ser mudo')
        print(f'hook: {base_t:.1f} s, inteiro, com o som dele' + ('' if base_t <= 5.05 else ' (passa dos ~5 s da H2: na cópia, só se o do viral for desse tamanho)'))
    hd = base_t
    for ne, e in enumerate(ent):
        v = som(e); cache = os.path.join(tmp, f'palavras-{os.path.basename(e)}-{len(v)}-{o.modelo.replace("/", "_")}.json')
        if not os.path.exists(cache): json.dump(QA.transcrever(v, o.modelo, copy[ne] if len(ent) == len(copy) else ' '.join(copy)), open(cache, 'w'))
        pal = json.load(open(cache))
        for x in P.get('palavra_certa', []):  # a palavra que o corte à mão mudou: a transcrição é de antes do corte
            i = [k for k, w in enumerate(pal) if w[0].strip('.,!?') == x['era'] and abs(w[1] - x['ini']) < 1]
            if len(i) != 1: sys.exit(f'"palavra_certa": achei {len(i)} "{x["era"]}" perto de {x["ini"]} s, e tem de ser 1')
            if x['fica']: pal[i[0]] = [x['fica'], x['ini'], pal[i[0]][2]]
            else: pal.pop(i[0])  # o transcritor ouviu uma palavra que não existe ("You You need"): sai da legenda
        cs = silencios(v, C['corte']) if P.get('cortar', True) else []
        cs += [tuple(c) for c in P.get('cortes_a_mao', {}).get(os.path.basename(e), [])]; cs.sort()
        ruins += [f'{os.path.basename(e)} {r}' for r in medir_cortes(v, [c for c in cs if list(c) not in P.get('cortes_a_mao', {}).get(os.path.basename(e), [])], pal)]
        t = 0.0; meus = []
        for a, b in cs + [(len(v) / SR, None)]:
            if a - t > 0.08: meus.append(CS.alinhar(e, t, a))
            t = max(t, b or 0)
        # cada palavra vai para o trecho em que ela mais aparece; a que o transcritor pôs dentro de uma pausa vai para o trecho mais perto
        # (até 23/12/2026 ela sumia da legenda: 9 palavras no 1º teste). Só some a que está num corte à mão.
        mao = P.get('cortes_a_mao', {}).get(os.path.basename(e), []); ini = []
        for a, b in meus: ini.append(base_t); keep.append((e, a, b)); base_t += b - a
        for w, i, f in pal:
            if any(x - .02 <= i and f <= y + .02 for x, y in mao): continue
            k = max(range(len(meus)), key=lambda q: (max(0, min(f, meus[q][1]) - max(i, meus[q][0])), -min(abs(i - meus[q][1]), abs(f - meus[q][0])))); a, b = meus[k]
            x, y = min(max(i, a), b), min(max(f, a), b); x, y = ini[k] + x - a, ini[k] + y - a
            if ws and x < ws[-1][1] + .05: x = ws[-1][1] + .05
            ws.append([w, x, max(y, x + .08)])
    for d in QA.falas(copy, ws)[0]: ruins.append('a fala contra a copy: ' + d)
    for d in QA.falas(copy, ws)[1]:  # a palavra a mais iria para a legenda ("2222", "You You need"): só passa depois de ouvida (25/12/2026)
        if 'na copy ""' in d: ruins.append('palavra a mais na fala: ' + d + '. Ouvir: se ela disse mesmo, "cortes_a_mao" (e "palavra_certa"); se foi o transcritor, "palavra_certa" com "fica": ""')
        else: print('olhar:', d)
    if ruins and not P.get('aceito'):
        print('REPROVOU antes de renderizar (documento, parte 5):'); [print(' -', r) for r in ruins]
        sys.exit('conserte (os números do corte, "cortes_a_mao" ou o take) ou ponha "aceito": "<motivo e quem aceitou>"')
    pela_copy(copy, ws)
    cta = None
    if P.get('seta', True):
        fr = [AC._limpa(x) for x in P.get('cta_frase', '').split()]; lw = [AC._limpa(w[0]) for w in ws]
        cta = next((ws[i][1] for i in range(len(lw)) if fr and lw[i:i + len(fr)] == fr), None) if fr else AC.achar_cta(ws)
        if cta is None:  # a 5.1: o vídeo de venda não sai sem o começo do CTA; na amostra, só avisa (30/12/2026: aqui só avisava)
            print(f'não achei o começo do CTA{" (a cta_frase não está na fala)" if fr else ""}: a seta ficaria fora; ponha a "cta_frase" como ela é dita, ou "seta": false se o vídeo não tem CTA')
            if not o.amostra: sys.exit(1)
    dur = base_t; A, B = (0.0, dur)
    if o.amostra:
        A, B = [float(x) for x in o.amostra.split('-')]; B = min(B, dur); t = 0; k2 = []
        for e, a, b in keep:
            i, f = max(A, t), min(B, t + b - a)
            if f - i > .04: k2.append((e, a + i - t, a + f - t))
            t += b - a
        keep = k2
    # 3: a base cortada em quadros inteiros, com o som junto (cortar_sincronizado.py)
    base = os.path.join(tmp, f'base{sufixo}.mp4'); durs = CS.montar_base([dict(src=e, a=a, b=b) for e, a, b in keep], base, W, H, os.path.join(tmp, 'partes' + sufixo)); dur = sum(durs)
    if x := conferir_base(base, keep, durs): print('REPROVOU o corte:'); [print(' -', r) for r in x]; sys.exit(1)
    rel = lambda x: x - A; hr = min(max(0.0, rel(hd)), dur); meio = lambda e, a, b, pc=90: (lambda q: float(np.percentile(q, pc)) if len(q) else -60.0)((lambda z: z[z > -60])(e[int(a / (dur or 1) * len(e)):int(b / (dur or 1) * len(e))]))
    e, _ = EV.janelas_db(base); ref = meio(e, hr, dur) if dur - hr > 1 else float(np.percentile(e[e > -60], 90))  # a voz, sem contar o hook
    gh = 0.0
    if hr > .2 and dur - hr > 1:
        dif = meio(e, 0, hr, 97) - ref; gh = P['hook_db'] - dif if 'hook_db' in P else 0.0
        print(f'o som do hook: {dif:+.0f} dB da voz' + (f', levado a {P["hook_db"]:+.0f}' if gh else ('' if -14 <= dif <= 3 else ': AVISO, longe da voz; ouvir e pôr "hook_db" (-6 é um começo)')))
        if gh:  # só o pedaço do hook muda de volume; a imagem é copiada
            bh = base[:-4] + '-hook.mp4'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-c:v', 'copy', '-af', f"volume={gh:.1f}dB:enable='lt(t,{hr:.3f})'", '-c:a', 'aac', '-b:a', '192k', bh], check=True); base = bh
    # 4: o preset; a legenda desce até sair de cima da boca (o rosto achado pelo opencv na base, sem texto), a mesma altura no vídeo todo
    L = C['legenda']; meia = L['tamanho'] * 1.24 / H; R = QA.rostos(base, ini=hr if dur - hr > 1 else 0.0)  # sem o hook, que não tem rosto
    if R is None: print('AVISO: sem o opencv 4: conferir com os olhos se a legenda não cobre o rosto')
    elif len(R[0]) < R[1] * .5: print(f'AVISO: achei o rosto em só {len(R[0])} de {R[1]} quadros: conferir com os olhos se a legenda não cobre o rosto')
    else:
        q = np.array(R[0]); boca, queixo = np.percentile(q[:, 1], 95), np.percentile(q[:, 2], 90); antes = L['altura']
        L['altura'] = round(float(min(max(antes, queixo + meia), max(antes, L.get('desce_ate', antes)))), 3); cobre = float((q[:, 1] > L['altura'] - meia).mean())
        print(f'legenda a {L["altura"]:.1%} da altura (o preset: {antes:.0%}); rosto achado em {len(q)} de {R[1]} quadros, queixo em {queixo:.0%}, boca coberta em {cobre:.0%} deles')
        if cobre > .05: print('REPROVOU: a legenda cobre a boca; mudar a "altura" ou o "desce_ate" no pedido'); sys.exit(1) if not P.get('aceito') else None
        if P.get('caixa') and (olhos := float(np.percentile(q[:max(1, int(C['caixa']['fim'])), 0] * .62 + q[:max(1, int(C['caixa']['fim'])), 2] * .38, 5))) < C['caixa']['altura'] + (len(P['caixa']) * C['caixa']['tamanho'] * .71 + 24) / H: print(f'AVISO: a caixa do topo chega nos olhos ({olhos:.0%} da altura): subir a "altura" da caixa')
        if cta is not None and np.percentile(q[:, 3], 5) < C['seta']['x'] + .05 and np.percentile(q[:, 2], 95) > C['seta']['de']: print('AVISO: a seta encosta no rosto')
    fl = fonte(L, o.fontes); seq, t0 = [], 0.0; vazio = os.path.join(tmp, 'vazio.png'); camada(W, H).save(vazio); bl = blocos(ws, L['palavras_por_vez']); n = 0
    lp = lambda p: p.strip('.,!?:;"').upper() if L.get('maiusculas') else p.strip('.,!?:;"')
    for i, b in enumerate(bl):
        fim = b[-1][2] + .35; fim = min(fim, bl[i + 1][0][1]) if i + 1 < len(bl) else fim
        linhas = quebra(' '.join(lp(x[0]) for x in b), fl, W * L['largura_max']); y = H * L['altura'] - (len(linhas) - 1) * L['tamanho'] * .62
        partes = [(b[0][1], fim, None)] if not (L.get('palavra_falada') or L.get('surge_com_a_voz')) else [(x[1], b[j + 1][1] if j + 1 < len(b) else fim, j) for j, x in enumerate(b)]
        for a, z, j in partes:
            a, z = max(rel(a), t0), min(rel(z), dur)
            if z - a < .02: continue
            if a > t0 + .001: seq.append((vazio, a - t0))
            p = os.path.join(tmp, f'l{sufixo}{n:04d}.png'); n += 1; letra(W, H, linhas, fl, L, y, L['tamanho'] * 1.24, j, j if L.get('surge_com_a_voz') else None).save(p); seq.append((p, z - a)); t0 = z
    if dur > t0: seq.append((vazio, dur - t0))
    lst = os.path.join(tmp, f'legenda{sufixo}.txt'); open(lst, 'w').write(''.join(f"file '{p}'\nduration {d:.4f}\n" for p, d in seq) + f"file '{seq[-1][0]}'\n")
    fix = []
    if P.get('caixa'): fix.append((png_caixa(W, H, P['caixa'], C['caixa'], o.fontes), C['caixa']['ini'], C['caixa']['fim']))
    for x in P.get('numeros', []):
        c = dict(C['numeros'], **{k: x[k] for k in ('cor', 'tamanho') if k in x}); fix.append((png_numero(W, H, x, c, fonte(c, o.fontes)), x.get('ini', 0), x.get('fim', 10 ** 6)))
    for x in P.get('textos', []):
        c = dict(C['numeros'], contorno=5, sombra=0); c.update({k: x[k] for k in ('cor', 'tamanho', 'contorno', 'sombra') if k in x}); f = fonte(c, o.fontes); q = lambda v: {'hook': hd - .03, 'cta': cta if cta is not None else 10 ** 6}.get(v, v)
        if (lt := max(f.getlength(l) for l in x['linhas']) / W) > .92: sys.exit(f'o texto "{x["linhas"]}" ocupa {lt:.0%} da largura: diminuir o "tamanho"')
        fix.append((letra(W, H, [[l] for l in x['linhas']], f, c, H * x['y'] - (len(x['linhas']) - 1) * c['tamanho'] * .6, c['tamanho'] * 1.2), q(x.get('ini', 0)), q(x.get('fim', 10 ** 6))))
    if cta is not None: fix.append((png_seta(W, H, C['seta']), cta, 10 ** 6, C['seta'].get('pula')))
    args = ['ffmpeg', '-v', 'error', '-y', '-i', base, '-f', 'concat', '-safe', '0', '-i', lst]; fil = [f'[1:v]fps={C["tela"]["fps"]},format=rgba,setpts=PTS-STARTPTS[lg]', '[0:v][lg]overlay=0:0:eof_action=pass[v]']; ult = 'v'; k = 2
    if P.get('clarao') and hr > .2 and dur - hr > .3:  # branco cheio no 1º quadro da fala, sumindo em ~0,2 s, por baixo da legenda
        fil[1:] = [f"color=c=white:s={W}x{H}:r={C['tela']['fps']}:d=0.25,format=rgba,fade=t=out:st=0.03:d=0.18:alpha=1,setpts=PTS+{hr:.4f}/TB[cl]", f"[0:v][cl]overlay=0:0:eof_action=pass:enable='between(t,{hr - .001:.4f},{hr + .25:.4f})'[b0]", '[b0][lg]overlay=0:0:eof_action=pass[v]']
    for im, a, z, *pula in fix:
        a, z = max(0, rel(a)), min(dur, rel(z))
        if z - a < .04: continue
        p = os.path.join(tmp, f'f{sufixo}{k}.png'); im.save(p); args += ['-loop', '1', '-framerate', str(C['tela']['fps']), '-t', f'{z + .1:.3f}', '-i', p]
        yy = 0
        if pula and pula[0]:  # a seta que pula: parada embaixo metade do tempo, sobe em 3 degraus e volta de uma vez (medido no viral, 24 quadros por segundo)
            s, alt = pula[0]['cada'], pula[0]['altura'] * H; q = f'mod(t-{a:.3f},{s})/{s}'; yy = f"'if(lt({q},.52),0,if(lt({q},.68),{-alt * .36:.0f},if(lt({q},.83),{-alt * .65:.0f},{-alt:.0f})))'"
        fil.append(f"[{ult}][{k}:v]overlay=0:{yy}:enable='between(t,{a:.3f},{z:.3f})'[v{k}]"); ult = f'v{k}'; k += 1
    # 5: voz + sons + música, sem passar do pico
    sons = [dict(s, pico_em=rel(s['pico_em']) if not isinstance(s['pico_em'], str) else s['pico_em']) for s in P.get('sons', [])]
    sons = [s for s in sons if isinstance(s['pico_em'], str) or 0 <= s['pico_em'] <= dur]; am = '0:a'
    for s in sons:
        if s['pico_em'] == 'fim-do-hook':  # o som acaba no último instante do hook; a fala entra logo depois
            if hr <= .2: sys.exit('"fim-do-hook" sem hook no pedido: dizer o segundo')
            c = EV.cauda(s.get('som') or s['arquivo']); s['pico_em'] = hr - c; print(f"som: {s.get('som') or os.path.basename(s['arquivo'])} acaba aos {hr:.2f} s, no fim do hook (o golpe {c * 1000:.0f} ms antes)")
    if sons:
        ins, fs, r = EV.filtros_sons({'entrada': base, 'sons': sons, 'corte': P.get('corte')}, k); args += ins; fil += fs; k += len(sons); am = '[aout]'; [print('som:', x) for x in r]
    if P.get('som_do_hook'):
        if hr <= 2: sys.exit('"som_do_hook" sem um hook de mais de 2 s')
        SH = _mod('som_do_hook')
        w = os.path.join(tmp, f'som-do-hook{sufixo}.wav'); so = P['som_do_hook'] == 'estalo'; gs = ref - SH.VOZ; golpe = SH.montar(hr, w, so, float(P.get('estalo_mais', 0)), 10 ** (C['saida']['pico_max_db'] / 20) * .92 / 10 ** (gs / 20) * .97); gs = ref - SH.VOZ; args += ['-i', w]
        fil.append(f"[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={gs:.1f}dB[sh]"); a0 = am if am.startswith('[') else f'[{am}]'
        fil.append(f'{a0}aformat=sample_rates=48000:channel_layouts=stereo[vh];[vh][sh]amix=inputs=2:normalize=0:duration=first[mh]'); am = '[mh]'; k += 1
        print(f'som do hook: só o estalo do aluno, aos {golpe:.2f} s, e o eco acaba aos {hr:.2f} s' if so else f'som do hook: os 2 risers sobem até {golpe:.2f} s, o estalo, e acaba aos {hr:.2f} s, no fim do hook (de {SH.COMECO:.0f} a {SH.FIM:.0f} dB da voz)')
    if P.get('musica'):
        M = C['musica']; mi = max(M.get('entra', 0), 0 if P.get('musica_no_hook') else hr); m0 = float(P.get('musica_ini', 0)); e2, _ = EV.janelas_db(P['musica'], ini=m0, fim=m0 + dur - mi, hp=0); g = float(P.get('musica_db', M['volume_db']))
        # o volume da música como no CapCut (o aluno, 24/12/2026: "-15db no volume da musica"); o ouvido dele é o alto-falante do celular, que não toca o grave: a conferência é acima de 250 Hz
        mc = float(np.percentile(EV.janelas_db(P['musica'], ini=m0, fim=m0 + dur - mi)[0], 90)); perto, longe = M['abaixo_da_voz_no_celular']
        dif = ref - (mc + g); g += 0 if 'musica_db' in P else (dif - perto if dif < perto else dif - longe if dif > longe else 0)
        bur = [m0 + i / 20 for i in range(0, len(e2) - 60, 100) if np.percentile(e2[i:i + 100], 80) < np.percentile(e2, 90) - 15]
        if bur: print(f"aviso: a música quase some em {len(bur)} trecho(s) de 5 s, a partir do segundo {bur[0]:.0f} dela: escolher outra ou mudar o \"musica_ini\"")
        if len(e2) / 20 < dur - mi - 1: print(f"aviso: a música tem só {len(e2) / 20:.0f} s a partir do segundo {m0:.0f}, e o vídeo pede {dur - mi:.0f} s: ela recomeça do ponto inicial")
        sobe = f",volume='if(between(t,{rel(cta) - 2:.2f},{rel(cta):.2f}),{10 ** (M['sobe_antes_do_cta_db'] / 20):.3f},1)':eval=frame" if cta is not None and M.get('sobe_antes_do_cta_db') else ''
        args += ['-stream_loop', '-1', '-ss', f'{m0:.2f}', '-i', P['musica']]; am2 = am if am.startswith('[') else f'[{am}]'
        fil.append(f"[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{dur - mi:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,adelay={int(mi * 1000)}:all=1,volume={g:.1f}dB{sobe},afade=t=out:st={max(0, dur - M['some_no_fim']):.3f}:d={M['some_no_fim']}[mu]")
        fil.append(f'{am2}aformat=sample_rates=48000:channel_layouts=stereo[vz];[vz][mu]amix=inputs=2:normalize=0:duration=first[mx]'); am = '[mx]'; print(f'música: volume {g:.1f} dB' + ('' if 'musica_db' in P or abs(g - M['volume_db']) < .05 else f' (o de sempre, {M["volume_db"]}, a deixaria {dif:.0f} dB abaixo da voz)') + f'; no celular, {ref - mc - g:.0f} dB abaixo da voz' + (f', entra aos {mi:.1f} s, depois do hook' if mi else ''))
    am2 = am if am.startswith('[') else f'[{am}]'; fil.append(f"{am2}alimiter=limit={10 ** (C['saida']['pico_max_db'] / 20) * .92:.3f}:level=false,apad,atrim=0:{dur:.3f}[af]")
    args += ['-filter_complex', ';'.join(fil), '-map', f'[{ult}]', '-map', '[af]', '-c:v', 'libx264', '-crf', str(C['saida']['crf']), '-preset', 'veryfast' if o.amostra else C['saida']['preset'], '-pix_fmt', 'yuv420p',
             '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{dur:.3f}', '-movflags', '+faststart', final]
    subprocess.run(args, check=True)
    emendas, t = [], 0.0
    for d in durs[:-1]: t += d; emendas.append(round(t, 3))
    json.dump({'nome': P['nome'], 'video': final, 'copy': P['copy'], 'emendas': emendas, 'cta': None if cta is None else rel(cta), 'dur': dur, 'preset': C, 'amostra': o.amostra}, open(os.path.join(out, P['nome'] + sufixo + '.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'ok {final} {dur:.1f} s, {len(keep)} trechos, {len(bl)} blocos de legenda, CTA em {cta and round(cta, 1)}')
    if o.amostra: return print('amostra pronta: ver e mandar ao aluno para aprovar (documento, parte 3)')
    sys.exit(QA.conferir(final, P['copy'], out, emendas, o.modelo))


if __name__ == '__main__':
    main()
