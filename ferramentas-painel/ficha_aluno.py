#!/usr/bin/env python3
"""A ficha do aluno: os 4 passos antes de toda volta (20/12/2026; o aluno: "essas 4 regras ai, quero que vire uma trava,
pra vc nao esquecer e nao passar batido. nao cometa erros").

Uso:  python3 -I ferramentas-painel/ficha_aluno.py "<nome como no Discord>" ["<outro jeito de escrever o nome>" ...]

Os 4 passos, todos de uma vez:
  1. AS CONVERSAS: as seções do CONTATOS-ALUNOS.md com a pessoa e a ÚLTIMA (o dia, a hora e o fim do texto), para dizer
     ao aluno de onde mandar a continuação.
  2. OS FATOS: as linhas do FATOS-DO-ALUNO.md e do QUADRO VIVO do COMUNIDADE (e o "O QUE FALTA") com a pessoa.
  3. O DISCORD: todas as mensagens escritas pela pessoa nas 45+ leituras (HISTORICO-DISCORD/), com o arquivo, o dia e
     a hora, sem repetir a mesma mensagem de 2 leituras; e as vezes em que alguém a marcou (@nome).
  4. O QUE FALTA: os 11 assuntos e o 2n (como cria e mantém várias contas do Muse), já tocados ou não, pela conversa
     salva e pelo que ela escreveu no Discord.
A ficha inteira vai para ferramentas-painel/fichas/<nome>.md (ler inteira antes de sugerir); na tela sai o resumo.

A trava: a ficha grava a impressão digital das seções da pessoa no CONTATOS (fichas/.marcas.json). O conferir_volta.py
não deixa passar a volta se a ficha não existe ou se o CONTATOS da pessoa mudou depois dela (a continuação salva depois
da ficha): aí roda de novo a ficha.
"""
import datetime
import glob
import hashlib
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import foco  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PASTA = os.path.join(RAIZ, 'ferramentas-painel', 'fichas')
MARCAS = os.path.join(PASTA, '.marcas.json')

