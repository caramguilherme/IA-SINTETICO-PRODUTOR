#!/usr/bin/env python3
"""A trava da volta a um aluno (15/12/2026; o aluno: "se eu to mandando a conversa com ela, nem que seja um trecho, vc precisa ler a
conversa toda com a aluna, que vc ja tem salvo, pra me sugerir a resposta. senao vou ficar falando, perguntando, coisas que ja foram
respondidas.. consegue por regra e trava pra isso tb?"; a regra do método do `CONTATOS-ALUNOS.md`, item 2f).

O que faz, antes de eu sugerir qualquer volta:
  1. junta TUDO o que está salvo com a pessoa no `CONTATOS-ALUNOS.md` (cada seção com o nome dela no título, e as linhas de outras
     seções que citam o nome) e a linha dela no `FATOS-DO-ALUNO.md`, e grava em TRABALHO/conversa-<nome>.md para eu ler inteiro;
  2. confere cada pergunta da sugestão (as linhas com "?") contra o que já foi dito: as palavras de conteúdo da pergunta (o começo de
     cada uma, para pegar "vende", "vendeu", "vendendo") procuradas linha a linha no que está salvo; a linha que tem metade ou mais
     delas aparece como "talvez já respondida";
  3. para (sai com erro) se alguma pergunta tiver uma linha assim, até eu ler a linha e decidir: tirar a pergunta, ou manter
     dizendo por quê com `--manter "<pergunta>|<motivo>"`.

Uso (da raiz, python3 -I):
  python3 -I ferramentas-painel/conferir_volta.py "<nome como no Discord>" sugestao.txt [--manter "pergunta|motivo"] [--saida PASTA] [--quadro-em-dia "o que entrou no quadro vivo"] [--li <código da conversa>] [--assunto <código do buscar_assunto.py>]
"""
import os, re, sys, unicodedata

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
PARADAS = set('''que qual quais como onde quando porque pra para por pelo pela com sem sobre mais menos muito mt muita isso esse essa
este esta aqui ali voce vc voces ela ele eles elas meu minha seu sua teu tua dos das nos nas uma uns umas tem ter tava estava esta
fazer faz fez sim nao tb tambem ainda ja so entao depois antes hoje ontem dia dias cada todo toda tudo coisa coisas gente kkk kkkk
quer queria pode posso consegue vai vou foi era sao ser seria acha achou'''.split())


def ponto_no_meio(linha):
    """True se a linha junta 2 frases com ponto ("boa, vou fazer igual. no ultimo…"); site, número e reticências não contam."""
    return bool(re.search(r'[^\W_][!?)]?(?<!\.)\. +[^\W_]', linha))


# As perguntas que não se fazem a um aluno do MVM, nem com --manter (o aluno, 15/12/2026 ~16h10: "obvio que sao os horarios de
# brasilia ne kkkk o cara é br, estamos no brasil, vc faz umas perguntas que pelo amor... e eu ja falei isso outra vez"; a 1ª vez
# foi em 13/12, quando ele trocou a pergunta do horário de Brasília do th pela do intervalo). Cada uma: (o padrão, o porquê).
OBVIAS = [
    (r'\b(brasilia|fuso|horario de br|horarios de br|hora de br)', 'o aluno do MVM é brasileiro: o horário que ele diz é o de Brasília'),
    (r'\b(voce e|vc e|e) (br\b|brasileir)', 'o aluno do MVM é brasileiro'),  # 21/12: o \b depois do br, senão 'é brabo' travava
    # O aluno, 15/12/2026 ~17h40: "é bem difícil, né, das pessoas mandar vídeo, mandar foto das avatares que elas rodam… pra
    # ninguém querer copiar… 5% mandou, e olhe lá. E outra, a pessoa já tá respondendo meio curta, meio seca… tenha bom senso".
    (r'\b(me manda|me envia|me passa|me mostra|consegue me mandar|consegue mandar|pode me mandar|manda (um|uma|o|a|os|as|uns))\b.*\b(video|videos|foto|fotos|link|print|avatar)',
     'pedir o vídeo, a foto, o link ou a avatar da pessoa: quase ninguém manda (medo de cópia) e cansa a conversa (o item 2h)'),
    # O aluno, 16/12/2026 ~17h10: "respostas assim, meio que confirmando o que a pessoa ja falou, nao faz sentido pra mim
    # mandar, acho que fica mto cara de IA" (as linhas "boa, entao a verificação nao derruba, anotado" e "e vendo vídeo,
    # curtindo e comentando na mão, faz sentido", que ele tirou da volta ao Kaike).
    (r'\banotad|\bfaz (total |todo )?sentido\b|^\s*(boa|show|ok|beleza|massa|saquei|entendi|caraca|po|ah)\s+(\w+\s+)?(entao|ou seja)\b',
     'linha que só repete ou confirma o que a pessoa disse ("anotado", "faz sentido", "entao X"): soa como IA (o item 2k)'),
    # O aluno, 17/12/2026 ~12h30 (o 11º assunto): "ferramenta do gustavo ja é um flow + muse ne… limite do claude nao preciso
    # saber"; "nao precisa saber o preço que paga por mes, so perguntar qual plano é que a gente ve o valor no site"; "tudo
    # isso entra nas travas".
    (r'\b(quanto|qto|qnt)\b.*\b(paga|pagando|gasta|gastando|custa|sai|investe)\b|\bpreco\b|\bvalor do plano\b|\bpor mes\b.*\b(paga|gasta)',
     'perguntar quanto a pessoa paga: só o nome do plano; o valor a gente vê no site da ferramenta (o 11º assunto)'),
    (r'\b(limite|plano|assinatura)\b.*\bclaude\b|\bclaude\b.*\b(limite|plano|assin|pro|max)\b',
     'perguntar do limite ou do plano do Claude: não entra (o 11º assunto é só imagem e vídeo)'),
    (r'\b(gs focus|focus hub|ferramenta do gustavo)\b.*\b(usa|gera|faz)\b.*\b(flow|muse)\b|\b(flow|muse)\b.*\b(gs focus|focus hub|ferramenta do gustavo)\b.*\?',
     'perguntar se a ferramenta do Gustavo usa o Flow ou o Muse: ela é o Flow + o Muse (só aceita os 2)'),
]

# O 2x (28/12/2026 ~00h19; o aluno: "nao tem que deixar assunto nenhum pra call, temos que perguntar na conversa do discord
# pra termos a resposta do que ele falou salva aqui, no historico"). O erro: "ai a gente ve junto esse avatar 3" na volta ao Marcus.
_VERBO = r'(a gente (ja )?(ve|fala|conversa|olha|resolve)|(te|lhe) (pergunto|explico|conto|mostro|falo)|(me|nos) (explica|conta|mostra|fala|ensina)|(vc|voce) (me |nos )?(explica|conta|mostra|ensina|fala)|deixa(mos)?|guard(o|a|amos)|falamos|conversamos)'
PRA_CALL = (rf'\bcall\b.*\b{_VERBO}\b', rf'\b{_VERBO}\b.*\b(na|pra|para a|pela|nossa) (nossa )?call\b')


def adia_pra_call(linha, anterior=''):
    """True se a linha deixa um assunto para a call, no lugar de perguntar na DM (o 2x). Marcar a call pode."""
    l, a = norm(linha).strip(), norm(anterior).strip()
    if any(re.search(p, l) for p in PRA_CALL):
        return True
    return bool(re.search(r'\bcall\b', a) and re.match(rf'(e )?(ai|la|dai)\b.*\b{_VERBO}\b', l))



def e_o_aluno(nome):
    """21/12/2026 ~13h30 (o furo do Guilherme Garbellotto): o aluno é o "Guilherme" sozinho (o [MVM] e a vírgula já saem no
    cabeçalho); "Guilherme Garbellotto" é outra pessoa. Antes, qualquer nome com "guilherme" contava como o aluno."""
    n = re.sub(r'\[[^\]]*\]', '', nome).strip().strip(',').strip().lower()
    return n in ('guilherme', 'caramguilherme')

def hoje_brt():
    """O dia de hoje em Brasília (23/12/2026, o pente fino): o ambiente roda em UTC e, entre 21h e 0h de Brasília, o
    date.today() já dizia o dia seguinte (a trava dos 14 dias e a do post de 7 dias contavam 1 dia a mais)."""
    return agora_brt().date()


def agora_brt():
    import datetime
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo('America/Sao_Paulo')).replace(tzinfo=None)
    except Exception:
        return datetime.datetime.utcnow() - datetime.timedelta(hours=3)


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9 ]+', ' ', s)


# As siglas e os sinônimos (22/12/2026, o 1 das mudanças aprovadas; o aluno: "e pq a trava nao pegou isso na conversa com
# ele? vc perguntou algo que ele ja havia falado"; "pode fazer"): "dm" tem 2 letras e ficava fora da comparação, e o th tinha
# respondido "tenho os 3 / story / comentario / e dm" (19/12). Cada grupo conta como 1 palavra só, nas 2 pontas.
GRUPOS = {
    '#dm': ['dm', 'dms', 'direct', 'directs', 'mensagem', 'mensagens', 'msg', 'msgs', 'inbox'],
    '#face': ['face', 'facebook', 'fb', 'pagina', 'paginas'],
    '#story': ['story', 'stories', 'storie', 'storys'],
    '#cta': ['cta', 'ctas'],
    '#ig': ['ig', 'insta', 'instagram'],
}
SINONIMO = {w: g for g, ws in GRUPOS.items() for w in ws}


def raizes(frase):
    out = set()
    for w in norm(frase).split():
        if w in SINONIMO:
            out.add(SINONIMO[w])
        elif len(w) >= 4 and w not in PARADAS:
            out.add(w[:4])
    return sorted(out)


def tem_raiz(r, nl):
    if r.startswith('#'):
        return any(re.search(r'\b' + w + r'\b', nl) for w in GRUPOS[r])
    return re.search(r'\b' + r, nl) is not None


