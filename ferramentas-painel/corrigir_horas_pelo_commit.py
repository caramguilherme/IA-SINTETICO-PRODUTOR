#!/usr/bin/env python3
"""Corrige as datas e horas "dd/12[/2026] ~HHhMM" escritas depois do commit que as gravou (21/12/2026; o aluno: "corrigir
todas as horas e datas, no horario de brasilia"). A outra conta escreveu horas adiantadas: a entrada que diz uma hora
depois do próprio commit está errada e vira a hora do commit, em Brasília; a hora citada dentro de outra entrada segue a
da entrada original. Uso: python3 -I ferramentas-painel/corrigir_horas_pelo_commit.py [--aplicar]  (sem --aplicar, só lista)."""
import re,subprocess,sys,json,datetime as dt
from collections import defaultdict
TZ=dt.timezone(dt.timedelta(hours=-3))
APPLY='--aplicar' in sys.argv
TOK=re.compile(r'(?<![\d/])(19|20|21)/12(/2026)?( ~(\d{2})h(\d{2})?(?![\d])|(?=[,;]))')
files=[f for f in subprocess.run(['git','grep','-l','-E',r'(19|20|21)/12(/2026)?( ~[0-9]{2}h|[,;])','--','*.md'],capture_output=True,text=True).stdout.split('\n') if f and not f.startswith('arquivo/')]
report=[]; changes=defaultdict(list); verdict={}; cand=[]
def written(m):
    d=int(m.group(1)); hh=m.group(4); mm=m.group(5)
    if hh is None: return d,None
    return d,(int(hh),int(mm or 0))
for f in files:
    lines=open(f,encoding='utf-8').read().split('\n')
    occ=[]
    for i,l in enumerate(lines):
        for m in TOK.finditer(l):
            notime=m.group(4) is None
            if notime:
                # só datas sem hora em começo de entrada ("**21/12/2026," ou "(21/12/2026;")
                pre=l[max(0,m.start()-2):m.start()]
                if not (m.group(2) and (pre.endswith('**') or pre.endswith('('))): continue
            key=l[m.start():m.start()+45]
            pre=l[max(0,m.start()-2):m.start()]
            prim=pre.endswith('**') or pre.endswith('(')
            occ.append((i,m,key,prim))
    if not occ: continue
    keys={k for _,_,k,_ in occ}
    first={}
    p=subprocess.Popen(['git','log','--reverse','--format=@@C %ct','-p','-U0','--',f],stdout=subprocess.PIPE,text=True,errors='ignore')
    ct=None
    for ln in p.stdout:
        if ln.startswith('@@C '): ct=int(ln[4:]); continue
        if ln.startswith('+') and not ln.startswith('+++'):
            for k in list(keys):
                if k in ln:
                    first[k]=ct; keys.discard(k)
            if not keys: p.kill(); break
    p.wait()
    for i,m,key,prim in occ:
        c=first.get(key)
        tok=m.group(0)
        if c is None: continue
        cd=dt.datetime.fromtimestamp(c,TZ)
        d,hm=written(m)
        if hm is None:
            wrong = cd.day< d
        else:
            w=dt.datetime(2026,12,d,hm[0],hm[1],tzinfo=TZ)
            wrong = w > cd+dt.timedelta(minutes=15)
        new=f"{cd.day:02d}/12{m.group(2) or ''} ~{cd.hour:02d}h{cd.minute:02d}"
        if prim:
            verdict.setdefault(tok.replace('/2026',''),set()).add('W:'+new.replace('/2026','') if wrong else 'ok')
        cand.append((f,i,m.start(),m.end(),tok,new if wrong else None,prim))
mapa={}
for tok,v in verdict.items():
    ws={x for x in v if x.startswith('W:')}
    if len(ws)==1 and 'ok' not in v: mapa[tok]=next(iter(ws))[2:]
n_direct=0; extra=0
for f,i,s,e,tok,new,prim in cand:
    base=tok.replace('/2026','')
    if not prim and base in mapa and tok[-1]!='6' and ' ~' in tok:
        nv=mapa[base]
        if '/2026' in tok: nv=nv.replace('/12 ','/12/2026 ',1)
        changes[f].append((i,s,e,tok,nv)); extra+=1
    elif new:
        changes[f].append((i,s,e,tok,new)); n_direct+=1
print('arquivos:',len(files),'trocas diretas:',n_direct,'pelo mapa:',extra)
for f,ch in changes.items():
    if not ch: continue
    print(f'\n## {f}: {len(ch)}')
    for i,s,e,tok,new in sorted(ch)[:400]:
        print(f'  l{i+1}: {tok} -> {new}')
if APPLY:
    for f,ch in changes.items():
        if not ch: continue
        lines=open(f,encoding='utf-8').read().split('\n')
        for i,s,e,tok,new in sorted(ch,key=lambda x:(x[0],-x[1])):
            assert lines[i][s:e]==tok
            lines[i]=lines[i][:s]+new+lines[i][e:]
        open(f,'w',encoding='utf-8').write('\n'.join(lines))
    print('APLICADO')
