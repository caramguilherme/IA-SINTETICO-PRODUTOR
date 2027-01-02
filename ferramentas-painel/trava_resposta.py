#!/usr/bin/env python3
"""As travas da resposta ao aluno (24/12/2026; o aluno: "Fazer as 6 travas"). Chamada pela trava_aviso_hook.py (hook Stop), no fim
de cada resposta. Barra a mensagem final (o que vem depois da última ferramenta) quando:
1. (a trava 1; a 1.1 e a 1.2) ela tem pergunta, sugestão ou "não achei" e nada foi procurado neste turno: o buscar.py com um termo do
   assunto, ou outra busca (ficha_aluno, buscar_assunto, conferir_volta, conferir_aviso, quem_falou, quem_apareceu), ou o FATOS lido.
   Medido em 24/12: de 133 respostas com pergunta ou sugestão, 42 tinham saído sem busca nenhuma;
2. (a trava 2; a 5.5 e a 6.2) ela leva um link do funil diferente, em qualquer letra, dos que estão no FATOS;
3. (a trava 3) falta contar um item de uma leitura do Discord ou de um material novo (fichas/.a_contar.json, escrito pelo
   contar_leitura.py e pela trava_envio.py). Para responder outra coisa no meio: a linha "Falta te contar: <n>".
4. (24/12/2026, o 2v do CONTATOS) um bloco de DM sai sem dizer a que mensagem da pessoa ele responde (o responde_a.py).
5. (24/12/2026, a 9.8) ela aprova uma imagem da Nora sem a conferência dos 10 pontos (conferir_imagem.py), aprovada nos últimos 30 minutos.
6. (24/12/2026, a 3.1b f) ela leva uma Ideia visual de um viral copiado sem o vídeo inteiro assistido (assistir_viral.py, o ASSISTIDO.json).
7. (25/12/2026, a 9.9) ela leva um prompt de imagem da Nora na cópia sem uma das partes do que deu certo (conferir_prompt_imagem.py).
8. (01/01/2027; o aluno, 2 vezes: "cade a sugestao de msg pra ela?") ele colou a conversa de uma pessoa do Face, ou pediu o que responder, e a resposta
   sai sem o texto pronto. Vê também a mensagem que ele manda no meio do trabalho. A conversa que chega só em print, sem texto, ela não enxerga.
9. (02/01/2027; o aluno, 3 vezes: "manda a da metade sempre, quando quer e nao tem saldo, e quando fala de conta, ou que nao tem nada") a pessoa do Face diz que não
   tem dinheiro e o texto sai sem a parte da cobrança menor (a 10-padrão do DM-AUTOMATICA-FACE.md). Fora: quem pediu para parar e quem fala em morrer.
O que ela NÃO garante: que eu entendi o que a busca achou.
Teste: python3 -I ferramentas-painel/testes/testar_seis_travas.py
"""
import importlib.util
import json
import os
import re
import sys
import unicodedata

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
A_CONTAR = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.a_contar.json')
PEDE = re.compile(r'\b(sugiro|minha sugestao|recomendo|minha recomendacao|eu faria|eu usaria|eu trocaria|nao achei|nao encontrei|nao esta registrad\w*|'
                  r'me manda|me confirma|me diz)\b')
OUTRAS = re.compile(r'(ficha_aluno|buscar_assunto|conferir_volta|conferir_aviso|quem_falou|quem_apareceu)\.py|FATOS-DO-ALUNO')
IMAGEM = re.compile(r'(\bimage(m|ns)\b[^.!?\n]{0,50}\b(aprovad\w+|ficou (boa|otima|perfeita|certa|pronta)|ta (boa|certa|otima|perfeita|pronta)|esta (boa|certa|otima|perfeita|pronta)|pode (usar|ir|subir|entrar))'
                    r'|\bpode (usar|subir|mandar|por|colocar) (essa|esta|a) (imagem|foto)\b|\baprov(o|ei|ada:?) (essa|esta|a) (imagem|foto)\b)')
