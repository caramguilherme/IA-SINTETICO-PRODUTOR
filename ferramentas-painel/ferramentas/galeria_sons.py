#!/usr/bin/env python3
"""A galeria dos sons da mineração e o mapa de onde eles entram (04/12/2026; regra 12.4b do REGRAS-DA-NORA.md).

O pedido do aluno (04/12): "criar os sons iguais ao que o pessoal já usa nos vídeos de mineração, pra gente usar igual
também, copiar eles… toda vez que eu te mandar esses vídeos de mineração, já… travar uma regra pra você sempre analisar…
em que momento que os sons entram, qual som é, pra gente poder ter ele na galeria… quando for fazer o vídeo, na hora da
edição, você já sabe certinho onde colocar."

Desde 15/12/2026 (o aluno: "tendo ou nao hook visual, quero que vc entenda onde ta esses sons, quais sons são esses, e salve
eles… (riser, e sons do mesmo grupo). musica nao"): entram também os efeitos POR BAIXO DA FALA, e o recorte sai da parte dos
EFEITOS (o `separar_efeitos.py`: o MRX separa a música dos efeitos no fundo sem a voz), sem a música dela; a "subida da música"
é a própria música e fica fora. Se o MRX levar o efeito para a música (12 dB ou mais abaixo do fundo), o recorte sai do fundo.

Roda depois do `analisar_audio.py` (o `minerar.py` chama os 2 sozinho). Para cada efeito de cada vídeo (fora e por baixo da fala):
  - recorta o som do FUNDO SEM A VOZ (o `sons/NOME-fundo-sem-voz.m4a` do analisar_audio), para a galeria
    `sons/galeria-mineracao/<DATA>/` (sem a voz da pessoa; a música dela, se tocar junto, vem junto: a coluna "Limpo?" diz);
  - mede o volume do efeito contra a voz do vídeo copiado (o "db" para a spec do `editar_video.py`, igual ao original);
  - acha a frase dita logo antes e logo depois (a transcrição do minerar.py), para saber onde ele entra na fala.
Saídas: o `ONDE-ENTRAM-OS-SONS.md` (na pasta da mineração do repositório, com --mineracao; senão em TRABALHO/som/), que
guarda a seção "## Na Nora" se ela já existir, e a seção da DATA no `sons/galeria-mineracao/GALERIA.md`.

Uso (python3 -I):
  python3 -I ferramentas-painel/ferramentas/galeria_sons.py TRABALHO DATA [--mineracao referencias-virais/<DATA>-mineracao]
          [--nomes "m01=nora92;m03=nora93 e nora97"] [--segs OUTRA_PASTA_DE_TRANSCRICOES]
  TRABALHO: a pasta do minerar.py (mNN.json, mNN-leve.mp4 e som/). DATA: 2026-12-03.
Na spec do editar_video.py: {"arquivo": "galeria-mineracao/<DATA>/<arquivo>", "pico_em": <segundo>, "db": <o db da galeria>}.
"""
import sys, os, re, json, glob, subprocess, unicodedata
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
GAL = os.path.join(AQUI, 'sons', 'galeria-mineracao')
SR = 22050
NA_NORA = ('---\n\n## Na Nora (preencher ao montar os painéis; regra 12.4b, com trava no conferir-painel.js)\n'
           'Uma linha por painel feito desta mineração, começando pelo nome dele em negrito (por exemplo **nora98:**), com cada som da galeria '
           'no take em que entra (o arquivo, entre qual frase e qual frase, e o db). Vídeo copiado sem som no meio: "nenhum som". '
           'Aquecimento que usa o cenário de um vídeo daqui: a linha dele também.\n')


def fmt(t):
    return (f'{t:.2f} s' if t < 60 else f'{int(t // 60)}:{t % 60:04.1f}').replace('.', ',')


def num(x, c=2):
    return f'{x:.{c}f}'.replace('.', ',')


def slug(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def ler(arq, ini=0.0, dur=None, hp=250):
    """O áudio em float mono 22 kHz (com passa-alta: o que o alto-falante do celular toca)."""
    d = ['-t', f'{dur:.3f}'] if dur else []
    af = ['-af', f'highpass=f={hp}'] if hp else []
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{max(ini, 0):.3f}'] + d + ['-i', arq, '-vn'] + af +
                         ['-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768


def db_janelas(a, w=0.05):
    n = int(SR * w)
    if len(a) < n:
        return np.array([-90.0])
    return np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + n] ** 2)) + 1e-9) for i in range(0, len(a) - n + 1, n)])


