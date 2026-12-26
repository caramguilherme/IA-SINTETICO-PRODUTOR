#!/usr/bin/env python3
"""A lista de perfis do dia, a partir do following.json que o aluno exporta do Instagram de mineração (24/12/2026).
Uso: python3 -I montar_lista.py <following.json> <mineração anterior: pasta ou following.json> <pasta da mineração nova> <dd/mm>
Faz sozinho o que era à mão até 16/12:
- fora: as contas pessoais (seguidas antes de 2026), as 3 do curso e as que não abriram na última vez em que foram olhadas (a regra de 11/12);
- quem trocou de nome: o Instagram guarda a hora em que ele seguiu, e ela não muda com o nome (vai para PERFIS-RENOMEADOS.tsv,
  que o historico_perfis.py lê, para a conta não perder o histórico);
- a ordem: as que já deram vídeo primeiro, as novas no meio e as de histórico fraco no fim (se o limite acabar, falta o que vale menos).
Grava perfis-seguidos.txt (a lista) e perfis-seguidos.tsv (com a hora em que seguiu, só dos perfis da mineração; as contas pessoais não vão para o git)."""
import datetime, json, pathlib, re, subprocess, sys
RAIZ = pathlib.Path(__file__).resolve().parents[2]; REF = RAIZ / 'referencias-virais'; CURSO = {'gstalves', 'appyon.io', 'mvmcreators'}; REN = REF / 'PERFIS-RENOMEADOS.tsv'


def ler(p):
    if p.suffix == '.tsv': return {c[0]: int(c[1]) for c in (l.split('\t') for l in p.read_text(encoding='utf-8').splitlines()[1:]) if len(c) > 1}
    j = json.loads(p.read_text(encoding='utf-8')); L = j if isinstance(j, list) else next(v for v in j.values() if isinstance(v, list))
    return {x['title']: x['string_list_data'][0].get('timestamp', 0) for x in L}


def main():
    novo, ant, saida = map(pathlib.Path, sys.argv[1:4]); dia = sys.argv[4]
    if ant.is_dir(): ant = next(iter([*ant.glob('perfis-seguidos.tsv'), *ant.glob('seguindo-*/following.json')]))
    N, A = ler(novo), ler(ant); corte = datetime.datetime(2026, 1, 1).timestamp()
    pes = [x for x, t in N.items() if t < corte]; ok = {x: t for x, t in N.items() if t >= corte and x not in CURSO}
    quando = {}
    for x, t in A.items(): quando.setdefault(t, []).append(x)
    ren = [(v[0], x) for x, t in ok.items() if x not in A for v in [[k for k in quando.get(t, []) if k not in N]] if len(v) == 1]
    velhos = [l.split('\t')[:2] for l in REN.read_text(encoding='utf-8').splitlines()[1:]] if REN.exists() else []
    with REN.open('a', encoding='utf-8') as f:
        if not velhos and REN.stat().st_size == 0: f.write('nome antigo\tnome novo\tvisto em\n')
        for a, b in ren:
            if [a, b] not in velhos: f.write(f'{a}\t{b}\t{dia}\n')
    subprocess.run([sys.executable, '-I', str(pathlib.Path(__file__).with_name('historico_perfis.py')), '--saida', str(REF / 'HISTORICO-PERFIS.md')], stdout=subprocess.DEVNULL, check=True)
    H = {}; ver = ''
    for l in (REF / 'HISTORICO-PERFIS.md').read_text(encoding='utf-8').splitlines():
        if l.startswith('## '): ver = l[3:].split(' (')[0]
        m = re.match(r'\| ([\w.]+) \|[^|]*\|\s*([\d.]*)\s*\| (.+) \|$', l)
        if m: H[m.group(1)] = (ver, float(m.group(2).replace('.', '') or 0), m.group(3))
    trocou = {b for _, b in ren}  # quem trocou de nome agora volta: o "não abre" era do nome antigo (26/12/2026, a soymateogarcia_)
    fecha = [x for x in ok if x not in trocou and x.lower() in H and H[x.lower()][2].replace(' · **nota no fim**', '').endswith('não abre')]
    P = [x for x in ok if x not in fecha]

    def peso(x):
        if x.lower() not in H: return (2, 0)
        v, n, h = H[x.lower()]
        if v == 'deixar de seguir': return (5, -n)
        if v == 'olhar': return (4, -n)
        b = 3 * h.count('BAIXAR') + h.count('talvez'); return (0, -b, -n) if b else (1, -n) if 'avaliado' in h or '+2d' in h else (3, -n)
    P.sort(key=peso); saida.mkdir(parents=True, exist_ok=True)
    (saida / 'perfis-seguidos.txt').write_text('\n'.join(P) + '\n', encoding='utf-8')
    (saida / 'perfis-seguidos.tsv').write_text('perfil\tseguido em (hora do Instagram)\n' + ''.join(f'{x}\t{ok[x]}\n' for x in P + fecha), encoding='utf-8')
    r = dict(ren); inv = {b: a for a, b in ren}
    print(f'{len(N)} seguidos: {len(P)} na lista | fora: {len(pes)} pessoais, {len([x for x in N if x in CURSO])} do curso, {len(fecha)} que não abrem ({", ".join(fecha)})')
    print('trocaram de nome:', '; '.join(f'{a} -> {b}' for a, b in ren) or 'nenhum')
    nov = [x for x in P if x not in A and x not in inv]; print(f'novos ({len(nov)}):', ', '.join(nov)); print('deixou de seguir:', ', '.join(x for x, t in A.items() if x not in N and x not in r and t >= corte) or 'ninguém')
    for v in ('deixar de seguir', 'olhar'): g = [x for x in P if x.lower() in H and H[x.lower()][0] == v]; print(f'"{v}" ({len(g)}):', ', '.join(g))
    print('os 12 primeiros:', ', '.join(P[:12]))


if __name__ == '__main__': main()