LINK = re.compile(r'https?://[^\s)<>"\'`*|\]]+')


def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def turno(caminho):
    """(a mensagem do aluno, a minha mensagem final, os comandos deste turno), lendo só o fim do transcript."""
    tam, n = os.path.getsize(caminho), 16 << 20
    while True:
        with open(caminho, 'rb') as f:
            f.seek(max(0, tam - n))
            ls = f.read().decode('utf-8', 'ignore').split('\n')[(1 if n < tam else 0):]
        dele, final, cmds, achou = '', [], [], False
        for l in ls:
            try:
                e = json.loads(l)
            except ValueError:
                continue
            m = e.get('message') or {}
            c, papel = m.get('content'), m.get('role') or e.get('type')
            if papel == 'user' and not e.get('isMeta'):
                tx = c if isinstance(c, str) else ' '.join(b.get('text', '') for b in c if isinstance(b, dict) and b.get('type') == 'text') if isinstance(c, list) else ''
                if tx.strip():
                    dele, final, cmds, achou = tx, [], [], True
            elif papel == 'assistant' and isinstance(c, list):
                for b in c:
                    if not isinstance(b, dict):
                        continue
                    if b.get('type') == 'tool_use':
                        if b.get('name') != 'WrapUp':
                            cmds.append(json.dumps(b.get('input') or {}, ensure_ascii=False))
                        final = []
                    elif b.get('type') == 'text':
                        final.append(b.get('text', ''))
        if achou or n >= tam:
            return dele, '\n'.join(final), cmds
        n *= 4


PESSOA = re.compile(r'responding to a user comment|respondendo a um comentario de usuario|facebook created this chat|o facebook criou (este|esse) (chat|bate)|'
                    r'\b(oq|o que|o q) (eu )?respond|sugest\w+ de (msg|mensagem|resposta)|\bqual (eh |e |é )?a (msg|mensagem)\b')
SEM_TEXTO = re.compile(r'nao precisa (de resposta|responder)|nao respond(e|a|er)\b|deixa sem resposta')


def pessoa_sem_texto(caminho):
    """Os pedidos de resposta a uma pessoa do Face ainda sem o texto pronto (um bloco para copiar) nem o "não precisa responder"."""
    tam = os.path.getsize(caminho); pend = []
    with open(caminho, 'rb') as f:
        f.seek(max(0, tam - (16 << 20))); ls = f.read().decode('utf-8', 'ignore').split('\n')
    for l in ls:
        if '"user"' not in l[:3000] and '"assistant"' not in l[:3000] and '"queued_command"' not in l:
            continue
        try:
            e = json.loads(l)
        except ValueError:
            continue
        m, a = e.get('message') or {}, e.get('attachment') or {}
        c, papel = m.get('content'), m.get('role')
        if a.get('type') == 'queued_command' and a.get('humanTurn'):
            c, papel = a.get('prompt'), 'user'
        if e.get('isMeta') or e.get('isCompactSummary') or e.get('isSidechain') or not c:
            continue
        t = c if isinstance(c, str) else '\n'.join(b.get('text', '') for b in c if isinstance(b, dict) and b.get('type') == 'text')
        if papel == 'user' and 'This session is being continued' not in t[:300] and PESSOA.search(norm(re.sub(r'<system-reminder>.*?</system-reminder>', '', t, flags=re.S))):
            pend.append(re.sub(r'\s+', ' ', t)[:60])
        elif papel == 'assistant' and ('```' in t or SEM_TEXTO.search(norm(t))):
            pend = []
    return pend


SEM_DINHEIRO = re.compile(r"\b(no|any|enough|extra|the|more) (money|funds|cash)\b|\bbroke\b|\bmy bills\b|\b(can'?t|cannot|couldn'?t) afford\b|\bpennies\b|\bmoney\b.{0,30}\b(card|account)\b")
FORA_DA_METADE = re.compile(r"\bstop (messag|text|send|writ)|^\s*stop\W*$|\bunsubscribe\b|\b(want|going|ready) to die\b|\bkill myself\b|\bsuicid|\bend my life\b", re.M)


