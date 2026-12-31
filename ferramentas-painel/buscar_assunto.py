#!/usr/bin/env python3
"""O assunto da conversa, procurado em tudo (24/12/2026; o aluno: "meu medo eh vc nao ler tudo, e deixar passar coisas
importantes que servem pra conversa que to mandando").

A ficha_aluno.py junta o que é DA PESSOA. Esta junta o que serve para a conversa e está em OUTRO lugar: o que os outros
alunos contaram do mesmo assunto, o que o aluno já decidiu e o que os professores disseram.

Uso (depois de salvar o RECEBIDO e de rodar a ficha):
  python3 -I ferramentas-painel/buscar_assunto.py "<nome>" <arquivo da conversa colada ou da transcrição> [<outro arquivo> ...] [--saida PASTA]

O que faz:
  1. separa cada fala da pessoa no arquivo (com a nossa pergunta logo antes, que diz do que ela está falando);
  2. procura cada uma, pelas palavras (as raras pesam mais) e pelo assunto (os 14 da ficha e os do dia a dia), em: todas as
     seções do CONTATOS, as DMs originais, o FATOS, o COMUNIDADE (com o quadro vivo), o PLANO-MVM, as LICOES, todas as leituras
     do Discord e do grupo do WhatsApp e as aulas (TRANSCRICOES);
  3. grava os trechos em assunto-<nome>.md: os dos alunos, os do nosso projeto e os dos professores, cada um com a origem;
     e, em 1 linha cada, os que sobraram, para nada sumir sem eu saber que existe.

A trava: o arquivo leva um código em 2 partes (no meio e no fim). O conferir_volta.py só passa com --assunto <código>, e o
código muda quando entra fala nova da pessoa.
"""
import glob
import hashlib
import json
import math
import os
import re
import sys

