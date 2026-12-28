"""Leva os dados do Hub de Copies de uma conta do Claude para a outra, pelo git (23/12/2026; o aluno: "eu uso essa conta e quando o
limite dela chega, eu vou para outra conta. Então tem que transferir de uma conta para outra sempre").

O banco/ é a cópia que vale. O mesmo comando serve para SAIR e para CHEGAR:
 1. o Claude chama db_list (as_file: true) em cada coleção do Hub da conta em que está;
 2. python3 -I ferramentas-painel/hub/hub_troca.py <conta> <coleção>=<arquivo ou vazio> [...]      (conta: contatocaram ou tiklojinhadogui)
 3. o que mudou no Hub entra no banco/ sozinho; o que mudou na outra conta sai em GRAVAR.json, pronto para o db_write_files
    (em partes de 50, contra o slug desta conta); gravou, repete 1 e 2: tem de dar "tudo igual".
Para cada documento, ele compara 3 versões: o Hub, o banco/ e a última que esta conta teve (SINCRONIA.json). Mudou só de um lado: vale
o que mudou. Mudou dos 2 lados: CONFLITO, ele não escolhe, mostra os campos, e o aluno decide (aí --fica hub|git <documento>).
As imagens têm um id em cada conta: no banco/ elas vão como @@nome@@, e a tabela de ids está no SINCRONIA.json ("imagens"). Imagem nova:
read_asset na conta de origem, o arquivo em imagens/, upload_asset na outra e o id na tabela."""
import hashlib, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
COLS = 'dias copies refs fatias mineracao ganchos_visuais agentes placar recados plano futuras rotina_dias rotina'.split()


def marca(x): return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def main(args, raiz=AQUI):
    fica = {}
    while '--fica' in args: i = args.index('--fica'); fica[args[i + 2]] = args[i + 1]; del args[i:i + 3]
    if not args or len(args) < 2: sys.exit(__doc__)
    conta, B = args[0], os.path.join(raiz, 'banco'); os.makedirs(B, exist_ok=True); fs = os.path.join(B, 'SINCRONIA.json'); S = json.load(open(fs, encoding='utf-8'))
    if conta not in S['imagens']: sys.exit(f'conta desconhecida: {conta}; as que existem: {", ".join(S["imagens"])}')
    ids = S['imagens'][conta]; hub, soltas, ver = {}, [], {}; lidas = {a.split('=', 1)[0] for a in args[1:]}
    if faltam := [c for c in COLS if c not in lidas]: sys.exit('falta ler do Hub: ' + ', '.join(faltam) + ' (coleção vazia: <coleção>=vazio)')
    for par in args[1:]:
        col, arq = par.split('=', 1)
        for l in ([] if arq == 'vazio' else open(arq, encoding='utf-8')):
            try: d = json.loads(l)
            except ValueError: continue
            if not isinstance(d.get('data'), dict) or not re.fullmatch(r'[A-Za-z0-9_.:@+~-]+', d.get('id') or ''): continue
            t = json.dumps(d['data'], ensure_ascii=False)
            for nome, i in ids.items(): t = t.replace(i, f'@@{nome}@@')
            soltas += [(f'{col}/{d["id"]}', x) for x in re.findall(r'"([0-9a-f]{32})"', t)]; hub[f'{col}/{d["id"]}'] = json.loads(t); ver[f'{col}/{d["id"]}'] = d.get('version')
    git = {f[:-5].replace('__', '/', 1): json.load(open(os.path.join(B, f), encoding='utf-8')) for f in os.listdir(B) if f.endswith('.json') and '__' in f}
    base = S['contas'].setdefault(conta, {}); grava, salva, briga, igual = [], [], [], 0
    for p in sorted(set(hub) | set(git)):
        h, g, b = (marca(hub[p]) if p in hub else None), (marca(git[p]) if p in git else None), base.get(p)
        if h == g: igual += 1; base[p] = g
        elif fica.get(p) == 'git' or (p not in fica and h == b and g): grava.append(p)
        elif h and (fica.get(p) == 'hub' or (p not in fica and g == b)): salva.append(p)
        else: briga.append((p, [k for k in sorted(set(hub.get(p, {})) | set(git.get(p, {}))) if hub.get(p, {}).get(k) != git.get(p, {}).get(k)]))
    for p in salva: json.dump(hub[p], open(os.path.join(B, p.replace('/', '__', 1) + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); base[p] = marca(hub[p])
    lista = []; pg = os.path.join(raiz, 'gravar'); os.makedirs(pg, exist_ok=True)
    for f in os.listdir(pg): os.remove(os.path.join(pg, f))
    for p in grava:
        t = json.dumps(git[p], ensure_ascii=False)
        for nome, i in ids.items(): t = t.replace(f'@@{nome}@@', i)
        if x := re.findall(r'@@([^@]+)@@', t): soltas.append((p, 'falta subir nesta conta: ' + ', '.join(x))); continue
        f = os.path.join(pg, p.replace('/', '__', 1) + '.json'); open(f, 'w', encoding='utf-8').write(t); lista.append({'op': 'set', 'path': p, 'file_path': f, **({'ifVersion': ver[p]} if ver.get(p) else {})})
    json.dump(lista, open(os.path.join(pg, 'GRAVAR.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); json.dump(S, open(fs, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print(f'{conta}: {igual} iguais; {len(salva)} do Hub para o git; {len(lista)} do git para gravar no Hub; {len(briga)} em conflito')
    for r, l in (('do Hub para o git', salva), ('gravar no Hub (gravar/GRAVAR.json)', [x['path'] for x in lista])): print(f' {r}:', ', '.join(l)) if l else None
    for p, k in briga: print(f' CONFLITO {p}: mudou nos 2 lados, campos {", ".join(k)[:200] or "(apagado de um lado)"}')
    for p, x in soltas: print(f' IMAGEM {p}: {x}')
    todos = {**git, **{p: hub[p] for p in salva}}  # 28/12/2026: a página só mostra a copy do dia que tem a ficha dias/<dia>; os 2 vídeos de 27/12 ficaram escondidos
    for p in sorted(todos):
        if p.startswith('copies/') and (dia := todos[p].get('dia')) and f'dias/{dia}' not in todos: print(f' COPY ESCONDIDA {p}: falta a ficha dias/{dia}')
    print('TUDO IGUAL' if not (salva or lista or briga or soltas) else 'depois de gravar, ler o Hub de novo e repetir até dar TUDO IGUAL' if lista else '')
    return igual, salva, [x['path'] for x in lista], [p for p, _ in briga]


if __name__ == '__main__': main(sys.argv[1:])
