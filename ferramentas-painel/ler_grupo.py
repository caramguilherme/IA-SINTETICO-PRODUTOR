#!/usr/bin/env python3
"""A leitura do grupo do WhatsApp, com trava em cada passo (23/12/2026; o aluno: "vc promete que vai ler tudo? … textos,
prompts, imagens, audios, tudo tudo? nao quero erro, de forma alguma. cria regras, travas, tudo que vc puder").

A ideia: nada depende da minha memória. Cada mensagem, áudio, imagem, vídeo, documento, prompt e link da exportação ganha
um número, e a leitura só fecha quando TODOS têm registro. O que não deu para ler também é registrado, com o motivo.

Os passos (P = MATERIAIS-GRUPO-WPP-APPYON/<AAAA-MM-DD>):
  1. preparar <o .zip, a pasta ou o .txt> --leitura AAAA-MM-DD
        abre a exportação, confere que nenhuma linha ficou de fora, troca os telefones, e-mails e senhas, dá o número a
        cada mensagem (M0001…) e a cada arquivo (A = áudio, I = imagem, V = vídeo, F = figurinha, D = documento) e link (L)
     respostas P <chat.md>  (opcional) a exportação do computador, que diz a que mensagem cada um respondeu: junta as duas
  2. transcrever P          os áudios (e o som dos vídeos) por 2 modelos; onde os 2 discordam, o áudio fica pendente
     ouvir P A001 [--de 5 --ate 12]     ouve o trecho de novo, mais devagar, pelos 2 modelos (mais 2 votos)
     audio P A001 --texto "<o texto conferido>" [--duvida "<o que não deu para ouvir>"]
  3. ver P                  monta a tela de cada imagem, vídeo, figurinha e PDF, com um código escrito na própria tela
     olhei P I001 --codigo "<os códigos lidos na tela>" --descricao "<o que mostra>" [--texto "<o texto da imagem>"]
           [--git sim|nao]  (sim só sem telefone, documento, código de login ou rosto de terceiro: aí ela entra no git)
     resolver P <ID> --motivo "<por que não dá para ler, ou o que é>"     o que não veio, não abre ou é cartão de contato
     link P L001 --estado aberto|nao-abre|nao-abri --nota "<o que tem lá, ou o motivo>"
  4. blocos P               corta a conversa em blocos para ler, com um código em 3 partes em cada um (só depois do 2 e do 3)
  5. eu leio cada bloco inteiro e escrevo P/notas/bloco-NN.md:
        CODIGO: xxx-yyy-zzz
        M0001-M0004 | conversa
        M0005 | conversa | por que não interessa          (a mensagem com sinal de conteúdo vai sozinha, com o motivo)
        M0006 | dica | Felps | "o trecho igual" | o que é, em 1 linha | QUADRO
     tipos com conteúdo: dica, processo, numero, ferramenta, prompt, copy, aviso, pergunta, link, contato
     destinos: QUADRO, FILA, FATOS, PLANO, CONTATOS, COMUNIDADE, LICOES, LEIA ou "nada: motivo"
     No documento de destino, a linha leva a referência G<ddmm>-M0006 (ex.: G2312-M0006).
  6. conferir P             tudo de uma vez; só com "PASSOU" grava o CONFERIDO.json, e sem ele o commit do LEIA.md não sai
  placar P                  quanto já foi lido (a resposta ao aluno leva esta linha enquanto a leitura estiver aberta)

O que fica no git: a conversa sem os telefones, o inventário, as notas e o LEIA.md. Em P/midia/ (fora do git): os arquivos
originais, o .txt com os números, as telas e os blocos. O teste com os erros plantados: testar_ler_grupo.py.
"""
import argparse
import collections
import datetime
import hashlib
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import unicodedata
import zipfile

RAIZ = os.path.abspath(os.environ.get('GRUPO_RAIZ') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
BASE = os.path.join(RAIZ, 'MATERIAIS-GRUPO-WPP-APPYON')
QUEM = os.path.join(BASE, 'QUEM-E-QUEM.md')
ALUNO = 'Guilherme (o aluno)'
CONTEUDO = ('dica', 'processo', 'numero', 'ferramenta', 'prompt', 'copy', 'aviso', 'pergunta', 'link', 'contato')
SEM = ('conversa', 'piada', 'logistica')
DESTINOS = {'QUADRO': 'COMUNIDADE-E-ESTRATEGIA.md', 'COMUNIDADE': 'COMUNIDADE-E-ESTRATEGIA.md',
            'FILA': 'FILA-DE-IDEIAS-E-TESTES.md', 'FATOS': 'FATOS-DO-ALUNO.md', 'PLANO': 'PLANO-MVM-LEGACY-APPYON.md',
            'CONTATOS': 'CONTATOS-ALUNOS.md', 'LICOES': 'LICOES-FLOW-E-PROMPTS.md', 'LEIA': None}
PRE = {'audio': 'A', 'imagem': 'I', 'video': 'V', 'figurinha': 'F', 'documento': 'D', 'contato': 'C', 'nao-veio': 'N'}
EXT = {'.opus': 'audio', '.ogg': 'audio', '.m4a': 'audio', '.mp3': 'audio', '.aac': 'audio', '.wav': 'audio', '.amr': 'audio',
       '.jpg': 'imagem', '.jpeg': 'imagem', '.png': 'imagem', '.heic': 'imagem', '.gif': 'imagem', '.webp': 'figurinha',
       '.mp4': 'video', '.mov': 'video', '.3gp': 'video', '.webm': 'video', '.mkv': 'video', '.vcf': 'contato'}
INV = '\u200e\u200f\u202a\u202b\u202c\u2066\u2067\u2068\u2069\ufeff'
IOS = re.compile(r'^\[(\d{1,4})[/.-](\d{1,2})[/.-](\d{2,4}),?\s+(\d{1,2}):(\d{2})(?::\d{2})?\s*([AaPp]\.?[Mm]\.?)?\]\s?(.*)$')
AND = re.compile(r'^(\d{1,2})[/.-](\d{1,2})[/.-](\d{2,4}),?\s+(?:às\s+)?(\d{1,2}):(\d{2})(?::\d{2})?\s*([AaPp]\.?[Mm]\.?)?\s+-\s(.*)$')
ANEXO = re.compile(r'<(?:anexado|attached|adjunto):\s*([^>]+)>|^(.+?\.\w{2,5}) \((?:arquivo anexado|file attached)\)', re.M)
OCULTA = re.compile(r'^<?(?:m[ií]dia (?:oculta|omitida)|media omitted|(?:[aá]udio|imagem|v[ií]deo|figurinha|gif|documento|cart[aã]o do contato|'
                    r'nota de v[ií]deo|mensagem de voz|image|video|audio|sticker|document|contact card)\s+(?:ocultad[oa]|omitid[oa]|omitted))>?$', re.I | re.M)
UNICA = re.compile(r'visualiza[cç][aã]o [uú]nica|view once', re.I)
APAGADA = re.compile(r'^(?:mensagem apagada|esta mensagem foi apagada|voc[eê] apagou esta mensagem|this message was deleted|you deleted this message)', re.I)
SISTEMA = re.compile(r'criptografia de ponta|end-to-end encrypted|entrou usando|entrou no grupo|adicion(ou|ado)|saiu( do grupo)?$|removeu|criou (o |este )?grupo|'
                     r'mudou (o|a|as|seu)|agora [eé] admin|mensagens tempor[aá]rias|fixou uma mensagem|joined using|added|left$|created group|changed (the|this)', re.I)
LINK = re.compile(r'https?://[^\s<>"\'\)\]]+|\bwww\.[^\s<>"\'\)\]]+|\b(?:discord\.gg|t\.me|wa\.me|chat\.whatsapp\.com)/[^\s<>"\'\)\]]+', re.I)
FONE = re.compile(r'(?<![\w/=.,-])(?:\+\s?\d{1,3}[\s.-]?)?(?:\(\d{2,3}\)\s?|\d{2}[\s.-])9?\s?\d{4}[\s.-]?\d{4}(?![\w/-])'
                  r'|(?<![\w/=.,-])(?!(?:19|20)\d\d-(?:19|20)\d\d)9?\d{4}-\d{4}(?![\w/-])|(?<![\w/=.,-])9\d{4}\s\d{4}(?![\w/-])'
                  r'|\+\s?\d[\d\s().-]{8,17}\d(?!\w)|(?<![\w/=.,-])(?:55)?\d{2}9\d{8}(?![\w/-])|(?<![\d.])\d{3}\.\d{3}\.\d{3}-\d{2}(?!\d)')
CREDENCIAL = re.compile(r'\S+@\S+\.\w{2,}\s*[:|;]\s*\S+|(?:senha|password|pass)\s*(?:é|eh|:|=)\s*\S+|\bsk-[\w-]{16,}|\b(?:ghp|gho|AIza|xox[bp])[\w-]{16,}', re.I)
EMAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.-]+\w')
SINAL = re.compile(r'\d|%|r\$|usd|\bk\b|\bviews?\b|cont(a|as)\b|muse|flow|heygen|veo\b|omni|kling|claude|gpt|gemini|proxy|vpn|geelark|multilogin|firemail|outlook|'
                   r'\bchip|avatar|copy|copies|hook|gancho|roteiro|prompt|miner|viral|viraliz|scop|story|stories|funil|checkout|clique|vend(a|e|i|eu|as|endo)|comiss|'
                   r'face\b|insta|p[aá]gina|perfil|\bdms?\b|automa|manychat|restri|bloque|bani|caiu|cair|derrub|shadow|aquec|hashtag|legenda|cta\b|link|'
                   r'gustavo|iorhan|kobata|kadu|appyon|manifest|numerolog|life path|love reading|quiz|postar|posto\b|postei|hor[aá]rio|crédito|credito|assina|plano|token|cort(e|a)|capcut|voz|eleven', re.I)
