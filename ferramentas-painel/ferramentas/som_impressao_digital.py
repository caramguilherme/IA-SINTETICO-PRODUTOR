"""A impressão digital de um som por picos (o jeito do Shazam), para achar um arquivo de fora (ex.: os 2 risers do aluno) dentro de um vídeo misturado.
Criado em 16/12/2026 depois que a onda (som_igual.py) e o espectro (som_parecido_espectro.py) falharam no controle de plantar o som num vídeo.
No controle: os 2 risers plantados a -12 dB foram achados no segundo exato (3 a 210 pontos casados; o ruído, 0 a 1; o limite usado: 8)."""
import sys, numpy as np, subprocess, collections
SR=11025; NFFT=1024; HOP=128
def onda(a, vel=1.0):
    af=[] if vel==1.0 else ['-af',f'asetrate={int(SR*vel)},aresample={SR}']
    raw=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',a,'-vn','-ac','1','-ar',str(SR)]+af+['-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).astype(np.float64)
def picos(x):
    if len(x)<NFFT: return []
    w=np.hanning(NFFT); fr=np.lib.stride_tricks.sliding_window_view(x,NFFT)[::HOP]*w
    S=np.log(np.abs(np.fft.rfft(fr,axis=1))+1e-9)
    from numpy.lib.stride_tricks import sliding_window_view as sw
    P=np.pad(S,((10,10),(10,10)),constant_values=-1e9)
    mx=sw(P,(21,21)).max(axis=(2,3))
    lim=np.percentile(S,90)
    t,f=np.where((S==mx)&(S>lim)&(np.arange(S.shape[1])[None,:]>3))
    return sorted(zip(t,f))
def hashes(pk, fan=8, dtmax=60):
    H=[]
    for i,(t1,f1) in enumerate(pk):
        n=0
        for t2,f2 in pk[i+1:]:
            dt=t2-t1
            if dt<1: continue
            if dt>dtmax: break
            H.append(((f1,f2,dt),t1)); n+=1
            if n>=fan: break
    return H
def indice(x):
    I=collections.defaultdict(list)
    for h,t in hashes(picos(x)): I[h].append(t)
    return I
def casar(I_long, x_curto):
    H=hashes(picos(x_curto))
    if not H: return 0,0,0
    off=collections.Counter()
    for h,t in H:
        for tl in I_long.get(h,()): off[tl-t]+=1
    if not off: return 0,len(H),0
    o,c=off.most_common(1)[0]
    return c,len(H),o*HOP/SR
