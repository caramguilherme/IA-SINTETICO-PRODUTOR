#!/usr/bin/env python3
"""(Desde 01/01/2027 a lista que vale é a do nota_geral.py; aqui, só para ver por que um vídeo não entrou.)
A régua v3 da mineração (11/12/2026): lê a tabela que a extensão do Claude no Chrome
junta (um Reel por linha) e devolve o que baixar, do mais forte para o mais fraco.

Uso: python3 -I regua_v3.py lote-01.md [lote-02.md ...] [--top 15]  (ou .csv)

A tabela (separada por ";", com o cabeçalho):
conta;seguidores;normal_12;link;idade;views;curtidas;comentarios;compartilhamentos;salvos;reposts;audio;legenda
- idade como o Insta mostra: "5 h", "1 d", "2 d" (ou "5 horas", "1 dia", "2 dias");
- os números como aparecem: "1,2 mi", "45,3 mil", "12.4K", "3M", "830"; vazio = o post não mostra;
- normal_12: a mediana das views dos 12 Reels mais recentes da conta, sem os fixados.
- a extensão abre só os destaques da grade: pelo menos 3x o normal_12 e pelo menos 15 mil views
  (11/12 ~22h, para gastar menos; o que esta régua pede para baixar, 5x e 30 mil × 0,5 a 1, fica sempre dentro).

O que mudou da v2 (o aluno, 11/12 ~17h55: "deixar ele um pouco mais difícil de passar";
"a conta do Felps… 2 milhões de seguidores. Não vai ter vídeo com 2 milhões de views"):
1. Fora da curva = 5x o normal da própria conta (a mediana dos 12 últimos), em toda conta;
   os seguidores só entram se faltar o normal (e acima de 500 mil, 0,5x, e não mais 1x).
2. Engajamento: 2 números ótimos entre compartilhamentos, comentários e salvos para baixar
   (na v2, 1 bastava); com 1 só visível, ele ótimo e 10x o normal.
3. No máximo 2 por conta e, no total, só os N mais fortes (15 por padrão; o aluno, 11/12 ~18h30: "pode deixar 15 vídeos no máximo"); o resto vira "talvez".
5. A idade (26/12/2026, o aluno: "Até 48 h exatas"): a hora exata do post sai do código do link; passou de 48 h, fica fora, mesmo
   que a tela diga "1 d" (o "1 d" vai de 24 a ~49 h). Os de até 24 h vêm primeiro na lista. A hora da leitura sai dos Reels que
   mostram "5 h" (a mediana de cada arquivo), ou do --lida "26/12/2026 14:30". Sem o código no link, vale a idade da tela.
4. A mesma legenda em outra conta soma 0,5 na força e só desempata (na web a legenda é quase sempre o CTA e as hashtags).
"""
import csv, datetime, re, sys, statistics

MET = [  # (campo, nome, ótimo %, médio %, peso)
    ('compartilhamentos', 'compart.', 2.0, 0.75, 1.5),
    ('comentarios', 'coment.', 1.0, 0.2, 1.25),
    ('salvos', 'salvos', 1.5, 0.5, 1.0),
    ('curtidas', 'curt.', 6.0, 3.0, 1.0),
    ('reposts', 'reposts', 0.3, 0.1, 1.0),
]
CHAVE = {'compartilhamentos', 'comentarios', 'salvos'}


def num(raw):
    s = str(raw or '').strip().lower().replace(' ', '')
    if not s or s in {'-', '–', 'n/a', 'na', 'nao', 'não'}:
        return None
    mult = 1
    m = re.search(r'(milhões|milhoes|milhão|milhao|mil|mi|mn|bi|k|m|b)$', s)
    if m:
        s = s[:-len(m.group(1))]
        u = m.group(1)
        mult = 1e3 if u in ('mil', 'k') else 1e9 if u in ('bi', 'b') else 1e6
    if not re.fullmatch(r'\d[\d.,]*', s):
        return None
    pd, pc = s.rfind('.'), s.rfind(',')
    if pd >= 0 and pc >= 0:
        dec = '.' if pd > pc else ','
        mil = ',' if dec == '.' else '.'
        n = float(s.replace(mil, '').replace(dec, '.'))
    elif pd >= 0 or pc >= 0:
        sep = '.' if pd >= 0 else ','
        partes = s.split(sep)
        if len(partes) > 2 or (len(partes[-1]) == 3 and mult == 1):
            n = float(''.join(partes))
        else:
            n = float(''.join(partes[:-1]) + '.' + partes[-1])
    else:
        n = float(s)
    return round(n * mult)


def idade(raw):
    """(fator, texto) ou None se passou de 2 dias."""
    s = re.sub(r'^(há|ha)\s+', '', str(raw or '').strip().lower())  # o Insta na web: "há 14 horas"
    m = re.match(r'(\d+)\s*(h|hora|horas|hr|hrs|min|m|minutos?)\b', s)
    if m:
        h = int(m.group(1)) if m.group(2).startswith('h') else 0
        return (0.5, f'{h} h') if h <= 12 else (0.75, f'{h} h')
    m = re.match(r'(\d+)\s*(d|dia|dias|day|days)\b', s)
    if m:
        d = int(m.group(1))
        return (1.0, f'{d} d') if d <= 2 else None
    return None