NUM = r'(?:\d[\d.,]*|zero|uma?|dois|duas|tr[eê]s|quatro|cinco|seis|meia|sete|oito|nove|dez|onze|doze|treze|quatorze|catorze|quinze|dezesseis|dezessete|dezoito|dezenove|' \
      r'vinte|trinta|quarenta|cinquenta|sessenta|setenta|oitenta|noventa|cem|cento|duzent[oa]s|trezent[oa]s|quatrocent[oa]s|quinhent[oa]s|seiscent[oa]s|setecent[oa]s|oitocent[oa]s|novecent[oa]s|mil|milh[aã]o|milh[oõ]es|bilh[oõ]es)'
CRITICA = re.compile(r'^(?:' + NUM + r'|n[aã]o|nunca|nem|sem|s[oó]|sempre|vez(es)?|views?)$', re.I)


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', s).strip()


def limpa(s):
    s = ''.join(c for c in s if c not in INV)
    return s.replace('\u202f', ' ').replace('\u00a0', ' ')


def sha(b):
    return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()


def le(p, padrao=None):
    if not os.path.exists(p):
        return padrao
    return json.load(open(p, encoding='utf-8'))


def grava(p, d):
    tmp = p + '.tmp'
    json.dump(d, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    os.replace(tmp, p)


def pasta(p):
    p = p if os.path.isabs(p) else (os.path.join(BASE, p) if re.match(r'^\d{4}-\d\d-\d\d\w*$', p) else os.path.join(RAIZ, p))
    if not os.path.exists(os.path.join(p, 'inventario.json')):
        sys.exit(f'Sem o inventario.json em {p}: rode antes o "preparar".')
    return p


def abre(p):
    return le(os.path.join(p, 'inventario.json'))


def fecha(p, inv):
    grava(os.path.join(p, 'inventario.json'), inv)
    escreve_conversa(p, inv)


# ---------------------------------------------------------------- quem é quem
def quem():
    """A tabela do QUEM-E-QUEM.md: | como aparece no grupo | nome no Discord | o que sabemos |."""
    mapa = {}
    if os.path.exists(QUEM):
        for l in open(QUEM, encoding='utf-8'):
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            if l.strip().startswith('|') and len(c) >= 2 and c[0] and not set(c[0]) <= set('-: ') and norm(c[0]) != 'como aparece no grupo':
                for jeito in c[0].split(';'):
                    mapa[chave_autor(jeito)] = c[1]
    return mapa


def chave_autor(a):
    a = limpa(a).strip().lstrip('~').strip()
    d = re.sub(r'\D', '', a)
    if len(d) >= 8 and not re.search(r'[a-zA-Z]', a):
        return 'final ' + d[-4:]
    m = re.match(r'(?:n[uú]mero )?final (\d{4})$', a, re.I)
    return 'final ' + m.group(1) if m else (norm(a) or a)  # o nome só com emoji (o Yago virou "🎰", 27/12/2026) fica como está


def nomes_da_pessoa(a):
    """Os outros jeitos em que a mesma pessoa já apareceu, pela linha dela no QUEM-E-QUEM.md, como saem na exportação."""
    eu, r = chave_autor(a) if a else None, []
    if eu and os.path.exists(QUEM):
        for l in open(QUEM, encoding='utf-8'):
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            jeitos = [j.strip() for j in c[0].split(';')] if l.strip().startswith('|') and len(c) >= 2 else []
            if any(chave_autor(j) == eu for j in jeitos):
                r += [f'{pre}{j}' for j in jeitos for pre in ('~ ', '', '~') if f'{pre}{j}' != a]
    return r


def sem_dado(t, conta):
    """Tira telefone, e-mail e senha do texto (o link fica inteiro, menos o wa.me, que é um telefone)."""
    guard = []

    def g(m):
        u = m.group(0)
        if re.search(r'wa\.me/|phone=|whatsapp\.com/send', u, re.I):
            conta['telefone'] += 1
            return '[link do WhatsApp com número]'
        guard.append(u)
        return f'\x00{len(guard) - 1}\x00'

    def troca(rx, por, chave, s):
        def f(m):
            conta[chave] += 1
            return por
        return rx.sub(f, s)
    t = troca(CREDENCIAL, '[login ou senha]', 'senha', t)
    t = LINK.sub(g, t)
    t = troca(EMAIL, '[e-mail]', 'e-mail', t)
    # a menção (@) a quem não está salvo vem como telefone: fica só o final, para saber de quem se fala
    t = re.sub(r'@\+?\d{5,12}(\d{4})\b', lambda m: f'@[final {m.group(1)}]', t)
    t = troca(FONE, '[número]', 'telefone', t)
    return re.sub(r'\x00(\d+)\x00', lambda m: guard[int(m.group(1))], t)


# ---------------------------------------------------------------- 1. preparar
def ler_txt(texto):
    """As mensagens do .txt. Devolve (mensagens, linhas órfãs). Toda linha tem de cair em alguma mensagem."""
    linhas = texto.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    while linhas and not linhas[-1].strip():
        linhas.pop()
    cab = [(IOS.match(limpa(l)) or AND.match(limpa(l))) for l in linhas]
    datas = [(int(m.group(1)), int(m.group(2))) for m in cab if m]
    if not datas:
        sys.exit('Nenhuma linha com data e hora no .txt: não é a exportação do WhatsApp, ou o formato é novo (olhar as 5 primeiras linhas).')
    mes_na_frente = any(b > 12 for _, b in datas) and not any(a > 12 for a, _ in datas)
    msgs, orfas = [], []
    for i, (l, m) in enumerate(zip(linhas, cab)):
        if not m:
            if msgs:
                msgs[-1]['linhas'].append(limpa(l))
            elif l.strip():
                orfas.append((i + 1, l))
            continue
        a, b, ano, h, mi, ap, resto = m.groups()
        a, b, ano, h = int(a), int(b), int(ano), int(h)
        if mes_na_frente:
            a, b = b, a
        ano = ano + 2000 if ano < 100 else ano
        if ap:
            h = h % 12 + (12 if ap[0].lower() == 'p' else 0)
        resto = limpa(resto)
        ma = re.match(r'^([^:\n]{1,70}?):(?:\s(.*)|)$', resto, re.S)
        # no iPhone, o aviso do WhatsApp vem com o nome do grupo na frente e uma marca invisível no começo do texto; no Android,
        # vem sem "nome:" (o "o BH adicionou o cara" de uma pessoa segue sendo dela)
        cru_corpo = re.match(r'^[^\]]*\]\s?[^:]{1,80}?:\s(.*)$', l.lstrip(INV), re.S)
        if ma and IOS.match(limpa(l)):
            eh_sis = bool(cru_corpo and cru_corpo.group(1)[:1] == '\u200e' and SISTEMA.search(ma.group(2) or '') and not ANEXO.search(resto))
        else:
            eh_sis = bool(ma and re.search(r'\b(mudou|alterou|adicionou|removeu|criou|changed|added)\b', ma.group(1), re.I))
        if ma and not eh_sis:
            autor, corpo = ma.group(1).strip(), ma.group(2) or ''
        else:
            autor, corpo = None, resto
        msgs.append({'quando': datetime.datetime(ano, b, a, h, int(mi)), 'autor': autor, 'linhas': [corpo], 'linha': i + 1})
    total = sum(len(m['linhas']) for m in msgs) + len(orfas)
    if total + sum(1 for l in linhas[:msgs[0]['linha'] - 1] if not l.strip()) != len(linhas):
        sys.exit(f'ERRO: {len(linhas)} linhas no .txt e {total} nas mensagens: alguma ficou de fora. Não siga.')
    return msgs, orfas, len(linhas)


def nome_zip(it):
    """O nome certo do arquivo: o iPhone grava o acento em UTF-8 sem avisar, e o Python lia "Edição" como "Edic╠ºa╠âo"
    (23/12/2026: o documento do briza aparecia como "não veio")."""
    n = it.filename
    if not it.flag_bits & 0x800:
        try:
            n = n.encode('cp437').decode('utf-8')
        except (UnicodeEncodeError, UnicodeDecodeError):
            pass
    return unicodedata.normalize('NFC', n)


def ja_lidas(msgs, antes, ult):
    """As impressões das mensagens e quais já foram lidas. A mesma mensagem pode sair com 1 minuto de diferença entre a
    exportação do celular e a do computador (7 em 23/12/2026): ela conta como lida quando a da leitura anterior, com o
    mesmo autor e o mesmo texto, ficou sem par nesta exportação."""
    impressoes, vez, corpo = [], collections.Counter(), []
    for m in msgs:
        c = (m['quando'], m['autor'], '\n'.join(m['linhas']))
        k = f"{c[0]:%Y-%m-%d %H:%M}|{c[1]}|{c[2]}"
        vez[k] += 1
        impressoes.append(sha(f'{k}|{vez[k]}')[:20])
        corpo.append(c)
    usadas = {h for h in impressoes if h in antes}
    lidas = [h in antes for h in impressoes]
    # quem trocou de nome no WhatsApp entre 2 exportações (27/12/2026: 278 mensagens antigas do Yago voltaram como novas)
    outros = {au: nomes_da_pessoa(au) for au in {c[1] for c in corpo} if au}
    vez2 = collections.Counter()
    for i, (q, au, tx) in enumerate(corpo):
        for nome in outros.get(au, ()):
            k = f'{q:%Y-%m-%d %H:%M}|{nome}|{tx}'
            vez2[k] += 1
            h = sha(f'{k}|{vez2[k]}')[:20]
            if not lidas[i] and h in antes and h not in usadas:
                usadas.add(h)
                lidas[i] = True
    for i, (q, au, tx) in enumerate(corpo):
        if lidas[i] or not ult or f'{q:%Y-%m-%d %H:%M}' > ult:
            continue
        for d, au in [(d, n) for d in (-1, 1) for n in [au, *outros.get(au, ())]]:
            k = f'{q + datetime.timedelta(minutes=d):%Y-%m-%d %H:%M}|{au}|{tx}'
            par = next((h for h in (sha(f'{k}|{v}')[:20] for v in range(1, 9)) if h in antes and h not in usadas), None)
            if par:
                usadas.add(par)
                lidas[i] = True
                break
    return impressoes, lidas


def preparar(a):
    if not re.match(r'^\d{4}-\d\d-\d\d\w*$', a.leitura):
        sys.exit('--leitura no formato AAAA-MM-DD (uma 2ª do mesmo dia: AAAA-MM-DDb).')
    P = os.path.join(BASE, a.leitura)
    M = os.path.join(P, 'midia')
    arqs = os.path.join(M, 'arquivos')
    if os.path.exists(arqs):
        shutil.rmtree(arqs)  # só o que esta ferramenta extraiu antes; o original é o .zip do aluno
    os.makedirs(arqs)
    ent = os.path.abspath(a.entrada)
    # abrir: só o nome do arquivo, sem as pastas de dentro (nada de sair da pasta)
    if os.path.isdir(ent):
        fontes = [(os.path.basename(x), os.path.join(d, x)) for d, _, fs in os.walk(ent) for x in fs]
        for n, c in fontes:
            shutil.copyfile(c, os.path.join(arqs, n))
        impressao = sha(''.join(sorted(n + sha(open(c, 'rb').read()) for n, c in fontes)))
    elif zipfile.is_zipfile(ent):
        impressao = sha(open(ent, 'rb').read())
        with zipfile.ZipFile(ent) as z:
            ruim = z.testzip()
            if ruim:
                sys.exit(f'O .zip está com defeito em "{ruim}": pedir de novo ao aluno.')
            for it in z.infolist():
                n = os.path.basename(nome_zip(it))
                if it.is_dir() or not n or n.startswith('._'):
                    continue
                dest = os.path.join(arqs, n)
                if os.path.exists(dest):
                    sys.exit(f'2 arquivos com o mesmo nome no .zip ("{n}"): olhar à mão antes de seguir.')
                with z.open(it) as o, open(dest, 'wb') as w:
                    shutil.copyfileobj(o, w)
    else:
        impressao = sha(open(ent, 'rb').read())
        shutil.copyfile(ent, os.path.join(arqs, os.path.basename(ent)))
    antigo = le(os.path.join(P, 'inventario.json'))
    if antigo and antigo['origem']['sha256'] == impressao:
        print(f'Mesma exportação de antes: os arquivos voltaram para {arqs} e o que já foi lido ficou como estava.')
        fecha(P, antigo)
        print(placar(P, antigo))
        return
    if antigo and not a.refazer:
        sys.exit(f'Já existe a leitura {a.leitura}, de outro arquivo. Use outro nome (ex.: {a.leitura}b) ou --refazer.')
    todos = sorted(os.listdir(arqs))
    txts = [n for n in todos if n.lower().endswith('.txt')]
    conv = [n for n in txts if n.lower() == '_chat.txt' or re.search(r'whatsapp', n, re.I)] or (txts if len(txts) == 1 else [])
    if len(conv) != 1:
        sys.exit(f'Não achei 1 (e só 1) .txt da conversa: {txts}')
    cru = open(os.path.join(arqs, conv[0]), encoding='utf-8-sig', errors='strict').read()
    msgs, orfas, nl = ler_txt(cru)

    # o que já foi lido numa leitura de antes não entra de novo
    antes, ult = set(), None
    for d in sorted(os.listdir(BASE)) if os.path.isdir(BASE) else []:
        iv = le(os.path.join(BASE, d, 'inventario.json')) if d != a.leitura else None
        if iv:
            antes |= set(iv['impressoes'])
            ult = max(ult or '', iv['origem']['ultima'])
    impressoes, lidas = ja_lidas(msgs, antes, ult)
    novas = [(m, h) for m, h, l in zip(msgs, impressoes, lidas) if not l]
    repet = len(msgs) - len(novas)
    buraco = bool(antes) and repet == 0

    mapa, conta = quem(), collections.Counter()
    inv = {'origem': {'arquivo': os.path.basename(ent), 'sha256': impressao, 'linhas': nl, 'mensagens_no_txt': len(msgs),
                      'repetidas_da_leitura_anterior': repet, 'orfas': len(orfas), 'primeira': f"{msgs[0]['quando']:%Y-%m-%d %H:%M}",
                      'ultima': f"{msgs[-1]['quando']:%Y-%m-%d %H:%M}"},
           'autores': {}, 'mensagens': [], 'midias': {}, 'links': {}, 'blocos': [], 'impressoes': [h for _, h in novas]}
    cont, usados, url_id, trocas = collections.Counter(), set(), {}, []

    def nova_midia(tipo, arquivo, mid, extra=None):
        cont[tipo] += 1
        i = f'{PRE[tipo]}{cont[tipo]:03d}'
        inv['midias'][i] = {'tipo': tipo, 'arquivo': arquivo, 'mensagem': mid, 'estado': 'pendente', **(extra or {})}
        return i
    for n, (m, _) in enumerate(novas, 1):
        mid = f'M{n:04d}'
        corpo = '\n'.join(m['linhas']).strip()
        ch = chave_autor(m['autor']) if m['autor'] else None
        if ch and ch not in inv['autores']:
            inv['autores'][ch] = {'nome': mapa.get(ch), 'mensagens': 0}
        if ch:
            inv['autores'][ch]['mensagens'] += 1
        ids = []
        for x in ANEXO.finditer(corpo):
            nome = unicodedata.normalize('NFC', (x.group(1) or x.group(2)).strip())
            tipo = EXT.get(os.path.splitext(nome)[1].lower(), 'documento')
            tem = nome in todos
            if tem and nome in usados:
                ids.append(nova_midia('nao-veio', nome, mid, {'nota': 'o mesmo arquivo citado em 2 mensagens'}))
                continue
            usados.add(nome)
            dig = sha(open(os.path.join(arqs, nome), 'rb').read()) if tem else None
            ids.append(nova_midia(tipo if tem else 'nao-veio', nome, mid,
                                  {'sha256': dig} if tem else {'nota': f'a conversa cita o arquivo ({tipo}) e ele não veio no .zip'}))
        resto = ANEXO.sub('', corpo).strip()
        for x in OCULTA.finditer(resto):
            ids.append(nova_midia('nao-veio', None, mid, {'nota': f'"{x.group(0)}": a exportação não trouxe a mídia'}))
        if UNICA.search(resto) or (not corpo and m['autor']):
            ids.append(nova_midia('nao-veio', None, mid, {'nota': 'visualização única, capa de álbum ou mensagem vazia: a exportação não traz'}))
        texto = sem_dado(OCULTA.sub('', resto).strip(), conta)
        if re.search(r'\[(?:número|e-mail|login ou senha|link do WhatsApp com número)\]', texto):
            trocas.append(f'{mid}: {texto[:140]!r}')
        if APAGADA.search(resto):
            texto = '[mensagem apagada por quem mandou]'
        ls = []
        for u in LINK.findall(texto):
            u = u.rstrip('.,;:!?')
            if u not in url_id:
                url_id[u] = f'L{len(url_id) + 1:03d}'
                inv['links'][url_id[u]] = {'url': u, 'mensagens': [], 'estado': 'pendente'}
            inv['links'][url_id[u]]['mensagens'].append(mid)
            ls.append(url_id[u])
        inv['mensagens'].append({'id': mid, 'quando': f"{m['quando']:%Y-%m-%d %H:%M}", 'autor': ch, 'texto': texto, 'midias': ids, 'links': ls})
    # os arquivos do .zip que nenhuma mensagem nova cita
    citados_antes = '\n'.join('\n'.join(m['linhas']) for m in msgs)
    for n in todos:
        if n in usados or n == conv[0]:
            continue
        if n in citados_antes and repet:
            continue  # de uma mensagem já lida na leitura anterior
        nova_midia(EXT.get(os.path.splitext(n)[1].lower(), 'documento'), n, None, {'nota': 'veio no .zip e nenhuma mensagem cita',
                                                                                   'sha256': sha(open(os.path.join(arqs, n), 'rb').read())})
    inv['tirados'] = dict(conta)
    os.makedirs(os.path.join(P, 'notas'), exist_ok=True)
    fecha(P, inv)
    c = collections.Counter(x['tipo'] for x in inv['midias'].values())
    print(f'PREPARADA: {P}')
    print(f'- {nl} linhas no .txt, todas em alguma mensagem ({len(orfas)} antes da 1ª data). {len(msgs)} mensagens, de {inv["origem"]["primeira"]} a {inv["origem"]["ultima"]}; '
          f'{repet} já lidas antes, {len(novas)} novas.')
    print('- Arquivos e mídias: ' + (', '.join(f'{v} {k}' for k, v in sorted(c.items())) or 'nenhum') + f'; {len(inv["links"])} links.')
    print(f'- Tirados do texto: {dict(conta) or "nada"}.')
    for x in trocas:
        print('    · conferir a troca (o original está no .txt da pasta midia/): ' + x)
    if orfas:
        print('- ATENÇÃO, linhas antes da 1ª data:', orfas[:5])
    if buraco:
        print(f'- BURACO: nenhuma mensagem da leitura anterior (que foi até {ult}) aparece nesta. Pedir a exportação desde lá.')
        inv['origem']['buraco'] = ult
        fecha(P, inv)
    if len(msgs) in (9999, 10000, 10001, 39999, 40000, 40001):
        print('- O total bate com o limite de exportação do WhatsApp: pode faltar o começo.')
    sem = [f'{k} ({v["mensagens"]})' for k, v in inv['autores'].items() if not v['nome']]
    if sem:
        print(f'- SEM NOME NO QUEM-E-QUEM.md ({len(sem)}): ' + '; '.join(sem))


def nome_de(inv, ch):
    if ch is None:
        return 'WhatsApp (aviso do grupo)'
    n = (inv['autores'].get(ch) or {}).get('nome')
    if n:
        return n
    return f'número {ch}' if re.match(r'final \d{4}$', ch) else ch


def mencao(inv, t):
    return re.sub(r'@\[(final \d{4})\]', lambda m: '@' + ((inv['autores'].get(m.group(1)) or {}).get('nome') or f'[{m.group(1)}]'), t)


def corpo_de(inv, m, tags=True):
    """O texto da mensagem com a transcrição, a descrição e o texto das mídias dela."""
    out = [m['texto']] if m['texto'] else []
    for i in m['midias']:
        x = inv['midias'][i]
        cab = f'[{x["tipo"]} {i}' + (f', {x["segundos"]} s' if x.get('segundos') else '') + ']' if tags else ''
        if x['estado'] == 'pendente':
            out.append(f'{cab} PENDENTE'.strip())
            continue
        partes = []
        if x.get('transcricao') is not None:
            partes.append((f'(fala) ' if tags else '') + (x['transcricao'] or 'sem fala'))
        if x.get('duvida'):
            partes.append(f'(duvidoso: {x["duvida"]})')
        if x.get('descricao'):
            partes.append(('(mostra) ' if tags else '') + x['descricao'])
        if x.get('texto'):
            partes.append(('(texto) ' if tags else '') + x['texto'])
        if x.get('motivo'):
            partes.append(('(não lido) ' if tags else '') + x['motivo'])
        out.append(f'{cab} ' + ' '.join(partes))
    return '\n'.join(out).strip()


def resposta_de(inv, m):
    """A que mensagem ela responde (só com o "respostas"). Fica fora do corpo: o trecho citado é fala de outra pessoa."""
    r = m.get('resposta')
    if not r:
        return ''
    q = ((inv['autores'].get(r['autor']) or {}).get('nome') or r['autor'])
    return f'> respondendo a: @{q} ' + mencao(inv, r['texto']).replace('\n', ' ') + '\n'


def respostas(a):
    """Junta a exportação do computador (.md, com "> _autor: trecho_") à do celular (com a mídia)."""
    P = pasta(a.pasta)
    inv = abre(P)
    poe_nomes(P, inv)
    cru = open(a.md, encoding='utf-8-sig').read().replace('\r', '')
    por_nome = collections.defaultdict(list)
    for k, v in inv['autores'].items():
        por_nome[v['nome'] or k].append(k)
    mapa = quem()

    def dono(x):
        x = x.strip()
        if norm(x) == 'voce':
            n = mapa.get('voce') or mapa.get('guilherme') or ALUNO
        else:
            d = re.sub(r'\D', '', x)
            n = mapa.get(f'final {d[-4:]}') if len(d) > 7 else mapa.get(chave_autor(x))
            if not n:
                return f'final {d[-4:]}' if len(d) > 7 else chave_autor(x)
        return (por_nome.get(n) or [n])[0]
    MES = dict(zip('janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split(), range(1, 13)))
    dia, md = '', []
    for l in cru.split('\n'):
        m = re.match(r'^## (\d{1,2}) de (\S+) de (\d{4})', l)
        if m:
            dia = f'{m.group(3)}-{MES[m.group(2).lower()]:02d}-{int(m.group(1)):02d}'
            continue
        m = re.match(r'^\[(\d\d:\d\d)\] (?:\*\*(.+?):\*\*|__(.*?)__) ?(.*)$', l)
        if m:
            md.append({'quando': f'{dia} {m.group(1)}', 'autor': dono(m.group(2)) if m.group(2) else None, 'cita': [], 'texto': [m.group(4)] if m.group(4) else []})
        elif md:
            c = md[-1]['cita']  # a citação de 2 linhas ou mais só leva o ">" na 1ª e fecha com "_" na última
            aberta = c and c[0].startswith('> _') and not c[-1].rstrip().endswith('_') and not md[-1]['texto']
            (c if (l.startswith('> ') and not md[-1]['texto']) or aberta else md[-1]['texto']).append(l)
    so = lambda x: re.sub(r'\W+', '', norm(re.sub(r'\[(Imagem|V[ií]deo|Figurinha|Mensagem de voz|Mensagem de album|Documento|GIF|[ÁA]udio)\]|<Mensagem editada>', '', x)))
    minuto = lambda q: datetime.datetime.strptime(q, '%Y-%m-%d %H:%M')
    msgs, usado, casadas, postas, sem = inv['mensagens'], set(), 0, 0, []
    for x in md:
        if x['autor'] is None:
            continue
        alvo, melhor = None, None
        for k, m in enumerate(msgs):
            if k in usado or m['autor'] != x['autor'] or abs((minuto(m['quando']) - minuto(x['quando'])).total_seconds()) > 60:
                continue
            c1, c2 = so('\n'.join(x['texto'])), so(m['texto'])
            if c1[:60] == c2[:60]:
                alvo = k
                break
        if alvo is None:
            sem.append(f'{x["quando"]} {x["autor"]}: {" ".join(x["texto"])[:70]}')
            continue
        usado.add(alvo)
        casadas += 1
        if x['cita']:
            c = '\n'.join(re.sub(r'^> ?', '', z) for z in x['cita']).strip().strip('_')
            q, _, tr = c.partition(': ')
            msgs[alvo]['resposta'] = {'autor': dono(q), 'texto': sem_dado(tr, collections.Counter())}
            postas += 1
    inv['origem']['respostas'] = {'casadas': casadas, 'do_md': len(md), 'com_resposta': postas}
    fecha(P, inv)
    print(f'{casadas} mensagens casadas de {len(md)} do .md; {postas} com a resposta. Sem par: {len(sem)}')
    for x in sem[:20]:
        print('   - ' + x)


def escreve_conversa(p, inv):
    """A conversa inteira no formato das leituras do Discord (a ficha_aluno.py e o conferir_aviso.py leem)."""
    o = inv['origem']
    L = [f'# O grupo do WhatsApp dos alunos que rodam a Appyon · {os.path.basename(p)}', '',
         f'{len(inv["mensagens"])} mensagens novas; a exportação vai de {o["primeira"]} a {o["ultima"]}. Os telefones, e-mails e senhas foram trocados. '
         + ('A que mensagem cada um respondeu veio da exportação do computador; as reações não vêm.' if o.get('respostas') else
            'A exportação do WhatsApp não diz a que mensagem cada um respondeu nem as reações.'), '']
    dia = ''
    for m in inv['mensagens']:
        d = m['quando']
        if d[:10] != dia:
            dia = d[:10]
            L += ['', f'## {dia[8:10]}/{dia[5:7]}/{dia[:4]}']
        L += ['', f'**{d[11:13]}h{d[14:16]} · {nome_de(inv, m["autor"])}**', resposta_de(inv, m) + f'[{m["id"]}] ' + (mencao(inv, corpo_de(inv, m)) or '(vazia)')]
    open(os.path.join(p, 'conversa.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')


# ---------------------------------------------------------------- 2. os áudios
# Os 2 modelos rodam sem dica de vocabulário: no teste de 23/12/2026 com o áudio do Felps de 21/12 13h14, a dica fez o modelo
# trocar "se não passar das 200 views" por "passado a 200 views" e engolir "11:11, 4:44 espalhado". Sem ela, os 2 ouviram certo
# (o modelo small, usado até aqui, tinha ouvido "duas vezes"). O que eles sempre erram nos nomes é trocado depois:
NOMES = [(r'\bhulk\b', 'hook'), (r'\b(?:reidin|rei ?gen|hei ?gen|ray ?gen|hey ?jen)\b', 'HeyGen'), (r'\b(?:muz|mius|miuse)\b', 'Muse'),
         (r'\b(?:many|meni|mini) ?chat\b', 'ManyChat'), (r'\b(?:gui|gi|dji) ?lark\b', 'GeeLark')]


def nomes_certos(t):
    for a, b in NOMES:
        t = re.sub(a, b, t, flags=re.I)
    return t


def segundos(f):
    r = subprocess.run(['ffprobe', '-v', 'quiet', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
    try:
        return round(float(r), 1)
    except ValueError:
        return 0.0


def palavras(t):
    return re.findall(r'[\wÀ-ú$%]+(?:[.,]\d+)?', t.lower())


IGUAIS = {'ta': 'esta', 'to': 'estou', 'pra': 'para', 'pro': 'para', 'ce': 'voce', 'vc': 'voce', 'tava': 'estava', 'ne': '', 'um': '1', 'uma': '1',
          **{w: str(k) for k, w in enumerate('zero x dois tres quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete dezoito dezenove vinte'.split()) if w != 'x'},
          'duas': '2', 'trinta': '30', 'quarenta': '40', 'cinquenta': '50', 'sessenta': '60', 'setenta': '70', 'oitenta': '80', 'noventa': '90', 'cem': '100',
          'duzentas': '200', 'duzentos': '200', 'trezentas': '300', 'trezentos': '300', 'quinhentas': '500', 'quinhentos': '500', 'mil': '1000'}
MIUDAS = set('e a o as os é ah eh ai aí ó oh né se de do da que mas então tipo assim hum uhum na no'.split()) | {''}


def divergencias(a, b):
    """Onde os 2 modelos ouviram diferente. A crítica mexe em número, negação ou "views"."""
    import difflib
    pa, pb = palavras(a), palavras(b)
    chave = lambda w: IGUAIS.get(norm(w), norm(w))  # "três" e "3", "tá" e "está" são a mesma coisa
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [chave(x) for x in pa], [chave(x) for x in pb], autojunk=False).get_opcodes():
        if op == 'equal':
            continue
        x, y = pa[i1:i2], pb[j1:j2]
        if all(w in MIUDAS for w in x + y):
            continue  # "é", "né", "aí" a mais ou a menos não muda a frase
        crit = any(CRITICA.match(w) for w in x + y) or max(len(x), len(y)) >= 4
        out.append({'a': ' '.join(pa[max(0, i1 - 3):i1]) + ' [' + ' '.join(x) + '] ' + ' '.join(pa[i2:i2 + 2]), 'b': ' '.join(y), 'critica': crit})
    return out


def transcrever(a):
    P = pasta(a.pasta)
    inv = abre(P)
    arqs = os.path.join(P, 'midia', 'arquivos')
    fila = [(i, x) for i, x in inv['midias'].items() if x['tipo'] in ('audio', 'video') and (not x.get('modelos') or a.de_novo)]
    if not fila:
        print('Nenhum áudio para transcrever.')
        return
    import numpy as np
    from faster_whisper import WhisperModel
    sons = {}
    for i, x in fila:
        f = os.path.join(arqs, x['arquivo'])
        x['segundos'] = segundos(f)
        raw = subprocess.run(['ffmpeg', '-loglevel', 'quiet', '-i', f, '-vn', '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
        sons[i] = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    guarda = os.path.join(P, 'midia', 'transcricoes.json')  # se parar no meio, continua de onde parou
    feito = le(guarda, {}) if not a.de_novo else {}
    res = {i: feito.get(i, {}) for i, _ in fila}
    for modelo in (a.modelo1, a.modelo2):
        if all(modelo in res[i] for i, _ in fila):
            continue
        m = WhisperModel(modelo, device='cpu', compute_type='int8')
        for i, x in fila:
            if modelo in res[i]:
                continue
            if len(sons[i]) < 1600:
                res[i][modelo] = {'texto': '', 'ate': 0}
                continue
            segs, _ = m.transcribe(sons[i], language='pt', beam_size=5, vad_filter=False, condition_on_previous_text=False)
            segs = list(segs)
            res[i][modelo] = {'texto': nomes_certos(' '.join(s.text.strip() for s in segs)), 'ate': round(segs[-1].end, 1) if segs else 0}
            grava(guarda, res)
            print(f'{modelo} · {i} ({x["segundos"]} s) ok', flush=True)
        del m
    for i, x in fila:
        t1, t2 = res[i][a.modelo1], res[i][a.modelo2]
        x['modelos'] = {a.modelo1: t1['texto'], a.modelo2: t2['texto']}
        x['divergencias'] = divergencias(t1['texto'], t2['texto'])
        x['falta_fim'] = bool(x['segundos'] and x['segundos'] - max(t1['ate'], t2['ate']) > 4)
        n1 = palavras(t1['texto'])
        x['repete'] = any(n1[k:k + 4] == n1[k + 4:k + 8] == n1[k + 8:k + 12] for k in range(len(n1)))
        x['transcricao'] = t1['texto']
        if x['tipo'] == 'audio':
            ok = not x['divergencias'] and not x['falta_fim'] and not x['repete'] and n1
            x['estado'] = 'ok' if ok else 'pendente'
        print(f'\n{i} · {x["segundos"]} s · {x["estado"]}' + (' · FALTA O FIM' if x['falta_fim'] else '') + (' · REPETE' if x['repete'] else ''))
        print('   ' + t1['texto'])
        for d in x['divergencias']:
            print(f'   {"!!" if d["critica"] else " ?"} {d["a"]}  ⟵ o outro modelo: "{d["b"]}"')
    # 24/12/2026: enquanto os modelos rodavam, eu registrei as imagens, e o inventário velho gravou por cima; agora só o que é da transcrição entra no de agora
    novo = abre(P)
    for i, x in fila:
        novo['midias'][i].update({k: x[k] for k in ('segundos', 'modelos', 'divergencias', 'falta_fim', 'repete', 'transcricao')} | ({'estado': x['estado']} if x['tipo'] == 'audio' else {}))
    inv = novo
    fecha(P, inv)
    pend = [i for i, x in inv['midias'].items() if x['tipo'] == 'audio' and x['estado'] == 'pendente']
    print(f'\n{len(pend)} áudio(s) para conferir (onde os 2 modelos discordam, ouvir o trecho de novo): {", ".join(pend) or "nenhum"}')


def ouvir(a):
    """Ouve de novo um trecho, mais devagar, pelos 2 modelos, com o segundo de cada frase: mais 2 votos onde eles discordaram."""
    P = pasta(a.pasta)
    x = abre(P)['midias'][a.id]
    import numpy as np
    from faster_whisper import WhisperModel
    f = os.path.join(P, 'midia', 'arquivos', x['arquivo'])
    corte = (['-ss', str(a.de)] if a.de else []) + (['-to', str(a.ate)] if a.ate else [])
    raw = subprocess.run(['ffmpeg', '-loglevel', 'quiet', *corte, '-i', f, '-vn', '-af', f'highpass=f=80,loudnorm,atempo={a.vel}', '-f', 's16le', '-ac', '1', '-ar', '16000', '-'],
                         capture_output=True).stdout
    som = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    for modelo in a.modelos.split(','):
        segs, _ = WhisperModel(modelo, device='cpu', compute_type='int8').transcribe(som, language='pt', beam_size=5, condition_on_previous_text=False)
        print(f'== {modelo}, a {a.vel} da velocidade')
        for s in segs:
            print(f'   {s.start * a.vel + (a.de or 0):5.1f} s  {nomes_certos(s.text.strip())}')


def audio(a):
    P = pasta(a.pasta)
    inv = abre(P)
    x = inv['midias'].get(a.id)
    if not x or x['tipo'] not in ('audio', 'video'):
        sys.exit('Esse ID não é de áudio nem de vídeo.')
    if not x.get('modelos'):
        sys.exit('TRAVA: antes de fechar, rode o "transcrever" (os 2 modelos).')
    texto = a.texto.strip()
    if not texto and any(len(palavras(t)) > 3 for t in x['modelos'].values()):
        sys.exit('TRAVA: os modelos ouviram fala e o texto veio vazio.')
    base = [norm(w) for t in x['modelos'].values() for w in palavras(t)]
    fora = [w for w in palavras(texto) if norm(w) not in base]
    curto = min(len(palavras(t)) for t in x['modelos'].values())
    if len(palavras(texto)) < 0.8 * curto:
        sys.exit(f'TRAVA: o texto tem {len(palavras(texto))} palavras e o menor dos modelos, {curto}: faltou pedaço. O texto é a fala inteira, não um resumo.')
    if fora and not a.corrigi:
        sys.exit('TRAVA: palavras que nenhum dos 2 modelos ouviu: ' + ', '.join(dict.fromkeys(fora)) +
                 '. Se ouvi o trecho de novo e é isso mesmo, repetir com --corrigi "<como conferi>".')
    x.update(transcricao=texto, estado='ok' if x['tipo'] == 'audio' else x['estado'], fala_conferida=True)
    if a.corrigi:
        x['corrigi'] = a.corrigi
    if a.duvida:
        x['duvida'] = sem_dado(a.duvida, collections.Counter())
    fecha(P, inv)
    print(f'{a.id}: fala fechada' + (f', com dúvida ({a.duvida})' if a.duvida else '') + '. ' + placar(P, inv))


# ---------------------------------------------------------------- 3. as imagens, os vídeos, as figurinhas e os documentos
def faixa(im, codigo, rotulo):
    from PIL import Image, ImageDraw, ImageFont
    im = im.convert('RGB')
    if im.width < 520:
        im = im.resize((520, round(im.height * 520 / im.width)))
    out = Image.new('RGB', (im.width, im.height + 44), 'white')
    out.paste(im, (0, 0))
    try:
        f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
    except OSError:
        f = ImageFont.load_default(24)
    ImageDraw.Draw(out).text((10, im.height + 8), f'{rotulo}   codigo {codigo}', fill='black', font=f)
    return out


def codigo():
    return ''.join(secrets.choice('acdefhkmnprtuvwxy347') for _ in range(4))


def ver(a):
    from PIL import Image, ImageOps, ImageSequence
    P = pasta(a.pasta)
    inv = abre(P)
    arqs, tela = os.path.join(P, 'midia', 'arquivos'), os.path.join(P, 'midia', 'telas')
    os.makedirs(tela, exist_ok=True)

    def fatias(im):
        im = ImageOps.exif_transpose(im).convert('RGB')
        if im.width > 1200:
            im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
        y, r = 0, []
        while True:
            r.append(im.crop((0, y, im.width, min(im.height, y + 1500))))
            if y + 1500 >= im.height:
                return r
            y += 1380

    def salva(i, ims, x):
        cs, nomes = [], []
        for k, im in enumerate(ims, 1):
            c = codigo()
            n = f'{i}-{k:02d}.png'
            faixa(im, c, f'{i} {k}/{len(ims)}').save(os.path.join(tela, n))
            cs.append(sha(c))
            nomes.append(n)
        x['codigos'], x['telas'] = cs, nomes
        print(f'{i} ({x["tipo"]}, {x["arquivo"]}): ' + ', '.join(os.path.join(tela, n) for n in nomes))
    vistos = {}
    for i, x in inv['midias'].items():
        if x['estado'] == 'pendente' and x['tipo'] in ('imagem', 'figurinha') and vistos.setdefault(x.get('sha256'), i) != i:
            print(f'{i}: o mesmo arquivo de {vistos[x["sha256"]]} (o registro de lá vale aqui)')
            continue
        if x['estado'] != 'pendente' or x['tipo'] in ('audio', 'nao-veio', 'contato') or (x.get('telas') and all(os.path.exists(os.path.join(tela, n)) for n in x['telas'])):
            continue
        f = os.path.join(arqs, x['arquivo'])
        ext = os.path.splitext(f)[1].lower()
        try:
            if x['tipo'] in ('imagem', 'figurinha'):
                im = Image.open(f)
                if getattr(im, 'n_frames', 1) > 1:
                    qs = [q.convert('RGB').copy() for q in ImageSequence.Iterator(im)]
                    im = qs[len(qs) // 2]
                salva(i, fatias(im), x)
            elif x['tipo'] == 'video':
                s = segundos(f)
                x['segundos'] = s
                n = max(4, min(48, int(s // 2) + 1))
                folhas, quadros = [], []
                for k in range(n):
                    t = s * (k + 0.5) / n
                    png = os.path.join(tela, f'.{i}-q.png')
                    subprocess.run(['ffmpeg', '-loglevel', 'quiet', '-y', '-ss', f'{t:.2f}', '-i', f, '-frames:v', '1', '-vf', 'scale=380:-2', png])
                    if os.path.exists(png):
                        quadros.append(Image.open(png).convert('RGB').copy())
                        os.remove(png)
                if not quadros:
                    raise ValueError('o ffmpeg não tirou nenhum quadro')
                for k in range(0, len(quadros), 8):
                    g = quadros[k:k + 8]
                    w, h = g[0].size
                    fo = Image.new('RGB', (4 * w, ((len(g) + 3) // 4) * h), 'white')
                    for j, q in enumerate(g):
                        fo.paste(q, ((j % 4) * w, (j // 4) * h))
                    folhas.append(fo)
                salva(i, folhas, x)
            elif ext == '.pdf':
                subprocess.run(['pdftoppm', '-r', '110', '-png', f, os.path.join(tela, f'.{i}-p')], check=True)
                pag = sorted(n for n in os.listdir(tela) if n.startswith(f'.{i}-p'))
                ims = []
                for n in pag:
                    ims += fatias(Image.open(os.path.join(tela, n)))
                    os.remove(os.path.join(tela, n))
                salva(i, ims, x)
            else:
                cru = None
                if ext in ('.txt', '.md', '.csv', '.json', '.srt', '.html', '.py', '.js'):
                    cru = open(f, encoding='utf-8', errors='replace').read()
                elif ext == '.docx':
                    with zipfile.ZipFile(f) as z:
                        xml = z.read('word/document.xml').decode('utf-8', 'replace')
                    cru = re.sub(r'<[^>]+>', '', re.sub(r'</w:p>', '\n', xml))
                if cru is None:
                    print(f'{i} ({x["arquivo"]}): sem jeito automático de abrir. Abrir à mão e usar o "resolver".')
                    continue
                os.makedirs(os.path.join(P, 'textos'), exist_ok=True)
                dest = os.path.join(P, 'textos', f'{i}.txt')
                open(dest, 'w', encoding='utf-8').write(sem_dado(cru, collections.Counter()))
                cs, ls = [codigo() for _ in range(3)], sem_dado(cru, collections.Counter()).split('\n')
                k = max(1, len(ls) // 3)
                n = f'{i}.txt'
                open(os.path.join(tela, n), 'w', encoding='utf-8').write('\n'.join(ls[:k] + [f'[[codigo {cs[0]}]]'] + ls[k:2 * k] + [f'[[codigo {cs[1]}]]'] + ls[2 * k:] + [f'[[codigo {cs[2]}]]']))
                x['codigos'], x['telas'], x['texto_inteiro'] = [sha(c) for c in cs], [n], f'textos/{i}.txt'
                print(f'{i} (documento, {x["arquivo"]}): {os.path.join(tela, n)}')
        except Exception as e:
            print(f'{i} ({x["arquivo"]}): NÃO ABRIU ({type(e).__name__}: {e}). Olhar à mão ou "resolver" com o motivo.')
    fecha(P, inv)


def olhei(a):
    P = pasta(a.pasta)
    inv = abre(P)
    x = inv['midias'].get(a.id)
    if not x or not x.get('codigos'):
        sys.exit('Esse ID não tem tela montada (rode o "ver" antes).')
    dados = re.findall(r'[a-z0-9]{4}', a.codigo.lower())
    if [sha(c) for c in dados] != x['codigos']:
        sys.exit(f'TRAVA: os códigos não batem ({len(x["codigos"])} tela(s)). Abrir cada uma com o Read e ler o código no rodapé.')
    if len(a.descricao.split()) < (2 if x['tipo'] == 'figurinha' else 6):
        sys.exit('TRAVA: descrição curta demais. Dizer o que a imagem mostra; com texto na tela, o --texto leva ele inteiro.')
    if x['tipo'] == 'video' and not x.get('modelos'):
        sys.exit('TRAVA: o som do vídeo ainda não foi transcrito (rode o "transcrever").')
    if x['tipo'] == 'video' and not x.get('fala_conferida') and (x['divergencias'] or x['falta_fim'] or x['repete']):
        sys.exit('TRAVA: a fala do vídeo tem divergência entre os 2 modelos; feche antes com o "audio".')
    if x['tipo'] == 'imagem' and a.git not in ('sim', 'nao'):
        sys.exit('TRAVA: dizer --git sim ou --git nao (nao: tem telefone, documento, código de login, dado ou rosto de terceiro).')
    x.update(estado='ok', descricao=sem_dado(a.descricao, collections.Counter()), texto=sem_dado(a.texto or '', collections.Counter()), git=a.git or 'nao')
    if a.git == 'sim':
        os.makedirs(os.path.join(P, 'imagens'), exist_ok=True)
        x['no_git'] = f'imagens/{a.id}{os.path.splitext(x["arquivo"])[1].lower()}'
        shutil.copyfile(os.path.join(P, 'midia', 'arquivos', x['arquivo']), os.path.join(P, x['no_git']))
    for j, y in inv['midias'].items():  # a mesma figurinha ou imagem mandada de novo
        if j != a.id and y['estado'] == 'pendente' and y['tipo'] in ('imagem', 'figurinha') and y.get('sha256') == x['sha256']:
            y.update(estado='ok', descricao=f'(igual a {a.id}) ' + x['descricao'], texto=x['texto'], git='nao')
            print(f'{j}: igual a {a.id}, registrada junto.')
    fecha(P, inv)
    print(f'{a.id}: registrada. ' + placar(P, inv))


def resolver(a):
    P = pasta(a.pasta)
    inv = abre(P)
    x = inv['midias'].get(a.id)
    if not x:
        sys.exit('ID que não existe.')
    if len(a.motivo.split()) < 4:
        sys.exit('TRAVA: o motivo em 1 frase de verdade.')
    if (x.get('codigos') or x.get('modelos')) and not a.mesmo_assim:
        sys.exit('TRAVA: esse arquivo abriu. Ler com o "olhei" ou o "audio" (ou --mesmo-assim, com o motivo).')
    x.update(estado='nao-lido', motivo=sem_dado(a.motivo, collections.Counter()))
    fecha(P, inv)
    print(f'{a.id}: fica como não lido, com o motivo. ' + placar(P, inv))


def link(a):
    P = pasta(a.pasta)
    inv = abre(P)
    x = inv['links'].get(a.id)
    if not x:
        sys.exit('Link que não existe.')
    if len(a.nota.split()) < 4:
        sys.exit('TRAVA: a nota diz o que tem no link, ou por que não abri.')
    x.update(estado=a.estado, nota=a.nota)
    fecha(P, inv)
    print(f'{a.id} ({x["url"][:80]}): {a.estado}. ' + placar(P, inv))


# ---------------------------------------------------------------- 4. os blocos
def digital(inv, ids):
    """A impressão do que está escrito num bloco (sem o nome da pessoa: descobrir quem é não obriga a reler)."""
    q = set(ids)
    return sha('\n'.join(f'{m["id"]}|{m["quando"]}|{m["autor"]}|{corpo_de(inv, m)}' + (f'|{m["resposta"]["autor"]}|{m["resposta"]["texto"]}' if m.get('resposta') else '') for m in inv['mensagens'] if m['id'] in q))


def blocos_velhos(inv):
    return [f'bloco-{b["n"]:02d}: a conversa mudou depois da leitura (rodar o "blocos" e reler)' for b in inv['blocos']
            if digital(inv, expande(f'{b["de"]}-{b["a"]}')) != b['texto']]


def sigilo(a):
    """Tira do que vai para o git a mensagem com assunto pessoal de terceiro (dívida, imposto, saúde; 27/12/2026, com o repositório
    público), DEPOIS de lida no bloco. O original fica em midia/, fora do git; a nota dela só pode ser "conversa"."""
    P = pasta(a.pasta); inv = abre(P); bom = [digital(inv, expande(f'{b["de"]}-{b["a"]}')) == b['texto'] for b in inv['blocos']]
    if not inv['blocos'] or not all(bom):
        sys.exit('TRAVA: o sigilo só entra depois dos blocos lidos, com eles em dia.')
    orig = os.path.join(P, 'midia', 'inventario-antes-do-sigilo.json')
    if not os.path.exists(orig):
        grava(orig, inv)
    marca, por_id = f'[assunto pessoal, fora do git: {a.motivo}]', {m['id']: m for m in inv['mensagens']}
    for i in [x for faixa in a.ids.split(',') for x in expande(faixa.strip())]:
        m = por_id[i]
        m['texto'] = marca
        for x in m['midias']:
            y = inv['midias'][x]
            for k in ('modelos', 'divergencias', 'duvida', 'texto'):
                y.pop(k, None)
            for k in ('transcricao', 'descricao'):
                if y.get(k):
                    y[k] = marca
        inv.setdefault('fora_do_git', []).append(i)
    for b in inv['blocos']:
        b['texto'] = digital(inv, expande(f'{b["de"]}-{b["a"]}'))
    fecha(P, inv)
    print(f'{len(inv["fora_do_git"])} mensagem(ns) fora do git; o original em {orig}')


def poe_nomes(P, inv):
    mapa, mudou = quem(), False
    for k, v in inv['autores'].items():
        if mapa.get(k) and mapa[k] != v['nome']:
            v['nome'], mudou = mapa[k], True
    if mudou:
        fecha(P, inv)


def contar(inv):
    """O que tem de ser contado ao aluno na resposta, mesmo o que eu achar que não serve para a Nora (23/12/2026; o aluno: "Eu pedi
    para você falar tudo para mim"): em 23/12 li o documento do Jean Lucas, que respondia a uma pergunta dele, e não contei."""
    v = {i: f'o documento {x["arquivo"]}' for i, x in inv['midias'].items() if x['tipo'] == 'documento'}
    v.update({i: 'o link ' + x['url'][:60] for i, x in inv['links'].items()})
    v.update({i: 'o print: ' + (x.get('descricao') or '')[:70] for i, x in inv['midias'].items()
              if x['tipo'] == 'imagem' and len(x.get('texto') or '') >= 100})
    v.update({m['id']: 'a pergunta do aluno: ' + re.sub(r'\s+', ' ', m['texto'])[:70] for m in inv['mensagens']
              if m['autor'] and nome_de(inv, m['autor']) == ALUNO and '?' in m['texto']})
    return v


def perguntas_de_antes(P):
    """As perguntas do aluno na leitura anterior: a resposta costuma cair na exportação seguinte."""
    ant = sorted(d for d in os.listdir(BASE) if d < os.path.basename(os.path.normpath(P)) and os.path.exists(os.path.join(BASE, d, 'inventario.json')))
    if not ant:
        return []
    with open(os.path.join(BASE, ant[-1], 'inventario.json'), encoding='utf-8') as g:
        inv = json.load(g)
    return [f'{i} ({ant[-1]}): {x}' for i, x in contar(inv).items() if i.startswith('M')]


def blocos(a):
    P = pasta(a.pasta)
    inv = abre(P)
    poe_nomes(P, inv)
    sem = [k for k, v in inv['autores'].items() if not v['nome']]
    if sem:
        sys.exit('TRAVA: sem o nome no QUEM-E-QUEM.md: ' + '; '.join(sem) + ' (perguntar ao aluno; se ele não souber, "não identificado (final NNNN)").')
    pend = [i for i, x in inv['midias'].items() if x['estado'] == 'pendente']
    if pend:
        sys.exit(f'TRAVA: {len(pend)} mídia(s) sem ler ({", ".join(pend[:30])}). A conversa se lê com os áudios e as imagens no lugar deles.')
    if inv['blocos'] and not a.de_novo and not blocos_velhos(inv) and os.path.isdir(os.path.join(P, 'midia', 'blocos')):
        sys.exit('Os blocos já existem e a conversa não mudou: seguir a leitura neles (--de-novo troca os códigos e obriga a reler).')
    d = os.path.join(P, 'midia', 'blocos')
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    grupos, atual, tam = [], [], 0
    for m in inv['mensagens']:
        t = f'**{m["quando"][8:10]}/{m["quando"][5:7]} {m["quando"][11:]} · {nome_de(inv, m["autor"])}** [{m["id"]}]\n' + resposta_de(inv, m) + (mencao(inv, corpo_de(inv, m)) or '(vazia)') + '\n'
        if atual and tam + len(t) > 16000:
            grupos.append(atual)
            atual, tam = [], 0
        atual.append((m['id'], t))
        tam += len(t)
    if atual:
        grupos.append(atual)
    inv['blocos'] = []
    for n, g in enumerate(grupos, 1):
        cs, k = [codigo()[:3] for _ in range(3)], len(g)
        L = [f'# Bloco {n} de {len(grupos)}: {g[0][0]} a {g[-1][0]}\n']
        for j, (_, t) in enumerate(g):
            L.append(t)
            if j == k // 3:
                L.append(f'[[código, 1ª parte: {cs[0]}]]\n')
            if j == (2 * k) // 3:
                L.append(f'[[código, 2ª parte: {cs[1]}]]\n')
        L.append(f'[[código, 3ª parte: {cs[2]}]]')
        open(os.path.join(d, f'bloco-{n:02d}.md'), 'w', encoding='utf-8').write('\n'.join(L))
        inv['blocos'].append({'n': n, 'de': g[0][0], 'a': g[-1][0], 'codigo': sha('-'.join(cs)), 'texto': digital(inv, [i for i, _ in g])})
    fecha(P, inv)
    print(f'{len(grupos)} bloco(s) em {d}. Ler cada um INTEIRO (Read) e escrever {P}/notas/bloco-NN.md.')
    for x in perguntas_de_antes(P):
        print('  a pergunta do aluno na leitura anterior (ver se alguém respondeu nesta): ' + x)


# ---------------------------------------------------------------- 5. conferir
def expande(t):
    m = re.match(r'^M(\d{4})(?:\s*-\s*M?(\d{4}))?$', t.strip())
    if not m:
        return None
    a, b = int(m.group(1)), int(m.group(2) or m.group(1))
    return [f'M{i:04d}' for i in range(a, b + 1)] if b >= a else None


def igual(s):
    s = s.replace('“', '"').replace('”', '"').replace('’', "'").replace('‘', "'")
    return re.sub(r'\s+', ' ', s).strip().strip('"').strip()


def ler_notas(P, inv):
    """As linhas das notas: (bloco, nº da linha, ids, tipo, campos). E os erros de forma."""
    linhas, erros, feitos = [], [], set()
    por_id = {m['id']: m for m in inv['mensagens']}
    for b in inv['blocos']:
        arq = os.path.join(P, 'notas', f'bloco-{b["n"]:02d}.md')
        nome = f'bloco-{b["n"]:02d}'
        if not os.path.exists(arq):
            erros.append(f'{nome}: sem as notas ({b["de"]} a {b["a"]})')
            continue
        txt = open(arq, encoding='utf-8').read()
        mc = re.search(r'^CODIGO:\s*(\S+)', txt, re.M)
        if not mc or sha(mc.group(1).strip().lower()) != b['codigo']:
            erros.append(f'{nome}: o código da leitura não bate (o bloco não foi lido até o fim, ou mudou)')
            continue
        dentro = set(expande(f'{b["de"]}-{b["a"]}'))
        for n, l in enumerate(txt.split('\n'), 1):
            if not re.match(r'^\s*(- )?M\d', l):
                if l.strip() and not re.match(r'^(CODIGO:|#|<!--)', l.strip()):
                    erros.append(f'{nome}:{n}: linha fora do formato: "{l.strip()[:70]}"')
                continue
            c = [x.strip() for x in re.sub(r'^\s*- ', '', l).split(' | ')]
            ids = expande(c[0])
            tipo = norm(c[1]) if len(c) > 1 else ''
            if not ids or tipo not in CONTEUDO + SEM:
                erros.append(f'{nome}:{n}: ID ou tipo que não existe: "{l.strip()[:70]}"')
                continue
            fora = [i for i in ids if i not in dentro or i not in por_id]
            if fora:
                erros.append(f'{nome}:{n}: {fora[0]} não é deste bloco')
                continue
            linhas.append((nome, n, ids, tipo, c[2:]))
        feitos.add(b['n'])
    return linhas, erros, feitos


def rev(P, inv):
    """Todos os erros da leitura, em grupos."""
    E = collections.OrderedDict()
    por_id = {m['id']: m for m in inv['mensagens']}
    corpo = {k: mencao(inv, corpo_de(inv, m, tags=False)) for k, m in por_id.items()}
    G = 'G' + os.path.basename(P)[8:10] + os.path.basename(P)[5:7] + os.path.basename(P)[10:]

    E['quem é quem'] = [f'{k} ({v["mensagens"]} mensagens): pôr no QUEM-E-QUEM.md (ou "não identificado")' for k, v in inv['autores'].items() if not v['nome']]
    E['mídias sem ler'] = [f'{i} ({x["tipo"]}, {x["mensagem"]})' for i, x in inv['midias'].items() if x['estado'] == 'pendente']
    E['links sem ver'] = [f'{i} {x["url"][:80]}' for i, x in inv['links'].items() if x['estado'] == 'pendente']
    E['a exportação'] = ([f'buraco desde a leitura anterior ({inv["origem"]["buraco"]})'] if inv['origem'].get('buraco') and not inv['origem'].get('buraco_ok') else []) + \
                        ([] if inv['blocos'] or not inv['mensagens'] else ['os blocos ainda não foram montados'])
    E['blocos velhos'] = blocos_velhos(inv)

    linhas, forma, _ = ler_notas(P, inv)
    E['notas'] = forma
    cobre = collections.defaultdict(list)
    for nome, n, ids, tipo, c in linhas:
        for i in ids:
            cobre[i].append((nome, n, tipo, c, len(ids)))
    if inv['blocos']:
        falta = [i for i in por_id if i not in cobre]
        E['mensagens sem nota'] = falta
    E['mensagem com 2 classes'] = [i for i, v in cobre.items() if any(t in SEM for *_, t, _, _ in v) and any(t in CONTEUDO for *_, t, _, _ in v)]
    segunda, citacao, autor, destino, refs = [], [], [], [], []
    docs = {}
    for i, v in cobre.items():
        m = por_id[i]
        if m['autor'] is None:
            continue
        com_midia = [x for x in m['midias'] if inv['midias'][x]['tipo'] != 'figurinha']
        sinal = bool(SINAL.search(LINK.sub(' link ', corpo[i]))) or len(corpo[i]) > 160 or com_midia or m['links']
        for nome, n, tipo, c, k in v:
            if tipo in SEM and sinal and (k > 1 or not c or len(c[0].split()) < 2):
                segunda.append(f'{nome}:{n}: {i} tem sinal de conteúdo ("{corpo[i][:60]}"): vai sozinha, com o motivo, ou vira nota')
    for nome, n, ids, tipo, c in linhas:
        if tipo in SEM:
            continue
        if len(c) != 4:
            citacao.append(f'{nome}:{n}: faltam campos (quem | "trecho" | o que é | destino)')
            continue
        q, trecho, oque, dest = c
        t = igual(trecho)
        juntos = [igual(corpo[i]) for i in ids]
        if not re.match(r'^["“].*["”]$', trecho):
            citacao.append(f'{nome}:{n}: o trecho tem de vir entre aspas, igual ao da mensagem')
        elif not t or not any(t in x for x in juntos + [igual(' '.join(corpo[i] for i in ids))]):
            citacao.append(f'{nome}:{n}: o trecho não existe em {ids[0]}: "{t[:70]}"')
        elif len(t.split()) < 3 and not re.search(r'\d|://', t) and all(len(x.split()) > 4 for x in juntos):
            citacao.append(f'{nome}:{n}: trecho curto demais (3 palavras ou mais, ou com o número)')
        donos = {norm(nome_de(inv, por_id[i]['autor'])) for i in ids}
        if norm(q) not in donos:
            autor.append(f'{nome}:{n}: a nota diz "{q}" e quem falou foi {" / ".join(sorted(donos))}')
        nums = lambda s: set(re.findall(r'\d+(?:[.,]\d+)*', s))
        meus = {x for i in ids for x in por_id[i]['midias'] + por_id[i]['links']}  # o ID da própria mídia ("I005") não é número do resumo
        soltos = nums(re.sub(r'\b[A-Z]\d{3}\b', lambda x: ' ' if x.group(0) in meus else x.group(0), oque)) - nums(' '.join(corpo[i] for i in ids))
        if soltos:
            citacao.append(f'{nome}:{n}: número no resumo que não está na mensagem: {", ".join(sorted(soltos))}')
        if re.match(r'^nada:\s*\S+(\s+\S+)+', dest):
            continue
        for d1 in [x.strip() for x in dest.split('+')]:
            if d1 not in DESTINOS:
                destino.append(f'{nome}:{n}: destino que não existe: "{d1}"')
                continue
            alvo = os.path.join(RAIZ, DESTINOS[d1]) if DESTINOS[d1] else os.path.join(P, 'LEIA.md')
            if alvo not in docs:
                docs[alvo] = open(alvo, encoding='utf-8').read() if os.path.exists(alvo) else ''
            texto = docs[alvo]
            if d1 == 'QUADRO':
                k = texto.find('## O QUADRO VIVO DO QUE OS ALUNOS FAZEM')
                texto = texto[k:] if k >= 0 else ''
            if not any(re.search(rf'{G}-{i}\b', texto) for i in ids):
                destino.append(f'{nome}:{n}: não achei {G}-{ids[0]} em {os.path.basename(alvo)}' + (' (no quadro vivo)' if d1 == 'QUADRO' else ''))
    E['conversa com sinal de conteúdo'] = segunda
    E['trecho ou número'] = citacao
    E['quem falou'] = autor
    E['destino'] = destino

    # o relatório
    leia, arq = [], os.path.join(P, 'LEIA.md')
    if not os.path.exists(arq):
        leia.append('sem o LEIA.md')
    else:
        t = open(arq, encoding='utf-8').read()
        for i, x in inv['midias'].items():
            if (x['estado'] == 'nao-lido' or x.get('duvida')) and not re.search(rf'\b{i}\b', t):
                leia.append(f'{i} ({"dúvida no áudio" if x.get("duvida") else "não lido"}) tem de estar no LEIA.md')
        for i, x in inv['links'].items():
            if x['estado'] == 'nao-abre' and i not in t:
                leia.append(f'{i} (link que não abre) tem de estar no LEIA.md')
        k = re.search(r'^## O que contar ao aluno.*$', t, re.M)
        parte = re.split(r'^## ', t[k.end():], maxsplit=1, flags=re.M)[0] if k else ''
        if not k:
            leia.append('falta a seção "## O que contar ao aluno" (o que chegou, o que é, e se serve ou não, com o porquê)')
        for i, x in contar(inv).items():
            if k and not re.search(rf'\b{i}\b', parte):
                leia.append(f'{i} ({x}) tem de estar em "O que contar ao aluno", mesmo se não servir para a Nora')
        for ch in {por_id[i]['autor'] for _, _, ids, tipo, _ in linhas if tipo in CONTEUDO for i in ids if por_id[i]['autor']}:
            if norm(nome_de(inv, ch)) not in norm(t):
                leia.append(f'{nome_de(inv, ch)} tem nota com conteúdo e não aparece no LEIA.md')
        for n, l in enumerate(t.split('\n'), 1):
            ids = re.findall(r'\bM\d{4}\b', l)
            for i in ids:
                if i not in por_id:
                    leia.append(f'LEIA.md:{n}: {i} não existe')
            tudo = igual(' '.join(corpo[i] for i in ids if i in por_id))
            for q in re.findall(r'["“]([^"“”]{8,})["”]', l) if ids else []:
                for ped in re.split(r'\s*(?:…|\.\.\.)\s*', q):
                    if len(ped.split()) >= 2 and igual(ped) not in tudo:
                        leia.append(f'LEIA.md:{n}: a citação não está em {", ".join(ids)}: "{ped[:60]}"')
    E['LEIA.md'] = leia
    E['dado de terceiro'] = vazou(P, inv)
    for x in set(m for m in docs):
        for r in set(re.findall(rf'{G}-(M\d{{4}})\b', docs[x])):
            if r not in por_id:
                refs.append(f'{os.path.basename(x)}: {G}-{r} não existe')
    E['referência errada'] = refs
    return E


def vazou(P, inv=None):
    out = []
    for d, ds, fs in os.walk(P):
        ds[:] = [x for x in ds if x != 'midia']
        for f in fs:
            c = os.path.join(d, f)
            r = os.path.relpath(c, P)
            if f.lower().endswith(('.md', '.txt', '.json')):
                t = open(c, encoding='utf-8', errors='ignore').read()
                if f == 'inventario.json':
                    t = re.sub(r'"(sha256|codigo|texto|arquivo|url)": "[0-9a-f]{20,}"|"[0-9a-f]{20,}"', '', t)
                t = LINK.sub(lambda m: ' ' if not re.search(r'wa\.me/\+?\d|phone=\d', m.group(0)) else m.group(0), t)
                t = re.sub(r'\d{4}-\d\d-\d\d \d\d:\d\d|\d{4}-\d\d-\d\d', '', t)
                t = re.sub(r'[\w-]*\d{4}-\d\d-\d\d[\w-]*\.\w+|(IMG|VID|PTT|AUD|STK|DOC)-\d+-WA\d+\.\w+', '', t)
                for m in FONE.finditer(t):
                    out.append(f'{r}: parece telefone ("{m.group(0).strip()[:4]}…")')
                for m in CREDENCIAL.finditer(t):
                    out.append(f'{r}: parece login ou senha')
            elif inv is None or not any(x.get('no_git') == r and x.get('git') == 'sim' for x in inv['midias'].values()):
                out.append(f'{r}: arquivo que não foi liberado para o git')
    return out


def impressao_final(P):
    h = hashlib.sha256()
    for d, ds, fs in os.walk(P):
        ds[:] = sorted(x for x in ds if x != 'midia')
        for f in sorted(fs):
            if f not in ('CONFERIDO.json',) and not f.endswith('.tmp'):
                h.update(os.path.relpath(os.path.join(d, f), P).encode())
                h.update(open(os.path.join(d, f), 'rb').read())
    return h.hexdigest()


def fechada(P):
    c = le(os.path.join(P, 'CONFERIDO.json'))
    return bool(c and c.get('impressao') == impressao_final(P))


def placar(P, inv=None):
    inv = inv or abre(P)
    linhas, _, feitos = ler_notas(P, inv)
    lidas = len({i for _, _, ids, _, _ in linhas for i in ids})
    M = inv['midias'].values()
    p = [f'mensagens {lidas}/{len(inv["mensagens"])}']
    for t, r in (('audio', 'áudios'), ('imagem', 'imagens'), ('video', 'vídeos'), ('figurinha', 'figurinhas'), ('documento', 'documentos')):
        g = [x for x in M if x['tipo'] == t]
        if g:
            p.append(f'{r} {sum(1 for x in g if x["estado"] == "ok")}/{len(g)}')
    if inv['links']:
        p.append(f'links {sum(1 for x in inv["links"].values() if x["estado"] != "pendente")}/{len(inv["links"])}')
    nl = sum(1 for x in M if x['estado'] == 'nao-lido')
    if nl:
        p.append(f'{nl} sem como ler (com o motivo)')
    return 'Placar da leitura: ' + ', '.join(p) + '.'


def conferir(a):
    P = pasta(a.pasta)
    inv = abre(P)
    poe_nomes(P, inv)
    E = rev(P, inv)
    ruins = 0
    for k, v in E.items():
        print(f'{"OK   " if not v else "TRAVA"} {k}' + (f': {len(v)}' if v else ''))
        for x in v[:a.quantos]:
            print('        - ' + x)
        if len(v) > a.quantos:
            print(f'        … e mais {len(v) - a.quantos}')
        ruins += len(v)
    print(placar(P, inv))
    alvo = os.path.join(P, 'CONFERIDO.json')
    if ruins:
        if os.path.exists(alvo):
            os.remove(alvo)
        print(f'NÃO PASSOU: {ruins} ponto(s).')
        sys.exit(1)
    grava(alvo, {'quando': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'), 'impressao': impressao_final(P), 'placar': placar(P, inv)})
    print('PASSOU: todas as mensagens, mídias e links têm registro.')
    print('AGORA, NA RESPOSTA AO ALUNO, contar cada item de "O que contar ao aluno" (também os que não servem, com o porquê):')
    for i, x in contar(inv).items():
        print(f'  - {i}: {x}')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='cmd', required=True)
    c = s.add_parser('preparar'); c.add_argument('entrada'); c.add_argument('--leitura', required=True); c.add_argument('--refazer', action='store_true'); c.set_defaults(f=preparar)
    c = s.add_parser('respostas'); c.add_argument('pasta'); c.add_argument('md'); c.set_defaults(f=respostas)
    c = s.add_parser('transcrever'); c.add_argument('pasta'); c.add_argument('--modelo1', default='large-v3-turbo'); c.add_argument('--modelo2', default='medium'); c.add_argument('--de-novo', action='store_true'); c.set_defaults(f=transcrever)
    c = s.add_parser('ouvir'); c.add_argument('pasta'); c.add_argument('id'); c.add_argument('--de', type=float, default=0); c.add_argument('--ate', type=float); c.add_argument('--vel', type=float, default=0.8); c.add_argument('--modelos', default='large-v3-turbo,medium'); c.set_defaults(f=ouvir)
    c = s.add_parser('audio'); c.add_argument('pasta'); c.add_argument('id'); c.add_argument('--texto', required=True); c.add_argument('--duvida'); c.add_argument('--corrigi'); c.set_defaults(f=audio)
    c = s.add_parser('ver'); c.add_argument('pasta'); c.set_defaults(f=ver)
    c = s.add_parser('olhei'); c.add_argument('pasta'); c.add_argument('id'); c.add_argument('--codigo', required=True); c.add_argument('--descricao', required=True); c.add_argument('--texto'); c.add_argument('--git', choices=('sim', 'nao')); c.set_defaults(f=olhei)
    c = s.add_parser('sigilo'); c.add_argument('pasta'); c.add_argument('ids'); c.add_argument('--motivo', required=True); c.set_defaults(f=sigilo)
    c = s.add_parser('resolver'); c.add_argument('pasta'); c.add_argument('id'); c.add_argument('--motivo', required=True); c.add_argument('--mesmo-assim', action='store_true'); c.set_defaults(f=resolver)
    c = s.add_parser('link'); c.add_argument('pasta'); c.add_argument('id'); c.add_argument('--estado', choices=('aberto', 'nao-abre', 'nao-abri'), required=True); c.add_argument('--nota', required=True); c.set_defaults(f=link)
    c = s.add_parser('blocos'); c.add_argument('pasta'); c.add_argument('--de-novo', action='store_true'); c.set_defaults(f=blocos)
    c = s.add_parser('conferir'); c.add_argument('pasta'); c.add_argument('--quantos', type=int, default=12); c.set_defaults(f=conferir)
    c = s.add_parser('placar'); c.add_argument('pasta'); c.set_defaults(f=lambda a: print(placar(pasta(a.pasta))))
    a = p.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
