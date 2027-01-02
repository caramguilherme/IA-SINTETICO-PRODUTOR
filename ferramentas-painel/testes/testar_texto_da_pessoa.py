#!/usr/bin/env python3
"""Testa a trava 8 do trava_resposta.py e a leitura das mensagens do meio do trabalho (01/01/2027; o aluno, 2 vezes: "cade a sugestao de msg pra ela?").
Uso: python3 -I testar_texto_da_pessoa.py"""
import importlib.util, json, os, sys, tempfile
P = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
s = importlib.util.spec_from_file_location('tr', os.path.join(P, 'trava_resposta.py')); tr = importlib.util.module_from_spec(s); s.loader.exec_module(tr)
U = lambda t: {'type': 'user', 'message': {'role': 'user', 'content': t}}
A = lambda t: {'type': 'assistant', 'message': {'role': 'assistant', 'content': [{'type': 'text', 'text': t}]}}
F = lambda p: {'type': 'attachment', 'attachment': {'type': 'queued_command', 'prompt': p, 'humanTurn': True}}
CONV = 'Fulana\n21:46\nYou are responding to a user comment to a post on your Page.\nI see a star'
BLOCO = 'Manda assim:\n```\nHi 💜\n```\nEm português: oi'
CASOS = [
    ('a conversa colada, sem o texto', [U(CONV), A('O funil está certo.')], 1),
    ('a conversa colada, com o texto', [U(CONV), A(BLOCO)], 0),
    ('a pergunta no meio do trabalho, sem o texto', [U('veja o funil'), F('cade a sugestao de msg pra ela?'), A('O vídeo roda.')], 1),
    ('a pergunta no meio do trabalho, com o texto', [U('veja o funil'), F('cade a sugestao de msg pra ela?'), A(BLOCO)], 0),
    ('o texto veio antes de outro trabalho', [U(CONV), A(BLOCO), U('e o tracker?'), A('348 cliques.')], 0),
    ('2 pessoas, só 1 respondida', [U(CONV), A(BLOCO), F('oq eu respondo?'), A('O checkout abre.')], 1),
    ('em português', [U('Você está respondendo a um comentário de usuário em um post'), A('Certo.')], 1),
    ('não precisa responder', [U(CONV), A('Não precisa responder: ela só agradeceu.')], 0),
    ('qual a msg', [U('qual a msg pra quem responde yes dps da dm automatica?'), A('É a primeira.')], 1),
    ('mensagem comum', [U('postei o video'), A('Boa.')], 0),
    ('a pergunta com imagem', [F([{'type': 'image'}, {'type': 'text', 'text': 'oq ela falou?\noq eu respondo?'}]), A('Ela disse oi.')], 1),
    ('o aviso de tarefa não conta', [{'type': 'attachment', 'attachment': {'type': 'queued_command', 'prompt': 'oq eu respondo', 'humanTurn': None}}, A('Ok.')], 0)]
certo = 0
for nome, ev, n in CASOS:
    with tempfile.NamedTemporaryFile('w', suffix='.jsonl', delete=False, encoding='utf-8') as f: f.write('\n'.join(json.dumps(e, ensure_ascii=False) for e in ev))
    r = tr.pessoa_sem_texto(f.name); os.remove(f.name); ok = (len(r) > 0) == (n > 0); certo += ok
    print('ok ' if ok else 'ERRADO', nome, r)
print(f'{certo} de {len(CASOS)}'); sys.exit(certo != len(CASOS))
