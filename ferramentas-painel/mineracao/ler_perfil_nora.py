import re,csv,datetime,json,statistics as st
A='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'; BR=datetime.timezone(datetime.timedelta(hours=-3))
def quando(sc):
    n=0
    for c in sc: n=n*64+A.index(c)
    return datetime.datetime.fromtimestamp(((n>>23)+1314220021721)/1000,datetime.timezone.utc)
t=open('/home/user/IA-SINTETICO-PRODUTOR/MATERIAIS-METRICAS-PERFIL-24-12/perfil-da-nora.md',encoding='utf-8').read()
G=[(int(a),b,int(c.replace('.',''))) for a,b,c in re.findall(r'^(\d+);https://www\.instagram\.com/norakensleytarot/reel/([\w-]+)/;([\d.]+);',t,re.M)]
P3={m[0]:m[1:] for m in re.findall(r'^https://www\.instagram\.com/norakensleytarot/reel/([\w-]+)/;(2026[^;]+);(\d*);(\d*);(\d*);',t,re.M)}
if __name__=='__main__':
    print(len(G),len(P3))
    d=[abs((quando(s)-datetime.datetime.fromisoformat(P3[s][0].replace('Z','+00:00'))).total_seconds()) for s in P3]; print('erro da hora pelo código (s): max',max(d),'mediana',st.median(d))
    R=[r for r in csv.DictReader(open('/home/user/IA-SINTETICO-PRODUTOR/METRICAS-NORA.csv',encoding='utf-8-sig')) if r['rede'].lower().startswith('insta')]
    L=[]
    for r in R:
        m=re.match(r'(\d\d)/(\d\d)(?:.*?(\d\d)h(\d\d))?',r['postado']); 
        if not m: print('sem data',r['video'][:30],r['postado'][:30]); continue
        dt=datetime.datetime(2026,int(m[2]),int(m[1]),int(m[3] or 12),int(m[4] or 0),tzinfo=BR); L.append((dt,r))
    L.sort(key=lambda x:x[0]); H=sorted(((quando(s).astimezone(BR),s,v) for _,s,v in G))
    print(len(L),len(H))
    for (dt,r),(q,s,v) in zip(L,H):
        o=r['views'].strip(); dif=(q-dt).total_seconds()/3600
        print(f"{r['video'].split('·')[0].strip()[:12]:12} csv {dt:%d/%m %H:%M} | insta {q:%d/%m %H:%M} dif {dif:+.1f}h | {o or '--':>5} -> {v}")