def sem_a_metade(dele, final):
    """A pessoa do Face diz que não tem dinheiro, e o texto pronto não leva a parte da cobrança menor."""
    d = norm(re.sub(r'<system-reminder>.*?</system-reminder>', '', dele, flags=re.S)).replace('’', "'")
    blocos = norm(' '.join(re.findall(r'```\w*\n(.*?)```', final, re.S)))
    return bool(PESSOA.search(d) and SEM_DINHEIRO.search(d) and not FORA_DA_METADE.search(d) and blocos and 'smaller first payment' not in blocos)


def limpa(t):
    """Sem os textos para copiar (as DMs passam pelo conferir_volta.py) e sem o que está entre aspas."""
    t = re.sub(r'```.*?(```|$)', ' ', t, flags=re.S)
    t = re.sub(r'(?m)^\s*>.*$', ' ', t)
    return re.sub(r'"[^"\n]*"|“[^”\n]*”|https?://\S+', ' ', t)


def procurou(cmds, dele, final):
    alvo = norm(dele + ' ' + final)
    for c in cmds:
        if OUTRAS.search(c):
            return True
        if 'buscar.py' in c:
            termos = [w for a, b in re.findall(r'\\"([^"\\]+)\\"|\'([^\']+)\'', c.split('buscar.py', 1)[1]) for w in re.findall(r'\w{4,}', norm(a or b))]
            if any(w[:5] in alvo for w in termos):
                return True
    return False


def links_certos():
    t = open(os.path.join(RAIZ, 'FATOS-DO-ALUNO.md'), encoding='utf-8').read()
    return {u.rstrip('.,;:') for u in LINK.findall(t) if 'auralyapp' in u and '\\_' not in u}


def do_funil(u):
    return bool(re.search(r'aural\w*\.com|[?&]aff=|dl7zx', u, re.I))


def faltam_contar(final):
    if not os.path.exists(A_CONTAR):
        return []
    itens = json.load(open(A_CONTAR, encoding='utf-8'))
    alvo = norm(final)
    if re.search(r'falta te contar: ?\**\d+', alvo):
        return []
    falta = []
    for i in itens:
        ps = re.findall(r'\w{4,}', norm(i['chave'])) or [norm(i['chave'])]
        if sum(p in alvo for p in ps) * 2 < len(ps):
            falta.append(i)
    if not falta:
        os.remove(A_CONTAR)
    return falta


