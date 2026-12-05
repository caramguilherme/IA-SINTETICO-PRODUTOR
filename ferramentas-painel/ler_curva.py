"""Lê a curva de retenção de um vídeo da Nora pelo método da aula 5 do sprint (Gustavo, 04/12)
e pela regra 13.5 (Robert): em qual das 3 formas a curva ficou, o sintoma e o conserto.

Uso:
  python3 -I ferramentas-painel/ler_curva.py --nome nora91-ig --ret "3:47,8:13,15:7,30:4,60:2" \
      --dur 85 --views 123 [--cta 75] [--cliques 0] [--checkouts 0] [--vendas 0]

--ret: os pontos da curva do Insights ("segundo:%"), o que o print mostrar (3, 8 e 15 s no mínimo).
--cta: o segundo em que começa o pedido do story (sem ele, usa os últimos 15% do vídeo).
Os limites (proposta de 05/12, ajustáveis): o hook falha com menos de 45% aos 3 s (o skip acima
de 55%, a régua do Kallaway); o começo do body falha se menos da metade de quem passou dos 3 s
ainda está aos 8 s; o body despenca se, na metade do vídeo, ficam menos de 10%; o CTA só se julga
com 10% ou mais chegando a ele; "não viralizou" é abaixo de 500 views com ~24 h.
"""
import argparse


def curva(txt):
    pts = sorted((float(a), float(b)) for a, b in (p.split(':') for p in txt.split(',') if p.strip()))
    if len(pts) < 2:
        raise SystemExit('ERRO: preciso de pelo menos 2 pontos da curva (ex.: "3:47,8:13,15:7")')
    return pts


def em(pts, t):
    if t <= pts[0][0]:
        return pts[0][1]
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if t0 <= t <= t1:
            return v0 + (v1 - v0) * (t - t0) / (t1 - t0)
    return None  # depois do último ponto: não invento


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--nome', required=True)
    ap.add_argument('--ret', required=True)
    ap.add_argument('--dur', type=float, required=True)
    ap.add_argument('--views', type=int, required=True)
    ap.add_argument('--cta', type=float)
    ap.add_argument('--cliques', type=int)
    ap.add_argument('--checkouts', type=int)
    ap.add_argument('--vendas', type=int)
    a = ap.parse_args()
    pts = curva(a.ret)
    r3, r8 = em(pts, 3), em(pts, 8)
    meio = em(pts, a.dur / 2)
    t_cta = a.cta if a.cta is not None else a.dur * 0.85
    r_cta = em(pts, t_cta)

    fmt = lambda v: '?' if v is None else f'{v:.0f}'
    print(f'== {a.nome}: {a.views} views; {fmt(r3)}% aos 3 s, {fmt(r8)}% aos 8 s, '
          f'{fmt(meio)}% na metade ({a.dur / 2:.0f} s), {fmt(r_cta)}% no CTA ({t_cta:.0f} s)')
    if r3 is None or r8 is None:
        raise SystemExit('ERRO: a curva precisa ter os pontos dos 3 e dos 8 s')
    print('Sintoma:', 'não viralizou (abaixo de 500 views) → o 1º suspeito é o hook'
          if a.views < 500 else 'viralizou → olhar o body e o CTA pelos cliques')
    if r3 < 45:
        forma = 'HOOK: a curva cai quase toda no começo'
        conserto = ('trocar os 3 primeiros segundos (o gancho visual, o falado e o escrito juntos; '
                    'um formato que já viralizou; uma pergunta), com o body fixo')
    elif r8 / r3 < 0.5:
        forma = 'BODY (no começo): passa do hook e despenca entre 3 e 8 s'
        conserto = 'a 2ª frase (3 a 8 s) tem que re-enganchar; nada de pedido nem enrolação ali'
    elif meio is None:
        forma = 'SEM LEITURA DO MEIO: o hook e o começo do body passaram, mas a curva não chega à metade do vídeo'
        conserto = f'mandar o % do Insights na metade ({a.dur / 2:.0f} s) e no CTA ({t_cta:.0f} s)'
    elif meio < 10:
        forma = 'BODY: segura o hook, vai perdendo e despenca antes da metade'
        conserto = 'o body monótono: gancho novo a cada poucos segundos, reforçar a pergunta, cortar o que enrola'
    elif r_cta is None:
        forma = 'SEM LEITURA DO CTA: o hook e o body seguram, mas a curva não chega ao pedido'
        conserto = f'mandar o % do Insights no CTA ({t_cta:.0f} s)'
    elif r_cta >= 10 and a.cliques == 0:
        forma = 'CTA: chegaram ao pedido e ninguém clicou'
        conserto = 'o CTA mais claro ("toca na minha foto de perfil, o resto está no story") e ligado ao que o funil entrega'
    else:
        forma = 'BOA: desce devagar e só cai no fim'
        conserto = 'replicar (o "replicar" do Gustavo é só para vídeo de 5 a 10 mil)'
    print('Forma:', forma)
    print('Conserto:', conserto)
    if r_cta is not None and r_cta < 10:
        print(f'O CTA não se julga: só {r_cta:.0f}% chegam a ele.')
    if a.cliques is not None:
        if a.vendas:
            print(f'Funil: 1 venda a cada {a.cliques / a.vendas:.0f} cliques (a régua: 102 a 875 nos exemplos da aula 5; a nossa, ~330)', end='')
            if a.checkouts:
                print(f'; {100 * a.vendas / a.checkouts:.1f}% dos checkouts viraram venda (a régua do MVM: 8,2%)', end='')
            print('; com menos de 3 vendas, a taxa não se lê.' if a.vendas < 3 else '.')
        else:
            print(f'Funil: {a.cliques} cliques, {a.checkouts or 0} checkouts, 0 venda (a taxa não se lê sem venda).')


if __name__ == '__main__':
    main()