ASSUNTOS = [
    ('1. aquecimento', r'aquec|72 ?h|rolando o feed'),
    ('2. conta presa entre 100 e 200 views', r'100 ?(e|,|/|-|a|ou) ?200|zona cinz|presa|trava(va|da|do|das|dos|ndo|m)? (em|nos) 1\d\d|piso de 1\d\d|n[ãa]o passa(r|va|vam|m)? de (90|100)\b'),  # os 2 últimos: 23/12/2026, o victor rhea ("ficam no piso de 100-180"; "não passar de 100") dava NADA AINDA; e, no mesmo dia, o Baran ("travadas em 100-200 views") e a Larissa ("essa questão dos 100, 200 views")
    ('3. hook prende e o corpo não segura', r'\bcorpo\b|\bbody\b|reten'),
    # 22/12/2026 (o aluno: "esse lance do dinheiro no face, é um bom assunto pra perguntar pros alunos… os que nao responderam,
    # vale perguntar"): o 4 vira ★, e a pista fica só no dinheiro ligado à copy, ao vídeo, ao Face ou à restrição (antes,
    # qualquer "money" de uma copy colada ou "sem dinheiro pra proxy" contava como já tocou).
    ('4. dinheiro na copy do Face (deixam a promessa de dinheiro igual ao viral ou tiram? já tomaram restrição por isso?)', r'(dinheiro|money|grana|financ|\bbank\b|\bcash\b).{0,60}(copy|fala|face|video|imagem|promess|restri|cai|caiu|derrub|tir|puni|bloque|entreg)|(copy|fala|falo|falar|face|promess|tirei|tirou|tira|restri).{0,40}(dinheiro|money|grana|financ)'),
    ('5. de onde vem o clique (fixado, story, DM)', r'fixad|clique|click'),
    # 22/12/2026, o furo achado no Maycon Douglas ("Vou seguindo todos os perfis do nicho ai automaticamente aparece a maioria
    # dos maiores perfis"): a resposta de como minera nem sempre tem a palavra "minerar"; entram o seguir os perfis do nicho,
    # o Scoped e o explorar.
    ('6. mineração', r'miner|swipe|espion|viral de|perfis do nicho|seguindo (todos )?(os )?perfis|sigo (uns |os |todos os )?perfis|scop+ed|pelo explorar'),
    ('7. a copy: do zero ou do viral', r'do zero|igual igual|copia|modela'),
    ('8. o story', r'story|stories|adesivo'),
    # 25/12/2026 (o aluno: "um dos assuntos importantes/prioritarios… o que eles colocam na legenda quando vao postar no
    # insta/face, e oq colocam no comentario fixado"): o 9 vira ★ e se divide em 2. A pista larga ("legenda") contava a legenda
    # de dentro do vídeo; quem já falou está na tabela do COMUNIDADE (a tabela_legenda), que manda na pista.
    ('9. a legenda do post no Insta e no Face (vazia, texto com CTA, hashtags)', r'hashtag|hastag|legenda (do|dos|de|no|na|nos)? ?(post|posts|reels?|videos?|face|insta|facebook|instagram)|legenda.{0,40}(vazi|em branco|sem nada|\bcta\b)|(vazi|em branco).{0,25}legenda|(descricao|titulo) (do|dos|no) (video|videos|reels?|post)'),
    ('9b. o texto do comentário fixado (o que escrevem junto do link no Face; se fixam algo no Insta)', r'(texto|frase|escrev\w*).{0,60}fixad|fixad.{0,60}(texto|frase|escrev|: )'),
    ('10. as datas na copy', r'\bdata\b|december|dezembro'),
    ('11. ferramentas de imagem e vídeo (quais, plano, quantas contas, vídeos por dia)', r'muse|flow|heygen|kling|veo|higgsfield|hedra|ferramenta|focus hub|assin|token|quantas contas|videos por dia'),
    ('2n. como cria e mantém várias contas do Muse (e-mail, IP/proxy, aparelho, quantas por dia, se compra)', r'contas? (do|no) muse|muse.{0,40}(cria|conta)|(cria|criar|criando|farm|compr).{0,40}muse|firemail|telegram'),
    # 22/12/2026, o furo achado na Isadora Tolentino ("começando direto na copy msm"; "não tem gancho chamativo assim não"):
    # quem não usa hook visual responde sem dizer "hook visual"; entra o começar direto na copy e o sem gancho.
    ('12. o hook visual: como montam (de onde tiram a ideia, a ferramenta, quantos cortes e segundos, mudo ou com fala, o som)', r'hook visual|gancho visual|pre ?hook|pre-gancho|omni|cortes?\b|asmr|riser|direto na copy|gancho chamativo|sem (hook|gancho)'),
    ('13. o vídeo congruente: o cenário, a roupa e o formato ligados à copy (o que trocam e o que mantêm)', r'cenari|formato|congru|roupa'),
    # 22/12/2026 (o aluno, depois do Chefinho: "sempre que eu configurava automaçao de DM a pagina tomava restriçao de
    # mensagem"): "a automaçao de dm é um assunto interessante pra entrar nos assuntos prioritarios". Como o 4, só conta a
    # resposta dela nas nossas DMs, sem as linhas com "?" (no Discord, a pergunta dela ou a citação de outro davam o falso
    # "já tocou" e escondiam o que falta).
    ('14. a automação de DM (usam? qual ferramenta, o ManyChat ou a do Meta? tomaram restrição de mensagem, e quanto tempo depois? quanto converte?)', r'(\bdm\b|direct|mensage\w*|inbox)\s+automat|automa\w*\s+(de|da|do|no|na|pra|para)\s+(dm|direct|mensage\w*|resposta|coment)|many\s?chat|resposta\w*\s+automat|\bdm\b.{0,40}(coment|palavra|link|convert)|coment\w*.{0,40}\bdm\b|automa\w* da meta|sem poder mandar mensage\w*|restri\w* de mensage\w*'),  # 22/12: o Thales ("aquela automação da meta", 14/12) não batia
    # 26/12/2026 (o aluno: "e tb saber sobre as paginas no face, dm automatica, o que eles fazem pro perfil/pagina nao cairem"): como o 4 e o
    # 14, só conta a fala da pessoa nas nossas DMs, sem as linhas com "?".
    ('15. a Página e o perfil do Face de pé (já caiu? por qual motivo? voltou? o que fazem para não cair: os pedidos e a ameaça na copy, o rótulo de IA, quantos posts por dia, o perfil pessoal ou comprado, outro administrador)', r'(pagina|perfi|conta|face)\w*.{0,60}\b(cai|caiu|cair|caem|caiam|caindo|caiu|derrub\w*|suspen\w*|bloque\w*|restri\w*|de pe|estour\w*|desativ\w*)\b|\b(cai|caiu|cair|caem|caindo|derrub\w*|suspen\w*|restri\w*)\b.{0,60}(pagina|perfi|conta|face)|contingencia|engajamento nao autentico'),
    # 27/12/2026 (o aluno: "um assunto prioritario tb é saber sobre o avatar 3 no heygen, precisamos descobrir isso"): como o 4, o 14 e
    # o 15, só conta a fala da pessoa nas nossas DMs, sem as linhas com "?".
    ('16. o Avatar 3 do HeyGen (usam? vende? o que fazem para ficar real: a foto base, a boca aberta ou fechada, a voz, a repetição depois de 30 s, o 4k; quantos créditos ou minutos por vídeo, quantos vídeos por dia, qual plano e quanto custa)', r'avatar ?(3|iii|tres)\b|(heygen|hygen|hey gen).{0,60}\b(v3|iii|3)\b(?! ?(contas|dias|vezes|meses))'),
    # 27/12/2026 (o aluno: "varios alunos deixam ligada e nao cai, pq? é isso que temos que saber e descobrir"): só a fala dela nas DMs, sem "?".
    ('17. a DM automática ligada sem a Página cair (o que faz de diferente: o texto muda por vídeo? a Página no perfil pessoal? quantos comentários por dia? o rótulo de IA em todos?)', r'(automa\w*|\bdms?\b|messenger).{0,90}(nunca|sem restri|n(ao)? (caiu|cai|tomei|deu)|de pe|muda\w*|vari[ao]\w*|deixo (ativ|ligad))|(nunca|sem restri|n(ao)? (caiu|tomei)|deixo (ativ|ligad)\w*).{0,90}(automa\w*|\bdms?\b|messenger)'),
    # 30/12/2026 (o aluno: "um assunto prioritario que precisamos saber, é quais paises cada aluno deixa no face… tier 1, tier 2, os dois, ou
    # diferente"): só a fala dela nas DMs, sem "?"; a do Discord ou do grupo sai embaixo. O "tier" da comissão (100 vendas) não conta.
    ('18. os países da Página do Face (só o tier 1, os 2 tiers, aberto ou outra lista? já mudou, e o que aconteceu com as views e a venda? de onde vêm as vendas?)', r'^(?!.*(comiss|recorrenc|\d+ vendas|renova|patente|\bproxy\b)).*(\btiers? ?(1|2|um|dois)\b|(restri\w*|filtro|bloque\w*|marc\w*|abri\w*|deix\w*|coloq\w*|coloc\w*|bot\w*|libera\w*).{0,30}\bpais(es)?\b|\bpais(es)?\b.{0,30}(restri|bloque|filtro)|\b(pro|pra o|para o|ao|foi|bom) mundo todo\b|mundo todo pra|nem boto restric|n aparecer (as )?filipinas)'),
    # 31/12/2026 ~16h14 (o ok do aluno: "Pode"): dos nossos 3 espelhados, só 1 foi bem. Só a fala dela nas DMs, sem "?"; fica fora o espelhar a voz
    # (o FusionVoice, o Baran), o print espelhado e o avatar que repete o movimento.
    ('19. o que fazem depois que um vídeo estoura (postam igual, espelham, trocam o gancho, a roupa ou o corpo, regravam? em quantos dias? quantas vezes até parar? vendeu de novo?)', r'^(?!.*(\bvoz\b|iphone|\btela\b|moviment|gesto|fusion|clon)).*((replic|repost|espelh|repit|repet|regrav|refaz|refac)\w*.{0,70}(video|copy|gancho|hook|roda|pega|valid|(deu|dado) (bom|certo)|da (bom|certo)|viraliz|estour|bomb|roupa|cenario)|(video|copy|gancho|hook|valid\w*|(deu|dado) (bom|certo)|da (bom|certo)|viraliz\w*|estour\w*|bomb\w*).{0,70}(replic|repost|espelh|repit|repet|regrav|refac)|(estour|bomb|deu bom|da bom)\w*.{0,60}(troc(o|a|ar|ei|ando|amos)|mud(a|ar|ei|ando|amos))\b)'),
    # 02/01/2027 (o aluno: "um dos assuntos prioritarios novo… é sobre essas metricas, cliques, checkouts, etc / entender melhor pq da tanto checkout e
    # pouca venda"): só a fala dela nas DMs, sem "?"; conta a taxa dita com número ou o porquê, e não o checkout solto ("nenhum checkout ainda").
    ('20. as métricas: cliques, checkouts e vendas (vende a cada quantos checkouts e quantos cliques? quando deu muito checkout e pouca venda, o que era: a copy, o público, o pagamento? o que mudou, e para quanto foi?)', r'\d+ ?checkouts?.{0,60}\bvend\w*|\bvend\w*.{0,60}\d+ ?checkouts?|checkouts?.{0,80}(publico|idade|copy|congru|qualific|curios|pagament|cartao|velh|60\+)|a cada \d+ ?(cliques?|checkouts?)|\d+ ?cliques?.{0,60}\bvendas?\b|\d+ ?%.{0,30}(checkout|convers)'),
]

