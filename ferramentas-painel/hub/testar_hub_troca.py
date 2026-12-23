"""Testa o hub_troca.py com 2 contas de mentira e mudanças plantadas (nada toca no Hub de verdade)."""
import contextlib, io, json, os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hub_troca as H

R = tempfile.mkdtemp(); os.makedirs(R + '/banco')
json.dump({'contas': {}, 'imagens': {'contatocaram': {'foto.jpg': 'a' * 32}, 'tiklojinhadogui': {'foto.jpg': 'b' * 32}}}, open(R + '/banco/SINCRONIA.json', 'w'))
hubs = {'contatocaram': {'copies/n1': {'views': 1, 'img': 'a' * 32}, 'dias/d1': {'x': 1}}, 'tiklojinhadogui': {}}
erros = 0


def roda(conta, *extra):
    args = [conta]
    for c in H.COLS:
        f = f'{R}/{c}.txt'; ds = {p.split('/')[1]: d for p, d in hubs[conta].items() if p.startswith(c + '/')}
        open(f, 'w').write('\n'.join(json.dumps({'id': k, 'data': d, 'version': 7}) for k, d in ds.items())); args.append(f'{c}={f}' if ds else f'{c}=vazio')
    s = io.StringIO()
    with contextlib.redirect_stdout(s): r = H.main(args + list(extra), R)
    for x in json.load(open(R + '/gravar/GRAVAR.json')): hubs[conta][x['path']] = json.load(open(x['file_path']))   # o que o db_write_files faria
    return r, s.getvalue()


def confere(nome, ok):
    global erros; erros += not ok; print('ok    ' if ok else 'FALHOU', nome)


C, T = 'contatocaram', 'tiklojinhadogui'
roda(C); r, _ = roda(T); confere('documento novo vai sem versão', all('ifVersion' not in x for x in json.load(open(R + '/gravar/GRAVAR.json')))); confere('a conta vazia recebe tudo', sorted(r[2]) == ['copies/n1', 'dias/d1'])
confere('a imagem troca de id na outra conta', hubs[T]['copies/n1']['img'] == 'b' * 32)
r, s = roda(T); confere('repetir dá TUDO IGUAL', 'TUDO IGUAL' in s)
hubs[T]['copies/n1']['views'] = 500; hubs[T]['copies/n2'] = {'views': 7}; roda(T); r, _ = roda(C); G = {x['path']: x.get('ifVersion') for x in json.load(open(R + '/gravar/GRAVAR.json'))}
confere('o que já existe vai com a versão lida (não passa por cima de quem gravou no meio)', G == {'copies/n1': 7, 'copies/n2': None})
confere('o que ele preencheu na outra conta chega aqui', hubs[C]['copies/n1'] == {'views': 500, 'img': 'a' * 32} and hubs[C]['copies/n2'] == {'views': 7})
hubs[C]['dias/d1']['x'] = 2; r, _ = roda(C); confere('o mudado aqui vai para o git, e nada volta velho', r[1] == ['dias/d1'] and not r[2])
hubs[T]['dias/d1']['x'] = 3; r, s = roda(T); confere('mudou nos 2 lados: conflito, sem escolher', r[3] == ['dias/d1'] and hubs[T]['dias/d1']['x'] == 3 and 'campos x' in s)
r, _ = roda(T, '--fica', 'hub', 'dias/d1'); r2, _ = roda(C); confere('o aluno escolhe, e a escolha vale nas 2', hubs[C]['dias/d1']['x'] == 3)
del hubs[C]['copies/n2']; r, _ = roda(C); confere('apagado de um lado: pergunta, não apaga nem traz de volta sozinho', r[3] == ['copies/n2'])
r, _ = roda(C, '--fica', 'git', 'copies/n2'); confere('a escolha do git traz de volta', hubs[C].get('copies/n2') == {'views': 7})
hubs[C]['copies/n1']['img2'] = 'c' * 32; r, s = roda(C); confere('imagem nova sem cópia: avisa', 'IMAGEM copies/n1' in s)
try: H.main([C, 'copies=vazio'], R); confere('faltou coleção: para', False)
except SystemExit as e: confere('faltou coleção: para', 'falta ler' in str(e))
print('TODOS PASSARAM' if not erros else f'{erros} FALHARAM'); sys.exit(bool(erros))