COD = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
LIMITE = 48  # horas


def hora_do_link(u):
    """A hora do post (segundos), do código do link do Reel; None sem o código."""
    m = re.search(r'/(?:reels?|p)/([\w-]{11})(?![\w-])', u or '')
    if not m:
        return None
    n = 0
    for c in m.group(1):
        n = n * 64 + COD.index(c)
    return ((n >> 23) + 1314220021721) / 1000


def por_horas(linhas, lida=None):
    """Põe em cada linha as 'horas' de vida na hora da leitura (a mediana dos que mostram "N h", por arquivo)."""
    est = {}
    for r in linhas:
        m, p = re.search(r'(\d+)\s*h', str(r.get('idade') or '').lower()), hora_do_link(r.get('link'))
        if m and p:
            est.setdefault(r.get('arq'), []).append(p + (int(m.group(1)) + .5) * 3600)
    todas = [x for v in est.values() for x in v]
    for r in linhas:
        p = hora_do_link(r.get('link'))
        ref = lida or (statistics.median(est.get(r.get('arq')) or todas) if todas else None)
        r['horas'] = (ref - p) / 3600 if p and ref else None
    return lida or (statistics.median(todas) if todas else None)


def fmt(n):
    if n is None:
        return '–'
    if n >= 1e6:
        return f'{n/1e6:.1f} mi'.replace('.', ',')
    if n >= 1e4:
        return f'{n/1e3:.0f} mil'
    if n >= 1e3:
        return f'{n/1e3:.1f} mil'.replace('.', ',')
    return str(int(n))


def palavras(leg):
    return set(re.findall(r"[a-záéíóúãõâêôçñ']+", (leg or '').lower())[:15])


def avaliar(r):
    ag = idade(r['idade'])
    V, F, N = num(r['views']), num(r['seguidores']), num(r['normal_12'])
    if ag is None:
        return 'nao', 'mais de 2 dias (ou a idade não veio)', 0, None
    f, idt = ag
    if not V:
        return 'nao', 'sem views', 0, None
    piso = 30000 * f
    if N:
        req, base = max(piso, 5 * N * f), f'5x o normal ({fmt(N)})'
        x = V / N
    elif F:
        m = 10 if F < 1e5 else 2 if F < 5e5 else 0.5
        req, base = max(piso, m * F * f), f'{m}x os seguidores ({fmt(F)})'
        x = None
    else:
        return 'nao', 'sem o normal e sem os seguidores', 0, None
    eng, ot, md, otk, vis_k, soma, mx = [], 0, 0, 0, 0, 0, 0
    for campo, nome, o, mm, w in MET:
        val = num(r.get(campo))
        if val is None:
            continue
        p = val / V * 100
        lv = 2 if p >= o else 1 if p >= mm else 0
        if campo in CHAVE:
            vis_k += 1
            if lv == 2:
                otk += 1
        ot += lv == 2
        md += lv == 1
        soma += w * lv
        mx += w * 2
        eng.append(f"{nome} {f'{p:.2f}'.replace('.', ',')}%" + ('*' if lv == 2 else ''))
    info = {'V': V, 'x': x, 'xs': (V / F) if F else None, 'req': req, 'base': base, 'idt': idt, 'eng': ', '.join(eng)}
    if V < piso:
        return 'nao', f'pouca view (piso {fmt(piso)} para {idt})', 0, info
    if V < req:
        return 'nao', f'não está fora da curva (precisa de {fmt(req)}: {base})', 0, info
    forca = min(V / req, 4) / 4 * 5 + (soma / mx * 4 if mx else 0)
    if otk >= 2:
        v, mot = 'baixar', 'fora da curva e 2 números fortes'
    elif vis_k == 1 and otk == 1 and N and V >= 10 * N * f:
        v, mot = 'baixar', 'muito fora da curva (10x) e o único número visível forte'
    elif otk == 1 or ot + md >= 2:
        v, mot = 'talvez', 'fora da curva, mas só 1 número forte'
    elif vis_k == 0 and not eng:
        v, mot = 'talvez', 'fora da curva, sem engajamento visível'
    else:
        v, mot = 'nao', 'muita view e pouca reação'
    return v, mot, forca, info