def janela(e, dur):
    """O trecho do efeito que vai para a galeria: o ataque inteiro e a cauda, sem pegar a fala vizinha."""
    nome = e['nome'].lower()
    if e['tipo'] == 'impacto' and 'fogo' not in nome:
        a, b = e.get('pico', e['ini']) - 0.15, e.get('pico', e['ini']) + 1.6
    elif e['tipo'] == 'riser':
        a, b = e['ini'] - 0.25, e['fim'] + 0.35
    else:
        a, b = e['ini'] - 0.12, max(e['fim'], e['ini'] + 0.5) + 0.5
    return max(0.0, a), min(dur, b)


def efeitos_de(fundo, trab, nome):
    """A parte dos efeitos (sem a voz e sem a música) do vídeo, feita uma vez e guardada no TRABALHO."""
    dest = os.path.join(trab, 'som', 'sons', f'{nome}-efeitos.wav')
    if not os.path.exists(dest) and os.path.exists(fundo):
        subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'separar_efeitos.py'), fundo, dest], capture_output=True)
    return dest if os.path.exists(dest) else None


def fim_do_riser(src, e, b, dur):
    """O riser pode seguir depois do fim que o detector marcou (o do m04 de 14/12 subia até 1,55 s, e o detector parou em 1,03 s):
    estende até o som cair 10 dB abaixo do pico, no máximo 1,2 s a mais."""
    ef = db_janelas(ler(src, e['ini'], min(dur, e['fim'] + 1.2) - e['ini'], hp=0))
    if len(ef) < 2:
        return b
    k = int(np.argmax(ef))
    cai = [i for i in range(k, len(ef)) if ef[i] < ef[k] - 10]
    return min(dur, max(b, e['ini'] + (cai[0] if cai else len(ef)) * 0.05 + 0.15))


def segs_da_fala(trab, nome, outra=None):
    f = os.path.join(outra or trab, f'{nome}.json')
    if not os.path.exists(f):
        return []
    j = json.load(open(f))
    segs = j['segs'] if isinstance(j, dict) else j
    return [dict(ini=s['ini'], fim=s['fim'], txt=(s.get('texto') or s.get('txt') or '').strip()) for s in segs]


CTA_STORY = re.compile(r"\b(stor(y|ies)|link|profile|bio|tap|click|follow)\b", re.I)
SELOS = re.compile(r"\b(like|save|share|comment|seal|seals|type|write)\b", re.I)


def momento(t, segs):
    """Em que parte da copy o som entra (15/12/2026; o aluno: "entenda os momentos que entra o som dentro da copy… antes de
    começar a falar, na hr do cta, no meio do boddy"): pela frase que está sendo dita (ou a última dita antes) no segundo t."""
    if not segs:
        return 'sem a fala transcrita'
    if t < segs[0]['ini'] - 0.05:
        return 'antes da 1ª palavra'
    if t > segs[-1]['fim'] + 0.3:
        return 'depois da última palavra'
    s = [x for x in segs if x['ini'] <= t + 0.3][-1]
    resto = ' '.join(x['txt'] for x in segs if x['ini'] >= s['ini'])
    if CTA_STORY.search(s['txt']) or (len(resto.split()) < 40 and CTA_STORY.search(resto)):
        return 'no CTA (story, link, perfil)'
    if SELOS.search(s['txt']):
        return 'nos selos / no pedido de comentário'
    if t - segs[0]['ini'] <= 10:
        return 'no gancho (os 10 s da fala)'
    return 'no corpo'


def frase_vizinha(segs, ini, fim):
    antes = [s for s in segs if s['fim'] <= ini + 0.3]
    depois = [s for s in segs if s['ini'] >= fim - 0.6]
    a = f'“{antes[-1]["txt"][-90:]}” ({fmt(antes[-1]["fim"])})' if antes else '— (o começo do vídeo)'
    d = f'“{depois[0]["txt"][:90]}” ({fmt(depois[0]["ini"])})' if depois else '— (o fim do vídeo)'
    return a, d


