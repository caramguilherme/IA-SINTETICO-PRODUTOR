import sys, glob, os
sys.path.insert(0,__import__('os').path.dirname(__file__)); import som_impressao_digital as Z
R={'metálico':'ferramentas-painel/ferramentas/sons/Riser Metallic Sound Effect shorts (aluno).mp3','lento':'ferramentas-painel/ferramentas/sons/riser sound effect (aluno).mp3'}
VELS=(0.95,0.97,1.0,1.03,1.05,1.1)
RV={k:{v:Z.onda(r,v) for v in VELS} for k,r in R.items()}
LIM=8  # o ruído deu 0 a 1; o plantado a -12 dB deu 3 a 41
print('== os 15 vídeos de 16/12 (o áudio inteiro e a faixa de efeitos)')
for f in sorted(glob.glob('/tmp/claude-0/s/226976155520/scratchpad/min1612/m??.wav')):
    n=os.path.basename(f)[:3]; ef=f'/tmp/claude-0/s/226976155520/scratchpad/min1612/som/sons/{n}-efeitos.wav'
    linha=[]
    for nome,arq in (('inteiro',f),('efeitos',ef)):
        if not os.path.exists(arq): continue
        I=Z.indice(Z.onda(arq))
        for k in R:
            c,h,o,v=max(((*Z.casar(I,RV[k][v]),v) for v in VELS),key=lambda t:t[0])
            if c>=LIM: linha.append(f'{k} no {nome}: {c} casados, no {o:.1f}s, vel {v}')
    print(n, ' | '.join(linha) if linha else '—')
print('\n== a galeria (cada recorte contra os 2 risers)')
gal=sorted(glob.glob('ferramentas-painel/ferramentas/sons/galeria-mineracao/*/*.m4a'))
IR={k:{v:Z.indice(RV[k][v]) for v in VELS} for k in R}
cont={k:[] for k in R}
for g in gal:
    x=Z.onda(g)
    for k in R:
        c,h,o,v=max(((*Z.casar(IR[k][v],x),v) for v in VELS),key=lambda t:t[0])
        if c>=LIM: cont[k].append((c,h,v,g.split('galeria-mineracao/')[1]))
print('galeria:',len(gal),'sons')
for k in R:
    print(f'{k}: {len(cont[k])} iguais')
    for c,h,v,g in sorted(cont[k],reverse=True)[:15]: print(f'   {c} de {h} casados (vel {v}) {g}')
