#!/usr/bin/env python3
"""A trava da voz (02/01/2027): sem a medida, com o vídeo mudado depois dela ou com cena fora, a edição não roda."""
import json, os, subprocess, sys, tempfile
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(R, 'ferramentas-painel', 'ferramentas'))
import voz_unica as U
ok = n = 0
def c(nome, v):
    global ok, n; n += 1; ok += bool(v); print('ok  ' if v else 'FALHOU', nome)
with tempfile.TemporaryDirectory() as d:
    v = os.path.join(d, 'v.mp4'); open(v, 'wb').write(b'abc'); g = lambda **k: json.dump(k, open(v + '.voz.json', 'w'))
    c('sem medida, trava', 'não foi medida' in U.trava([v])[0])
    g(soma=U.soma(v), fora=[], cenas=3); c('medida e sem cena fora, passa', U.trava([v]) == [])
    g(soma=U.soma(v), fora=[2], cenas=3); c('com cena fora, trava', '[2]' in U.trava([v])[0])
    g(soma=U.soma(v), fora=[], cenas=3); open(v, 'ab').write(b'd'); c('vídeo mudado depois da medida, trava', 'mudou' in U.trava([v])[0])
    p = os.path.join(d, 'p.json'); json.dump({'nome': 't', 'entradas': [v], 'saida': d, 'copy': v, 'sem_musica': 'teste', 'sem_sons': 'teste'}, open(p, 'w'))
    r = subprocess.run([sys.executable, os.path.join(R, 'ferramentas-painel', 'ferramentas', 'editar_preset.py'), p], capture_output=True, text=True); s = r.stdout + r.stderr
    c('o editar_preset.py para na trava (ou na da leitura, que vem antes)', r.returncode and ('TRAVA DA VOZ' in s or 'TRAVA DA LEITURA' in s)); print('   ', s.strip()[-160:])
print(f'{ok} de {n}'); sys.exit(ok != n)