def ja_na_galeria(novo, feitos, data):
    """O mesmo som já guardado (de outra mineração, ou deste mesmo lote antes dele): o `som_igual.py`, pela onda. O aluno (15/12):
    "se ja nao sao usados em outros videos… vc nao precisa salvar todos pq ja temos o original na galeria"."""
    sys.path.insert(0, AQUI)
    import som_igual
    cands = [g for g in sorted(glob.glob(os.path.join(GAL, '*', '*.m4a'))) if os.path.basename(os.path.dirname(g)) != data] + feitos
    melhor, s_m = None, som_igual.IGUAL
    for g in cands:
        if os.path.abspath(g) == os.path.abspath(novo):
            continue
        s = som_igual.similaridade(novo, g)
        if s >= s_m:
            melhor, s_m = g, s
    return melhor, s_m


def processar(trab, data, nomes, segs_dir=None):
    pasta = os.path.join(GAL, data)
    os.makedirs(pasta, exist_ok=True)
    feitos = []  # os recortes novos guardados neste lote (o original de um som que se repete depois nele)
    videos = []
    for jf in sorted(glob.glob(os.path.join(trab, 'som', '*-som.json'))):
        d = json.load(open(jf))
        nome = d['nome']
        fundo = os.path.join(trab, 'som', d.get('fundo_sem_voz') or f'sons/{nome}-fundo-sem-voz.m4a')
        orig = d['arquivo'] if os.path.isabs(d['arquivo']) else os.path.join(trab, d['arquivo'])
        if not os.path.exists(orig):
            orig = os.path.join(trab, os.path.basename(d['arquivo']))
        com_voz = not os.path.exists(fundo)
        fonte = orig if com_voz else fundo
        # a voz do vídeo copiado: o percentil 90 das janelas de 50 ms dentro da fala (a referência do db, como no editar_video.py)
        ref = None
        if d['fala'] and os.path.exists(orig):
            a = ler(orig)
            e = db_janelas(a)
            m = np.zeros(len(e), bool)
            for i0, i1 in d['fala']:
                m[int(i0 / 0.05):int(i1 / 0.05)] = True
            e = e[m[:len(e)] & (e > -60)]
            ref = float(np.percentile(e, 90)) if len(e) else None
        segs = segs_da_fala(trab, nome, segs_dir)
        efs = None if com_voz else efeitos_de(fundo, trab, nome)
        linhas = []
        for e in [x for x in d['efeitos'] if slug(x.get('nome', '')) != 'subida-da-musica']:  # a música fica fora (o aluno, 15/12)
            a, b = janela(e, d['duracao'])
            src, de_orig = fonte, False
            baixo = bool(e.get('durante_fala'))
            if efs:  # o recorte sai da parte dos efeitos, sem a música; se o MRX levou o efeito para a música, do fundo
                w0, w1 = e['ini'], max(e['fim'], e['ini'] + 0.15)
                if float(db_janelas(ler(efs, w0, w1 - w0)).max()) > float(db_janelas(ler(fundo, w0, w1 - w0)).max()) - 12:
                    src = efs
            if e['tipo'] == 'riser':
                b = fim_do_riser(src, e, b, d['duracao'])
            # o separador de voz às vezes leva o efeito junto com a voz (o whoosh e a batida do m06: o fundo ficou 30 dB abaixo do original);
            # aí o som sai do vídeo original, só na pausa da fala (do fim da palavra de antes ao começo da de depois)
            if not com_voz and not baixo and os.path.exists(orig):
                w0, w1 = e['ini'], max(e['fim'], e['ini'] + 0.15)
                p_or = float(db_janelas(ler(orig, w0, w1 - w0)).max())
                p_fu = float(db_janelas(ler(fundo, w0, w1 - w0)).max())
                if p_or - p_fu > 12:
                    src, de_orig = orig, True
                    a = max([a] + [f1 + 0.03 for f0, f1 in d['fala'] if f1 <= w1])
                    b = min([b] + [f0 - 0.02 for f0, f1 in d['fala'] if f0 >= a])
            if b - a < 0.15:
                print(f'  {nome} {e["nome"]} {fmt(e["ini"])}: sem trecho sem a voz; fica fora da galeria')
                continue
            pico = e.get('pico', e['ini'])
            arq = f'{data}-{nome}-{slug(e["nome"])}-{str(round(pico, 1)).replace(".", ",")}s.m4a'
            # limpo? o pico do efeito contra o fundo de antes (ou de depois, no começo do vídeo), no mesmo fundo sem voz
            m0 = a if de_orig else e['ini']
            ef = db_janelas(ler(src, m0, max(0.1, (b if de_orig else min(e['fim'] + 0.3, b)) - m0)))
            pk = float(ef.max())
            base = src if src == efs else (fundo if not com_voz else src)
            viz = ler(base, a - 1.5, 1.4) if a >= 1.6 else ler(base, b + 0.1, 1.4)
            chao = float(np.median(db_janelas(viz)))
            delta = pk - chao
            limpo = 'limpo' if delta >= 10 else ('a música dela por baixo' if delta >= 4 else 'misturado na música dela')
            if src == efs:
                limpo += ', sem a música (MRX)'
            if baixo:
                limpo += '; por baixo da fala'
            if de_orig:
                limpo = f'do vídeo original, na pausa da fala (o separador levou o som com a voz; {b - a:.2f} s)'
            if com_voz:
                limpo += ' (com a voz: faltou o fundo sem voz)'
            dbref = None if ref is None else round(pk - ref)
            # a música não entra (o aluno, 15/12: "musica nao"): por baixo da fala, o detector também pega partes da música; só fica
            # o que o MRX separou como efeito e está 10 dB ou mais acima do resto; fora da fala, o "misturado na música dela" (< 4 dB) sai
            if (baixo and not (src == efs and delta >= 10)) or (not de_orig and delta < 4):
                print(f'  {nome} {e["nome"]} {fmt(e["ini"])}: fora (é a música ou não se separa dela: {delta:.0f} dB)')
                continue
            while arq in {os.path.basename(f) for f in feitos}:  # 2 efeitos no mesmo décimo de segundo: o 2º não apaga o 1º
                arq = arq.replace('.m4a', '-b.m4a')
            if dbref is not None and dbref < -25:
                limpo = f'quase inaudível no original ({dbref} dB da voz): não vale copiar'
                arq_ok = False
            else:
                arq_ok = True
                fo = max(0.08, min(0.25, (b - a) * 0.2))
                subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', src, '-vn',
                                '-af', f'afade=t=in:st=0:d=0.015,afade=t=out:st={b - a - fo:.3f}:d={fo:.3f}',
                                '-ac', '2', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', os.path.join(pasta, arq)], check=True)
                orig_igual, s_igual = ja_na_galeria(os.path.join(pasta, arq), feitos, data)
                if orig_igual:  # o mesmo som já está guardado: não guarda de novo; o mapa aponta para o original
                    os.remove(os.path.join(pasta, arq))
                    arq = os.path.relpath(orig_igual, GAL)
                    limpo += f'; o mesmo som de `{os.path.basename(orig_igual)}` ({s_igual:.2f}), já na galeria'
                else:
                    feitos.append(os.path.join(pasta, arq))
            antes, depois = frase_vizinha(segs, e['ini'], e['fim'])
            quando = ('(por baixo da fala) ' if baixo else '') + fmt(e['ini']) if e['fim'] - e['ini'] < 0.4 or e['tipo'] != 'riser' else f'{fmt(e["ini"])} a {fmt(e["fim"])}'
            pk_pack = f'`{e["pack"][0]}` (' + f'{e["pack"][1]:.2f}'.replace('.', ',') + ')' if e.get('pack') else '—'
            linhas.append(dict(momento=momento(e.get('pico', e['ini']), segs), quando=quando, nome=e['nome'], arq=arq if arq_ok else None, antes=antes, depois=depois, limpo=limpo, delta=delta,
                               db=dbref, pico=pico, pico_no_arq=round(max(0.0, pico - a), 2), pack=pk_pack, dur=round(b - a, 2)))
        videos.append(dict(nome=nome, dur=d['duracao'], linhas=linhas, para=nomes.get(nome, '')))
    return videos


