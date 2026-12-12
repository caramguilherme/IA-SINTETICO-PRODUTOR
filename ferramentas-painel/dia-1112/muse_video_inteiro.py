#!/usr/bin/env python3
"""O vídeo inteiro numa mensagem só ao Muse (o modelo do Vinicius B, 11/12/2026, adaptado à Nora).

Uso: python3 -I muse_video_inteiro.py NORAAQ06 [NORA94 ...]
Lê o PACOTE do PAINEL-<NOME>.html (já conferido pelo conferir-painel.js) e grava, nesta pasta,
<nome>-video-inteiro.md (a mensagem) e <nome>-video-inteiro.html (a página com o botão de copiar).
Não inventa fala, cena, voz nem movimento: tudo sai do painel; o resto é o molde fixo abaixo.
O aluno gera a imagem antes (a seção da imagem do painel), anexa e cola a mensagem; o Muse gera os
takes, junta e devolve o <nome>-montado.mp4, que vem para a minha edição (o topo, os sons, a legenda
e as versões do Insta e do Face).
"""
import html, json, pathlib, re, sys

R = pathlib.Path(__file__).resolve().parents[2]
AQUI = pathlib.Path(__file__).resolve().parent
MAX_PALAVRAS = 22  # a 10.13 (o Vinicius usa 21)


def pacote(nome):
    t = (R / f'PAINEL-{nome}.html').read_text()
    return json.loads(re.search(r'const PACOTE = (\{.*?\});\n', t, re.S).group(1))


def copiar(p, campo):
    for s in p['central']['config']:
        for f in s['campos']:
            if f.get('campo') == campo and f.get('copiar'):
                return f['copiar'].strip()
    raise SystemExit(f'falta o campo "{campo}" no painel')


def palavras(s):
    return len(s.split())


