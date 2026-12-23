# O teste da trava da regra 1.9b (07/12/2026): planta 12 erros de propósito no texto 2 da correção ao Muse (só entre os marcadores COLAR-2),
# roda o conferir_fatos.py em cópias e diz quais ele pegou. Em 07/12, pegou 11 de 12; o que escapa (o 19% do aq01 trocado por 26%, um
# número que também está na prova da mesma entrada) aparece no --mutar. As cópias (_teste.md e _teste-FONTES.md) são apagadas no fim.
# 23/12/2026 (o pente fino): o teste tinha parado de testar. O texto de 06/12 diz que o hook de 4 ou 5 clipes "nunca foi ao ar", o que deixou
# de ser verdade depois (o nora93), e a trava reprovava o texto sem nenhum erro plantado: tudo saía "PEGOU". Agora ele roda antes o texto
# sem erro (a base) e só conta como PEGOU a reprovação que não está na base.
# Uso (raiz): python3 -I ferramentas-painel/testes/teste_erros_plantados_conferir_fatos.py
import pathlib
import subprocess, shutil, sys
R = str(pathlib.Path(__file__).resolve().parents[2]) + "/"
T=R+"MATERIAIS-ANALISE-COPY-MUSE/CORRECAO-AO-MUSE-06-12.md"
F=R+"MATERIAIS-ANALISE-COPY-MUSE/CORRECAO-AO-MUSE-06-12-FONTES.md"
TT=R+"MATERIAIS-ANALISE-COPY-MUSE/_teste.md"; TF=R+"MATERIAIS-ANALISE-COPY-MUSE/_teste-FONTES.md"
plantas=[
 ("faixa trocada (os 2 que passavam)", "travaram (de 10 a 42 views)", "travaram (de 4 a 26 views)"),
 ("o 12% no lugar do 15% (os 2 que passavam)", "aos 19 s no aq02 (15%, na leitura", "aos 19 s no aq02 (12%, na leitura"),
 ("troca entre 2 vídeos", "o nora83 (615), o nora84 (497)", "o nora83 (497), o nora84 (615)"),
 ("número pequeno", "a loteria em 2 vídeos, do mesmo roteiro", "a loteria em 3 vídeos, do mesmo roteiro"),
 ("parte de um total", "em 5 dos 6 (só o do sal", "em 4 dos 6 (só o do sal"),
 ("a faixa antiga", "ficaram entre 122 e 246 views no Insta", "ficaram entre 122 e 159 views no Insta"),
 ("o fim de outra faixa", "ficaram entre 52 e 292 views", "ficaram entre 52 e 339 views"),
 ("a data da faixa", "De 13 a 16/11: rituais", "De 13 a 17/11: rituais"),
 ("o tempo de outro vídeo", "(com 19% ainda assistindo)", "(com 26% ainda assistindo)"),
 ("a hora", "às 19h27 de 24/11", "às 19h25 de 24/11"),
 ("a duração", "de 1:25 a 1:36 no Insta", "de 1:25 a 1:34 no Insta"),
 ("a contagem", "os 7 minutos em 14", "os 7 minutos em 16"),
]
def reprova():
    r=subprocess.run(["python3","-I",R+"ferramentas-painel/conferir_fatos.py",TT,"--fontes",TF,"--entre","COLAR-2: início","COLAR-2: fim"],capture_output=True,text=True)
    return "NÃO PASSOU" in r.stdout, [l.strip()[2:] for l in r.stdout.split("\n") if l.strip().startswith("- ")]
shutil.copy(T,TT); shutil.copy(F,TF)
_, base = reprova()
print(f"a base (sem erro plantado): {len(base)} reprovação(ões) do que mudou na planilha desde 06/12" + "".join("\n   · "+l[:150] for l in base))
pegos=0
for nome, a, b in plantas:
    t=open(T,encoding="utf-8").read(); f=open(F,encoding="utf-8").read()
    i0=t.index("<!-- COLAR-2: início -->"); i1=t.index("<!-- COLAR-2: fim -->")
    meio=t[i0:i1]
    if meio.count(a)!=1:
        print(f"?? {nome}: o trecho aparece {meio.count(a)} vezes no texto 2"); continue
    open(TT,"w",encoding="utf-8").write(t[:i0]+meio.replace(a,b)+t[i1:])
    open(TF,"w",encoding="utf-8").write(f.replace(a,b))
    _, novas = reprova()
    motivo=[l[:120] for l in novas if l not in base][:1]
    pegos+=bool(motivo)
    print(("PEGOU   " if motivo else "PASSOU! ")+nome+("  -> "+motivo[0] if motivo else ""))
print(f"{pegos} de {len(plantas)} (o certo: 11 de 12; escapa o tempo de outro vídeo, que aparece no --mutar)")
import os; os.remove(TT); os.remove(TF)