# A prioridade (21/12/2026; o aluno: "o foco é vender / é montar um bom hook visual / saber como fazem (se mineram e copia
# 100%, ou se mudam algumas coisas) / o nosso foco é os videos terem views, e pra isso, o video precisa ser congruente, o
# hook chamar atençao, os cenarios, o formato, etc"): só estes entram na cobrança da volta (o 2h1 do conferir_volta.py);
# os outros vão quando cabem no que a pessoa contou, e o 10 (as datas) só se ela tocar no assunto.
PRIORIDADE = ('12.', '6.', '7.', '13.', '2n.', '4.', '14.', '15.', '16.', '17.', '18.', '9.', '9b.', '19.', '20.')  # o 4 e o 14 desde 22/12/2026; o 9 e o 9b desde 25/12/2026; o 15 desde 26/12/2026; o 16 e o 17 desde 27/12/2026; o 18 desde 30/12/2026; o 19 desde 31/12/2026; o 20 desde 02/01/2027. A ordem de agora entre os ★: o foco.py


def tabela_legenda(com, nomes):
    """O que a tabela "A LEGENDA DO POST E O COMENTÁRIO FIXADO, POR ALUNO" do COMUNIDADE diz da pessoa: {'9': True/False,
    '9b': True/False}, ou {} se ela não está lá. "em aberto" na coluna, mesmo só numa parte, = falta. Fora da tabela, a lista dos em aberto = {}."""
    i = com.find('### A LEGENDA DO POST E O COMENTÁRIO FIXADO, POR ALUNO')
    if i < 0:
        return {}
    for l in com[i:].split('\n## ', 1)[0].split('\n'):
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if l.startswith('| **') and len(c) == 4 and any(casa(n, norm(c[0].strip('* '))) for n in nomes):
            return {'9': 'em aberto' not in norm(c[1]), '9b': 'em aberto' not in norm(c[2])}
    return {}