def main():
    args = sys.argv[1:]
    top, lida = 15, None
    if '--lida' in args:
        i = args.index('--lida'); fuso = datetime.timezone(datetime.timedelta(hours=-3))
        lida = datetime.datetime.strptime(args[i + 1], '%d/%m/%Y %H:%M').replace(tzinfo=fuso).timestamp(); del args[i:i + 2]
    if '--top' in args:
        i = args.index('--top'); top = int(args[i + 1]); del args[i:i + 2]
    linhas = []
    for arq in args:  # um ou mais lotes (.csv, ou o .md da extensão, com a tabela num bloco de código)
        txt = open(arq, encoding='utf-8-sig').read()
        if arq.lower().endswith('.md'):
            blocos = re.findall(r'```[^\n]*\n(.*?)```', txt, re.S)
            txt = '\n'.join(b for b in blocos if 'conta;seguidores' in b) or txt
            txt = '\n'.join(l for l in txt.splitlines() if l.count(';') >= 10)
        cab = None
        for r in csv.reader(txt.splitlines(), delimiter=';'):
            r = [c.strip() for c in r]
            if r and r[0].lower() == 'conta':
                cab = [c.lower() for c in r]; continue
            if cab and any(r):
                linhas.append(dict(zip(cab, r + [''] * (len(cab) - len(r))), arq=arq))
    sem_link = {}
    for r in linhas:
        if not r.get('link'):
            sem_link.setdefault(r.get('idade', '') or 'sem idade', set()).add(r['conta'])
    _vistos = set()
    linhas = [r for r in linhas if r.get('link') and not (r['link'] in _vistos or _vistos.add(r['link']))]
    ref = por_horas(linhas, lida)
    res = []
    for r in linhas:
        v, mot, forca, info = avaliar(r)
        if r['horas'] is not None and r['horas'] > LIMITE and v != 'nao':
            v, mot = 'nao', f"mais de {LIMITE} h ({r['horas']:.0f} h pelo link)"
        if info and r['horas'] is not None:
            info['idt'] = f"{r['horas']:.0f} h"
        res.append(dict(r=r, v=v, mot=mot, forca=forca, info=info, same=False))
    # a mesma legenda em outra conta (a receita da maioria)
    for a in res:
        pa = palavras(a['r'].get('legenda'))
        if len(pa) < 6:
            continue
        for b in res:
            if b is a or b['r']['conta'].lower() == a['r']['conta'].lower():
                continue
            pb = palavras(b['r'].get('legenda'))
            if len(pb) >= 6 and len(pa & pb) / min(len(pa), len(pb)) >= 0.6:
                a['same'] = True
                break
    for a in res:
        if a['same'] and a['v'] in ('baixar', 'talvez'):
            a['forca'] += 0.5  # só desempata: na web, a legenda do nicho é quase sempre o CTA e as hashtags
            # (11/12, lote 03: "Check out my Stories right now…" em 2 contas), e não o roteiro; não sobe o "talvez"
    novo = lambda a: 0 if (a['r']['horas'] if a['r']['horas'] is not None else 99) <= 24 else 1  # os de até 24 h primeiro
    bons = sorted([a for a in res if a['v'] == 'baixar'], key=lambda a: (novo(a), -a['forca']))
    por_conta, final = {}, []
    for a in bons:
        c = a['r']['conta'].lower()
        por_conta[c] = por_conta.get(c, 0) + 1
        if por_conta[c] > 2:
            a['v'], a['mot'] = 'talvez', '3º ou mais da mesma conta'
        elif len(final) >= top:
            a['v'], a['mot'] = 'talvez', f'fora do top {top}'
        else:
            final.append(a)
    print(f'# Mineração, régua v3: {len(linhas)} Reels lidos; {len(final)} para baixar '
          f'(no máximo {top}, 2 por conta)')
    if ref:
        q = datetime.datetime.fromtimestamp(ref, datetime.timezone(datetime.timedelta(hours=-3)))
        fora = sum(1 for r in linhas if r['horas'] is not None and r['horas'] > LIMITE)
        print(f'Lida em {q:%d/%m/%Y %H:%M}; {fora} com mais de {LIMITE} h ficaram fora; os de até 24 h primeiro.')
    print()
    for i, a in enumerate(final, 1):
        r, inf = a['r'], a['info']
        x = f" ({inf['x']:.0f}x o normal)" if inf['x'] else (f" ({inf['xs']:.0f}x os seguidores; sem o normal)" if inf['xs'] else '')
        print(f"{i}. BAIXAR · força {a['forca']:.1f} · @{r['conta'].lstrip('@')} · {fmt(inf['V'])} views{x} · "
              f"{inf['idt']} · {inf['eng']}{' · legenda repetida em outra conta' if a['same'] else ''}\n   {r['link']}")
    tal = sorted([a for a in res if a['v'] == 'talvez'], key=lambda a: (novo(a), -a['forca']))
    if tal:
        print('\n## Talvez (só se faltar vídeo)')
        for a in tal:
            print(f"- @{a['r']['conta'].lstrip('@')} · {fmt(a['info']['V'])} views · {a['info']['idt']} · força {a['forca']:.1f} · {a['mot']} · {a['r']['link']}")
    nao = [a for a in res if a['v'] == 'nao']
    for idt, contas in sorted(sem_link.items()):
        print(f'\n## Sem Reel para avaliar ("{idt}"): {len(contas)} perfis ({", ".join(sorted(contas))})')
    print(f'\n## Não: {len(nao)}')
    motivos = {}
    for a in nao:
        k = re.sub(r'\(.*\)', '', a['mot']).strip()
        motivos[k] = motivos.get(k, 0) + 1
    for k, n in sorted(motivos.items(), key=lambda kv: -kv[1]):
        print(f'- {n}: {k}')


if __name__ == '__main__':
    main()