def escrever_mapa(videos, data, destino):
    old = open(destino, encoding='utf-8').read() if os.path.exists(destino) else ''
    i = old.find('\n## Na Nora')
    if i >= 0:
        j = old.rfind('---', 0, i)
        cauda = old[j if j >= 0 and i - j < 10 else i + 1:]
    else:
        cauda = NA_NORA
    L = [f'# Onde entram os sons nos vídeos da mineração de {data} (o mapa para a edição)', '',
         'Feito pelo `ferramentas-painel/ferramentas/galeria_sons.py` (regra 12.4b). Cada efeito que o `analisar_audio.py` achou, **fora e por baixo da fala** '
         '(nas pausas, nos cortes e antes da 1ª palavra), com a frase dita logo antes e logo depois e o arquivo na galeria '
         f'(`ferramentas-painel/ferramentas/sons/galeria-mineracao/{data}/`, recortado do fundo sem a voz). O "db" é o pico do efeito contra a voz '
         'do vídeo copiado: na spec do `editar_video.py`, ele deixa o som no mesmo volume do original. Desde 15/12 entram também os '
         '"por baixo da fala", recortados da parte dos efeitos (o MRX tira a música); a "subida da música" é a própria música e fica fora.', '']
    for v in videos:
        L.append(f'## {v["nome"]}' + (f' → {v["para"]}' if v['para'] else '') + f' · {fmt(v["dur"])}')
        if not v['linhas']:
            L += ['Nenhum efeito (fora a música).', '']
            continue
        L += ['| Quando | Na copy | O quê | Depois de (a frase dita antes) | Antes de (a frase dita depois) | Na galeria (db; limpo?) | O mais parecido do nosso pack |',
              '|---|---|---|---|---|---|---|']
        for x in v['linhas']:
            db = '—' if x['db'] is None else f'{x["db"]:+d} dB'
            gal = f'`{x["arq"]}` ({db}; {x["limpo"]})' if x['arq'] else f'— ({x["limpo"]})'
            L.append(f'| {x["quando"]} | {x["momento"]} | **{x["nome"]}** | {x["antes"]} | {x["depois"]} | {gal} | {x["pack"]} |')
        L.append('')
    with open(destino, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n' + cauda.rstrip('\n') + '\n')


def escrever_galeria(videos, data, mineracao):
    idx = os.path.join(GAL, 'GALERIA.md')
    topo = ('# A galeria dos sons da mineração (regra 12.4b, desde 04/12/2026)\n\n'
            'Os efeitos que as contas que viralizam usam (o sino, o estalo de fogo, a batida de coração, o whoosh, o riser, a subida da música, '
            'o impacto), recortados do fundo sem a voz de cada vídeo minerado pelo `../../galeria_sons.py`, que o `minerar.py` roda sozinho. '
            'Um bloco por mineração, com o vídeo de onde veio, onde ele entra na fala e o volume dele contra a voz.\n\n'
            '- **Na edição:** `{"arquivo": "galeria-mineracao/<DATA>/<arquivo>", "pico_em": <o segundo no nosso vídeo>, "db": <o db da tabela>}` '
            'no "sons" da spec do `editar_video.py` (o editor acha o pico do arquivo sozinho). Onde cada som entra em cada painel: a seção "Na Nora" '
            'do `som/ONDE-ENTRAM-OS-SONS.md` da mineração.\n'
            '- **"Limpo?":** "limpo" = o efeito fica 10 dB ou mais acima do fundo; "a música dela por baixo" = 4 a 10 dB (um pedacinho da música '
            'dela vem junto); "misturado na música dela" = menos de 4 dB (é a própria música subindo: na edição, a nossa música subindo faz o mesmo papel, '
            'ou o parecido do pack).\n'
            '- **De onde vêm:** de vídeos de outras contas. São efeitos de biblioteca (os do CapCut e do Insta), de 0,5 a 2 s; a música delas, '
            'quando vem junto, é um pedaço curto.\n')
    old = open(idx, encoding='utf-8').read() if os.path.exists(idx) else topo
    secoes = re.split(r'(?m)^(?=## \d{4}-\d{2}-\d{2})', old)
    cab = topo if not old.startswith('# A galeria') else secoes[0]
    resto = {s.split('\n', 1)[0][3:13]: s for s in secoes[1:]}
    L = [f'## {data} (a mineração de {data}' + (f'; o mapa em `{mineracao}/som/ONDE-ENTRAM-OS-SONS.md`' if mineracao else '') + ')', '',
         '| Arquivo | O quê | De onde (o vídeo e o tempo) | Depois de · antes de | db contra a voz | Limpo? | Parecido no pack |',
         '|---|---|---|---|---|---|---|']
    n = 0
    fora = []
    for v in videos:
        for x in v['linhas']:
            if not x['arq']:
                fora.append(f'{v["nome"]} {x["nome"].lower()} {x["quando"]}')
                continue
            n += 1
            db = '—' if x['db'] is None else f'{x["db"]:+d}'
            L.append(f'| `{x["arq"]}` ({num(x["dur"], 1)} s; o pico aos {num(x["pico_no_arq"], 2)} s) | **{x["nome"]}** | {v["nome"]}'
                     f'{" (" + v["para"] + ")" if v["para"] else ""}, {x["quando"]} | {x["antes"]} · {x["depois"]} | {db} | {x["limpo"]} '
                     f'({x["delta"]:.0f} dB) | {x["pack"]} |')
    if not n:
        L.append('| — | nenhum efeito fora da fala nesta mineração | | | | | |')
    if fora:
        L += ['', f'Fora da galeria (quase inaudíveis no original, mais de 25 dB abaixo da voz: o detector achou, mas ninguém ouve): {"; ".join(fora)}.']
    resto[data] = '\n'.join(L) + '\n\n'
    with open(idx, 'w', encoding='utf-8') as f:
        f.write(cab.rstrip('\n') + '\n\n' + ''.join(resto[k] for k in sorted(resto, reverse=True)))
    return n


def escrever_padroes(videos, data):
    """O `sons/PADROES-DOS-SONS.md`: os momentos da copy em que cada tipo de som entra, somando todas as minerações (o
    `sons/padroes.json` guarda cada uma; esta reescreve só a sua)."""
    base = os.path.join(AQUI, 'sons')
    js = os.path.join(base, 'padroes.json')
    tudo = json.load(open(js, encoding='utf-8')) if os.path.exists(js) else {}
    tudo[data] = {v['nome']: [dict(tipo=x['nome'], momento=x['momento'], quando=x['quando'], arq=x['arq'], db=x['db'])
                              for x in v['linhas'] if x['arq']] for v in videos}
    json.dump(tudo, open(js, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cont, vids, exemplos = {}, {}, {}
    nvid = sum(len(m) for m in tudo.values())
    for d, ms in sorted(tudo.items()):
        for nome, efs in ms.items():
            for x in efs:
                k = (x['tipo'], x['momento'])
                cont[k] = cont.get(k, 0) + 1
                vids.setdefault(k, set()).add(f'{d} {nome}')
                exemplos.setdefault(k, []).append(f'{d[5:]} {nome}, {x["quando"]}')
    L = ['# Os padrões dos sons das minerações (onde cada som entra na copy)', '',
         'Feito pelo `galeria_sons.py` a cada mineração (regra 12.4b; o aluno, 15/12/2026: "analise, entenda os momentos que entra o som '
         'dentro da copy, pra vc fazer iguals nos meus videos, usar os mesmos sons, nos mesmos momentos"). Conta os efeitos fora e por baixo '
         'da fala, sem a música, desde a mineração de 14/12 (as anteriores só tinham os de fora da fala e não entram aqui).', '',
         f'**{nvid} vídeos analisados** ({", ".join(sorted(tudo))}).', '',
         '| O som | Onde entra na copy | Em quantos vídeos | Onde (mineração, vídeo, segundo) |', '|---|---|---|---|']
    for (tp, mo), n in sorted(cont.items(), key=lambda kv: (-len(vids[kv[0]]), kv[0])):
        L.append(f'| **{tp}** | {mo} | {len(vids[(tp, mo)])} de {nvid} | {"; ".join(exemplos[(tp, mo)][:6])}{" …" if n > 6 else ""} |')
    L += ['', '**Como uso na edição:** na cópia 100%, os sons do vídeo copiado, nos mesmos segundos (o mapa da mineração). Fora dela, '
          'os momentos que mais se repetem aqui, com o arquivo da galeria do mesmo tipo (a 12.4a: os da galeria valem também fora das cópias).']
    open(os.path.join(base, 'PADROES-DOS-SONS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')


def main():
    args = [a for a in sys.argv[1:]]
    if len(args) < 2:
        sys.exit(__doc__)
    trab, data = args[0], args[1]
    mineracao = args[args.index('--mineracao') + 1] if '--mineracao' in args else None
    nomes = dict(x.split('=', 1) for x in args[args.index('--nomes') + 1].split(';')) if '--nomes' in args else {}
    segs_dir = args[args.index('--segs') + 1] if '--segs' in args else None
    videos = processar(trab, data, nomes, segs_dir)
    destino = os.path.join(RAIZ, mineracao, 'som', 'ONDE-ENTRAM-OS-SONS.md') if mineracao else os.path.join(trab, 'som', 'ONDE-ENTRAM-OS-SONS.md')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    escrever_mapa(videos, data, destino)
    n = escrever_galeria(videos, data, mineracao)
    escrever_padroes(videos, data)
    print(f'galeria: {n} sons em sons/galeria-mineracao/{data}/; mapa: {os.path.relpath(destino, RAIZ) if mineracao else destino}')
    for v in videos:
        for x in v['linhas']:
            print(f'  {x["arq"] or v["nome"] + " " + x["nome"] + " (fora)"}: {x["limpo"]} ({x["delta"]:.0f} dB), db {x["db"]}')


if __name__ == '__main__':
    main()
