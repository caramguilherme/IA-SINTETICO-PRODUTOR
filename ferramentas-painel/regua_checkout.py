"""A régua do checkout (26/12/2026; o aluno: "Oq temos de % de checkout em cima dos cliques?"): os painéis da Appyon que os alunos postaram, lidos dos
.md do HISTORICO-DISCORD (cliques, checkouts, vendas). Uso: python3 -I ferramentas-painel/regua_checkout.py. Painel novo: uma linha a mais na lista do mês.
Os de outubro são os fechamentos de 31/10 a 02/11, sem o nome; os de novembro, quase todos o mês fechado; os de dezembro, de 1 a 7 dias."""
import statistics as st
OUT=[(60354,5614,553),(46970,2415,276),(104398,5545,499),(205795,6352,349),(8236,486,46),(5337,307,28),(1833,139,15),(19320,815,83),(61617,3118,347),(36142,1569,217),(74052,4640,484),(13721,741,79),(173262,8029,1012),(59887,3304,334),(22160,1072,111),(23866,1638,102)]
NOV=[('William Macedo',15228,920,90),('briza',25817,1478,142),('David Nunes',82279,4543,322),('Lucas Guitel',13981,790,65),('joao',54568,2724,222),('Mateus/Yuri/Felipe',5295,301,24),('Felipe Peres',6370,241,28),('Thiago',7121,355,30),('Vinicius Almeida',36689,1984,180),('TallisonRS',2301,179,13),('Lívia',20019,1268,111),('Joana',177986,10601,1015),('Gustavo Oliveira',20971,850,100),('Caio 1',5210,261,25),('Rundouglas nov',10157,1024,32),('Filipe Barbosa',1441,79,10)]
DEZ=[('briza 7d',12149,642,77),('ThaísFrias 7d',2777,117,11),('Marcelo 24/12',580,31,2),('Leonardo 24/12',296,24,2),('Leonardo 23/12',493,34,1),('Leonardo 5000',5000,150,2),('dudupm 21/12',1800,77,18),('briza 21/12',2703,103,14),('th',2639,111,13),('Chefinho 19/12',1378,68,14),('Isadora',499,18,1),('Kassio',2340,115,4),('erick',1016,76,2),('Davi Lopes',1254,63,13),('Wall',687,49,7),('Caio dia',687,25,8),('briza 02/12',1122,75,12)]
def r(L,n):
    L=[x[-3:] for x in L]; C,K,V=map(sum,zip(*L)); a=[k/c*100 for c,k,v in L]; b=[v/k*100 for c,k,v in L]; z=[v/c*100 for c,k,v in L]
    print(f'{n}: {len(L)} painéis | {C:,} cliques {K:,} ck {V:,} vendas | ck/clique soma {K/C*100:.1f}% mediana {st.median(a):.1f}% faixa {min(a):.1f}-{max(a):.1f} | venda/ck soma {V/K*100:.1f}% mediana {st.median(b):.1f}% faixa {min(b):.1f}-{max(b):.1f} | venda/clique {V/C*100:.2f}% = 1 a cada {C/V:.0f}; 1 ck a cada {C/K:.0f}')
r(OUT,'OUT'); r(NOV,'NOV'); r(DEZ,'DEZ'); r(OUT+[x[1:] for x in NOV],'MESES'); 
M=[('',)+x for x in OUT]+NOV   # por tamanho (01/01/2027)
for t,a,b in (('200+ vendas no mês',200,9e9),('100 a 199',100,200),('menos de 100',0,100)): r([x for x in M if a<=x[-1]<b],t)
for n,c,k,v in [x for x in NOV+DEZ]: print(f'  {n:20s} {c:7d} {k:6d} {v:5d}  ck {k/c*100:4.1f}%  venda/ck {v/k*100:4.1f}%  1 venda a cada {c/v:.0f}')
for q,k in ((51.5,6.2),(58.4,6.8),(61.4,None),(62.7,7.2)):
    if k: print(q,k,'->',round(q*k/100,2),'% 1 a cada',round(10000/(q*k)))
for p in (.0451,.05,.0319): print(p,[ (n,round((1-p)**n*100)) for n in (34,40,60,65,75,90)])
