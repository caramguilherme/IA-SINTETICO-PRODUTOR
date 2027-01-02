#!/usr/bin/env python3
"""A nota de conjunto: a ordem do 1 ao 15 de toda a mineração (a 13.3b; aprovada pelo aluno em 01/01/2027: "Sim").

O aluno: "eu não quero que você escolha o vídeo com mais visualização. Eu quero que você escolha o melhor vídeo com base em tudo".

Uso: python3 -I nota_geral.py referencias-virais/<data>-mineracao [--top 15] [--gravar]
Lê os lotes/*.md. Com --gravar, escreve na pasta o ORDEM-PELA-NOTA.md, o PARA-BAIXAR.tsv (para o baixar_reels.py) e o contas.tsv (para o
mais_repetidas.py, que dá a ordem das copies depois de transcritas). Não escreve por cima do PARA-BAIXAR.tsv que já existe.

A nota vai de 0 a 100. Cada número vale de 0 a 10 numa escala de multiplicar (dobrar conta igual em qualquer tamanho):
0 é o dos 10% mais fracos dos 325 destaques de 24, 26 e 31/12/2026; 10 é o dos 2% mais fortes. Os pesos:
  alcance, 50: o quanto passou do normal da conta 30, as views 20
  reação, 50: comentários 20, compartilhamentos 20, curtidas 10 (sempre a % das views)
Os salvos ficam fora: o Instagram não mostra os dos outros (0 dos 325). Os pesos são escolha minha: ainda há poucas copies
postadas na Nora para tirar deles os números (o teste com pesos ao acaso está no LEIA da mineração de 31/12).

Quem entra: fora da curva (5x o normal e o piso de views da régua v3), até 48 h pelo link, no máximo 2 por conta.
A ordem das copies: a mesma copy conta uma vez, pelo melhor vídeo dela. Até 5 pontos de diferença é empate, e ganha a que o CTA dá
nome a algo que o funil entrega (02/01/2027, o ok do aluno), depois a que está em mais contas, em mais vídeos e a maior nota.
"""
import csv, glob, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import regua_v3 as R

PESOS = {'x': 30, 'V': 20, 'comentarios': 20, 'compartilhamentos': 20, 'curtidas': 10}
ESCALA = {'V': (19200, 1300000), 'x': (3.34, 117.98), 'comentarios': (0.52, 6.63), 'compartilhamentos': (0.38, 6.18), 'curtidas': (2.37, 12.81)}
EMPATE = 5


def pontos(k, v):
    a, b = ESCALA[k]
    return max(0.0, min(10.0, 10 * math.log(v / a) / math.log(b / a))) if v else 0.0


def nota(V, x, comentarios, compartilhamentos, curtidas):
    """V em número; x = vezes o normal; os 3 últimos em % das views."""
    d = dict(V=V, x=x, comentarios=comentarios, compartilhamentos=compartilhamentos, curtidas=curtidas)
    return sum(PESOS[k] * pontos(k, d[k]) for k in PESOS) / 10


def codigo(link):
    m = re.search(r'/(?:reels?|p)/([\w-]{11})', link or ''); return m.group(1) if m else ''


def ler(pasta):
    L = []
    for arq in sorted(glob.glob(pasta + '/lotes/*.md')):
        t = open(arq, encoding='utf-8-sig').read()
        t = '\n'.join(b for b in re.findall(r'```[^\n]*\n(.*?)```', t, re.S) if 'conta;seguidores' in b) or t
        cab = None
        for r in csv.reader([l for l in t.splitlines() if l.count(';') >= 10], delimiter=';'):
            r = [c.strip() for c in r]
            if r[0].lower() == 'conta':
                cab = [c.lower() for c in r]
            elif cab:
                L.append(dict(zip(cab, r + [''] * (len(cab) - len(r))), arq=arq))
    vistos = set(); L = [r for r in L if codigo(r.get('link')) and not (codigo(r['link']) in vistos or vistos.add(codigo(r['link'])))]
    R.por_horas(L)
    for r in L:
        V, N = R.num(r['views']), R.num(r['normal_12']); r['V'], r['x'] = V, (V / N if V and N else None)
        for k in ('comentarios', 'compartilhamentos', 'curtidas'):
            n = R.num(r.get(k)); r['p_' + k] = n / V * 100 if n is not None and V else 0
        r['cod'] = codigo(r['link']); r['nota'] = nota(V, r['x'], r['p_comentarios'], r['p_compartilhamentos'], r['p_curtidas'])
        r['fora'] = R.avaliar(r)[1]
    return L


