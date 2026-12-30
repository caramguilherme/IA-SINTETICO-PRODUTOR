#!/usr/bin/env python3
"""A prova de que eu ENTENDI a pessoa, e não só li (30/12/2026; o aluno: "garante que eu li, não que entendi certo… entao resolve").

Um arquivo ao lado da volta, conferido pelo conferir_volta.py --entendi <arquivo>. Cada linha amarra o que eu acho à fala da própria pessoa:
    E: usa o Avatar 3 e o 6 no HeyGen | "Eu crio com avatar 3 e 6"
    P: de onde vc tira os hooks? | "troco os hooks" | falta de onde vêm
    P: e a legenda, copia a do video viral? | nada dito | legenda, descrição, caption
- E = o que eu entendi (1 ou mais). A fala entre aspas tem de ser dela, igual. Sai na resposta, em "**O que eu entendi:**", para o aluno pegar o erro na hora.
- P = cada pergunta da volta: ou a fala dela mais perto do assunto e o que ainda falta saber, ou "nada dito" com 3 ou mais palavras do assunto. O "nada
  dito" é procurado em tudo o que ela disse (a DM, o grupo e o Discord): se uma aparece, trava e mostra as falas. O caso do Caio1094 (o Avatar 3) cai aqui.
"""
import re
from responde_a import norm


def _fala(l):
    return re.sub(r'> respondendo a:.*?( / |$)', '', l.split('] ', 1)[-1])


def le(texto):
    return [(l[0].upper(), [p.strip() for p in l[2:].split('|')]) for l in (x.strip() for x in texto.split('\n')) if re.match(r'[EePp]:', l)]


def confere(texto, perguntas, falas):
    """(os erros, [os E]) da prova contra as falas da pessoa ("- [arquivo, data] fala")."""
    itens, erros = le(texto), []
    nf = [(' ' + norm(_fala(l)) + ' ', l) for l in falas]
    def cita(c):
        n = norm(c.strip('"“”'))
        return bool(n) and any(' ' + n + ' ' in f and (len(n.split()) >= 3 or f.strip() == n) for f, _ in nf)
    es = [p for t, p in itens if t == 'E']
    if nf and not es:
        erros.append('falta o que eu entendi da pessoa: E: <o que entendi> | "<a fala dela>"')
    for p in es:
        if len(p) < 2 or not cita(p[1]):
            erros.append(f'"{p[0][:70]}": a fala de prova não é dela, ou é curta demais ({p[1][:60] if len(p) > 1 else "sem fala"})')
    ps = [p for t, p in itens if t == 'P']
    for q in perguntas:
        a = next((p for p in ps if norm(p[0]) and norm(p[0]) in norm(q)), None)
        if not a or len(a) < 3:
            erros.append(f'a pergunta "{q[:70]}" está sem a prova: P: <a pergunta> | "<a fala dela mais perto>" | <o que falta saber>, ou P: <a pergunta> | nada dito | <3 palavras do assunto>')
        elif norm(a[1]) == 'nada dito':
            ts = [norm(t) for t in a[2].split(',') if norm(t)]
            if len(ts) < 3 or not any(w[:5] in norm(q) for t in ts for w in t.split() if len(w) >= 4):
                erros.append(f'a pergunta "{q[:70]}": o "nada dito" pede 3 ou mais palavras do assunto, e uma delas da própria pergunta')
                continue
            acha = [l for f, l in nf if any(' ' + t in f for t in ts)]
            if acha:
                erros.append(f'a pergunta "{q[:70]}": ELA JÁ FALOU DISSO ({len(acha)}); leia e troque o "nada dito" pela fala: ' + ' || '.join(x[:230] for x in acha[-8:]))
        elif not cita(a[1]):
            erros.append(f'a pergunta "{q[:70]}": a fala de prova não é dela, ou é curta demais ({a[1][:60]})')
        elif len(a[2].split()) < 3:
            erros.append(f'a pergunta "{q[:70]}": falta dizer o que ainda não se sabe')
    return erros, [p[0] for p in es]


def no_final(final, f):
    """A resposta ao aluno com uma volta que passou, mas sem mostrar o que eu entendi da pessoa."""
    n = norm(final)
    falta = [e for e in f.get('entendi') or [] if norm(e) not in n]
    return [f'falta mostrar o que eu entendi de {f.get("nome")}: **O que eu entendi:** ' + '; '.join(falta)] if falta else []
