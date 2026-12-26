#!/usr/bin/env python3
"""A cor dos olhos da Nora nos clipes (25/12/2026, o nora102; o aluno: "a cor do olho dela no começo do video, pos hook, ta diferente"). O Muse
puxa a íris para o amarelo em alguns takes; aqui ela volta ao castanho-esverdeado da folha v5b. A máscara é pela própria cor (amarelada e escura,
perto do olho achado pelo detector), então acompanha o movimento; o que já está certo quase não muda. Os do Flow não precisaram.
Uso pelo preparar_clipes.py: centros(quadros 1080x1920) e corrigir(quadro, centro). Conferir com os olhos: um recorte dos olhos antes e depois."""
import cv2,numpy as np,sys
FC=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml'); EC=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_eye.xml')
def centros(F):
    """o centro de cada olho em cada quadro (pelo detector, sem refinar), os buracos preenchidos; r = o raio da íris"""
    D=[]; 
    for f in F:
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); q=.5; z=cv2.resize(g[380:1250,150:930],None,fx=q,fy=q,interpolation=cv2.INTER_AREA); e=EC.detectMultiScale(z,1.07,6,minSize=(38,38),maxSize=(95,95)); P=[((a+d/2)/q+150,(c+k*.54)/q+380,d/q) for a,c,d,k in e]; b=None
        for i in range(len(P)):
            for j in range(len(P)):
                p,s=P[i],P[j]; dx,dy=s[0]-p[0],s[1]-p[1]
                if 140<dx<330 and abs(dy)<dx*.45 and .6<p[2]/s[2]<1.6:
                    v=abs(dx-215)+abs(p[2]-s[2]); b=(v,p,s) if b is None or v<b[0] else b
        D.append(b and (b[1][:2],b[2][:2]))
    k=[i for i,d in enumerate(D) if d]
    if len(k)<max(3,len(F)*.12): return None,len(k)/len(F)
    A=np.array([[*D[i][0],*D[i][1]] for i in k]); M=np.array([np.median(A[max(0,j-4):j+5],0) for j in range(len(A))]); ok=np.abs(A-M).max(1)<45; A=A[ok]; k=np.array(k)[ok]
    T=np.stack([np.interp(np.arange(len(F)),k,A[:,c]) for c in range(4)],1); T=cv2.GaussianBlur(T.astype(np.float32),(1,5),0) if len(F)>5 else T; return T,len(k)/len(F)
R=26
def pedaco(f,x,y,u=62): X,Y=int(x),int(y); s=(slice(max(0,Y-u),Y+u),slice(max(0,X-u),X+u)); return s,cv2.cvtColor(f[s],cv2.COLOR_BGR2LAB).astype(np.float32)-np.float32([0,128,128])
def mascara(a,u=62,lo=4,hi=12):
    L,A,B=a[...,0],a[...,1],a[...,2]; yy,xx=np.mgrid[:L.shape[0],:L.shape[1]]; d=np.hypot(xx-u,yy-u); st=lambda v,p,q:np.clip((v-p)/(q-p),0,1)
    m=st(B-A,lo,hi)*st(-L,-150,-120)*st(-d,-R*2.3,-R*1.6)*st(L,16,34); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))); return cv2.GaussianBlur(m,(0,0),1.6)
def corrigir(f,t):
    """tira o amarelo da íris (a cor da folha: castanho-esverdeado), só onde a máscara pega; o que já está na cor quase não muda"""
    f=f.copy()
    for l in(0,2):
        s,a=pedaco(f,t[l],t[l+1])
        if a.shape[:2]!=(124,124): continue
        m=mascara(a)[...,None]; n=a.copy(); n[...,2]=np.where(a[...,2]>15,15+(a[...,2]-15)*.38,a[...,2]); n[...,1]=np.where(a[...,1]>5,5+(a[...,1]-5)*.3,a[...,1]); n[...,0]=a[...,0]*.93
        o=cv2.cvtColor(np.clip(n+np.float32([0,128,128]),0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32); f[s]=np.clip(f[s]*(1-m)+o*m+.5,0,255).astype(np.uint8)
    return f
def medir(F,T):
    V=[]
    for f,t in zip(F,T):
        for l in(0,2):
            s,a=pedaco(f,t[l],t[l+1])
            if a.shape[:2]!=(124,124): continue
            m=mascara(a)
            if m.sum()>350: V.append([(a[...,k]*m).sum()/m.sum() for k in range(3)])
    return (np.median(V,0),len(V)/(2*len(F))) if len(V)>3 else (None,0)