def conferir(dados):
    caminho = dados.get('transcript_path') or ''
    if not os.path.exists(caminho):
        return ''
    dele, final, cmds = turno(caminho)
    if not final.strip():
        return ''
    erros, t = [], limpa(final)
    s = importlib.util.spec_from_file_location('lido_inteiro', os.path.join(RAIZ, 'ferramentas-painel', 'lido_inteiro.py'))
    li = importlib.util.module_from_spec(s); s.loader.exec_module(li)
    for f in li.sessao_nova(caminho, dados.get('cwd') or ''):
        erros.append(f'A SESSÃO NOVA (o item 6 da seção 0): leia inteiro com o Read antes de responder: {f}')
    pede = '?' in t or PEDE.search(norm(t))
    if pede and not procurou(cmds, dele, final):
        erros.append('A BUSCA (a 1.1): a resposta tem pergunta, sugestão ou "não achei", e nada foi procurado neste turno. Rode python3 -I '
                     'ferramentas-painel/buscar.py com 3 ou mais termos do assunto (e o FATOS), leia o que sair e veja se o aluno já respondeu, já decidiu '
                     'ou já mandou. Se sim, tire a pergunta ou a sugestão.')
    certos = links_certos()
    for u in {x.rstrip('.,;:') for x in LINK.findall(final)}:
        if do_funil(u) and u not in certos:
            erros.append(f'O LINK (a 5.5): "{u}" não é igual, letra por letra, a nenhum link do funil no FATOS. Copie de lá.')
    marca = os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.passou.json')
    if os.path.exists(marca):
        s = importlib.util.spec_from_file_location('responde_a', os.path.join(RAIZ, 'ferramentas-painel', 'responde_a.py'))
        ra = importlib.util.module_from_spec(s); s.loader.exec_module(ra)
        for e in ra.no_final(final, {k: v for k, v in json.load(open(marca, encoding='utf-8')).items() if v.get('partes')}):
            erros.append(f'A QUE RESPONDE (o 2v): {e}. O formato: **Responde a:** "<a fala da pessoa>" e, embaixo, o bloco só com o que vai nela.')
    if IMAGEM.search(norm(t)):
        s = importlib.util.spec_from_file_location('conferir_imagem', os.path.join(RAIZ, 'ferramentas-painel', 'conferir_imagem.py'))
        ci = importlib.util.module_from_spec(s); s.loader.exec_module(ci)
        if ci.recente() != 'aprovada':
            erros.append('A IMAGEM DA NORA (a 9.8): a resposta aprova uma imagem, e não há conferência APROVADA dos últimos 30 minutos. Rode python3 -I '
                         'ferramentas-painel/conferir_imagem.py preparar <imagem> [--viral <print>], abra a folha e feche os 10 pontos.')
    if '```' in final:
        s = importlib.util.spec_from_file_location('assistir_viral', os.path.join(RAIZ, 'ferramentas-painel', 'assistir_viral.py'))
        av = importlib.util.module_from_spec(s); s.loader.exec_module(av)
        for v in av.sem_conferir(final):
            erros.append(f'O VIRAL INTEIRO (a 3.1b f): a Ideia visual que começa por "{v[:60]}" não foi conferida contra o vídeo todo. Rode python3 -I '
                         'ferramentas-painel/assistir_viral.py preparar <vídeo>, abra TODAS as folhas e feche com os 10 itens e cada frase.')
        s = importlib.util.spec_from_file_location('conferir_prompt_imagem', os.path.join(RAIZ, 'ferramentas-painel', 'conferir_prompt_imagem.py'))
        cp = importlib.util.module_from_spec(s); s.loader.exec_module(cp)
        for b in re.findall(r'```\w*\n(.*?)```', final, re.S):
            if f := cp.falta(b):
                erros.append('O PROMPT DA IMAGEM (a 9.9): ' + '; '.join(f) + '. O modelo está na skill prompt-nano-banana (referencias/cenario-pela-referencia-felps.md).')
    for x in pessoa_sem_texto(caminho):
        erros.append(f'O TEXTO PARA A PESSOA: ele mandou "{x}" e ainda não recebeu a resposta pronta. Dê o texto num bloco para copiar, com a tradução (o '
                     'DM-AUTOMATICA-FACE.md), ou escreva que não precisa responder e por quê.')
    if sem_a_metade(dele, final):
        erros.append('A DA METADE (decisão dele, 02/01/2027): a pessoa diz que não tem dinheiro, e o texto não leva a parte da cobrança menor. Use a 10-padrão do '
                     'DM-AUTOMATICA-FACE.md, sem prometer a metade e com as contas dela em primeiro lugar.')
    falta = faltam_contar(final)
    if falta:
        erros.append('FALTA CONTAR AO ALUNO: ' + '; '.join(f'{i["chave"]} ({i["o_que"][:90]})' for i in falta[:15]) + '. Ponha cada um na mensagem final, também o '
                     f'que não serve, com o porquê; ou, se a resposta é sobre outra coisa, a linha "Falta te contar: {len(falta)}".')
    return ('TRAVAS DA RESPOSTA (24/12/2026):\n- ' + '\n- '.join(erros)) if erros else ''


if __name__ == '__main__':
    try:
        erro = conferir(json.load(sys.stdin))
    except ValueError:
        sys.exit(0)
    if erro:
        print(erro, file=sys.stderr)
        sys.exit(2)
