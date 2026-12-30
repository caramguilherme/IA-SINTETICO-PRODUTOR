"""Quantos Reels passam na régua v3 com cada corte de idade; a hora exata do post sai do código do link (26/12/2026).\nUso: python3 -I ferramentas-painel/mineracao/medir_corte.py"""
import sys,re,csv,glob,datetime,statistics as st,importlib.util
from zoneinfo import ZoneInfo
R=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))+'/'
sp=importlib.util.spec_from_file_location('r',R+'ferramentas-painel/mineracao/regua_v3.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
Z=ZoneInfo('America/Sao_Paulo'); A='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
def hora(u):
    n=0
    for x in re.search(r'/(?:reel|p)/([\w-]{11})',u).group(1): n=n*64+A.index(x)
    return datetime.datetime.fromtimestamp(((n>>23)+1314220021721)/1000,Z)
for d in ('14','16','24'):
    L=[];
    for a in sorted(glob.glob(R+f'referencias-virais/2026-12-{d}-mineracao/lotes/*.md')):
        cab=None; lote=[]
        for r in csv.reader(open(a,encoding='utf-8-sig').read().splitlines(),delimiter=';'):
            r=[c.strip() for c in r]
            if r and r[0].lower()=='conta': cab=[c.lower() for c in r]; continue
            if cab and len(r)>9: 
                q=dict(zip(cab,r+['']*20)); 
                if re.search(r'/(?:reel|p)/[\w-]{11}',q['link']): q['h']=hora(q['link']); lote.append(q)
        lo=[];hi=[];err=0
        for q in lote:
            k=re.search(r'(\d+)\s*h',q['idade'])
            if k: lo.append(q['h']+datetime.timedelta(hours=int(k.group(1)))); hi.append(lo[-1]+datetime.timedelta(hours=1))
        for q in lote:
            q['lida']=(sorted(lo)[len(lo)//2]+datetime.timedelta(minutes=30)) if lo else None
        L+=lote
    ref=st.median([q['lida'].timestamp() for q in L if q['lida']])
    vis=set(); L=[q for q in L if not(q['link'] in vis or vis.add(q['link']))]
    ok=tot=0
    for q in L:
        t=(q['lida'].timestamp() if q['lida'] else ref); q['x']=(t-q['h'].timestamp())/3600
        k=re.search(r'(\d+)\s*(h|d)',q['idade'])
        if k: tot+=1; mostra=q['x'] if k.group(2)=='h' else q['x']/24; ok+= abs(int(mostra)-int(k.group(1)))<=1 if k.group(2)=='h' else int(mostra+.06)==int(k.group(1)) or int(mostra-.06)==int(k.group(1))
    um=[q['x'] for q in L if re.match(r'(há )?1 ?d',q['idade'])]
    print(f"== {d}/12: lida ~{datetime.datetime.fromtimestamp(ref,Z):%d/%m %H:%M}; {len(L)} Reels; idade do link bate com a tela em {ok}/{tot}; '1 d' vai de {min(um):.0f} a {max(um):.0f} h, {len(um)} Reels")
    B=[(m.avaliar(q),q) for q in L]
    for c in (24,30,36,48,72):
        for v in ('baixar',):
            s=[(a[2],q) for a,q in B if a[0]=='baixar' and q['x']<=c]; n={}; f=[]
            for w,q in sorted(s,key=lambda z:-z[0]):
                n[q['conta']]=n.get(q['conta'],0)+1
                if n[q['conta']]<=2: f.append(q)
            t=[q for a,q in B if a[0]=='talvez' and q['x']<=c]
            print(f"   até {c} h: {min(15,len(f))} para baixar ({len(f)} aprovados), {len(t)} talvez")