def ordenar(L, top=15):
    c, F = {}, []
    for r in sorted(L, key=lambda r: -r['nota']):
        if (r['horas'] is not None and r['horas'] > R.LIMITE) or re.search('não está fora da curva|pouca view|sem views|mais de 2 dias|sem o normal', r['fora']):
            continue
        k = r['conta'].lower().lstrip('@'); c[k] = c.get(k, 0) + 1
        if c[k] <= 2:
            F.append(r)
    return F[:top]


def das_copies(itens, funil=None):
    """itens: [(nome da copy, conta, nota, rótulo)] -> a ordem das copies, com o empate de 5 pontos. funil: {nome da copy: True ou False}, se o CTA
    dela dá nome a algo que o funil entrega. Cada copy sai com o "empate": os nomes das que disputaram aquele lugar com ela."""
    funil = funil or {}
    G = {}
    for n, conta, nt, rot in itens:
        G.setdefault(n, []).append((nt, conta, rot))
    G = [{'copy': n, 'nota': max(g)[0], 'melhor': max(g)[2], 'contas': len({x[1] for x in g}), 'videos': len(g)} for n, g in G.items()]
    saida = []
    while G:
        teto = max(g['nota'] for g in G)
        D = [g for g in G if teto - g['nota'] <= EMPATE]
        e = max(D, key=lambda g: (funil.get(g['copy']) is True, g['contas'], g['videos'], g['nota']))
        e['empate'] = [g['copy'] for g in D if g is not e]; saida.append(e); G.remove(e)
    return saida


def por_codigo(pasta):
    """{código do link: nota} de toda a mineração; vazio sem os lotes."""
    return {r['cod']: r['nota'] for r in ler(pasta)}


def main():
    a = sys.argv[1:]; top = 15; gravar = '--gravar' in a
    if gravar:
        a.remove('--gravar')
    if '--top' in a:
        i = a.index('--top'); top = int(a[i + 1]); del a[i:i + 2]
    if len(a) != 1:
        sys.exit(__doc__)
    P = a[0].rstrip('/'); L = ler(P); F = ordenar(L, top); v = lambda n, c=2: f'{n:.{c}f}'.replace('.', ',')
    S = [f'# A ordem pela nota de conjunto ({len(L)} Reels lidos)\n\n| | Nota | Conta | Views | Vezes o normal | Comentários | Compart. | Curtidas | Idade |\n|---|---|---|---|---|---|---|---|---|']
    for i, r in enumerate(F, 1):
        S.append(f"| {i} | {v(r['nota'], 1)} | @{r['conta'].lstrip('@')} ({r['cod']}) | {R.fmt(r['V'])} | {r['x']:.0f}x | {v(r['p_comentarios'])}% | {v(r['p_compartilhamentos'])}% | {v(r['p_curtidas'])}% | {(r['horas'] or 0):.0f} h |")
    print('\n'.join(S))
    if gravar:
        open(P + '/ORDEM-PELA-NOTA.md', 'w', encoding='utf-8').write('\n'.join(S) + '\n')
        d = re.search(r'\d{4}-(\d\d)-(\d\d)', os.path.basename(P)); d = f'{d.group(2)}/{d.group(1)}' if d else ''
        if os.path.exists(P + '/PARA-BAIXAR.tsv'):
            sys.exit('\nO PARA-BAIXAR.tsv já existe: não mexi nele (os números mNN já estão em uso). Gravei só o ORDEM-PELA-NOTA.md.')
        idade = lambda r: f"{(r['horas'] or 0):.0f} h"
        open(P + '/PARA-BAIXAR.tsv', 'w', encoding='utf-8').write(f'nº\tconta\tviews em {d}\tvezes o normal\tidade\tlink\tnota\n' + ''.join(
            f"{i:02d}\t{r['conta'].lstrip('@')}\t{R.fmt(r['V'])}\t{r['x']:.0f}x\t{idade(r)}\t{r['link']}\t{v(r['nota'], 1)}\n" for i, r in enumerate(F, 1)))
        open(P + '/contas.tsv', 'w', encoding='utf-8').write('n\tconta\tviews\tidade\n' + ''.join(f"{i:02d}\t@{r['conta'].lstrip('@')}\t{R.fmt(r['V'])}\t{idade(r)}\n" for i, r in enumerate(F, 1)))
        print('\nGravei o ORDEM-PELA-NOTA.md, o PARA-BAIXAR.tsv e o contas.tsv.')


if __name__ == '__main__':
    main()