def com_ano(mes, dia, hoje=None):
    """(ano, mês, dia) de um "dd/mm" sem o ano: o que ainda não chegou é do ano passado (30/12/2026). Sem isso, de 01/01/2027 em
    diante janeiro vinha antes de dezembro, e "a última mensagem" da pessoa era a de 31/12."""
    hoje = hoje or (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3)).date()
    m, d = int(mes), int(dia)
    return (hoje.year - ((m, d) > (hoje.month, hoje.day)), m, d)


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', s)


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', norm(s)).strip('-')


def casa(n, texto, titulo=False):
    """O nome bate? Nome de 2 ou mais palavras: pedaço do texto. Nome de 1 palavra (20/12, o Thiago: "thiago" pegava
    o Thiago Correa, o Thiago S e o Thiaguin): no autor, só o nome inteiro, sem as etiquetas ([MVM], a patente, o emoji);
    no título do CONTATOS e na marcação (@), só seguido de fim, pontuação, parêntese ou etiqueta, nunca de outra palavra."""
    if ' ' in n.strip():
        return n in texto
    if titulo:
        return re.search(r'(?<![a-z0-9])' + re.escape(n) + r'(?![a-z0-9])(?! [a-z0-9])', texto) is not None
    base = re.sub(r'\[[^\]]*\]|\([^)]*\)', ' ', texto)
    base = re.sub(r'[^a-z0-9 ]', ' ', base).split()
    return base == re.sub(r'[^a-z0-9 ]', ' ', n).split()  # o nome com ponto ("Cardoso.eth", 21/12) limpo do mesmo jeito que o autor


def secoes(nomes):
    txt = open(os.path.join(RAIZ, 'CONTATOS-ALUNOS.md'), encoding='utf-8').read()
    partes = re.split(r'(?m)^(?=## )', txt)
    return [p for p in partes if p.startswith('## ') and any(casa(n, norm(p.split('\n', 1)[0]), titulo=True) for n in nomes)]


def pares():
    """{@usuário: (o nome, quantas seções, a última data)} dos títulos do CONTATOS, "Nome (usuario)"."""
    D = {}
    for l in open(os.path.join(RAIZ, 'CONTATOS-ALUNOS.md'), encoding='utf-8'):
        if not l.startswith('## '):
            continue
        d = re.search(r'(\d\d/\d\d)/\d{4}', l)
        for n, u in re.findall(r'(?:^|[;,] |\b(?:ao|à|a|do|da|de|com o|com a) )((?:[A-ZÀ-Ý@][^\s(;,]*|th|briza|joao|dudupm|marcos|victor|xand)(?: [^(;,]{1,25})?) \(([a-z0-9_.]{3,32})\)', l):
            n = re.sub(r'^.*\b(?:DM|volta|resposta|continuação|1ª) (?:ao|à|a|do|da) ', '', n).strip()
            v = D.get(u, (n, 0, ''))
            D[u] = (n, v[1] + 1, d.group(1) if d else v[2])
    return D


def parecidos(nome):
    """24/12/2026, a 3ª proteção: a pessoa sem conversa salva pode ser alguém conhecido que trocou de nome no Discord. Compara
    o nome com os nomes e os @ que já conversaram com o aluno."""
    import difflib
    so = lambda s: re.sub(r'[^a-z0-9]', '', norm(re.sub(r'\[[^\]]*\]', '', s)))
    a, out = so(nome), []
    if len(a) < 4:
        return out
    for u, (n, k, d) in pares().items():
        tok_a, tok_n = norm(nome).split(), norm(n).split()
        for b in (so(n), so(u)):
            if (a == b or min(len(a), len(b)) >= 6 and (a in b or b in a and (len(b) >= 9 or ' ' not in norm(nome).strip()))
                    or difflib.SequenceMatcher(None, a, b).ratio() >= .82 or (len(tok_n) == 1 and len(n) >= 5 and tok_a[0] == tok_n[0])):
                out.append(f'{n} (@{u}, {k} conversas, a última em {d})')
                break
    return out


