#!/usr/bin/env python3
"""Cada trecho da volta com a mensagem que ele responde (24/12/2026; o aluno, sobre a volta ao Lucas Dusi: "eu respondo o que em cada msg
que ele mandou? quero que tenha isso nas suas sugestoes de resp"; o item 2v do CONTATOS). No arquivo da sugestão, uma linha ">>" antes de
cada trecho diz a que fala ele responde:

    >> Já subo vídeo de venda kkk mas é por ansiedade msm
    kkkk ansiedade que vende ta valendo
    >> áudio de 17h39
    …
    >> mensagem nova            (só a 1ª DM ou a retomada; com outra resposta na volta, não: o 2m12)

O conferir_volta.py barra a sugestão sem a marca e a marca que não é fala da pessoa; a trava_contatos_commit.py aceita o bloco com as marcas;
a trava_resposta.py barra a resposta ao aluno em que um bloco da DM sai sem o "Responde a" em cima."""
import os, re, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # o hook abre este arquivo por fora, sem a pasta no caminho

NOVA = re.compile(r'^\(?(mensagem nova|1a dm|primeira dm|solta)\)?$')
MIDIA = re.compile(r'^(audio|imagem|figurinha|foto|print|video)\b.*?(\d{1,2}) ?[h: ] ?(\d{2})\b')


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower().replace('ª', 'a')).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9]+', ' ', s)).strip()


def separa(texto):
    """(o texto sem as marcas, [(a marca, [as linhas do trecho])]); o que vem antes da 1ª marca fica com a marca vazia."""
    partes, limpo = [], []
    for l in texto.strip().split('\n'):
        if l.startswith('>>'):
            partes.append((l[2:].strip().strip('"“”'), []))
        elif l.strip():
            if not partes:
                partes.append(('', []))
            partes[-1][1].append(l.rstrip())
            limpo.append(l.rstrip())
    return '\n'.join(limpo), partes


def confere(partes, falas):
    """Os erros das marcas; falas = as linhas "- [arquivo, data hora] fala" do conferir_volta.falas_originais."""
    erros = []
    textos = [' ' + norm(l.split('] ', 1)[-1]) + ' ' for l in falas]
    rotulos = ' '.join(l.split('] ', 1)[0] for l in falas)
    for marca, linhas in partes:
        n = norm(marca.replace('…', ' ').replace('...', ' '))
        if not n:
            erros.append(f'o trecho "{linhas[0][:60] if linhas else ""}" não diz a que mensagem responde (">> <a fala da pessoa>")')
        elif not linhas:
            erros.append(f'a marca "{marca[:60]}" ficou sem trecho embaixo')
        elif NOVA.match(n):
            continue
        elif MIDIA.match(n) and re.search(r'\b0?%d:%s\b' % (int(MIDIA.match(n).group(2)), MIDIA.match(n).group(3)), rotulos):
            continue
        elif not any(' ' + n + ' ' in t for t in textos):
            erros.append(f'a marca "{marca[:80]}" não é fala da pessoa em nenhum arquivo das DMs: copie a fala como ela escreveu')
    # 28/12/2026 (o aluno, com a volta ao Castanho: "mandei assim pra vc entender o jeito de escrever/perguntar/responder"; o 2m10 e o 2m12):
    # o assunto novo não vai numa mensagem à parte, entra na última resposta. A "mensagem nova" só vale quando a volta não responde a nada.
    if any(NOVA.match(norm(m)) for m, _ in partes) and any(m and not NOVA.match(norm(m)) for m, _ in partes):
        erros.append('a "mensagem nova" junto com respostas (o 2m12): ponha as linhas dela no fim da última resposta, sem mensagem à parte')
    return erros


def no_final(final, feitas):
    """Os blocos de DM da resposta ao aluno sem o "Responde a" em cima; feitas = o .passou.json (texto e partes)."""
    erros, antes = [], ''
    ped = re.split(r'(```[^\n]*\n.*?(?:```|$))', final, flags=re.S)
    for p in ped:
        if not p.startswith('```'):
            antes = p
            continue
        cab, corpo = p.split('\n', 1)
        ls = [l.strip() for l in corpo.rstrip('`').split('\n') if len(l.split()) >= 3]
        # a volta que mais bate com o bloco; no empate, a última (24/12/2026: a versão trocada do Dudu Moletta, com a mesma linha
        # do fim noutra fala, dava alarme falso na versão nova)
        bate = [(sum(l in {x.strip() for x in (f.get('texto') or '').split('\n')} for l in ls), i, f) for i, f in enumerate(feitas.values())]
        for f in [max(bate, key=lambda x: x[:2])[2]] if bate and max(bate, key=lambda x: x[:2])[0] else []:
            import entendi  # 30/12/2026: o que eu entendi da pessoa sai junto, para o aluno pegar o erro antes de mandar
            erros += [x for x in entendi.no_final(final, f) if x not in erros]
            marcas = [norm(m.replace('…', ' ').replace('...', ' ')) for m, linhas in f['partes'] if any(l.strip() in ls for l in linhas)]
            topo = norm(antes)
            if len(marcas) > 1:
                erros.append(f'o bloco "{ls[0][:50]}" junta {len(marcas)} respostas: um bloco para cada mensagem respondida')
            elif not re.search(r'\bresponde\w*\b|\bmensagem nova\b|\bsolta\b', topo) or (marcas and not NOVA.match(marcas[0]) and marcas[0] not in topo):
                erros.append(f'o bloco "{ls[0][:50]}" saiu sem o Responde a: "{(f["partes"][0][0] if not marcas else marcas[0])[:60]}" em cima')
        antes = ''
    return erros