RAIZ = os.path.abspath(os.environ.get('NORA_RAIZ_TESTE') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import conferir_volta as V  # noqa: E402
import ficha_aluno as F  # noqa: E402

V.RAIZ = F.RAIZ = RAIZ
MARCA = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.assunto.json')
PROFS = ('gustavo alves', 'luigi constantino', 'iorhan', 'kobata', 'victor theotonio', 'adonias dantas', 'ju santos',
         'kadu sousa', 'pedro franchin', 'thamires ribeiro')

# Os assuntos do dia a dia, além dos 14 da ficha: dois jeitos de falar da mesma coisa que não têm palavra em comum.
TEMAS = [(n.split('(')[0].strip(), p) for n, p in F.ASSUNTOS if not n.startswith(('10.', '11.', '7.'))] + [
    ('copiar igual ou mudar a copy', r'copia\w* (100|igual|tudo)|igual ao viral|igual igual|copy (do|de) viral|modela(r|ndo|gem|m)\b|top creator|mesmas? copys?|varia\w* (a|na) copy'),
    ('quando desistir ou insistir', r'insist|desist|descart|gaveta|larg(o|a|uei|ar) (a|essa|o) (conta|pagina|perfil|avatar)|nao vinga|\d+ ?(-|a) ?\d+ videos|(uns|foram|com|depois de) \d+ videos|quantos videos|tracao|1 semana eu ja troco'),
    ('trocar o avatar', r'(troc|mud)\w* (de |o |a |do |da |meu |minha )?(avatar|skin)|avatar nov|skin (nova|antiga)|apeg'),
    ('conta nova que viraliza', r'contas? nov\w+.{0,40}(viral|melhor|bomba|entreg|pega)|subo uma nova|sobe uma (conta|nova)|abrir outra|conta do zero'),
    ('proxy, IP e aparelho', r'prox(y|ies)|\bisp\b|scamal|ipqual|residencial|geelark|mesmo ip|\bwifi\b|dolphin|adspower|multilogin'),
    ('restrição, queda e contestação', r'restri|suspens|desativ|contest|recorr|derrub|(pagina|conta|perfil|perfis|paginas)\w* .{0,25}cai|cai\w* .{0,25}(pagina|conta|perfil)|shadow|banid|bloque|voltou'
     # 28/12/2026, a Juliana Kli: "minhas paginas perderam a recomendacao e 2 perfis foram de F" não casava com nada
     r'|recomendac(ao|oes)|nao autentic|\b(foi|foram|vai|ir) de f\b|perd\w+ .{0,20}(paginas?|perfi[ls]|perfis|contas?)\b'),
    ('as views caíram', r'(views?|alcance|entrega|visualiza\w*)\b.{0,30}\b(cai|caiu|cair|cairam|caem|caindo|despenc\w*|baix\w*|diminu\w*|morre\w*)\b|\b(cai|caiu|cair|cairam|caem|caindo|queda)\b.{0,30}(views?|alcance|entrega)|flop'),
    ('postar na mão ou por ferramenta', r'extens(ao|oes)|agenda\w*|na mao|automatiz\w* (os )?post|business suite|buffer|postagem auto|publer|postiz'),
    ('a automação ligada ou desligada', r'automa(cao|coes|tic\w*)\b.{0,45}(ativ|ligad|deslig|\bdm\b|direct|coment|face|pagina|meta|insta|mensag)|(ativ\w*|ligad\w*|deslig\w*|sem|tem|uso|usa|usar|com|configur\w*|disparar) .{0,14}automa(cao|coes|tic)'),
    ('a resposta pública no comentário', r'(respond|respost)\w* .{0,30}(comentario|publico)|comentario .{0,30}respond|sem responder'),
    ('conta de HeyGen', r'heygen|hey gen|avatar 3|avatar iii|avatar 4'),
    ('Flow, créditos e Gmail', r'\bflow\b|lower priority|ultra|\bgmails?\b|omni|\bveo\b|creditos?'),
    ('limite do Muse', r'limite (do|no) muse|muse.{0,30}(limite|trav|indispon|nao disponivel)|takes? por conta|servico de video'),
    ('qualidade da imagem e do vídeo', r'360p|720p|1080|4k\b|upscal|sharpen|\bflash\b|realis|qualidade|nitid|cara de ia'),
    # 30/12/2026, o Adão Gomes: "Só clonar voz de pessoa real" não casava com nada
    ('a voz do avatar', r'clon\w* .{0,20}\bvoz|\bvoz(es)?\b .{0,25}(clon|real|robotic|pront|espelh|avatar|flow|muse|heygen)|espelh\w* .{0,12}\bvoz|voice (mirror|clon|changer)|eleven ?labs|fusion ?voice'),
    ('retenção e gancho', r'reten|gancho|\bhook|3 ?s(eg)?\b|swipe|pular|assistind'),
    ('quantos vídeos por dia e a hora', r'videos? (por|no|ao) dia|\d+ por dia|horario|\b\d{1,2}h da|de manha|madrugada|constancia|intervalo|de \d+ em \d+ ?h|a cada \d+ ?h'),
    # 28/12/2026, o marcos costa: "signo irmaooo" (do que falam as copys que mais vendem) nao casava com nada
    ('do que a copy fala (signo, parente, letras do nome)', r'\bsignos?\b|zodiac|astrolog|numerolog|parente (que|no)|familia no ceu|letras do nome|\bloteria\b|lottery'),
    ('funil, VSL e checkout', r'funil|\bvsl|checkout|love read|manifest|soulmate|life path|abundance|quiz|risely|upsell'),
    ('cliques por venda', r'cliques? .{0,20}(venda|por)|venda .{0,25}cliques?|convers(ao|ão|oes)|converte'),
    ('primeira venda e resultado', r'(primeira|1a|1ª|primeiras) venda|comec\w* (a )?vend|vendeu|vendas? (no|em|num) (dia|mes)|bateu .{0,12}\d+k'),
    ('avatar homem, mulher, idade', r'avatar .{0,20}(homem|mulher|velh|nov[ao]|idos|jovem|bonit|comum)|homem no|mulher no'),
    ('país do público', r'\beua\b|\bindia\b|\busa\b|gringo|pais(es)?\b|publico americano|restricao de pais'),
    ('engajamento curto antes de vender', r'engajament|video curto|copy curta|\b(15|20|30) ?s(eg|egundos)?\b|so de view|video de view'),
    ('saque e pagamento', r'\bsaque|\bpix\b|payout|appyon pay|\bcnpj|imposto|receber (o|a|em)'),
    ('repulsa, ritual e objeto do hook', r'nojent|repuls|aranha|sapo|\bsal\b|vinho|ritual|vela|tesoura|chave|pendulo|baralho|cartas?\b'),
    ('conteúdo original', r'nao original|original\w*|conteudo repetid|reutiliz|metadad|fusion ?z|hash'),
    ('verificação', r'verificac|selfie|documento|telefone|\bsms\b'),
    ('Claude e automação da produção', r'\bclaude\b|focus hub|automatiz\w* (a|uma|parte|tudo)|script|codex|chatgpt|\bgpt\b'),
]
TEMAS = [(n, re.compile(p)) for n, p in TEMAS]
CURTAS = {'dm', 'ip', 'ia', 'ig', 'cta', 'vsl', 'isp', 'vpn', 'bio', 'gpt', 'api', 'sms', 'pix', 'eua', 'uk', 'pov', 'ugc', 'ads'}
VAZIAS = V.PARADAS | set('''mano irmao irma cara vdd verdade acho tipo assim agora mesmo msm fica ficou ficar deixa deixo deixar deu dando
nada algo alguma algum alguem outro outra outros outras sempre nunca bom boa melhor pior muita muitas poucos pouco pouca foda massa show
bora aqui acabei ideia parte falou falo falar fala falei disse conta contas video videos opa salve tudo certo blz beleza pessoa pessoas
usar uso usando usa usei saber sabe quero querendo coloco colocar coloca colocou comecar comecou comecando tinha tenho temos fosse
tambem porque pq vezes gente vcs voces nossa nosso obrigado valeu tranquilo entendi tendi bem bastante demais primeiro ultimo
semana hora horas minuto dias meses mes ano hoje amanha noite tarde manha teste testar testando vendo olha olhar achei postar posto
postei postando depende depender dependendo demora demorou demorar demoraram demorando primeiros primeiras ultimos cabeca numero sendo
resposta respondi respondeu perguntei pergunta duvida interessante legal certeza problema perfil perfis pagina paginas estou estava estao sendo seja mandar mandei manda mando pegar pego pega peguei tirar'''.split())


def palavras(s):
    out = set()
    for w in re.findall(r'[a-z0-9]+', F.norm(s)):
        if w in VAZIAS:
            continue
        if w in CURTAS or re.fullmatch(r'\d{3,4}p|\d+k', w):
            out.add(w)
        elif len(w) >= 4 and not w.isdigit():
            out.add(w[:5])
    return out


def pedacos(txt, alvo=520):
    """A linha comprida (o quadro vivo, o FATOS) em pedaços de ~500 letras, cortada no fim das frases."""
    if len(txt) <= alvo * 1.5:
        return [txt]
    ps = re.split(r'\s+(?=\*\*[OA] [A-ZÀ-Ý][^*]{2,60}\()', txt)  # o quadro vivo: cada pessoa ("**O Baran (DM, …") é um pedaço
    if len(ps) > 1:
        return [y for x in ps for y in pedacos(x, alvo)]
    fr, out, atual = re.split(r'(?<=[.;?!])\s+', txt), [], ''
    for f in fr:
        if atual and len(atual) + len(f) > alvo:
            out.append(atual)
            atual = f
        else:
            atual = (atual + ' ' + f).strip()
    if atual:
        out.append(atual)
    return out


def blocos_da_conversa(texto):
    """[(autor, hora, texto)] de uma conversa colada do Discord ou de um .md do claude.ai, na ordem."""
    out = []
    for l in texto.split('\n'):
        s = l.strip()
        m = V.CAB_CLAUDE.match(s) or V.CAB_COLADO.match(s)
        if m:
            a, h = (m.group(2), m.group(1)) if m.re is V.CAB_CLAUDE else (m.group(1), m.group(2))
            a = re.sub(r'^\d+\.\s+', '', a).strip()
            if out and out[-1][0] == a and out[-1][1] == h:
                continue
            out.append([a, h, []])
            continue
        if not s or s.startswith(('#', '```')) or re.match(r'^\d+\.\s*(\[mvm\],?)?\s*$', s, re.I) or not out:
            continue
        s = re.sub(r'^\d+\.\s+', '', s)
        if F.norm(s).strip() == F.norm(re.sub(r'\[[^\]]*\],?', '', out[-1][0])).strip():  # o rodapé: o nome sozinho
            out.append(['(rodapé)', '', []])
            continue
        out[-1][2].append(s)
    return [(a, h, ' / '.join(t)) for a, h, t in out if t and a != '(rodapé)']


def dono(titulo):
    t = re.sub(r'^## (RECEBIDO|SUGERIDO|ENVIADO)[^(]*\(', '', titulo)
    m = re.search(r'; (?:(?:DM|a DM|a volta|volta|resposta) (?:ao|à|a) )?(?:o |a )?([A-ZÀ-Ý@][^(;,]{1,40}|th|briza|joao|dudupm|marcos costa|victor rhea)', t)
    return (m.group(1).strip() if m else ''), (re.search(r'(\d\d/\d\d)(?:/\d{4})?', titulo) or [None, ''])[1]


def lidos(rel):
    """Os trechos de 1 arquivo: [grupo, origem, quem, dia, texto, título da seção]; de todas as pessoas."""
    U, c, b = [], os.path.join(RAIZ, rel), os.path.basename(rel)
    tx = open(c, encoding='utf-8', errors='ignore').read()

    def poe(g, orig, quem, dia, txt, tit=''):
        for p in pedacos(txt.strip()):
            U.append([g, orig, quem, dia, p, tit])

    if b == 'CONTATOS-ALUNOS.md':
        ln = 1
        for sec in re.split(r'(?m)^(?=## )', tx):
            tit = sec.split('\n', 1)[0] if sec.startswith('## ') else ''
            quem, dia = dono(tit) if tit else ('', '')
            nossa = bool(re.match(r'## .*?(SUGERIDO|ENVIADO|NÃO USAR|Rascunho)', tit)) and 'RECEBIDO' not in tit
            cod, bl = False, []
            for i, l in enumerate(sec.split('\n')):
                if l.startswith('```'):
                    if cod and bl and not nossa:
                        for a, h, x in blocos_da_conversa('\n'.join(bl)):
                            if not V.e_o_aluno(a):
                                poe('alunos', f'CONTATOS:{ln + i}', a, dia, x, tit)
                    cod, bl = not cod, []
                elif cod:
                    bl.append(l)
                elif i and l.strip():
                    if nossa and not re.match(r'\s*- \*\*(Recebid|O que (fica|tirar|el[ea]s?))', l):
                        continue
                    if not re.match(r'\s*- \*\*(Enviad|Sugerid|Por que)', l):
                        poe('alunos', f'CONTATOS:{ln + i}', quem, dia, l, tit)
            ln += sec.count('\n')
    elif rel.startswith(('MATERIAIS-DMS-COLADAS', 'MATERIAIS-PRINTS-DMS')):
        md = re.search(r'\d{4}-(\d\d)-(\d\d)', rel)
        dia = f'{md.group(2)}/{md.group(1)}' if md else ''
        if 'transcric' in b.lower():
            quem = re.sub(r'-?(audios?|\d+h\d+|n\d+)', '', os.path.basename(os.path.dirname(rel))[11:]).strip('-').replace('-', ' ')
            for rot, x in V.falas_da_transcricao(tx):
                poe('alunos', rel, quem, dia, x)
        else:
            for a, h, x in blocos_da_conversa(tx):
                if not V.e_o_aluno(a):
                    poe('alunos', rel, a, dia, x)
    elif rel.startswith(('HISTORICO-DISCORD', 'MATERIAIS-GRUPO-WPP')):
        orig = b if 'GRUPO-WPP' not in rel else 'GRUPO DO WHATSAPP ' + os.path.basename(os.path.dirname(rel))
        dia = ''
        for bl in re.split(r'\n(?=\*\*\d\dh\d\d\s·\s|## \d\d/\d\d)', tx):
            if bl.startswith('## '):
                dia = bl[3:8]
                continue
            m = re.match(r'\*\*(\d\dh\d\d)\s·\s([^*]+)\*\*\n(.*)', bl, re.S)
            if m and not V.e_o_aluno(m.group(2)):
                a = F.norm(m.group(2))
                poe('profs' if any(p in a for p in PROFS) else 'alunos', orig, m.group(2).strip(), f'{dia} {m.group(1)}',
                    ' / '.join(x.strip() for x in m.group(3).splitlines() if x.strip()))
    elif rel.startswith('TRANSCRICOES'):
        jan, ini = '', 0
        for i, l in enumerate(tx.split('\n') + [None], 1):
            if l is not None and l.strip() and not l.startswith('#'):
                ini = ini or i
                jan = (jan + ' ' + l.strip()).strip()
            if jan and (l is None or len(jan) > 420):
                poe('profs', f'{b}:{ini}', '', '', jan)
                jan, ini = '', 0
    else:
        for i, l in enumerate(tx.split('\n'), 1):
            if l.startswith('#') or '[Superado' in l[:40] or not l.strip():
                continue
            m = re.search(r'\*\*(.{8,90}?)\*\*', l)
            for k, p in enumerate(pedacos(l.strip())):
                poe('nosso', f'{b.split("-")[0].split(".")[0]}:{i}', '', '', p if k == 0 or not m else f'({m.group(1)}) … {p}')
    return [u + [sorted(palavras(u[4])), [k for k, (_, p) in enumerate(TEMAS) if p.search(F.norm(u[4]))]] for u in U]


FONTES = ['CONTATOS-ALUNOS.md', 'MATERIAIS-DMS-COLADAS/**/*.txt', 'MATERIAIS-DMS-COLADAS/**/*.md', 'MATERIAIS-PRINTS-DMS-*/**/*.txt',
          'MATERIAIS-PRINTS-DMS-*/**/*.md', 'FATOS-DO-ALUNO.md', 'COMUNIDADE-E-ESTRATEGIA.md', 'PLANO-MVM-LEGACY-APPYON.md', 'LICOES-ATIVAS.md',
          'CLONE-ATIVO.md', 'FILA-DE-IDEIAS-E-TESTES.md', 'METRICAS-NORA-LEIA.md', 'HISTORICO-DISCORD/*.md', 'MATERIAIS-GRUPO-WPP-APPYON/*/conversa.md',
          'TRANSCRICOES/*.md', 'TRANSCRICOES/*.txt']


def tudo():
    """Todos os arquivos, com o que já foi separado guardado por arquivo (só refaz o que mudou)."""
    eu = hashlib.sha1(open(os.path.abspath(__file__), 'rb').read() + open(F.__file__, 'rb').read()).hexdigest()[:10]
    cp = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.corpus.json')
    try:
        C = json.load(open(cp, encoding='utf-8'))
        C = C if C.get('versao') == eu else {}
    except Exception:
        C = {}
    novo, mudou = {'versao': eu}, False
    for pad in FONTES:
        for c in sorted(glob.glob(os.path.join(RAIZ, pad), recursive=True)):
            rel = os.path.relpath(c, RAIZ)
            if re.search(r'prompt|(^|/)(resumo-|PARA-A-|LEIA)', rel, re.I) and rel != 'METRICAS-NORA-LEIA.md' or rel in novo:
                continue
            h = hashlib.sha1(open(c, 'rb').read()).hexdigest()[:12]
            if rel in C and C[rel][0] == h:
                novo[rel] = C[rel]
            else:
                novo[rel], mudou = [h, lidos(rel)], True
    if mudou or len(novo) != len(C):
        os.makedirs(os.path.dirname(cp), exist_ok=True)
        json.dump(novo, open(cp, 'w', encoding='utf-8'), ensure_ascii=False)
    return novo


def corpus(nomes):
    """Tudo, sem o que é da própria pessoa (está na ficha e na conversa inteira) e sem o repetido."""
    memo, vistos, U = {}, set(), []

    def dela(q, titulo):
        if (q, titulo) not in memo:
            memo[q, titulo] = bool(q) and any(F.casa(n, F.norm(q).strip(), titulo=titulo) for n in nomes)
        return memo[q, titulo]
    C = tudo()
    grande = F.norm(open(os.path.join(RAIZ, 'CONTATOS-ALUNOS.md'), encoding='utf-8').read())
    for rel, v in C.items():
        if rel == 'versao':
            continue
        dm = rel.startswith(('MATERIAIS-DMS', 'MATERIAIS-PRINTS'))
        # o áudio da própria pessoa: o nome vem da pasta, às vezes só o 1º ("larissa-audios-16h44")
        if dm and 'transcri' in rel.lower() and v[1] and any(set(F.norm(v[1][0][2]).split()) <= set(x.split()) and v[1][0][2] for x in nomes):
            continue
        for u in v[1]:
            if dela(u[2], False) or dela(u[5], True):
                continue
            n = F.norm(u[4])
            if len(n) < 12 or n[:160] in vistos or (dm and all(F.norm(x).strip()[:45] in grande for x in u[4].split(' / '))):
                continue
            if u[0] == 'nosso' and any(re.match(r'(\(.{8,90}?\) \.\.\. )?[-* ]*(o |a )?' + re.escape(x) + r'\b', n) for x in nomes):
                continue  # o pedaço do quadro vivo que é da própria pessoa
            vistos.add(n[:160])
            U.append(u)
    return U


def trecho(txt, achadas, tam=340):
    if len(txt) <= tam:
        return txt
    n = [F.norm(x) for x in txt.split(' ')]
    pesos = [1 if any(re.sub(r'[^a-z0-9]', '', w).startswith(a) for a in achadas) else 0 for w in n]
    L = txt.split(' ')
    jan = 55
    melhor = max(range(0, max(1, len(L) - jan + 1)), key=lambda i: sum(pesos[i:i + jan]))
    return ('… ' if melhor else '') + ' '.join(L[melhor:melhor + jan]) + (' …' if melhor + jan < len(L) else '')


class Busca:
    def __init__(self, nomes):
        self.U = corpus(nomes)
        self.pal = [frozenset(u[6]) for u in self.U]
        self.tem = [frozenset(u[7]) for u in self.U]
        N, df, dt = len(self.U), {}, {}
        for p in self.pal:
            for w in p:
                df[w] = df.get(w, 0) + 1
        for x in self.tem:
            for k in x:
                dt[k] = dt.get(k, 0) + 1
        self.idf = {w: math.log(N / c) for w, c in df.items()}
        self.idt = {k: math.log(N / c) for k, c in dt.items()}
        self.df = df

    def temas(self, s):
        n = F.norm(s)
        return {k for k, (_, p) in enumerate(TEMAS) if p.search(n)}

    def tem_assunto(self, linha):
        return bool(self.temas(linha)) or sum(1 for w in palavras(linha) if self.df.get(w, 0) <= 60) >= 2

    def procura(self, fala, contexto=''):
        """O trecho entra se tem um assunto da fala e mais uma coisa em comum (outro assunto ou uma palavra), ou 2 palavras
        raras, ou 1 raríssima. O contexto (a nossa pergunta e as outras linhas dela) pesa menos."""
        pf, pc = palavras(fala), palavras(contexto)
        tf = self.temas(fala)
        tc = self.temas(contexto) - tf
        res = []
        for i in range(len(self.U)):
            a, t1 = pf & self.pal[i], tf & self.tem[i]
            if not a and not t1:
                continue
            b, t2 = (pc - pf) & self.pal[i], tc & self.tem[i]
            raras = [w for w in a if self.df[w] <= 60]
            if not ((t1 and (len(t1) > 1 or t2 or a or b)) or len(raras) >= 2 or any(self.df[w] <= 12 for w in raras)):
                continue
            s = sum(self.idf[w] for w in a) + .35 * sum(self.idf[w] for w in b) + 1.6 * sum(self.idt[k] for k in t1) + .7 * sum(self.idt[k] for k in t2)
            u = self.U[i]
            s *= 1.15 if u[1].startswith(('CONTATOS', 'MATERIAIS', 'GRUPO', 'FATOS', 'COMUNIDADE')) else 1  # a conversa nossa e a decisão pesam mais
            s *= .7 if u[4].rstrip().endswith('?') and u[0] == 'alunos' else 1  # a pergunta de outro, sem resposta
            res.append((s / (1 + len(self.pal[i]) / 80), i, a | b, t1 | t2))
        res.sort(key=lambda x: -x[0])
        return res, sorted(TEMAS[k][0] for k in tf | tc)


def codigo(nome):
    """O código da conversa (o mesmo do conferir_volta.py): muda quando entra fala nova da pessoa. '' se ela ainda não falou."""
    return V.codigo_da_conversa(nome)


def main():
    a = sys.argv[1:]
    saida = os.path.dirname(os.path.abspath(a[1])) if len(a) > 1 else '.'
    if '--saida' in a:
        i = a.index('--saida')
        saida = a[i + 1]
        del a[i:i + 2]
    if len(a) < 2:
        sys.exit(__doc__)
    nome, arqs = a[0], a[1:]
    n1 = F.norm(nome).strip()
    marcas = json.load(open(F.MARCAS.replace(F.PASTA, os.path.join(RAIZ, 'ferramentas-painel', 'fichas')), encoding='utf-8')) if os.path.exists(os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.marcas.json')) else {}
    nomes = (marcas.get(F.slug(nome)) or {}).get('nomes') or [n1]
    falas = []
    for f in arqs:
        tx = open(f, encoding='utf-8').read()
        if 'transcric' in os.path.basename(f).lower():
            for rot, x in V.falas_da_transcricao(tx):
                # a fala comprida do áudio vira linhas (as frases), para cada assunto dela ter a sua busca
                falas.append((rot or 'áudio', ' / '.join(re.split(r'(?<=[.?!])\s+', x.strip('" '))), ''))
            continue
        antes, usada = '', False
        for au, h, t in blocos_da_conversa(tx):
            if V.e_o_aluno(au):
                antes, usada = ((antes if not usada else '') + ' / ' + t).strip(' /')[-500:], False
            elif any(F.casa(n, F.norm(au).strip()) or F.casa(n, V._deacc(au)) for n in nomes):
                usada = True
                m = re.match(r'(.*?)\s*\((?:respondendo|em resposta) a:? ?["“](.+?)["”].*\)\s*$', h)
                falas.append((m.group(1), t, m.group(2)) if m else (re.sub(r' \((respondendo|em resposta).*', '', h), t, antes))
    if not falas:
        sys.exit(f'Nenhuma fala de "{nome}" em {", ".join(arqs)}: confira o nome como está no Discord e o arquivo.')
    M = json.load(open(MARCA, encoding='utf-8')) if os.path.exists(MARCA) else {}
    reg, cod = M.get(F.slug(nome), {}), codigo(nome)
    antigas = set(reg.get('antes', []) if reg.get('conversa') == cod else reg.get('antes', []) + reg.get('agora', []))
    marca = lambda l: hashlib.sha1(F.norm(l).strip().encode()).hexdigest()[:10]
    # 26/12/2026: salvar o RECEBIDO depois da busca muda o código da conversa; se este arquivo é o mesmo da última busca, ela roda de novo
    deste = {marca(l) for f in falas for l in f[1].split(' / ')}
    if deste <= antigas and deste & set(reg.get('agora', [])):
        antigas = set(reg.get('antes', []))
    falas = [(h, ' / '.join(n), x) for h, t_, x in falas for n in [[l for l in t_.split(' / ') if marca(l) not in antigas]] if n]
    if not falas:
        sys.exit('Todas as falas deste arquivo já foram procuradas numa conversa anterior: confira se é o arquivo novo.')
    B = Busca(nomes)
    # Cada linha com assunto próprio é uma busca; as linhas seguidas com os mesmos assuntos andam juntas; o resto da fala e a
    # nossa pergunta são o contexto. A linha curta ("Usa", "tipo uns 3") anda com a de antes; a fala sem nenhuma linha com
    # assunto ("depende a conta") entra inteira, com a pergunta que ela respondeu.
    buscas = []
    for h, t_, antes in falas:
        ls, grupos = t_.split(' / '), []
        for l in ls:
            if l.startswith('[') or not B.tem_assunto(l):
                continue
            k = B.temas(l)
            g = next((g for g in grupos if k and (k <= g[0] or g[0] <= k)), None) or (grupos[-1] if grupos and len(l.split()) <= 3 else None)
            if g:
                g[0] |= k
                g[1].append(l)
            else:
                grupos.append([set(k), [l]])
        if not grupos:
            grupos = [[set(), [x for x in ls if not x.startswith('[')] or ls]]
        for k, g in grupos:
            fala, resto_ = ' / '.join(g), ' / '.join(x for x in ls if x not in g)
            ant = buscas[-1] if buscas else None
            if ant and ant[2] == antes and (len(fala.split()) <= 3 or not k or k <= ant[4]):
                ant[1] += ' / ' + fala
                ant[4] |= k
                continue
            buscas.append([h, fala, antes, (antes + ' / ' + resto_).strip(' /'), set(k)])
    out, usados, total = [], set(), 0
    P = out.append
    P(f'# O assunto da conversa com {nome}, procurado em tudo ({len(B.U):,} trechos de outras pessoas, do projeto e das aulas)\n')
    P('Para ler inteiro antes de sugerir a volta. O que é da própria pessoa está na ficha e na conversa inteira.\n')
    tetos = (9, 5, 3) if len(buscas) <= 2 else (7, 4, 2) if len(buscas) <= 4 else (5, 3, 2)
    sobra = 24 if len(buscas) <= 2 else 14
    for h, fala, antes, ctx, _ in buscas:
        res, temas = B.procura(fala, ctx)
        P(f'\n## {h}: "{fala[:420]}"')
        if antes:
            P(f'(a nossa pergunta antes: "{antes[-260:]}")')
        P(f'Assuntos: {", ".join(temas) or "nenhum da lista"}')
        if not res:
            P('Nada sobre isso nos outros lugares.')
            continue
        resto = []
        for g, tit, teto in (('alunos', 'O que outros alunos contaram', tetos[0]), ('nosso', 'O que já está no projeto (o FATOS, o quadro vivo, o PLANO-MVM, a FILA, as lições)', tetos[1]), ('profs', 'O que os professores disseram', tetos[2])):
            por, n = {}, 0
            do_g = [r for r in res if B.U[r[1]][0] == g]
            cg = do_g[0][0] * .4 if do_g else 0
            linhas = []
            for s, i, ach, t in do_g:
                _, orig, quem, dia, txt = B.U[i][:5]
                if s < cg and n >= teto - 1:
                    break
                q = F.norm(quem) or orig
                if i in usados:
                    continue
                if n >= teto or por.get(q, 0) >= 2:
                    resto.append((s, i))
                    continue
                por[q] = por.get(q, 0) + 1
                n += 1
                usados.add(i)
                linhas.append(f'- {("**" + quem + "**, ") if quem else ""}{dia + ", " if dia else ""}{orig}: {trecho(txt, ach)}')
            if linhas:
                P(f'\n{tit}:')
                out.extend(linhas)
                total += n
        resto.sort(reverse=True)
        # 28/12/2026: com o ★ 17 novo, a busca da DM automática passou de 500 trechos e a dica do Ricardo Júnior ("só a DM") ficou
        # abaixo das 24 linhas; no assunto grande, 20 linhas a mais.
        lim = sobra + 20 if len(resto) > 300 else sobra
        # 31/12/2026: a dica do Ricardo Júnior sumiu de novo, porque 25 das 68 linhas eram do COMUNIDADE, que repete o que já está na
        # conversa de cada um. No assunto grande, cada documento nosso tem no máximo 8 linhas e cada pessoa, 2; o resto da lista é de
        # quem ainda não apareceu.
        if len(resto) > 300:
            por, fica, sai = {}, [], []
            for r in resto:
                q = F.norm(B.U[r[1]][2]) or B.U[r[1]][1].split(':')[0]
                por[q] = por.get(q, 0) + 1
                (fica if por[q] <= (2 if B.U[r[1]][2] else 8) else sai).append(r)
            resto = fica + sai
        if resto:
            P(f'\nTambém tocam no assunto ({len(resto)}; os {min(len(resto), lim)} mais próximos, em 1 linha):')
            for s, i in resto[:lim]:
                _, orig, quem, dia, txt = B.U[i][:5]
                P(f'  · {quem + ", " if quem else ""}{dia + ", " if dia else ""}{orig}: {re.sub(chr(92) + "s+", " ", txt)[:160]}')
    c = hashlib.sha1(('assunto' + cod + '\n'.join(f[1] for f in falas)).encode()).hexdigest()[:6]
    meio = next((k for k in range(len(out) // 2, len(out)) if out[k].startswith(('- ', '  · '))), len(out) // 2)
    out.insert(meio, f'[CÓDIGO DO ASSUNTO, parte 1 de 2: {c[:3]}]')
    P(f'\n[CÓDIGO DO ASSUNTO, parte 2 de 2: {c[3:]}] (a volta passa com --assunto <parte1><parte2>)')
    os.makedirs(saida, exist_ok=True)
    arq = os.path.join(saida, f'assunto-{F.slug(nome)}.md')
    open(arq, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    M[F.slug(nome)] = {'conversa': cod, 'codigo': c, 'antes': sorted(antigas), 'agora': sorted({marca(l) for f in falas for l in f[1].split(' / ')})}
    os.makedirs(os.path.dirname(MARCA), exist_ok=True)
    json.dump(M, open(MARCA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'ASSUNTO: {len(buscas)} assunto(s) nas falas de {nome}, {len(B.U):,} trechos procurados, {total} para ler → {arq} ({os.path.getsize(arq) // 1000} KB). LER INTEIRO com o Read.')


if __name__ == '__main__':
    main()