def repetido(nomes, sec):
    """O mesmo nome com 2 pessoas nos títulos: os @ (ou o "das vagas…") que vêm entre parênteses logo depois dele."""
    vistos = {}
    for s in sec:
        t = s.split('\n', 1)[0]
        nt = ''.join(unicodedata.normalize('NFKD', c.lower()).encode('ascii', 'ignore').decode()[:1] or ' ' for c in t)
        for n in nomes:
            for m in re.finditer(r'(?<![a-z0-9])' + re.escape(n) + r'[^a-z0-9(;,]{0,8}(?:\[mvm\] ?)?\(([^()]{3,40})\)', nt):
                x = m.group(1).strip()
                if re.fullmatch(r'[a-z0-9_.]{3,32}', x) or x.startswith(('das ', 'dos ', 'do ', 'da ', 'o do ', 'a da ')):
                    if not re.fullmatch(r'\d+|\d{1,2}h(\d{2})?|discord|dm|mvm|appyon', x):  # a hora: 25/12/2026, o '(01h49)' do título virava um 2º @
                        vistos[x] = vistos.get(x, 0) + 1
    return [f'"{x}" ({k})' for x, k in vistos.items()] if len(vistos) > 1 else []


def impressao(nomes):
    return hashlib.sha256(''.join(secoes(nomes)).encode()).hexdigest()


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    # 28/12/2026 ~01h10: apelido só de emoji ("🎰🃏💵", o Yago) vira texto vazio e casava com TODAS as mensagens (ficha de 2,3 MB)
    sem_letra = [n for n in sys.argv[1:] if not re.search('[a-z0-9]', norm(n))]
    if sem_letra:
        print('Fora da busca, porque não tem letra nem número: ' + ', '.join(sem_letra))
        sys.argv = [x for x in sys.argv if x not in sem_letra]
        if len(sys.argv) < 2:
            sys.exit('Falta um nome com letra.')
    nomes = [norm(n).strip() for n in sys.argv[1:]]
    principal = sys.argv[1]
    out = []
    P = out.append

    # 1. as conversas
    sec = secoes(nomes)
    P(f'# A ficha de {principal} ({", ".join(sys.argv[1:])})\n')
    # 0. o ranking da Appyon (21/12/2026; o aluno: "a lista atualizada, pra sabermos alguns alunos que podemos conversar,
    # e tb as vezes ja estamos falando com eles quando vamos responder algum aluno"): o mais novo em MATERIAIS-RANKING-MVM/
    import glob
    rk = sorted(glob.glob(os.path.join(RAIZ, 'MATERIAIS-RANKING-MVM', 'ranking-appyon-*.json')),
                key=lambda f: (f[-10:-8], f[-13:-11]))
    if rk:
        R = json.load(open(rk[-1], encoding='utf-8'))
        achou = []
        for aba, rot in (('total', 'Appyon total'), ('mes', 'Appyon mês atual')):
            for pos, nm in R[aba]['lista'].items():
                if nm != 'Membro MVM' and any(casa(n, norm(re.sub(r'[^\w &.\-]', '', nm)).strip()) for n in nomes):
                    achou.append(f'{rot}: {pos}º ("{nm}")')
        P(f'## 0. NO RANKING ({R["data"]}, `{os.path.relpath(rk[-1], RAIZ)}`; o aluno: {R["total"]["aluno"]} no total, {R["mes"]["aluno"]} no mês)\n')
        P(('- ' + '; '.join(achou) + ' (nome repetido como "joao", "Pedro", "Gabriel" ou "Paula" pode ser outra pessoa)') if achou
          else '- Fora do top 100 (ou com outro nome; os "Membro MVM" vêm sem nome).')
        P('')
    P('## 1. AS CONVERSAS (CONTATOS-ALUNOS.md)\n')
    if not sec:
        P('Nenhuma seção com o nome no título: é a 1ª conversa (ou o nome está escrito de outro jeito; tente outro).\n')
        for x in dict.fromkeys(y for n in sys.argv[1:] for y in parecidos(n)):
            P(f'**PODE SER {x}**: conferir pelo @ antes de tratar como pessoa nova.')
    else:
        rep = repetido(nomes, sec)
        if rep:
            P(f'**NOME REPETIDO: as conversas abaixo são de {", ".join(rep)}.** Ler só as da pessoa certa.')
        P(f'{len(sec)} seção(ões). Os títulos, em ordem:')
        for s in sec:
            P('- ' + s.split('\n', 1)[0][3:].strip()[:300])
        ult = sec[-1]
        P('\n### A ÚLTIMA SEÇÃO, inteira (de onde o aluno manda a continuação)\n')
        P(ult.strip())
        P('\n### As conversas inteiras, da 1ª à penúltima\n')
        for s in sec[:-1]:
            P(s.strip() + '\n')

    # 2. os fatos
    P('\n## 2. OS FATOS (FATOS-DO-ALUNO.md e o QUADRO VIVO do COMUNIDADE)\n')
    for l in open(os.path.join(RAIZ, 'FATOS-DO-ALUNO.md'), encoding='utf-8'):
        if any(n in norm(l) for n in nomes):
            P('- FATOS: ' + l.strip())
    com = open(os.path.join(RAIZ, 'COMUNIDADE-E-ESTRATEGIA.md'), encoding='utf-8').read()
    i = com.find('## O QUADRO VIVO DO QUE OS ALUNOS FAZEM')
    quadro = com[i:] if i >= 0 else ''
    for l in quadro.split('\n'):
        if any(n in norm(l) for n in nomes):
            P('- QUADRO: ' + l.strip())

    # 3. o discord
    P('\n## 3. O DISCORD (as mensagens escritas pela pessoa nas leituras; HISTORICO-DISCORD/)\n')
    msgs, vistas, marcada = [], set(), []
    # desde 23/12/2026, também o grupo do WhatsApp (o conversa.md do ler_grupo.py sai no formato das leituras)
    for f in sorted(glob.glob(os.path.join(RAIZ, 'HISTORICO-DISCORD', '*.md'))) + sorted(glob.glob(os.path.join(RAIZ, 'MATERIAIS-GRUPO-WPP-APPYON', '*', 'conversa.md'))):
        nome_arq = os.path.basename(f) if 'MATERIAIS-GRUPO' not in f else 'GRUPO DO WHATSAPP, leitura de ' + os.path.basename(os.path.dirname(f))
        if nome_arq.startswith(('resumo-', 'PROMPT-', 'PARA-A-')):
            continue
        txt = open(f, encoding='utf-8', errors='ignore').read()
        dia = ''
        for b in re.split(r'\n(?=\*\*\d\dh\d\d\s·\s|## \d\d/\d\d)', txt):
            if b.startswith('## '):
                dia = b[3:8]
                continue
            m = re.match(r'\*\*(\d\dh\d\d)\s·\s([^*]+)\*\*\n(.*)', b, re.S)
            if not m:
                continue
            autor = norm(m.group(2))
            corpo = m.group(3).strip()
            if any(casa(n, autor) for n in nomes):
                chave = (dia, m.group(1), corpo[:60])
                if chave in vistas:
                    continue
                vistas.add(chave)
                msgs.append((nome_arq, dia, m.group(1), m.group(2).strip(), corpo))
            elif any(casa('@' + n, norm(corpo), titulo=True) if ' ' not in n else '@' + n in norm(corpo) for n in nomes):
                marcada.append((nome_arq, dia, m.group(1), m.group(2).strip(), corpo))
        # Os outros 2 formatos das leituras: o de 29/10 a 02/11 ("- **11:00 Nome [MVM] (Major R$1M)** (resp. X): texto")
        # e o colado numerado ("2. Nome [MVM],  — 14:53" ou "— 21/10/2026 15:14", com o texto nas linhas de baixo).
        dia = ''
        L = txt.split('\n')
        for i, l in enumerate(L):
            h = re.match(r'## (\d\d/\d\d)', l)
            if h:
                dia = h.group(1)
                continue
            mb = re.match(r'- \*\*(\d{1,2}):(\d\d) ([^*]+?)\*\*(.*)', l)
            mc = re.match(r'\s*\d+\.\s*([^—\n]{1,60}?)\s*,?\s*—\s*(?:(\d\d)/(\d\d)/\d{4}\s+)?(\d{1,2}):(\d\d)\s*$', l)
            md = re.match(r'## Mensagem \d+ · (\d\d)/(\d\d)/\d{4} (\d\d)h(\d\d) · (.+)', l)
            if md:
                fim = next((j for j in range(i + 1, len(L)) if L[j].startswith('## ')), len(L))
                autor, hora, d = md.group(5), f'{md.group(3)}h{md.group(4)}', f'{md.group(1)}/{md.group(2)}'
                corpo = ' / '.join(x.strip() for x in L[i + 1:fim] if x.strip())[:700]
            elif mb:
                autor, hora, corpo = mb.group(3), f'{int(mb.group(1)):02d}h{mb.group(2)}', mb.group(4).lstrip(': ')
                d = dia
            elif mc:
                autor, hora = mc.group(1), f'{int(mc.group(4)):02d}h{mc.group(5)}'
                d = f'{mc.group(2)}/{mc.group(3)}' if mc.group(2) else dia
                corpo = ' / '.join(x.strip() for x in L[i + 1:i + 8] if x.strip() and not re.match(r'\s*\d+\.\s*[^—]{1,60}—', x))[:700]
            else:
                continue
            if any(casa(n, norm(autor)) for n in nomes):
                chave = (d, hora, corpo[:60])
                if chave not in vistas:
                    vistas.add(chave)
                    msgs.append((nome_arq, d, hora, autor.strip(), corpo))
            elif any(casa(n, norm(corpo), titulo=True) for n in nomes):
                marcada.append((nome_arq, d, hora, autor.strip(), corpo))

    def quando(x):
        d = x[1] if re.match(r'\d\d/\d\d', x[1] or '') else '00/00'
        return (*com_ano(d[3:5], d[0:2]), x[2])
    msgs.sort(key=quando)
    marcada.sort(key=quando)
    if not msgs:
        P('Nenhuma mensagem com esse nome de autor nos arquivos das leituras (tente o nome do Discord exato, ou um pedaço).')
    else:
        P(f'{len(msgs)} mensagem(ns) dela; a 1ª em {msgs[0][1]} {msgs[0][2]} ({msgs[0][0]}); a última em {msgs[-1][1]} {msgs[-1][2]} ({msgs[-1][0]}). Pela data:')
        for a, d, h, au, c in msgs:
            P(f'- {d} {h} · {a}: ' + ' / '.join(x for x in c.splitlines() if x.strip())[:3000])
    if marcada:
        P(f'\nMarcada por outros ({len(marcada)}):')
        for a, d, h, au, c in marcada[-30:]:
            P(f'- {d} {h} · {au} ({a}): ' + ' / '.join(x for x in c.splitlines() if x.strip())[:300])

    # 4. o que falta
    P('\n## 4. O QUE FALTA (os assuntos; ★ = a prioridade do aluno, 21/12: o hook visual, a mineração, copiar 100% ou mudar, o vídeo congruente e as contas do Muse; e, desde 22/12, o dinheiro na copy do Face e a automação de DM; e, desde 25/12, a legenda do post e o texto do comentário fixado; pista por palavras na conversa salva e no que ela escreveu no Discord)\n')
    # Só o que a pessoa falou (21/12/2026, o furo achado no pente fino das travas: as nossas perguntas, as SUGERIDO e as
    # ENVIADO, contavam como "já tocou", e o 2h1 não cobrava o assunto perguntado e nunca respondido): das seções do
    # CONTATOS, só as linhas de "Recebido" e as falas da pessoa dentro das conversas coladas (depois do cabeçalho dela,
    # até o próximo cabeçalho de outra pessoa); fora as SUGERIDO, as ENVIADO, os "Enviado" e as falas do aluno.
    def so_dela(secao):
        saida, bloco, autor_dela, em_sug = [], False, False, False
        cab = re.compile(r'^\s*(\d+\.\s+)?(?P<n>[^—\n]{2,60}?)\s*(\[[^\]]*\])?,?\s*—\s*(\d{2}/\d{2}|ontem|hoje|\d{1,2}:\d{2})', re.I)
        for l in secao.split('\n'):
            ln = norm(l)
            if l.startswith('```'):
                bloco = not bloco
                if bloco:
                    autor_dela = False
                continue
            if bloco:
                if em_sug:
                    continue
                m = cab.match(l)
                if m:
                    autor_dela = any(casa(n, norm(m.group('n')).strip()) for n in nomes) and 'guilherme' not in norm(m.group('n'))
                    continue
                if autor_dela:
                    saida.append(l)
                continue
            em_sug = bool(re.match(r'\s*- \*\*(sugerid|enviad|por que|o que o aluno|\(~)', ln)) or ln.startswith('## sugerido') or ln.startswith('## enviado')
            if re.match(r'\s*- \*\*recebid', ln):
                saida.append(l)
        return '\n'.join(saida)
    falas = '\n'.join(so_dela(x) for x in sec) + '\n' + '\n'.join(c for *_, c in msgs)
    linhas = [norm(l) for l in falas.split('\n') if l.strip()]
    # O 4 (22/12/2026) só conta a resposta dela nas nossas DMs, sem as linhas com "?": no Discord, a pista pegava a
    # pergunta dela ("falar de dinheiro… faz cair a conta??"), a citação de outra pessoa e "o funil promete" (a Lívia, o
    # Chefinho, o joao e o Yago apareciam como "já tocou" sem ter respondido).
    linhas_dm = [norm(l) for l in '\n'.join(so_dela(x) for x in sec).split('\n') if l.strip()]
    # 23/12/2026, o 4º pente fino: a resposta já registrada com o número do assunto no "Recebido (HHhMM, …; o ★ 14)" dava
    # "NADA AINDA" quando a fala não tinha a palavra da pista ("coloco a automação" do Ricardo Júnior; o Lucas Dusi, o Baran e
    # o Marcus no 12). O número que eu escrevi ao salvar conta como já tocado.
    marcados = set()
    for l in '\n'.join(so_dela(x) for x in sec).split('\n'):
        cab_r = re.match(r'\s*- \*\*Recebid\w* \((.*?)\)?:\*\*', l)
        for grupo in re.findall(r'(?:;|,|e) os? (?:★ )?((?:2n|9b|\d{1,2})(?:(?:, | e )(?:o )?(?:★ )?(?:2n|9b|\d{1,2})\b)*)(?=[;,)]|$| e )', cab_r.group(1)) if cab_r else []:
            marcados.update(re.findall(r'2n|9b|\d{1,2}', grupo))
    leg = tabela_legenda(com, nomes); ini_4 = len(out)
    for nome_a, pad in ASSUNTOS:
        so_dm = nome_a.startswith(('4.', '14.', '15.', '16.', '17.', '18.', '19.', '20.', '9.', '9b.'))
        base = linhas_dm if so_dm else linhas
        n = sum(1 for l in base if re.search(pad, l) and not (so_dm and '?' in l))
        if not n and nome_a.split('.', 1)[0] in marcados:
            n = 1
        num = nome_a.split('.', 1)[0]
        if num in leg:
            n = max(n, 1) if leg[num] else 0
        # 30/12/2026 ~02h25 (o aluno: "Toda vez vc erra e esquece"): nos assuntos contados só pela DM, a ficha dizia "NADA AINDA" para o que a
        # pessoa já tinha escrito no Discord ou no grupo (o Caio1094, 03/12: "Eu crio com avatar 3 e 6"), e eu perguntava de novo. A conta
        # da DM fica como está; o que ela disse fora da DM aparece aqui embaixo, com a data.
        fora = []
        if so_dm and not n:
            for _, d_f, h_f, _, c_f in msgs:
                for l_f in c_f.splitlines():
                    if l_f.strip() and '?' not in l_f and not l_f.lstrip().startswith('>') and 'respondendo a:' not in l_f and re.search(pad, norm(l_f)):
                        fora.append(f'{d_f} {h_f}: "{l_f.strip()[:180]}"')
        P(f'- {"★ " if nome_a.startswith(PRIORIDADE) else ""}{"já tocou" if n else "NADA AINDA NA DM" if fora else "NADA AINDA"} ({n}) · {nome_a}')
        if fora:
            P(f'  → JÁ FALOU DISSO NO DISCORD OU NO GRUPO ({len(fora)}): ' + ' | '.join(fora[-4:]))
    # 31/12/2026 ~16h14: o foco de agora, na ordem, em cima da lista (o foco.py; o 2h10 do CONTATOS)
    falta_foco = foco.faltando(out[ini_4:])
    out.insert(ini_4, '**O FOCO AGORA, na ordem (perguntar destes primeiro, um por volta), o que falta com esta pessoa:** ' + ('; '.join(f'{p}º, {n}' for p, n in falta_foco) or 'nada, os 6 já tocados: ler o que ela disse antes de voltar neles') + '.\n')
    ja_m, falta_m = foco.macetes(linhas)
    if ja_m or falta_m:
        out.insert(ini_4 + 1, '**O AVATAR 3 com esta pessoa (ela fala do HeyGen: esta pergunta vem primeiro, o 2h10):** já tocou em: ' + ('; '.join(ja_m) or 'nada') + '. **Falta:** ' + ('; '.join(falta_m) or 'nada: ler as falas dela e aprofundar') + '.\n')
    i = com.find('O QUE FALTA, POR ASSUNTO')
    if i >= 0:
        P('\nNo "O QUE FALTA, POR ASSUNTO" do COMUNIDADE, as linhas com a pessoa:')
        bloco = com[i:i + 40000]
        for l in bloco.split('\n'):
            if any(n in norm(l) for n in nomes):
                P('- ' + l.strip()[:600])

    os.makedirs(PASTA, exist_ok=True)
    arq = os.path.join(PASTA, slug(principal) + '.md')
    open(arq, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    marcas = json.load(open(MARCAS)) if os.path.exists(MARCAS) else {}
    # guarda as outras marcas da pessoa (a dos áudios, 20/12: rodar a ficha de novo apagava o achar_audios.py e travava à toa;
    # a marca velha não engana, porque o conferir_volta.py confere a hora dela contra a última conversa salva)
    marcas[slug(principal)] = {**marcas.get(slug(principal), {}), 'nomes': nomes, 'impressao': impressao(nomes)}
    json.dump(marcas, open(MARCAS, 'w'), ensure_ascii=False, indent=1)

    # na tela, o resumo
    print(f'FICHA: {arq} ({len(out)} linhas). LER INTEIRA antes de sugerir.')
    if sec:
        cab = sec[-1].split('\n', 1)[0][3:].strip()
        corpo = [l for l in sec[-1].split('\n')[1:] if l.strip()]
        print(f'\n1. ÚLTIMA CONVERSA SALVA ({len(sec)} seções): {cab[:300]}')
        print('   o fim dela:')
        for l in corpo[-8:]:
            print('   | ' + l[:300])
    else:
        print('\n1. NENHUMA CONVERSA SALVA com esse nome no CONTATOS.')
        for x in dict.fromkeys(y for n in sys.argv[1:] for y in parecidos(n)):
            print(f'   PODE SER {x}: conferir pelo @ antes de tratar como pessoa nova.')
    if sec and repetido(nomes, sec):
        print(f'   NOME REPETIDO: as conversas são de {", ".join(repetido(nomes, sec))}. Ler só as da pessoa certa.')
    print(f'\n2. FATOS e QUADRO: {sum(1 for l in out if l.startswith(("- FATOS", "- QUADRO")))} linha(s) (na ficha).')
    print(f'\n3. DISCORD: {len(msgs)} mensagem(ns) dela' + (f'; a última {msgs[-1][1]} {msgs[-1][2]}: ' + ' / '.join(msgs[-1][4].splitlines())[:250] if msgs else '') + f'; marcada {len(marcada)} vez(es).')
    print('\n4. O QUE FALTA:')
    i4 = next(k for k, l in enumerate(out) if l.lstrip().startswith('## 4. O QUE FALTA'))
    for l in out[i4 + 1:]:
        if (l.startswith('- ') and ('NADA AINDA' in l or 'já tocou' in l)) or l.startswith('  → JÁ FALOU'):
            print('   ' + l)


if __name__ == '__main__':
    main()
