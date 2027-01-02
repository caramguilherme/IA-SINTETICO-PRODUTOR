#!/usr/bin/env python3
"""Conta os comentários colados de uma publicação do Face (pelo computador, com "Todos os comentários"): quantas pessoas receberam a DM automática ("See Chat"), quantas não
("Enviar mensagem"), o que escreveram e as que nenhuma das 3 automações pega. Feito em 01/01/2027 para o perfume (388 de 448 receberam, 87%).
Uso: python3 -I contar_comentarios_face.py <colado.txt>      (o texto colado tem nome de pessoas: fica fora do git)
As palavras das 3 automações estão em W: trocar aqui quando o aluno trocar lá (o DM-AUTOMATICA-FACE.md)."""
import re,collections,sys
t=open(sys.argv[1],encoding='utf-8').read(); print(len(t))
i=t.index('MESSENGER'); L=[x.strip() for x in t[i:].split('\n')]
R=[];k=0
for n,x in enumerate(L):
    m=re.match(r'(Segunda|Terça|Quarta|Quinta|Sexta|Sábado|Domingo)(?:-feira)?, (\d+) de \w+ de (\d{4}) às (\d\d):(\d\d)$',x)
    if not m: continue
    nome=next(y for y in reversed(L[:n]) if y and y!='·'); cor=L[n+1:n+18]; fim=next((q for q,y in enumerate(cor) if y=='* Responder'),None)
    txt=' '.join(y for y in cor[:fim] if y and y!='·'); op=' '.join(cor[fim:fim+5])
    R.append((nome,int(m[4])*60+int(m[5]),txt,'S' if 'See Chat' in op else 'E' if 'Enviar mensagem' in op else '?',m[1]))
R=[r for r in R if r[0]!='Nora Kensley']
print('comentários',len(R),collections.Counter(r[3] for r in R)); P={}
for r in R: P.setdefault(r[0],[]).append(r)
rec=sum(any(r[3]=='S' for r in v) for v in P.values()); print('pessoas',len(P),'receberam',rec,round(100*rec/len(P),1),'%')
W={'222':'222|2 2 2|222!|2222|22|2-2-2|two two two|done|2 2|2'.split('|'),'amen':'amen|ok|amin|man|claim|accept|receive|yes|thank|1111'.split('|'),'all':'all|money|love|peace|manifest|hope|send|save|purpose|everything'.split('|')}
def pega(x): x=x.lower(); return [k for k,v in W.items() if any(w in x for w in v)]
sem=[r for r in R if not pega(r[2])]; print('sem palavra de automação:',collections.Counter(r[2] for r in sem),[r[3] for r in sem])
com=[r for r in R if pega(r[2])]; a=sum(r[3]=='S' for r in com); print('com palavra',len(com),'receberam',a,round(100*a/len(com),1),'%')
tem=[r for r in R if '222' in r[2]]; print('com 222:',len(tem),round(100*len(tem)/len(R)))
print('outros textos:',collections.Counter(r[2] for r in R if not re.fullmatch(r'222\.?',r[2])).most_common(60))
H=collections.Counter((r[4],r[1]//60) for r in R); print('por hora:',{f'{d} {h:02d}h':(n,sum(r[3]=='S' for r in R if (r[4],r[1]//60)==(d,h))) for (d,h),n in sorted(H.items())})
