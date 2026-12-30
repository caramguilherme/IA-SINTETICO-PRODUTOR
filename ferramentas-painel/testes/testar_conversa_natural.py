#!/usr/bin/env python3
"""O teste da conversa como 2 pessoas (24/12/2026, o 2t do CONTATOS), com as voltas erradas de 24/12 e as certas.
Uso: python3 -I ferramentas-painel/testes/testar_conversa_natural.py"""
import datetime, importlib.util, os, sys, tempfile
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def carrega(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(RAIZ, 'ferramentas-painel', n + '.py'))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m


cn, cv = carrega('conversa_natural'), carrega('conferir_volta')
R = []


def ok(n, c):
    R.append(bool(c)); print(('ok   ' if c else 'FALTA ') + n)


for l in ('vi no chat que teu link tava no funil errado', 'vi no chat que vc ta com uma msg pra cada grupo de palavras', 'vi vc falando do low priority ontem no chat',
          'vi tua pergunta ontem no chat dos gmail', 'vi que vc ta no top 15 do ranking', 'vc comentou no canal que a pagina caiu', 'vi teu post das variaçoes', 'vi seu resultado no vitorias'):
    ok('cita o canal: ' + l, cn.cita_canal(l))
for l in ('vi um cara no vitorias com 1 venda a cada 100 cliques', 'na aula 35 do ricardo falaram que derruba a pagina', 'um amigo me falou que a de msg nem mexe nas views',
          'vc me falou que ia voltar dps do natal', 'vi no chat que so quem assinou antes de maio tem'):
    ok('passa: ' + l, not cn.cita_canal(l))
ok('os números sem data, hora e numeração', cn.numeros('3. fiz 1,8k e 1.800 em 20/12/2026 às 15h12, 18 vendas') == {1800.0, 18.0})
for l in ('fui ver e da sim, o heygen tem conector. so que gasta credito', 'fez 80k cada. foi bom', 'boa, vou fazer igual. no ultimo o flow mudou a voz'):
    ok('ponto no meio, barra: ' + l, cv.ponto_no_meio(l))
for l in ('olha no heygen.com/mcp', 'deu 1.193 cliques', 'pera... ja te falo', 'e a call, fica pra hj? que hrs da pra vc?', 'boa irmao'):
    ok('ponto no meio, passa: ' + l, not cv.ponto_no_meio(l))
ag = datetime.datetime(2026, 12, 24, 2, 0)
with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, 'f.md')
    open(p, 'w', encoding='utf-8').write('- 26/11 12h43 · vitorias.md: fiquei uns 20 dias sem vender, voltou a vender\n- 21/12 15h12 · chat.md: meus vídeos desconexos com o funil, não tinha configurado o link certo\n'
                                         '- 23/12 20h00 · chat.md: hoje perdi 7 paginas do face\n- 21/12 15h13 · Outro (chat.md): eu fiz 40 vendas\n')
    can = cn.falas_do_canal(p, ag)
ok('lê só as mensagens da própria pessoa', len(can) == 3)
dm = '26. Fulano — 23/12/2026 21:54\npra falar a verdade, eu to meio parado, os videos pararam de vender\n10 videos de aquecimento'
f = lambda l, dm=dm: cn.so_no_canal(l, dm, can, ag, cv.raizes, cv.tem_raiz)
ok('pega o número que só está no canal', f('em novembro vc ficou 20 dias sem vender e voltou'))
ok('pega o assunto que só está no canal', f('teu link tava no funil errado?'))
ok('passa o que a pessoa disse na DM', not f('os teus videos pararam de vender do nada ou foi caindo?'))
ok('passa o número que está na DM', not f('naqueles 10 videos vc ja vendia?'))
ok('passa o do canal com menos de 24 h', not f('tu perdeu 7 paginas do face?'))
ok('passa a linha que fala só do aluno', not f('aqui fiquei 20 dias sem vender'))
C = r'^(oi+|fala+|e ai|eai)\b( [a-z0-9]+){0,2}? (tudo (certo|bem))( (mano|irmao))?$'
t = 'fala irmao, tudo certo mano?\noutra duvida kkk\nvc usa qual?\ne quantos por dia?\naqui to parado tb'
ok('barra mais pergunta que conversa', cn.so_pergunta(t, ['vc usa qual?', 'e quantos por dia?'], C) == (2, 1))
ok('passa com conversa', cn.so_pergunta(t + '\nbom natal irmao', ['vc usa qual?', 'e quantos por dia?'], C) is None)
DIEGO = """boa, minha unica venda ate hj veio do face, entao compensa ter as 2 sim
vc vai botar o msm video nas 2 ou faz um pra cada?
e aqueles teus que passaram de 85% no gancho, começavam com hook visual de objeto ou com ela ja falando?
pergunto pq vou minerar os proximos aqui e quero olhar mais pros 3 primeiros seg"""
ISA = """boaa, pro teu mac tem um instalador separado pra intel, ta no canal do focus hub
e fecha e abre ele antes de usar, a versao nova ja vem sem aquele erro que refazia o clipe e gastava credito do flow
um amigo trocou o avatar numa conta que pegava 1-3k, sem apagar nada, e depois disso ela começou a vender
essas 1 ou 2 que vao pra avatar, vc vai aquecer uns dias antes ou ja entra com video de venda?
outra duvida kkk
nos de desenho, qnd o pessoal sai antes do story, vc encurta o video ou muda a copy?"""
ok('passa a do Diego, que ele gostou', cn.comprida(DIEGO, C) is None)
ok('passa a do Diego com o cumprimento e a ponte', cn.comprida('fala irmao, tudo certo mano?\noutra duvida irmao kkk\n' + DIEGO, C) is None)
ok('barra a da Isadora, que ele achou grande', cn.comprida(ISA, C))
# A pergunta que a pessoa já respondeu no Discord ou no grupo (30/12/2026; o Caio1094 e o "avatar 3 ou 4?").
import datetime as _dt
CD = [(_dt.datetime(2026, 12, 3, 11, 21), '> respondendo a: @Caio1094 nem no avatar 3 tu consegue usar 1k créditos Eu uso Heygen + flow / Eu crio com avatar 3 e 6 / Pra alternar qualidade'),
      (_dt.datetime(2026, 12, 12, 7, 53), 'Mano eh assim mesmo no face / Vídeo pegando view e nada de clique')]
g = lambda q: cn.ja_disse_no_canal(q, CD, cv.raizes, cv.tem_raiz)
ok('pega a pergunta do avatar 3 ou 4, já respondida no Discord', g('vc roda no heygen tb? se sim, avatar 3 ou 4?'))
ok('passa a pergunta que ninguém respondeu', not g('a msm copy sai em todas no msm dia ou vc espaça?'))
ok('não conta o que é só da fala citada', not cn.ja_disse_no_canal('vc usa o heygen com qual avatar?', [(CD[0][0], '> respondendo a: @Fulano alguém usa o heygen com avatar 4? / Boa pergunta')], cv.raizes, cv.tem_raiz))
print(f'{sum(R)} de {len(R)}')
sys.exit(0 if all(R) else 1)
