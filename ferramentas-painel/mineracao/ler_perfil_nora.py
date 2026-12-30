"""Junta a leitura do Insta da Nora como visitante (o perfil-da-nora.md da extensão; o PROMPT-PERFIL-DA-NORA.md) com a planilha, vídeo por vídeo.
Uso, da raiz: python3 -I ferramentas-painel/mineracao/ler_perfil_nora.py MATERIAIS-METRICAS-PERFIL-<dd-mm>/perfil-da-nora.md
Mostra, na ordem, a hora do post pela planilha e pelo código do link, a diferença, e as views de antes e de agora. Não grava nada."""
import csv, datetime, pathlib, re, statistics as st, sys
RAIZ = pathlib.Path(__file__).resolve().parents[2]
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'; BR = datetime.timezone(datetime.timedelta(hours=-3))


def quando(codigo):
    """A hora exata do post, que está no código do link do Reel."""
    n = 0
    for c in codigo: n = n * 64 + A.index(c)
    return datetime.datetime.fromtimestamp(((n >> 23) + 1314220021721) / 1000, datetime.timezone.utc)


def com_ano(mes, dia, hora, minuto, agora=None):
    """O "dd/mm" da planilha não diz o ano: o que ainda não chegou é do ano passado."""
    agora = agora or datetime.datetime.now(BR); q = datetime.datetime(agora.year, mes, dia, hora, minuto, tzinfo=BR)
    return q if q <= agora + datetime.timedelta(days=1) else q.replace(year=agora.year - 1)


def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    t = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
    G = [(b, int(c.replace('.', ''))) for b, c in re.findall(r'^\d+;https://www\.instagram\.com/norakensleytarot/reel/([\w-]+)/;([\d.]+);', t, re.M)]
    P3 = dict(re.findall(r'^https://www\.instagram\.com/norakensleytarot/reel/([\w-]+)/;(20\d\d-[^;]+);', t, re.M))
    d = [abs((quando(s) - datetime.datetime.fromisoformat(h.replace('Z', '+00:00'))).total_seconds()) for s, h in P3.items()]
    if d: print(f'a hora pelo código contra a da tela, em {len(d)} Reels: erro máximo {max(d):.0f} s, mediana {st.median(d):.0f} s')
    L = []
    for r in csv.DictReader(open(RAIZ / 'METRICAS-NORA.csv', encoding='utf-8-sig')):
        if not r['rede'].lower().startswith('insta'): continue
        m = re.match(r'(\d\d)/(\d\d)(?:.*?(\d\d?)h(\d\d))?', r['postado'])
        if not m: print('sem data:', r['video'][:30], r['postado'][:30]); continue
        L.append((com_ano(int(m[2]), int(m[1]), int(m[3] or 12), int(m[4] or 0)), r))
    L.sort(key=lambda x: x[0]); H = sorted((quando(s).astimezone(BR), v) for s, v in G)
    print(len(L), 'na planilha;', len(H), 'no perfil' + ('' if len(L) == len(H) else ' (a conta não bate: daqui para baixo, conferir vídeo por vídeo)'))
    for (dt, r), (q, v) in zip(L, H):
        print(f"{r['id'][:22]:22} planilha {dt:%d/%m %H:%M} | insta {q:%d/%m %H:%M} dif {(q - dt).total_seconds() / 3600:+.1f}h | {r['views'].strip() or '--':>5} -> {v}")


if __name__ == '__main__': main()