def montar(nome):
    p = pacote(nome)
    nn = p['roteiro']['id'].split('-')[0]
    img = p['imagens'][0]['anexar'].replace('a ', '', 1).strip() if p['imagens'] else 'the attached image'
    cena = copiar(p, 'LIVRE — descreva como você quer o vídeo')
    voz = copiar(p, 'Perfil de voz do personagem')
    consist = copiar(p, 'Prompt de consistência de voz (opcional)').replace(' (clip {clip} of {total})', '')
    takes, vistos, iguais = [], {}, []
    for v in p['videos']:
        fala = v['fala'].strip()
        rot = v['rotulo'].split(' ')[0]
        if fala in vistos:  # a mesma fala (a versão do Face): não gera de novo
            iguais.append((rot, vistos[fala]))
            continue
        vistos[fala] = rot
        n = palavras(fala)
        assert n <= MAX_PALAVRAS, f'{nome} {rot}: {n} palavras (máximo {MAX_PALAVRAS})'
        takes.append((rot, v['rotulo'], fala, v['movimentacao'].strip(), n))
    total = sum(t[4] for t in takes)
    L = []
    L += [f'Character: Nora.',
          f'First Frame: the attached image ({img}), the first frame of EVERY take.',
          'Language: American English.',
          f'Output: one complete vertical 9:16 video with all {len(takes)} takes in order, assembled into one file.',
          '',
          '## LOCKS',
          '',
          'SCENE, CHARACTER, HAND & OBJECT LOCK',
          '',
          'Use the attached image as the first frame of every take, never a frame from another take. Keep the woman, the room, the objects, the light and the framing exactly as in the attached image. Her hands keep the objects exactly as the first frame shows them: nothing is picked up, put down, thrown, folded, flipped or passed to the other hand, and no object appears or disappears. When a direction says she points at something, she points without touching it. Each hand always has exactly five fingers.',
          '',
          cena,
          '',
          'EYE & GAZE LOCK',
          '',
          'Keep her warm hazel-brown eyes, the same in every take, never blue, gray or green, with coordinated pupils, natural blinking and eye contact with the lens.',
          '',
          'VOICE LOCK (the same in every take; include it verbatim in every take generation)',
          '',
          voz,
          '',
          consist,
          '',
          '## PERFORMANCE DIRECTION',
          '',
          'Start speaking on the first frame of every take. Expression comes from her face, eyebrows, eyes and small head movements; the hands follow only what each direction says. No prolonged breathing, no sighs, no silence before the first word, no padding. Viewer instructions (follow, comment) are spoken, never acted out. Numbers and dates are spoken as words exactly as written.',
          '',
          '## DIALOGUE & ACTING BLOCKS',
          '',
          f'Total spoken words: {total}. Blocks: {len(takes)}. Maximum block length: {MAX_PALAVRAS} spoken words. Never exceed ten seconds per take. Only the SPOKEN TEXT is spoken, word for word, each word once.',
          '']
    for i, (rot, rotulo, fala, mov, n) in enumerate(takes, 1):
        L += [f'{rot} | {n} words',
              'SPOKEN TEXT (verbatim, ONLY this is spoken, word for word):',
              f'"{fala}"',
              'DIRECTION (never spoken):',
              mov,
              '']
    L += ['## NEGATIVE CONSTRAINTS',
          '',
          'No change of face, hair, clothes, room or objects; no word changed, added, skipped or repeated; no sighs or audible breaths; no extra fingers; no object appearing, vanishing or changing hands; no zoom, cuts or reframing inside a take; no music, captions, subtitles or graphics.',
          '',
          '## EXECUTION & DELIVERY',
          '',
          'PROBE TAKE: generate T01 first. If it works, continue on your own through all takes, without asking for my approval between them. If a take is refused, do not rewrite it: tell me which one and wait. On 429 video_daily_budget_exhausted or another limit you cannot get past, stop and keep what is done.',
          '',
          'ASSEMBLY: trim only the head and the tail of each take, keeping every spoken word; no cuts inside a take. Join the takes in the order above into one file, with one loudness normalization on the final file only. Keep the native resolution.',
          '',
          f'CHECK: transcribe the assembled video and compare every spoken word with the {total} words of the blocks above. Regenerate only a block whose words came out wrong, or one with a gross visual break (a different face, a hand with the wrong number of fingers, an object appearing, vanishing or changing hands). Small drifts are fine: do not regenerate for them.',
          '',
          f'DELIVERY: one assembled MP4 named {nn}-montado.mp4. Tell me which blocks were regenerated and why.']
    msg = '\n'.join(L).rstrip() + '\n'
    md = [f'# {nn}: o vídeo inteiro numa mensagem ao Muse (o modelo do Vinicius B; gerado do PAINEL-{nome}.html)', '',
          f'**Antes:** gere a imagem pela seção da imagem do painel ({img}) e confira o rosto. **Depois:** na mesma conversa da Nora no Muse, anexe a imagem e cole a mensagem abaixo, inteira, de uma vez. O Muse devolve o `{nn}-montado.mp4` (sem a FusionZ e sem o CapCut); manda para mim e eu edito como sempre.', '']
    if iguais:
        md += ['**Takes que não vão na mensagem (a mesma fala de outro take; eu uso o outro na edição):** ' + ', '.join(f'{a} = {b}' for a, b in iguais), '']
    md += [f'**{len(takes)} takes, {total} palavras.**', '', '<!-- COLAR: início -->', msg.rstrip(), '<!-- COLAR: fim -->', '']
    (AQUI / f'{nn}-video-inteiro.md').write_text('\n'.join(md))
    pg = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{nn}: o vídeo inteiro no Muse</title><style>body{{font-family:system-ui,sans-serif;max-width:860px;margin:0 auto;padding:16px;background:#faf7f2;color:#222}}h1{{font-size:22px}}.tip{{background:#fff4d6;padding:10px;border-radius:8px;margin:10px 0}}button{{background:#7a3e9d;color:#fff;border:0;border-radius:8px;padding:12px 18px;font-size:16px;cursor:pointer}}pre{{white-space:pre-wrap;font-size:12.5px;background:#fff;border:1px solid #ddd;padding:12px;border-radius:8px;max-height:420px;overflow:auto}}</style></head><body>
<h1>{nn}: o vídeo inteiro numa mensagem ao Muse</h1>
<div class="tip"><b>1.</b> Gere a imagem pela seção da imagem do painel do {nn} ({html.escape(img)}) e confira o rosto.<br><b>2.</b> Na mesma conversa da Nora no Muse, anexe a imagem e cole a mensagem inteira, de uma vez.<br><b>3.</b> O Muse devolve o <b>{nn}-montado.mp4</b> (sem FusionZ e sem CapCut). Mande para mim, que eu edito.</div>
{('<div class="tip">Não vão na mensagem (a mesma fala de outro take; eu uso o outro na edição): ' + html.escape(', '.join(f'{a} = {b}' for a, b in iguais)) + '</div>') if iguais else ''}
<p><b>{len(takes)} takes, {total} palavras.</b></p>
<button onclick="navigator.clipboard.writeText(document.getElementById('m').textContent).then(()=>{{this.textContent='Copiado ✓'}})">Copiar a mensagem</button>
<pre id="m">{html.escape(msg)}</pre></body></html>'''
    (AQUI / f'{nn}-video-inteiro.html').write_text(pg)
    print(f'{nn}: {len(takes)} takes, {total} palavras; iguais: {iguais or "nenhum"}')


if __name__ == '__main__':
    for n in sys.argv[1:]:
        montar(n.upper())