def bate_linha(rz, nl):
    """A linha toca a pergunta? Metade ou mais das palavras dela, ou todas as siglas e sinônimos (2 ou mais) juntos."""
    hit = [r for r in rz if tem_raiz(r, nl)]
    canon = [r for r in rz if r.startswith('#')]
    return hit if (len(hit) >= max(1, (len(rz) + 1) // 2) or (len(canon) >= 2 and all(r in hit for r in canon))) else []


def _deacc(s):
    return unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()


CAB_CLAUDE = re.compile(r'^\*\*(\d{1,2}h\d{2}) · (.+?)\*\*\s*$')
CAB_COLADO = re.compile(r'^(?:\d+\.\s+)?(.+?)\s+—\s+((?:ontem|hoje)\b.*|\d{1,2}/\d{1,2}/\d{4}.*|\d{1,2}:\d{2}.*)$', re.I)


def falas_do_texto(texto, nome, nossas=False):
    """As linhas faladas pela pessoa num texto de conversa (o colado do Discord, "Nome — hora"; o .md do claude.ai,
    "**HHhMM · Nome**"), cada uma com a hora do cabeçalho; as do aluno e as de outras pessoas ficam de fora (nossas=True: só as do aluno)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from ficha_aluno import casa
    n = norm(nome).strip()
    saida, dela, hora = [], False, ''
    for l in texto.split('\n'):
        s = l.strip()
        m = CAB_CLAUDE.match(s) or CAB_COLADO.match(s)
        if m:
            hora = m.group(1) if m.re is CAB_CLAUDE else m.group(2)
            autor = m.group(2) if m.re is CAB_CLAUDE else m.group(1)
            # O nome com ponto (22/12, o Lito.Miguelito): o norm() tira o ponto do nome procurado, então o autor é visto
            # também limpo do mesmo jeito; antes, nenhuma fala original dele entrava.
            dela = e_o_aluno(autor) if nossas else (casa(n, _deacc(autor)) or casa(n, norm(autor).strip())) and not e_o_aluno(autor)
            continue
        if re.match(r'^\d+\.\s*(\[mvm\],?)?\s*$', s, re.I) or not s or s.startswith(('#', '```', '> respondendo')):
            continue
        # O rodapé do Discord colado (o nome e o usuário da pessoa, às vezes o status): a fala acaba no nome dela sozinho.
        if norm(s).strip() == n:
            dela = False
            continue
        # O que o claude.ai descreve no .md (a imagem, o áudio, a reação, os itens da descrição) não é fala da pessoa.
        if s.startswith(('Imagem:', 'Áudio:', 'Audio:', '*(rea', 'Captura de tela', 'Texto e números', '- ')):
            continue
        if dela:
            saida.append((hora.strip(), re.sub(r'^\d+\.\s+', '', s)))
    return saida


def falas_da_transcricao(tx):
    """[(rótulo, fala)] de uma transcrição de áudio, em todos os formatos que eu já usei: "> fala", "- **arquivo.ogg**: fala",
    "- **arquivo.ogg (voice-message_11, 26 s):** fala" e "- **Áudio 1 (9 s):** "fala"". 24/12/2026: só os 2 primeiros eram lidos,
    e os áudios da Larissa e do Ricardo Júnior de 23/12 ficavam de fora da conversa inteira (só entrava o meu resumo)."""
    saida, rot = [], ''
    for l in tx.split('\n'):
        s = l.strip()
        m = re.match(r'^- \*\*((?:Áudio|Audio)\b[^*]*?|[^*]+\.(?:ogg|m4a|mp3|opus|wav)[^*]*?):?\*\*(\s*\((?:[^()]|\([^()]*\))*\))?:?\s*(.*)$', s, re.I)
        if m:
            rot = m.group(1).strip()
            if m.group(3) and 'guilherme' not in rot.lower() and not re.match(r'sil[êe]ncio', m.group(3), re.I):
                saida.append((rot + (m.group(2) or ''), m.group(3)))
        elif s.startswith('> '):
            if 'guilherme' not in rot.lower():
                saida.append((rot, s[2:]))
        elif s.startswith('#') or (s.startswith('**') and s.endswith((':', '**'))):
            rot = s.strip('#* :')
    return saida


def falas_originais(nome):
    """As falas da própria pessoa nos arquivos originais das DMs (22/12/2026, o 4 das mudanças aprovadas: "a fala original
    entra na conversa inteira"): os colados e os .md do claude.ai em MATERIAIS-DMS-COLADAS/ e MATERIAIS-PRINTS-DMS-*/ com o
    nome dela no caminho, e as transcrições dos áudios dela; não só os meus resumos do CONTATOS."""
    slug = re.sub(r'[^a-z0-9]+', '-', norm(nome)).strip('-')
    if not slug:
        return []
    # O 1º nome também (os colados do Thales Cruz se chamam "thales-b", "thales-c"…), com 4 letras ou mais; a fala segue
    # filtrada pelo autor (o casa do falas_do_texto), então o arquivo de outra pessoa com o mesmo 1º nome não traz nada.
    # E o sobrenome (os do Guilherme Garbellotto se chamam "garbellotto-b"…): cada parte do nome com 4 letras ou mais.
    nomes_arq = [slug] + [x for x in slug.split('-') if '-' in slug and len(x) >= 4]
    pad = re.compile(r'(^|[-_/])(' + '|'.join(re.escape(x) for x in nomes_arq) + r')([-_./]|$)')
    import glob
    bases = [os.path.join(RAIZ, 'MATERIAIS-DMS-COLADAS')] + sorted(glob.glob(os.path.join(RAIZ, 'MATERIAIS-PRINTS-DMS-*')))
    linhas = []
    for base in bases:
        for raiz_, _, fs in sorted(os.walk(base)):
            for f in sorted(fs):
                rel = os.path.relpath(os.path.join(raiz_, f), RAIZ)
                rl = rel.lower()
                if not f.endswith(('.md', '.txt')) or 'prompt' in rl or not pad.search(rl[len('materiais-'):]):
                    continue
                try:
                    tx = open(os.path.join(RAIZ, rel), encoding='utf-8').read()
                except Exception:
                    continue
                curto = rel.split('/', 1)[1] if '/' in rel else rel
                if 'transcric' in f.lower():
                    linhas += [f'- [{curto}, {rot}] {s}' if rot else f'- [{curto}] {s}' for rot, s in falas_da_transcricao(tx)]
                for hora, s in falas_do_texto(tx, nome):
                    linhas.append(f'- [{curto}, {hora}] {s}')
    # 23/12/2026 ~12h33 (o aluno: "quando formos responder alunos, etc, vamos tirar dicas e insights/assuntos que tb foram
    # falados no wpp?"): as falas da pessoa no grupo do WhatsApp entram também, para a trava da pergunta repetida pegar o
    # que ela já contou lá. A ficha já lia o grupo; esta trava não.
    for f in sorted(glob.glob(os.path.join(RAIZ, 'MATERIAIS-GRUPO-WPP-APPYON', '*', 'conversa.md'))):
        leitura, dia = os.path.basename(os.path.dirname(f)), ''
        for parte in re.split(r'(?m)^(?=## \d\d/\d\d)', open(f, encoding='utf-8').read()):
            md = re.match(r'## (\d\d/\d\d)', parte)
            dia = md.group(1) if md else dia
            for hora, s in falas_do_texto(parte, nome):
                mm = re.match(r'\[(M\d+)\]\s*(.*)', s)
                ref, s = (', ' + mm.group(1), mm.group(2)) if mm else ('', s)
                # do áudio, só a fala; a descrição que eu fiz da imagem, do vídeo e do documento não é fala da pessoa
                s = re.sub(r'^\[audio [^\]]*\]\s*(\(fala\)\s*)?', '', s)
                if s and not re.match(r'\[(imagem|video|figurinha|documento|nao veio|não veio)', s):
                    linhas.append(f'- [GRUPO DO WHATSAPP, {leitura}, {dia} {hora}{ref}] {s}')
    # A mesma conversa é colada várias vezes (cada continuação repete o começo): cada fala entra 1 vez, a 1ª que aparece.
    vistas, unicas = set(), []
    for l in linhas:
        chave = norm(l.split('] ', 1)[-1]).strip()
        if chave and chave not in vistas:
            vistas.add(chave)
            unicas.append(l)
    return unicas


def texto_das_dms(nome, inteiras):
    """Só o que foi trocado na DM (24/12/2026, o 2t): os arquivos colados com fala da pessoa, inteiros (as 2 pontas), e, das conversas
    antigas, os blocos e as linhas "Recebido" e "Enviado" do CONTATOS; as minhas notas ("O que fica", "Quem é no Discord") ficam fora."""
    slug = re.sub(r'[^a-z0-9]+', '-', norm(nome)).strip('-')
    partes = []
    base = os.path.join(RAIZ, 'MATERIAIS-DMS-COLADAS')
    nomes_arq = [slug] + [x for x in slug.split('-') if '-' in slug and len(x) >= 4]
    pad = re.compile(r'(^|[-_/])(' + '|'.join(re.escape(x) for x in nomes_arq) + r')([-_./]|$)') if slug else None
    for raiz_, _, fs in os.walk(base):
        for f in fs:
            rel = os.path.relpath(os.path.join(raiz_, f), base).lower()
            if pad and f.endswith(('.md', '.txt')) and 'prompt' not in rel and pad.search(rel):
                tx = open(os.path.join(raiz_, f), encoding='utf-8', errors='ignore').read()
                if 'transcric' in f.lower() or falas_do_texto(tx, nome):
                    partes.append(tx)
    for s in inteiras:
        if 'RECEBIDO' in s.split('\n', 1)[0]:
            partes += re.findall(r'```\n(.*?)```', s, re.S)
        partes += [l for l in s.split('\n') if re.match(r'^- \*\*(Recebid|Enviad)', l.strip())]
    return '\n'.join(partes)


def tem_fala(secao):
    # 22/12/2026 (o aluno: "aprovado o 3 e o 4 com as salvaguardas"): uma seção de conversa traz algo da pessoa quando o
    # título diz RECEBIDO ou quando o conteúdo tem a fala dela ("- **Recebido…", "relato de 1 pessoa", "O que fica",
    # "O que tirar", "O que ele/ela contou/respondeu/disse"), venha salva com o título que for (a do #vitórias de 16/12
    # entrou como SUGERIDO); a seção só com a minha sugestão ou com o que o aluno mandou não conta.
    cab = secao.split('\n', 1)[0]
    if not re.match(r'## .*(RECEBIDO|SUGERIDO|ENVIADO)', cab):
        return False
    if 'RECEBIDO' in cab or re.search(r'colad|print|áudio|audio|transcrit', cab, re.I):  # o que o aluno colou ou mandou em print traz a fala
        return True
    return bool(re.search(r'(?m)^- \*\*(Recebid|O que fica|O que tirar|O que el[ea] (contou|respondeu|disse))|relato de 1 pessoa', secao))


def dm_em_lista(nomes):
    """23/12/2026, o furo do patryck_junior: a 1ª DM dele (11/12) estava numa seção com várias DMs, sem o nome no título, e a
    trava dos 14 dias não a via. Devolve (título, data) da última DM à pessoa numa seção SUGERIDO ou ENVIADO de várias
    pessoas (a linha "- **Fulano (…):**" ou "- **Sugerido ao Fulano…"). A seção "## NÃO ENVIADAS" que cita a pessoa
    apaga as de antes: o aluno disse que não mandou."""
    txt = open(os.path.join(RAIZ, 'CONTATOS-ALUNOS.md'), encoding='utf-8').read()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from ficha_aluno import casa
    bate = lambda s: any(casa(norm(n), norm(s), titulo=True) for n in nomes)
    achada = None
    for p in re.split(r'(?m)^(?=## )', txt):
        cab, _, corpo = p.partition('\n')
        if cab.startswith('## NÃO ENVIADAS'):
            if bate(re.sub(r'[,();]', ' . ', corpo.split('\n', 1)[0])):
                achada = None
            continue
        if not re.match(r'## (SUGERIDO|ENVIADO)', cab):
            continue
        d = re.search(r'(\d{2})/(\d{2})/(\d{4})', cab)
        if not d:
            continue
        for l in corpo.split('\n'):
            m = re.match(r'(?:- )?\*\*(?!\d)(?:(?:Sugerido|Enviado) (?:ao|à|a) )?([^(:,*]+)', l)
            if m and bate(m.group(1).strip()):
                achada = (cab, d.groups())
    return achada


def cita_no_meio(nome, l):
    """O nome de 1 palavra citado no meio de uma frase ("tu ve o Baran falando demorou… uns 90 videos"). 24/12/2026: a regra do
    título (o nome só antes de pontuação) deixava de fora 106 de 421 citações de 24 pessoas. O nome seguido de outro com
    maiúscula ("Pedro Ferraz") é outra pessoa."""
    n = unicodedata.normalize('NFKD', re.sub(r'[^\w .]', '', nome)).encode('ascii', 'ignore').decode().strip()
    if not n or ' ' in n:
        return False
    ll = unicodedata.normalize('NFKD', l).encode('ascii', 'ignore').decode()
    return re.search(r'(?<![A-Za-z0-9@/_-])(?i:' + re.escape(n) + r')(?![A-Za-z0-9/_-])(?!\s+(?!DM\b)[A-Z][a-z])', ll) is not None


def secoes_da_pessoa(nome):
    txt = open(os.path.join(RAIZ, 'CONTATOS-ALUNOS.md'), encoding='utf-8').read()
    partes = re.split(r'(?m)^(?=## )', txt)
    n = norm(nome)
    # O nome de 1 palavra (21/12/2026, o joao (Sargento) e o João Chubs juntos na "conversa inteira"): bate como na ficha
    # (o casa do ficha_aluno.py, titulo=True), só o nome seguido de fim, pontuação, parêntese ou etiqueta, nunca de outra palavra.
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from ficha_aluno import casa
    bate = lambda t: casa(n, norm(t), titulo=True)
    inteiras = [p for p in partes if bate(p.split('\n', 1)[0])]
    soltas = []
    for p in partes:
        if p in inteiras:
            continue
        for l in p.split('\n'):
            if bate(l) or (cita_no_meio(nome, l) and not re.match(r'\s*- \*\*(Sugerid|Enviad|Por que)', l)):
                soltas.append(l)
    fatos = [l for l in open(os.path.join(RAIZ, 'FATOS-DO-ALUNO.md'), encoding='utf-8').read().split('\n') if bate(l)]
    return inteiras, soltas, fatos


def codigo_da_conversa(nome, inteiras=None, originais=None):
    """O código de leitura da conversa: sai só das falas da pessoa e muda quando entra fala nova (usado também pelo buscar_assunto.py)."""
    import hashlib
    if inteiras is None:
        inteiras = secoes_da_pessoa(nome)[0]
    if originais is None:
        originais = falas_originais(nome)
    base = '\n\n'.join(p.strip() for p in inteiras if tem_fala(p)) + '\n\n' + '\n'.join(originais)
    return hashlib.sha1(base.encode()).hexdigest()[:9]


DIAS_DISCORD = 7


def discord_da_pessoa(ficha):
    """Tudo o que a pessoa escreveu no Discord, da seção 3 da ficha, 1 vez cada, com a fala citada encurtada (o grupo do WhatsApp já entra na conversa)."""
    if not os.path.exists(ficha):
        return []
    out = []
    for m in re.finditer(r'(?m)^- (\d\d/\d\d \d\dh\d\d) · ([^\n:]*?\.md): (.*)$', open(ficha, encoding='utf-8').read()):
        fala = re.sub(r'(> respondendo a:.{160}).*?(?= / |$)', r'\1…', m.group(3))
        if fala not in [o.split('] ', 1)[1] for o in out[-3:]]:
            out.append(f'- [{m.group(1)}] {fala}')
    return out


DISCORD_GRANDE = 40_000


def leitura_do_discord(nome, ficha, saida, agora, registro, falta):
    """(ok, aviso). 30/12/2026 (o aluno: "e pq a gente le o resumo da conversa com o caio, e nao a conversa toda?"; "precisa ter algo que te obrigue
    sim"): tudo o que a pessoa escreveu no Discord vai num arquivo só, e a volta só passa com ele lido inteiro, pela prova do lido_inteiro.py (o
    registro da sessão), de novo a cada compactação. Só quem escreveu muito (mais de 40 KB: o briza, o Yago…) vale 7 dias, ou até escrever algo novo."""
    import datetime, hashlib, json
    falas = discord_da_pessoa(ficha)
    if not falas:
        return True, 'discord: nada escrito por essa pessoa nas leituras'
    c, chave = hashlib.sha1('\n'.join(falas).encode()).hexdigest()[:9], os.path.basename(ficha)[:-3]
    arq = os.path.join(saida, f'discord-{chave}.md')
    open(arq, 'w', encoding='utf-8').write(f'# Tudo o que {nome} escreveu no Discord ({len(falas)} mensagens)\n\n' + '\n'.join(falas) + '\n')
    try:
        reg = json.load(open(registro, encoding='utf-8'))
    except Exception:
        reg = {}
    f = falta([arq])
    if not f:
        reg[chave] = {'codigo': c, 'quando': agora.isoformat()}
        json.dump(reg, open(registro, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        return True, f'discord: as {len(falas)} mensagens lidas (provado pelo registro da sessão)'
    r, kb = reg.get(chave, {}), os.path.getsize(arq)
    if kb > DISCORD_GRANDE and r.get('codigo') == c and (agora - datetime.datetime.fromisoformat(r['quando'])).days < DIAS_DISCORD:
        return True, f'discord: as {len(falas)} mensagens já lidas em {r["quando"][:16]}, e nada novo desde então'
    return False, f'TRAVA DO DISCORD: leia inteiro, com o Read, tudo o que "{nome}" escreveu no Discord ({max(1, kb // 1000)} KB) e rode de novo. {f[0]}'


def main():
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    nome, sug = a[0], a[1]
    # A trava da ficha (20/12/2026; o aluno: "essas 4 regras ai, quero que vire uma trava, pra vc nao esquecer e nao passar
    # batido"): a volta só passa se a ficha_aluno.py rodou para a pessoa DEPOIS da última mudança das conversas dela no CONTATOS.
    import importlib.util, json
    spec = importlib.util.spec_from_file_location('ficha_aluno', os.path.join(RAIZ, 'ferramentas-painel', 'ficha_aluno.py'))
    fa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fa)
    marcas = json.load(open(fa.MARCAS)) if os.path.exists(fa.MARCAS) else {}
    alvo = fa.norm(nome).strip()
    marca = marcas.get(fa.slug(nome)) or next((m for m in marcas.values() if alvo in m['nomes']), None)
    if not marca:
        sys.exit(f'TRAVA DA FICHA: não há ficha de "{nome}". Rode antes: python3 -I ferramentas-painel/ficha_aluno.py "{nome}" '
                 '(e outros jeitos do nome), leia a ficha inteira (as conversas, os fatos e o quadro, o Discord, o que falta) e rode de novo.')
    # 24/12/2026, a 3ª proteção da troca da ordem: a "1ª conversa" com quem pode ser alguém conhecido que trocou de nome.
    if not fa.secoes(marca['nomes']) and '--pessoa-nova' not in a:
        par = list(dict.fromkeys(y for n in marca['nomes'] for y in fa.parecidos(n)))
        if par:
            sys.exit(f'TRAVA DO NOME: não há conversa com "{nome}", mas pode ser {"; ".join(par)}. Confira pelo @: se for a mesma pessoa, rode a ficha '
                     'com o nome salvo; se for outra, rode de novo com --pessoa-nova "<como conferi>".')
    if fa.impressao(marca['nomes']) != marca['impressao']:
        sys.exit(f'TRAVA DA FICHA: as conversas de "{nome}" no CONTATOS mudaram depois da ficha (a continuação foi salva depois). '
                 f'Rode de novo: python3 -I ferramentas-painel/ficha_aluno.py {" ".join(chr(34) + n + chr(34) for n in marca["nomes"])} e leia a ficha.')
    print(f'ficha de "{nome}" em dia (ferramentas-painel/fichas/{fa.slug(nome)}.md)')
    # A trava dos 14 dias (20/12/2026; o aluno: "se faz mais de 14 dias (2 semanas), pode mandar uma msg de retomada sim"):
    # se a última seção da pessoa no CONTATOS é nossa (SUGERIDO ou ENVIADO, sem RECEBIDO depois) e tem menos de 14 dias,
    # a volta não passa. A data é a do título da seção, ou a de --ultima-nossa dd/mm/aaaa (a conversa colada que termina
    # numa mensagem nossa antiga).
    import datetime
    secs = fa.secoes(marca['nomes'])
    com_dm = any(re.match(r'## (RECEBIDO|SUGERIDO|ENVIADO)', x) for x in secs)  # "PARA MANDAR A PARTIR DE…" não é conversa
    lista = None if com_dm or '--ultima-nossa' in a else dm_em_lista(marca['nomes'])
    if lista:
        cab, (d, mth, y) = lista
        dias = (hoje_brt() - datetime.date(int(y), int(mth), int(d))).days
        if dias < 14:
            sys.exit(f'TRAVA DOS 14 DIAS: já saiu uma DM para "{nome}" há {dias} dia(s), numa seção com várias ({cab[3:120]}), e não há '
                     'resposta salva. Sem resposta, só depois de 14 dias (o item 2 do CONTATOS). Se o aluno disser que não mandou, '
                     'salvar a seção "## NÃO ENVIADAS" com o nome; se a data for outra, --ultima-nossa dd/mm/aaaa.')
        print(f'a última DM é nossa, de {dias} dias atrás, sem resposta: a retomada está liberada (o item 2)')
    if secs:
        cab = secs[-1].split('\n', 1)[0]
        nossa = re.match(r'## (SUGERIDO|ENVIADO)', cab) is not None
        # o furo de 21/12 (o Evair): a seção RECEBIDO da conversa colada que termina numa mensagem NOSSA passava sem a conta
        # dos dias. Agora a conta roda também com --ultima-nossa e quando o último cabeçalho da conversa colada (a que passou
        # pelo achar_audios.py) é do aluno (Guilherme).
        ult_colado = None
        arq = None
        cabs_c = []
        try:
            arq = (marca.get('audios') or {}).get('arquivo')
            if arq and os.path.exists(arq):
                spec_a = importlib.util.spec_from_file_location('achar_audios', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'achar_audios.py'))
                aa = importlib.util.module_from_spec(spec_a); spec_a.loader.exec_module(aa)
                cabs_c, _ = aa.achar(open(arq, encoding='utf-8').read())
                if cabs_c:
                    mlast = cabs_c[-1][1]
                    hd = re.search(r'(\d{1,2})/(\d{1,2})/(\d{4})', mlast.group('hora'))
                    if e_o_aluno(mlast.group('nome')) and hd:
                        ult_colado = hd.groups()
        except Exception:
            ult_colado = None
        # 21/12/2026 (o aluno: "a trava dos 14 dias é pra quem a gente mandou uma msg e nao responderam / se ja teve uma
        # conversa antes, ai pode enviar uma msg sim"): se a pessoa já respondeu alguma vez (um cabeçalho dela na conversa
        # colada, ou uma seção RECEBIDO com a fala dela), a trava não vale.
        ja_conversou = False
        try:
            if arq and os.path.exists(arq) and any(not e_o_aluno(c[1].group('nome')) for c in cabs_c):
                ja_conversou = True
        except Exception:
            pass
        if any(re.match(r'## RECEBIDO', x) and not re.search(r'sem resposta|só a nossa|só a mensagem do aluno', x.split('\n', 1)[0], re.I)
               for x in secs):
            ja_conversou = True
        if ja_conversou and (nossa or '--ultima-nossa' in a or ult_colado):
            print(f'"{nome}" já respondeu antes: a trava dos 14 dias não vale (o item 2, 21/12)')
        elif nossa or '--ultima-nossa' in a or ult_colado:
            if not nossa:
                cab = '## a conversa colada termina numa mensagem nossa'
            if '--ultima-nossa' in a:
                d, mth, y = a[a.index('--ultima-nossa') + 1].split('/')
            elif ult_colado and (not nossa or 'SEM RESPOSTA' in cab):  # a seção "ENVIADO, SEM RESPOSTA" tem a data do dia em que salvei, não a da mensagem
                d, mth, y = ult_colado
            else:
                mm = re.search(r'(\d{2})/(\d{2})/(\d{4})', cab)
                d, mth, y = mm.groups() if mm else ('01', '01', '1970')
            dias = (hoje_brt() - datetime.date(int(y), int(mth), int(d))).days
            if dias < 14:
                sys.exit(f'TRAVA DOS 14 DIAS: a última mensagem com "{nome}" é nossa e tem {dias} dia(s) ({cab[3:120]}). '
                         'Sem resposta, só depois de 14 dias (o item 2 do CONTATOS). Se a conversa colada termina numa mensagem '
                         'nossa mais antiga, rode com --ultima-nossa dd/mm/aaaa.')
            print(f'a última mensagem é nossa, de {dias} dias atrás: a retomada está liberada (mais de 14 dias, o item 2)')
    # A trava dos áudios (20/12/2026; o 2p do CONTATOS): o achar_audios.py rodou na conversa colada depois da última
    # conversa salva, e não há áudio pendente sem transcrição.
    au = marca.get('audios')
    if not au or au.get('conferido_em') != marca['impressao']:
        sys.exit(f'TRAVA DOS ÁUDIOS: a conversa colada de "{nome}" não passou pelo achar_audios.py depois da última conversa salva. '
                 f'Rode: python3 -I ferramentas-painel/achar_audios.py <conversa colada> --pessoa "{nome}"')
    if au.get('pendentes'):
        sys.exit(f'TRAVA DOS ÁUDIOS: {len(au["pendentes"])} áudio(s) de "{nome}" sem transcrição ({"; ".join(au["pendentes"])}). '
                 'Mande ao aluno o prompt do achar_audios.py; quando os arquivos chegarem, transcreva, salve no CONTATOS e rode '
                 f'python3 -I ferramentas-painel/achar_audios.py --transcritos "{nome}" "<o que foi transcrito>"')
    # A trava das encaminhadas (21/12/2026; o aluno: "olha ai vc errando, achando que era o th mas era a larissa / isso
    # nao pode acontecer e precisa virar regra/trava"): a conversa com mensagem encaminhada só passa com o autor de cada
    # uma escrito em --encaminhadas, e o que ela diz vai para o autor, não para quem encaminhou (o 2s do CONTATOS).
    if au.get('encaminhadas') and '--encaminhadas' not in a:
        sys.exit(f'TRAVA DAS ENCAMINHADAS: a conversa de "{nome}" tem {len(au["encaminhadas"])} mensagem(ns) encaminhada(s) '
                 f'({"; ".join(au["encaminhadas"])[:300]}). Ache o autor de cada uma e rode com '
                 '--encaminhadas "<de quem é cada uma e onde conferi>"; no CONTATOS e no quadro, o que ela diz vai para o autor.')
    if au.get('encaminhadas'):
        print(f'encaminhadas conferidas: {a[a.index("--encaminhadas") + 1]}')
    print(f'áudios de "{nome}": nenhum pendente' + (f' (transcritos: {au["transcritos"]})' if au.get('transcritos') else ''))
    # A trava da demora (21/12/2026; o 2m2 do CONTATOS; o aluno, sobre a volta à Mary: "vc esqueceu que ela foi a ultima
    # pessoa a falar dia 19, hj é dia 21, tem que voltar pedindo desculpas pela demora"): se a última mensagem da conversa
    # colada é da pessoa e tem 1 dia ou mais, a volta abre pedindo desculpa pela demora. --sem-demora "<motivo>" só se
    # a conversa colada não é a de agora.
    try:
        arq_c = au.get('arquivo')
        if arq_c and os.path.exists(arq_c):
            spec_d = importlib.util.spec_from_file_location('achar_audios', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'achar_audios.py'))
            ad = importlib.util.module_from_spec(spec_d); spec_d.loader.exec_module(ad)
            cabs_d, _ = ad.achar(open(arq_c, encoding='utf-8').read())
            if cabs_d:
                ml = cabs_d[-1][1]
                hd = re.search(r'(\d{1,2})/(\d{1,2})/(\d{4})\s+(\d{1,2}):(\d{2})', ml.group('hora'))
                if hd and not e_o_aluno(ml.group('nome')):
                    # 21/12/2026 ~13h05 (o aluno: "agora nao precisa mais vir com a desculpa da demora, pq sao conversas que
                    # os alunos responderam a menos de 24h"): conta em horas (no horário de Brasília), não em dia de calendário.
                    d_, m_, y_, hh_, mi_ = (int(x) for x in hd.groups())
                    try:
                        from zoneinfo import ZoneInfo
                        agora = datetime.datetime.now(ZoneInfo('America/Sao_Paulo')).replace(tzinfo=None)
                    except Exception:
                        agora = datetime.datetime.utcnow() - datetime.timedelta(hours=3)
                    horas_d = (agora - datetime.datetime(y_, m_, d_, hh_, mi_)).total_seconds() / 3600
                    dias_d = int(horas_d // 24)
                    abertura = norm(' '.join(l for l in open(sug, encoding='utf-8').read().split('\n')[:3]))
                    if horas_d < 24 and re.search(r'desculp|demora', abertura):
                        sys.exit(f'TRAVA DA DEMORA: a última mensagem de "{ml.group("nome").strip()}" tem {horas_d:.0f} h, menos de 24 h: '
                                 'sem a desculpa pela demora na abertura (o aluno, 21/12 ~13h05).')
                    if horas_d >= 24 and not re.search(r'desculp|demora', abertura):
                        if '--sem-demora' in a:
                            print(f'demora: {a[a.index("--sem-demora") + 1]}')
                        else:
                            sys.exit(f'TRAVA DA DEMORA: a última mensagem da conversa colada é de "{ml.group("nome").strip()}" e tem '
                                     f'{horas_d:.0f} h ({hd.group(1)}/{hd.group(2)}/{hd.group(3)} {hd.group(4)}:{hd.group(5)}). A volta abre pedindo desculpa pela demora (o 2m2: '
                                     '"salve, desculpa a demora kkk acabei ficando meio off esses ultimos dias"), nas 3 primeiras linhas.')
                    elif horas_d >= 24:
                        print(f'demora: a última mensagem da pessoa tem {horas_d:.0f} h, e a volta abre pedindo desculpa')
                    else:
                        print(f'demora: a última mensagem da pessoa tem {horas_d:.0f} h (menos de 24 h), sem a desculpa')
    except SystemExit:
        raise
    except Exception:
        pass
    manter = {}
    for i, x in enumerate(a):
        if x == '--manter' and i + 1 < len(a) and '|' in a[i + 1]:
            q, m = a[i + 1].split('|', 1)
            manter[norm(q).strip()] = m
    saida = a[a.index('--saida') + 1] if '--saida' in a else os.path.dirname(os.path.abspath(sug))
    inteiras, soltas, fatos = secoes_da_pessoa(nome)
    if not inteiras and not soltas:
        print(f'nada salvo com "{nome}" no CONTATOS: é a 1ª conversa (confira o nome como está no Discord)')
    originais = falas_originais(nome)
    tudo = ('\n\n'.join(inteiras) + '\n\n## FALAS ORIGINAIS DA PESSOA (dos arquivos das DMs, sem os meus resumos; o 4 das mudanças de 22/12)\n'
            + '\n'.join(originais) + '\n\n## Linhas de outras seções\n' + '\n'.join(soltas) + '\n\n## FATOS\n' + '\n'.join(fatos))
    arq = os.path.join(saida, f'conversa-{re.sub(r"[^a-z0-9]+", "-", norm(nome)).strip("-")}.md')
    # A trava da leitura (21/12/2026; o aluno, depois da volta à Isadora Tolentino que perguntou o que a conversa já
    # dizia: "mas vc precisa ler a conversa toda, isso é trava/regra"): o arquivo da conversa inteira leva um código de
    # leitura em 3 partes, uma no 1º terço, uma no 2º e uma no fim; a volta só passa com --li <as 3 partes juntas>.
    # O código muda quando a conversa muda (é tirado do próprio texto), então só sai lendo o arquivo de novo, inteiro.
    # 21/12/2026 ~23h (o aluno, "concordo", ao item 2 do pente fino): o código só muda quando entra fala nova da pessoa.
    # As seções SUGERIDO e ENVIADO (o que eu sugeri e o que o aluno mandou) ficam fora da conta, para salvar a minha
    # volta não obrigar a reler a conversa inteira; o arquivo continua com tudo.
    import hashlib as _hl
    # 22/12/2026 (o 4 do pente fino, aprovado com a salvaguarda): o código sai só das seções com a fala da pessoa; as
    # linhas de fora da conversa (as outras seções e o FATOS) não mudam o código, mas as novas desde a última leitura
    # aparecem inteiras na saída, logo abaixo, para eu ler (o .leitura.json das fichas guarda o que já foi visto).
    # 22/12/2026 ~08h20, o furo achado no Yago: a seção que era a última do CONTATOS terminava em 1 quebra de linha, e
    # com a minha SUGERIDO salva depois dela passava a terminar em 2; o código mudava sem fala nova. Agora sem as bordas.
    cod = codigo_da_conversa(nome, inteiras, originais)
    partes = [cod[0:3], cod[3:6], cod[6:9]]
    ls_ = tudo.split('\n')
    n_ = len(ls_)
    i1, i2 = max(1, n_ // 3), max(2, (2 * n_) // 3)
    ls_.insert(i2, f'\n[CÓDIGO DE LEITURA, parte 2 de 3: {partes[1]}]\n')
    ls_.insert(i1, f'\n[CÓDIGO DE LEITURA, parte 1 de 3: {partes[0]}]\n')
    ls_.append(f'\n[CÓDIGO DE LEITURA, parte 3 de 3: {partes[2]}] (a volta passa com --li <parte1><parte2><parte3>)')
    open(arq, 'w', encoding='utf-8').write('\n'.join(ls_))
    print(f'conversa inteira de "{nome}": {len(inteiras)} seções, {len(originais)} falas originais, {len(soltas)} linhas soltas, {len(fatos)} no FATOS, '
          f'{len(tudo):,} caracteres → {arq} (ler inteiro antes de sugerir)')
    li = a[a.index('--li') + 1] if '--li' in a and a.index('--li') + 1 < len(a) else ''
    if li.strip().lower() != cod:
        sys.exit(f'TRAVA DA LEITURA: leia a conversa inteira de "{nome}" ({arq}), do começo ao fim, com o Read (não grep, não tail): '
                 'ela tem um código de leitura em 3 partes espalhadas pelo texto. Rode de novo com --li <parte1><parte2><parte3>. '
                 + ('O código dado não confere (a conversa mudou ou faltou uma parte).' if li else ''))
    print('leitura: a conversa inteira foi lida (o código confere)')
    # 30/12/2026: o código acima passa de uma conversa para a outra no resumo da compactação; a prova é o que apareceu para mim desde a última.
    import lido_inteiro as li_
    f_ = li_.falta([arq])
    if f_:
        sys.exit(f'TRAVA DA LEITURA (a prova): desde a última compactação eu não li a conversa inteira de "{nome}". Leia com o Read e rode de novo. {f_[0]}')
    print('leitura: provada pelo registro da sessão')
    ok_d, aviso_d = leitura_do_discord(nome, os.path.join(RAIZ, 'ferramentas-painel', 'fichas', fa.slug(nome) + '.md'), saida, agora_brt(),
                                       os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.discord-lido.json'), li_.falta)
    if not ok_d:
        sys.exit(aviso_d)
    print(aviso_d)
    # A trava do assunto (24/12/2026; o aluno: "meu medo eh vc nao ler tudo, e deixar passar coisas importantes que servem pra
    # conversa que to mandando"): se a última coisa da pessoa é uma conversa recebida, a volta só passa depois do
    # buscar_assunto.py (o mesmo assunto em todas as outras conversas, no Discord, no grupo, nas aulas e nos fatos), lido.
    if inteiras and 'RECEBIDO' in inteiras[-1].split('\n', 1)[0]:
        try:
            reg = json.load(open(os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.assunto.json'), encoding='utf-8')).get(fa.slug(nome), {})
        except Exception:
            reg = {}
        if reg.get('conversa') != cod:
            sys.exit(f'TRAVA DO ASSUNTO: falta procurar o assunto desta conversa em tudo. Rode: python3 -I ferramentas-painel/buscar_assunto.py '
                     f'"{nome}" <o arquivo da conversa colada ou da transcrição> --saida {saida}, leia o arquivo inteiro com o Read e rode de novo com --assunto <código>.')
        ass = a[a.index('--assunto') + 1] if '--assunto' in a and a.index('--assunto') + 1 < len(a) else ''
        if ass.strip().lower() != reg['codigo']:
            sys.exit(f'TRAVA DO ASSUNTO: leia inteiro o assunto-{fa.slug(nome)}.md (o código está em 2 partes, no meio e no fim) e rode de novo com --assunto <parte1><parte2>.'
                     + (' O código dado não confere.' if ass else ''))
        f_ = li_.falta([os.path.join(saida, f'assunto-{fa.slug(nome)}.md')])
        if f_:
            sys.exit(f'TRAVA DO ASSUNTO (a prova): desde a última compactação eu não li o assunto inteiro. Leia com o Read e rode de novo. {f_[0]}')
        print('assunto: procurado em tudo e lido (o código confere)')
    lpath = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.leitura.json')
    try:
        vistos = json.load(open(lpath, encoding='utf-8'))
    except Exception:
        vistos = {}
    chave_p = norm(nome).strip()
    fora = list(dict.fromkeys(l for l in soltas + fatos if l.strip()))
    h = lambda l: _hl.sha1(l.strip().encode()).hexdigest()[:12]
    ja = set(vistos.get(chave_p, []))
    novas = [l for l in fora if h(l) not in ja]
    if novas:
        print(f'\nFORA DA CONVERSA, NOVO DESDE A ÚLTIMA LEITURA ({len(novas)} linha(s), do FATOS e de outras seções; ler cada uma, inteira):')
        for l in novas:
            print(f'   » {l.strip()}')
    else:
        print('fora da conversa: nada novo desde a última leitura')
    vistos[chave_p] = sorted({h(l) for l in fora})
    os.makedirs(os.path.dirname(lpath), exist_ok=True)
    json.dump(vistos, open(lpath, 'w', encoding='utf-8'), ensure_ascii=False)
    linhas = list(dict.fromkeys(l.strip() for l in tudo.split('\n') if l.strip()))  # a conversa é colada várias vezes: cada linha 1 vez
    # 22/12/2026, o falso alerta achado no Yago Huann e na Maraisa: a linha do assunto 4 nas "PERGUNTAS DO PROCESSO" do CONTATOS
    # cita os nomes de quem tem pista e traz a pergunta pronta ("**A pergunta, no jeito do aluno:** …"), que é a minha nota, não
    # uma resposta; o que vem depois desse marcador não entra na comparação.
    # E as linhas de assunto das listas ("PERGUNTAS DO PROCESSO" do CONTATOS e "O QUE FALTA" do COMUNIDADE, as que têm
    # "Já sabemos") resumem o assunto com os nomes de todos que têm pista: delas, só conta o trecho da própria pessoa (o nome
    # e o parêntese que vem logo depois), senão toda pergunta do assunto parece já respondida (o Yago, 22/12).
    def trecho_da_pessoa(l):
        nl = ''.join(unicodedata.normalize('NFKD', ch.lower()).encode('ascii', 'ignore').decode() or ' ' for ch in l)
        alvo = norm(nome).strip()
        i = nl.find(alvo)
        if i < 0:
            return ''
        j = l.find('(', i)
        if j < 0 or j - i > len(alvo) + 40:
            fim = l.find(';', i)
            return l[i:fim if fim > 0 else i + 200]
        d = 0
        for k in range(j, len(l)):
            d += {'(': 1, ')': -1}.get(l[k], 0)
            if d == 0:
                return l[i:k + 1]
        return l[i:i + 300]
    linhas = [l.split('**A pergunta, no jeito do aluno:**')[0].strip() for l in linhas]
    linhas = [trecho_da_pessoa(l) if 'Já sabemos' in l else l for l in linhas]
    # 23/12/2026, o 4º pente fino: o cabeçalho que eu escrevo em cima da sugestão ("**2. Fulano** (…; passou no
    # `conferir_volta.py`…):**") é nota minha, não resposta da pessoa; travava a versão nova da mesma DM (a ThaísFrias).
    linhas = [l for l in linhas if l and 'passou no `conferir_volta.py`' not in l]
    # 24/12/2026 (o aluno: "eu respondo o que em cada msg que ele mandou? quero que tenha isso nas suas sugestoes de resp"; o 2v): as linhas
    # ">> <a fala da pessoa>" dizem a que mensagem cada trecho responde; o texto conferido e salvo é o que fica sem elas.
    spec_r = importlib.util.spec_from_file_location('responde_a', os.path.join(RAIZ, 'ferramentas-painel', 'responde_a.py'))
    ra = importlib.util.module_from_spec(spec_r); spec_r.loader.exec_module(ra)
    texto_sug, partes_sug = ra.separa(open(sug, encoding='utf-8').read())
    # O cumprimento não é pergunta (23/12/2026, o pente fino): "fala irmao, tudo certo?" travava em quase toda volta (batia com
    # os cumprimentos de antes) e pedia um --manter à toa. Só sai a linha que é só o cumprimento até o 1º "?" e não tem outro.
    CUMPRIMENTO = r'^(oi+|ola|fala+|e ai|eai|opa|salve|bom dia|boa tarde|boa noite)\b( [a-z0-9]+){0,2}? (tudo (certo|bem|bom|na paz)|td (certo|bem|bom)|beleza|blz|suave|tranquilo|de boa)( (mano|irmao|cara|ai))?$'
    perguntas = [l.strip() for l in texto_sug.split('\n') if '?' in l and not
                 (l.count('?') == 1 and re.search(CUMPRIMENTO, re.sub(r'\s+', ' ', norm(l.split('?', 1)[0])).strip()))]
    trava = False
    for e in ra.confere(partes_sug, originais):
        trava = True
        print(f'\nA QUE RESPONDE (o 2v): {e}')
    obvias_vistas = set()
    # A trava do post velho (20/12/2026, o 2q) e a da conversa como 2 pessoas (24/12/2026, o 2t; o aluno: "nao quero que pareça coisa de
    # ia, que eu gravo tudo, que eu sei tudo… a nao ser que seja algo recente (menos de 24h)"): citar o que a pessoa disse num canal só com
    # --post-recente "dd/mm/aaaa hh:mm" de menos de 24 h (na 1ª DM, até 7 dias, só com a data). A de 20/12 não pegava "vi no chat que vc…".
    import datetime as _dt
    spec_n = importlib.util.spec_from_file_location('conversa_natural', os.path.join(RAIZ, 'ferramentas-painel', 'conversa_natural.py'))
    cn = importlib.util.module_from_spec(spec_n); spec_n.loader.exec_module(cn)
    agora_n = agora_brt().replace(tzinfo=None)
    aberta = bool(originais) or any('RECEBIDO' in x.split('\n', 1)[0] for x in inteiras)
    for l in [x.strip() for x in texto_sug.split('\n') if x.strip()]:
        if cn.cita_canal(l):
            mp = re.match(r'(\d{1,2})/(\d{1,2})/(\d{4})(?:\s+(\d{1,2})[:h](\d{2}))?$', a[a.index('--post-recente') + 1].strip()) if '--post-recente' in a else None
            if mp:
                d, mth, y = (int(mp.group(i)) for i in (1, 2, 3))
                horas_p = (agora_n - _dt.datetime(y, mth, d, int(mp.group(4) or 0), int(mp.group(5) or 0))).total_seconds() / 3600
                if horas_p < 24 or (not aberta and horas_p < 8 * 24):
                    print(f'\nok o que a pessoa disse no canal é de {horas_p:.0f} h atrás: "{l}"')
                    continue
                print(f'\nCANAL ANTIGO ({horas_p:.0f} h), o 2t: "{l}". Tire a linha: ninguém lembra disso; pergunte como quem não sabe.')
            else:
                print(f'\nCITA O QUE A PESSOA DISSE NUM CANAL, o 2t: "{l}". Só com --post-recente "dd/mm/aaaa hh:mm" de menos de 24 h (na 1ª DM, até 7 dias); senão, tire.')
            trava = True
    # As palavras que o aluno não usa (21/12/2026 ~19h05; o aluno: "para de usar bizu cara, eu nao falo assim"): a volta sai
    # no jeito dele (o 2m); a palavra da lista trava a linha, sem --manter. Para crescer a lista, só com o que ele disser.
    NAO_FALA = [r'\bbizus?\b', r'\bdo viral\b']  # "do viral" (23/12/2026; o aluno: "pega de video viral e nao do viral")
    for l in [x.strip() for x in texto_sug.split('\n') if x.strip()]:
        ruim = next((pad for pad in NAO_FALA if re.search(pad, norm(l))), None)
        if ruim:
            trava = True
            print(f'\nPALAVRA QUE O ALUNO NÃO USA (o 2m6): "{l}". Reescreva a linha no jeito dele (sem "bizu"; "de video viral", não "do viral").')
    # O ponto no meio da linha (30/12/2026, o 2m13; o aluno: "vai aprendendo meu jeito de escrever, responder etc"): em ~3.000 linhas
    # dele nas DMs, no grupo e com o th, 7 têm ponto no meio (e parte delas é fala de outra pessoa); ele quebra em 2 linhas. Eu juntei 2 ideias na volta ao th, e ele separou.
    for l in [x.strip() for x in texto_sug.split('\n') if x.strip() and not x.startswith('>>')]:
        if ponto_no_meio(l):
            trava = True
            print(f'\nPONTO NO MEIO DA LINHA (o 2m13): "{l}". Ele escreve uma ideia por linha: quebre em 2 linhas, sem o ponto.')
    # O fato vencido (23/12/2026; o aluno: "eu tenho 4 contas, nao sei pq vc fica falando que criei 3 e travei na 4ª. isso faz
    # tempo. eu ja criei a 4ª, e nao tentei mais dps"): o número de contas do Muse dele sai do FATOS ("As contas do Muse do aluno").
    # 23/12/2026, o pente fino: a 1ª versão barrava "quero fazer 3 videos por dia"; agora só o que fala de conta.
    COISA = r'(?! (video|take|avatar|clipe|reel|post|imagem|imagen|hook|copy|copies|teste|story|stories|venda|dia|pagina|perfi))'
    VENCIDO = (r'\b(criei|fiz|consegui (criar|fazer))( so| mais)? (3|tres)\b' + COISA +
               r'|\b(na|da) (4 ?a?|quarta)( conta)?( ja)? trav|\btrav\w* na (4 ?a?|quarta)( conta)?( |$)' + COISA)
    for l in [x.strip() for x in texto_sug.split('\n') if x.strip()]:
        nl = re.sub(r'\s+', ' ', norm(l)).strip()
        if re.search(VENCIDO, nl) and not re.search(r'\b(na|da) (4 ?a?|quarta) (cena|parte|fala|frase|tentativa|semana|vez)', nl):
            trava = True
            print(f'\nFATO VENCIDO: "{l}". O aluno tem 4 contas do Muse e não tentou criar outra depois da 4ª (23/12). Diga "to com 4 contas e quero criar mais".')
    for l in [x.strip() for x in texto_sug.split('\n') if x.strip()]:  # todas as linhas: o pedido pode vir sem "?"
        obvia = next((m for pad, m in OBVIAS if re.search(pad, norm(l))), None)
        if obvia:
            trava = True
            obvias_vistas.add(l)
            print(f'\nPERGUNTA OU PEDIDO QUE NÃO SE FAZ (nem com --manter): "{l}": {obvia}')
    ant = ''
    for l in [x.strip() for x in texto_sug.split('\n') if x.strip()]:
        if adia_pra_call(l, ant):
            trava = True
            print(f'\nASSUNTO DEIXADO PRA CALL (o 2x, nem com --manter): "{l}". Pergunte aqui, na DM: a resposta tem de ficar salva. Marcar a hora da call pode.')
        ant = l
    # O --manter só depois do alarme e o motivo com "nunca" conferido (22/12/2026, o 2 e o 3 das mudanças aprovadas; o erro
    # no th: o --manter já na 1ª rodada, com o motivo "no Face… nunca", e ele tinha dito "tenho os 3 / story / comentario /
    # e dm" em 19/12). Cada alarme fica guardado em fichas/.alarmes.json; um --manter sem o alarme antes, ou para uma
    # pergunta que a trava não barra, é recusado; e o motivo com "nunca" só passa citando, entre aspas, um trecho igual de
    # uma das falas da pessoa que a trava mostra.
    apath = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.alarmes.json')
    try:
        alarmes = json.load(open(apath, encoding='utf-8'))
    except Exception:
        alarmes = {}
    meus = alarmes.setdefault(norm(nome).strip(), {})
    usados = set()
    agora = agora_brt().strftime('%Y-%m-%d %H:%M')
    falas = [l for l in originais]
    for p_ in inteiras:
        for l in p_.split('\n'):
            if re.match(r'^- \*\*(Recebid|O que el[ea] (contou|respondeu|disse))', l.strip()):
                falas.append(l.strip())
        for bloco in re.findall(r'```\n(.*?)```', p_, re.S):
            falas += [f'- [CONTATOS, {h}] {s}' for h, s in falas_do_texto(bloco, nome)]

    def confere_manter(chave, rz):
        """None se o --manter vale; senão, o motivo da recusa (e as linhas para eu ler)."""
        usados.add(chave)
        if chave not in meus:
            return 'MANTER ANTES DO ALARME: rode primeiro sem o --manter; ele só vale depois de a trava barrar a pergunta.'
        mot = manter[chave]
        if rz and re.search(r'\bnunca\b', norm(mot)):
            canon = [r for r in rz if r.startswith('#')]
            fq = []
            for r in canon:  # as linhas de cada sigla da pergunta primeiro (o "e dm" do th não pode ficar de fora da lista)
                fq += [l for l in falas if tem_raiz(r, norm(l))][:6]
            fq += [l for l in falas if bate_linha(rz, norm(l))]
            fq = list(dict.fromkeys(fq))
            if fq:
                cits = [c for par in re.findall(r'"([^"]+)"|“([^”]+)”', mot) for c in par if c]
                if not any(len(norm(c).split()) >= 2 and any(norm(c).strip() in norm(l) for l in fq) for c in cits):
                    return ('MOTIVO COM "NUNCA" SEM CITAR O QUE LEU: estas falas da própria pessoa tocam a pergunta; leia cada uma e, '
                            'se mantiver, cite entre aspas um trecho igual (2 palavras ou mais) de uma delas no motivo:\n'
                            + '\n'.join(f'   ▸ {l[:220]}' for l in fq[:15]))
        return None

    # O que só está no canal, usado sem dizer (24/12/2026, o 2t): os "20 dias sem vender" do Gabriel e os "1,8k cliques" do dudupm.
    dm_real = texto_das_dms(nome, inteiras)
    canal = cn.falas_do_canal(os.path.join(RAIZ, 'ferramentas-painel', 'fichas', fa.slug(nome) + '.md'), agora_n)
    for l in [x.strip() for x in texto_sug.split('\n') if x.strip()]:
        achou = cn.so_no_canal(l, dm_real, canal, agora_n, raizes, tem_raiz)
        chave = norm('canal ' + l).strip()
        if achou and chave in manter:
            recusa = confere_manter(chave, [])
            trava = trava or bool(recusa)
            print(f'\n{recusa} ("{l}")' if recusa else f'\nMANTIDA (o canal) "{l}": {manter[chave]}')
        elif achou:
            trava = True
            meus[chave] = agora
            _, quando, fala, ns, rs = achou
            print(f'\nSÓ NO CANAL, o 2t: "{l}" usa o que a pessoa só contou no Discord ou no grupo, em {quando:%d/%m %Hh%M} ({", ".join([f"{x:g}" for x in ns] + rs)}): "{fala[:200]}". '
                  'Tire, ou pergunte como quem não sabe; se ela disse na DM também, ou se é coincidência, --manter "canal <a linha>|<onde ela disse>".')
    # A queda da conta do aluno (30/12/2026; "Ela caiu ontem, lembra?"): a linha para até eu ler a lista do FATOS e citar a última data.
    import quedas as qd
    da_queda = [x.strip() for x in texto_sug.split('\n') if x.strip() and qd.da_queda_dele(x)]
    if da_queda:
        dq = qd.datas()
        for l in da_queda:
            chave = norm('queda ' + l).strip()
            if chave in manter:
                usados.add(chave)
                recusa = confere_manter(chave, [])
                if not recusa and dq[-1][:5] not in manter[chave]:
                    recusa = f'O MOTIVO TEM DE CITAR A ÚLTIMA QUEDA ({dq[-1][:5]})'
                trava = trava or bool(recusa)
                print(f'\n{recusa} ("{l}")' if recusa else f'\nMANTIDA (a queda) "{l}": {manter[chave]}')
            else:
                trava = True
                meus[chave] = agora
                print(f'\nA QUEDA DA CONTA DO ALUNO: "{l}". As quedas, pelo FATOS: {", ".join(dq)}; A ÚLTIMA: {dq[-1]}. A linha está certa com essa data? '
                      'Se não, corrija; se sim, --manter "queda <a linha>|<o motivo, com a data da última queda>".')
    # O tamanho (24/12/2026 ~02h09, o 2u; o aluno: "respostas mt grandes, querendo explicar demais… isso passa um ar de IA").
    longa = cn.comprida(texto_sug, CUMPRIMENTO)
    if longa and '--detalhado' in a and len(a[a.index('--detalhado') + 1].split()) >= 4:
        print(f'\nMANTIDA comprida ({longa[0]} linhas, {longa[1]} palavras), assunto técnico: {a[a.index("--detalhado") + 1]}')
    elif longa and longa[0] <= cn.LINHAS_COM_CASO and longa[1] <= cn.MAX_PALAVRAS and '--caso' in a and len(a[a.index('--caso') + 1].split()) >= 4:
        print(f'\nMANTIDA com {longa[0]} linhas ({longa[1]} palavras), o caso do aluno contado inteiro (o 2m12): {a[a.index("--caso") + 1]}')
    elif longa:
        trava = True
        print(f'\nCOMPRIDA, o 2u: {longa[0]} linhas e {longa[1]} palavras (o limite é {cn.MAX_LINHAS} e {cn.MAX_PALAVRAS}). Corte a explicação: reagir, 1 informação que serve, 1 pergunta. '
              'Só passa maior se a pessoa pediu ajuda num assunto técnico: --detalhado "<o que ela pediu>"; ou, até 8 linhas e 90 palavras, com o caso do aluno contado inteiro antes da pergunta: --caso "<o que aconteceu com ele>".')
    demais = cn.so_pergunta(texto_sug, perguntas, CUMPRIMENTO)
    if demais and 'so pergunta' in manter:
        recusa = confere_manter('so pergunta', [])
        trava = trava or bool(recusa)
        print(f'\n{recusa} (só pergunta)' if recusa else f'\nMANTIDA a volta com mais perguntas que conversa: {manter["so pergunta"]}')
    elif demais:
        trava = True
        meus['so pergunta'] = agora
        print(f'\nSÓ PERGUNTA, o 2t: {demais[0]} pergunta(s) para {demais[1]} linha(s) de conversa. Reaja ao que a pessoa contou, conte algo do aluno, e deixe a pergunta que '
              'mais importa (ou --manter "so pergunta|<motivo>").')
    # O que nós já contamos (27/12/2026, o 2w; o aluno: "e falar dos takes do muse dnv? e se eu ja falei disso com a pessoa?… nem falar de
    # assunto que ja foi falado e resolvido"): até aqui só a pergunta era comparada; agora toda linha da volta, com tudo o que já saiu para ela.
    spec_j = importlib.util.spec_from_file_location('ja_contamos', os.path.join(RAIZ, 'ferramentas-painel', 'ja_contamos.py'))
    jc = importlib.util.module_from_spec(spec_j); spec_j.loader.exec_module(jc)
    ditas = jc.falas_nossas(nome, sys.modules[__name__], texto_sug)
    print(f'\no que nós já dissemos a "{nome}": {len(ditas)} falas comparadas com cada linha')
    for l in [x.strip() for x in texto_sug.split('\n') if x.strip()]:
        if l in obvias_vistas or re.search(CUMPRIMENTO, re.sub(r'\s+', ' ', norm(l.split('?', 1)[0])).strip()):
            continue
        rep = jc.repete(l, ditas, sys.modules[__name__])
        chave = norm('contado ' + l).strip()
        if rep and chave in manter:
            recusa = confere_manter(chave, [])
            trava = trava or bool(recusa)
            print(f'\n{recusa} ("{l}")' if recusa else f'\nMANTIDA (já contado) "{l}": {manter[chave]}')
        elif rep:
            trava = True
            meus[chave] = agora
            print(f'\nJÁ FALAMOS DISSO COM ELA, o 2w: "{l}"')
            for por, d, f in rep[-4:]:
                print(f'   · {d} ({por}): {f[:200]}')
            print('   Tire a linha, ou conte só o que mudou; se é mesmo novo, --manter "contado <a linha>|<o que mudou desde a data>".')
    for q in perguntas:
        if q in obvias_vistas:
            continue
        rz = raizes(q)
        if not rz:
            continue
        achados = []
        for l in linhas:
            if norm(q).strip() in norm(l):  # a própria pergunta, já sugerida antes
                continue
            hit = bate_linha(rz, norm(l))
            if hit:
                achados.append((len(hit), l[:220]))
        achados.sort(reverse=True)
        chave = norm(q).strip()
        if achados:
            if chave in manter:
                recusa = confere_manter(chave, rz)
                if recusa:
                    trava = True
                    print(f'\n{recusa} ("{q}")')
                else:
                    print(f'\nMANTIDA "{q}": {manter[chave]}')
            else:
                trava = True
                meus[chave] = agora
                print(f'\nTALVEZ JÁ RESPONDIDA: "{q}" (as palavras: {", ".join(rz)})')
                for _, l in achados[:5]:
                    print(f'   · {l}')
        else:
            if chave in manter:
                usados.add(chave)
                trava = True
                print(f'\nMANTER SEM ALARME: a trava não barrou "{q}"; tire o --manter dela.')
            print(f'\nok "{q}"')
    # A pergunta que a pessoa já respondeu no Discord ou no grupo (30/12/2026 ~02h20; o aluno: "O caio ja nao falou que usa o muse na
    # ferramenta do gu? Pq vc perguntou do heygen?"): perguntei ao Caio "avatar 3 ou 4?", e em 03/12 ele tinha escrito "Eu crio com avatar
    # 3 e 6" no chat-geral. A ficha mostrava, e esta trava só comparava a pergunta com a DM.
    for q in perguntas:
        if q in obvias_vistas:
            continue
        ditos = cn.ja_disse_no_canal(q, canal, raizes, tem_raiz)
        chave = norm('discord ' + q).strip()
        if ditos and chave in manter:
            recusa = confere_manter(chave, [])
            trava = trava or bool(recusa)
            print(f'\n{recusa} ("{q}")' if recusa else f'\nMANTIDA (o Discord) "{q}": {manter[chave]}')
        elif ditos:
            trava = True
            meus[chave] = agora
            print(f'\nTALVEZ JÁ DISSE NO DISCORD OU NO GRUPO: "{q}"')
            for quando, fala in ditos[:5]:
                print(f'   · {quando:%d/%m %Hh%M}: {fala[:260]}')
            print('   Se uma delas responde, troque a pergunta pela que ainda falta; senão, --manter "discord <a pergunta>|<por que nenhuma responde>".')
    # O que falta saber da pessoa: a lista dos assuntos fica só na ficha (a seção 4 da ficha_aluno.py), que conta só as falas
    # dela e tem os ★; a cópia que estava aqui (os 11 de 17/12) contava as nossas perguntas e saiu no pente fino de 23/12.
    # O quadro vivo (16/12/2026; o aluno: "vc nao ta atualizando aquele documento sobre as infos que a gente ta tirando dos
    # alunos?" e "vc vai errar novamente isso?"): toda conversa RECEBIDA no CONTATOS passa pelo "QUADRO VIVO DO QUE OS ALUNOS
    # FAZEM" do COMUNIDADE. O marcador diz quantas entradas RECEBIDO já passaram; se o CONTATOS tem mais, trava, até eu
    # atualizar o quadro e rodar com --quadro-em-dia "<o que entrou no quadro, ou 'nada novo'>", que sobe o marcador.
    cont = open(os.path.join(RAIZ, 'CONTATOS-ALUNOS.md'), encoding='utf-8').read()
    # 22/12/2026 (o 3 do pente fino, aprovado com a salvaguarda): contam só as seções que trazem a fala da pessoa, pelo
    # conteúdo (o tem_fala); a minha sugestão e o que o aluno mandou não trazem nada novo para o quadro.
    recebidas = [s.split('\n', 1)[0] for s in re.split(r'(?m)^(?=## )', cont) if tem_fala(s)]
    cpath = os.path.join(RAIZ, 'COMUNIDADE-E-ESTRATEGIA.md')
    com = open(cpath, encoding='utf-8').read()
    m = re.search(r'Quadro em dia com o CONTATOS: (\d+) entradas com fala da pessoa', com)
    feitas = int(m.group(1)) if m else 0
    if '--quadro-em-dia' in a:
        motivo = a[a.index('--quadro-em-dia') + 1]
        novo = f'Quadro em dia com o CONTATOS: {len(recebidas)} entradas com fala da pessoa'
        com = com.replace(m.group(0), novo) if m else com + f'\n- **{novo}** (o marcador do `conferir_volta.py`).\n'
        open(cpath, 'w', encoding='utf-8').write(com)
        print(f'\nquadro vivo: marcador de {feitas} para {len(recebidas)} ({motivo})')
    elif len(recebidas) > feitas:
        trava = True
        print(f'\nQUADRO VIVO ATRÁS: {len(recebidas) - feitas} conversa(s) recebida(s) no CONTATOS sem passar pelo quadro do COMUNIDADE:')
        for l in recebidas[feitas:]:
            print(f'   · {l[3:160]}')
        print('   Atualize a linha do assunto no "QUADRO VIVO DO QUE OS ALUNOS FAZEM" e rode de novo com --quadro-em-dia "<o que entrou, ou nada novo>".')
    # O 11º assunto inteiro (17/12/2026 ~14h05; o aluno: "ele gera no muse, mas como ele fez pra criar as contas? quantas
    # contas ele tem? é isso que precisamos saber tb, nao so saber qual ferramenta ele usa. vira regra e trava isso tambem"):
    # a pergunta da ferramenta não sai sozinha; vai com quantas contas e como a pessoa cria as contas, a menos que a conversa
    # já tenha a resposta (então --manter "assunto 11|<o que ela já disse, com a data>").
    sug_n = norm(texto_sug)
    pede_ferr = any(re.search(r'\b(muse|flow|heygen|ferramenta|gs hub|focus hub)\b', norm(q)) for q in perguntas)
    tem_qtas = re.search(r'quant[ao]s? contas?|quantas conta\b', sug_n)
    tem_como = re.search(r'como (vcs? |voces? |tu |ele |ela |eles |elas )?(ta |tao |esta |estao |faz |fazem |fez |fizeram |cria\w* |consegu\w* )[^?]*(conta|elas\b|eles\b)|cria\w* (as |essas |tuas |suas )?contas?', sug_n)
    # O HeyGen não tem "como cria" (21/12/2026; o aluno: "o heygen vc nao precisa ficar criando conta ne, vc assina os
    # planos… nao tem macetes pra criar igual flow e muse, que no flow precisa criar gmail e no muse precisa ter emails
    # disponiveis"): no HeyGen pergunta-se o plano e quantas contas assinadas, nunca como cria; a pergunta do "como cria"
    # só é pedida quando a volta fala do Muse, do Flow ou do GS Focus Hub, e a linha que junta o HeyGen e o "cria" trava.
    for q in perguntas:
        qn = norm(q)
        if 'heygen' in qn and re.search(r'\bcria\w*', qn) and not re.search(r'\b(muse|flow)\b', qn) and q not in manter:
            trava = True
            print(f'\nHEYGEN NÃO SE CRIA, SE ASSINA: "{q}" (o item 2j1 do CONTATOS: no HeyGen, o plano e quantas contas assinadas, sem o "como cria")')
    pede_criar = any(re.search(r'\b(muse|flow|gs hub|focus hub)\b', norm(q)) for q in perguntas)
    if pede_ferr and not pede_criar:
        tem_como = True
    if pede_ferr and not (tem_qtas and tem_como):
        if 'assunto 11' in manter:
            recusa = confere_manter('assunto 11', [])
            if recusa:
                trava = True
                print(f'\n{recusa} (o 11º)')
            else:
                print(f'\nMANTIDA a pergunta da ferramenta sem as 2 do 11º: {manter["assunto 11"]}')
        else:
            trava = True
            meus['assunto 11'] = agora
            falta = ' e '.join(x for x, ok in (('quantas contas', tem_qtas), ('como cria as contas', tem_como)) if not ok)
            print(f'\nO 11º ASSUNTO PELA METADE: a pergunta da ferramenta vai junto de quantas contas e de como a pessoa cria as contas; falta: {falta} '
                  '(se a conversa já tem a resposta, --manter "assunto 11|<o que ela já disse, com a data>")')
    # As contas de qual ferramenta (23/12/2026; o aluno, sobre a DM ao Dudu Moletta: "vc pergunta de contas e dps fala de muse,
    # mas antes vc pergunta qual ferramenta ele usa / ele nem falou de muse"): com a pergunta aberta (2 ou mais ferramentas na
    # mesma linha), o "quantas contas" tem de dizer de qual, na própria pergunta ("se vc usa o muse tb, quantas contas do muse…").
    ferr = r'\b(muse|flow|heygen|gs hub|focus hub)\b'
    if any(len(set(re.findall(ferr, norm(q)))) >= 2 for q in perguntas):
        for l in texto_sug.split('\n'):
            antes = norm(l.split('?', 1)[0])
            if '?' in l and re.search(r'quant[ao]s? contas?\b', antes) and not re.search(ferr, antes):
                trava = True
                print(f'\nCONTAS DE QUAL FERRAMENTA? "{l.strip()}" (a volta ainda pergunta qual ferramenta a pessoa usa: diga antes a do aluno e '
                      'pergunte "se vc usa o muse tb, quantas contas do muse vc tem e como cria elas?")')
    # A trava do fechamento (21/12/2026; o aluno, sobre o fechamento ao joaozmp: "nao tem mais nada pra perguntar pra ele?
    # daqueles 11/12 assuntos que é obrigatorio sabermos dos alunos?"): a volta sem nenhuma pergunta não passa enquanto a
    # ficha da pessoa tiver assunto "NADA AINDA"; fechar mesmo assim, só com --manter "fechar|<motivo>".
    if not perguntas:  # o cumprimento ("tudo certo?") não conta como pergunta (23/12/2026)
        fpath = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', fa.slug(nome) + '.md')
        # 22/12/2026 (o aluno, sobre o fechamento ao Diego Lima: "Nao tem nada pra perguntar dos assuntos não prioritários?"
        # e "sim, cobra os não prioritários tambem"): o fechamento também trava com assunto não prioritário vazio; os ★ vêm
        # primeiro na lista e nas perguntas. Fica de fora só o 10 (as datas), que só entra se a pessoa tocar (21/12).
        lf = open(fpath, encoding='utf-8').read().split('\n') if os.path.exists(fpath) else []
        vazias = [l for l in lf if 'NADA AINDA' in l and '·' in l and not l.split('·', 1)[1].strip().startswith('10.')]
        faltam = [l.split('·', 1)[1].strip() for l in vazias if '★' in l] + [l.split('·', 1)[1].strip() for l in vazias if '★' not in l]
        if faltam and 'fechar' not in manter:
            trava = True
            meus['fechar'] = agora
            print('\nFECHAMENTO COM ASSUNTO FALTANDO (o 2h1): a volta não tem pergunta e a ficha ainda tem, os ★ primeiro: ' + '; '.join(x[:90] for x in faltam) +
                  '. Ponha uma pergunta que falta (os ★ antes), no jeito do aluno; se a volta é só de conversa (o 2t: a amizade também conta), --manter "fechar|<motivo>".')
        elif faltam:
            recusa = confere_manter('fechar', [])
            if recusa:
                trava = True
                print(f'\n{recusa} (o fechamento)')
            else:
                print(f'\nMANTIDO o fechamento com assunto faltando: {manter["fechar"]}')
    # O foco (31/12/2026 ~16h14, o 2h10; o aluno: "Ta seguindo eles pra saber oq responder pra cada um?"): nas 15 voltas de 30/12 o comentário
    # fixado não foi perguntado nenhuma vez. A volta com pergunta e nenhuma do foco para, se a ficha ainda tem foco vazio.
    import foco as fo
    f_foco = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', fa.slug(nome) + '.md')
    fora_f = fo.fora_do_foco(fo.com_a_linha_de_cima([norm(q) for q in perguntas], '\n'.join(norm(l) for l in texto_sug.split('\n') if not l.lstrip().startswith('>'))), open(f_foco, encoding='utf-8').read().split('\n') if os.path.exists(f_foco) else [])
    if fora_f and 'foco' not in manter:
        trava = True
        meus['foco'] = agora
        print('\nFORA DO FOCO (o 2h10): nenhuma pergunta da volta é do foco de agora, e com esta pessoa ainda falta: ' + '; '.join(f'{p}º, {n}' for p, n in fora_f) +
              '. Troque a pergunta, ou ponha uma destas; se o que ela contou agora vale mais (ou ela não usa o Face), --manter "foco|<motivo>".')
    elif fora_f:
        recusa = confere_manter('foco', [])
        if recusa:
            trava = True
            print(f'\n{recusa} (o foco)')
        else:
            print(f'\nMANTIDA a volta fora do foco: {manter["foco"]}')
    sobra = [k for k in manter if k not in usados]
    if sobra:
        trava = True
        print('\nMANTER SEM ALARME: a trava não barrou ' + '; '.join(f'"{k}"' for k in sobra) + '; tire esse --manter.')
    os.makedirs(os.path.dirname(apath), exist_ok=True)
    json.dump(alarmes, open(apath, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if trava:
        sys.exit('\nTRAVA: leia as linhas acima. Tire a pergunta óbvia; a já respondida, tire ou mantenha com --manter "<pergunta>|<motivo>".')
    # 30/12/2026 (o aluno: "garante que eu li, não que entendi certo… entao resolve"): cada pergunta e o que eu entendi, com a fala da pessoa como prova.
    import entendi as en
    f_ent = a[a.index('--entendi') + 1] if '--entendi' in a and a.index('--entendi') + 1 < len(a) else ''
    if not f_ent or not os.path.exists(f_ent):
        sys.exit('TRAVA DO ENTENDI: falta a prova de que eu entendi a pessoa: --entendi <arquivo>, com as linhas E: e P: (o começo do entendi.py explica).')
    dc = discord_da_pessoa(os.path.join(RAIZ, 'ferramentas-painel', 'fichas', fa.slug(nome) + '.md'))
    e_ent, entendi_ = en.confere(open(f_ent, encoding='utf-8').read(), perguntas, originais + dc)
    if e_ent:
        sys.exit('TRAVA DO ENTENDI:\n- ' + '\n- '.join(e_ent))
    # A marca do "passou" (21/12/2026, a trava de salvar só depois de passar; o aluno: "Pôr as duas travas"): grava a
    # impressão do texto exato que passou; o trava_contatos_commit.py não deixa o commit levar uma SUGERIDO sem ela.
    import hashlib
    marca_p = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.passou.json')
    feitas = json.load(open(marca_p)) if os.path.exists(marca_p) else {}
    imp = hashlib.sha256('\n'.join(l.rstrip() for l in texto_sug.strip().split('\n')).encode()).hexdigest()
    feitas[imp] = {'nome': nome, 'quando': agora_brt().strftime('%Y-%m-%d %H:%M'), 'texto': texto_sug, 'partes': partes_sug, 'entendi': entendi_}
    os.makedirs(os.path.dirname(marca_p), exist_ok=True)
    json.dump(feitas, open(marca_p, 'w'), ensure_ascii=False, indent=1)
    print('\nna resposta, em cima dos blocos: **O que eu entendi:** ' + '; '.join(entendi_))
    print('\npassou: nenhuma pergunta repete o que já foi respondido')


if __name__ == '__main__':
    main()
