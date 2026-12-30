#!/usr/bin/env python3
"""O mesmo som pelo espectro ao longo do tempo (16/12/2026; o aluno: "quero que vc analise com os sons da nossa galeria, pra
saber quantos sons da galeria são iguais aos dois que eu vou te mandar").

O `som_igual.py` compara a onda amostra por amostra: serve entre recortes da galeria (passaram pelo mesmo caminho), mas falha
contra um arquivo de fora (MP3) ou recomprimido: um trecho do próprio riser recomprimido em AAC deu 0,25 a 0,65.
Aqui: o log-mel (40 bandas, 20 ms), sem o volume de cada quadro, deslizando o curto pelo longo. Os controles de 16/12: um trecho
do próprio riser recomprimido, 0,95 e 0,99; os 2 risers do aluno entre si, 0,16; os risers da galeria entre si, mediana 0,29.
Igual: a partir de ~0,85 (um par da galeria que é o mesmo som deu 0,90). Recortes curtos de ruído (whoosh, impacto) ficam altos
com qualquer som de ruído: conferir o tipo e ouvir.
Uso (python3 -I, da raiz): som_parecido_espectro.py  (o bloco do fim compara os 2 risers do aluno com a galeria)
"""
import sys, glob, subprocess, numpy as np
SR=16000; HOP=320; NFFT=1024  # 20 ms
def onda(a):
    raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',a,'-vn','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).astype(np.float64)
_M={}
def mel(a):
    if a in _M: return _M[a]
    x=onda(a)
    if len(x)<NFFT: _M[a]=None; return None
    w=np.hanning(NFFT); fr=np.lib.stride_tricks.sliding_window_view(x,NFFT)[::HOP]*w
    S=np.abs(np.fft.rfft(fr,axis=1))**2
    f=np.fft.rfftfreq(NFFT,1/SR); edges=np.geomspace(150,7500,41)
    B=np.stack([S[:,(f>=edges[i])&(f<edges[i+1])].sum(1) for i in range(40)],1)
    L=np.log(B+1e-9); L-=L.mean(1,keepdims=True)  # sem o volume de cada quadro: só a forma do espectro
    _M[a]=L; return L
def sim(longo, curto, min_s=0.5):
    A,Bm=mel(longo),mel(curto)
    if A is None or Bm is None: return 0.0,0
    if len(Bm)>len(A): A,Bm=Bm,A
    m=len(Bm)
    if m*HOP/SR<min_s: return 0.0,0
    b=(Bm-Bm.mean()); nb=np.linalg.norm(b)
    best=(0.0,0)
    for d in range(len(A)-m+1):
        a=A[d:d+m]-A[d:d+m].mean(); v=float((a*b).sum()/(np.linalg.norm(a)*nb+1e-12))
        if v>best[0]: best=(v,d)
    return best[0],best[1]*HOP/SR
if __name__=='__main__':
    U='ferramentas-painel/ferramentas/sons/'
    R={'metálico':U+'Riser Metallic Sound Effect shorts (aluno).mp3','lento':U+'riser sound effect (aluno).mp3'}
    T='/tmp/claude-0/s/226976155520/scratchpad/'
    print('controle (um trecho do próprio riser, recomprimido):', {k:round(sim(v,T+f'teste-{k}.m4a')[0],2) for k,v in R.items()})
    print('controle (os 2 risers entre si):', round(sim(R['metálico'],R['lento'])[0],2))
    gal=sorted(glob.glob('ferramentas-painel/ferramentas/sons/galeria-mineracao/*/*.m4a'))
    ris=[g for g in gal if '-riser-' in g]
    import itertools
    pares=[sim(a,b)[0] for a,b in itertools.combinations(ris[:25],2)]
    print(f'controle (risers da galeria entre si, {len(pares)} pares): mediana {np.median(pares):.2f}, 90% abaixo de {np.percentile(pares,90):.2f}, máx {max(pares):.2f}')
    for k,r in R.items():
        res=sorted(((sim(r,g),g) for g in gal),key=lambda t:-t[0][0])
        print(f'\n{k}: os 8 mais parecidos de {len(gal)}')
        for (s,o),g in res[:8]: print(f'   {s:.2f} (no segundo {o:.1f} do riser) {g.split("galeria-mineracao/")[1]}')
