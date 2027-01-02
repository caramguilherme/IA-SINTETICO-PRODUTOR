#!/usr/bin/env python3
"""O teste das 6 travas de 24/12/2026, com erros plantados: cada uma barra o erro e deixa passar o certo, pelos mesmos ganchos que rodam
de verdade (trava_aviso_hook.py e trava_contatos_commit.py). Roda numa cópia pequena do projeto, com um GitHub de mentira.
Uso: python3 -I ferramentas-painel/testes/testar_seis_travas.py [-v]"""
import glob, json, os, re, shutil, subprocess, sys, tempfile, datetime
from zoneinfo import ZoneInfo
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R = []
AG = datetime.datetime.now(ZoneInfo('America/Sao_Paulo'))
hora = lambda m=0: (AG + datetime.timedelta(minutes=m)).strftime('%d/%m/%Y ~%Hh%M')


def ok(n, c, s=''):
    R.append(bool(c)); print(('ok   ' if c else 'FALTA ') + n)
    if not c and '-v' in sys.argv:
        print('     →', s[-900:])


def main():
    with tempfile.TemporaryDirectory() as d:
        P = os.path.join(d, 'p'); fp = os.path.join(P, 'ferramentas-painel'); os.makedirs(fp + '/fichas')
        for f in glob.glob(RAIZ + '/ferramentas-painel/*.py'):
            shutil.copy(f, fp)
        shutil.copytree(RAIZ + '/ferramentas-painel/mineracao', fp + '/mineracao', ignore=shutil.ignore_patterns('__pycache__'))
        for f in ('FATOS-DO-ALUNO.md', 'CLAUDE.md', 'CONTATOS-ALUNOS.md', 'PENDENCIAS-DO-ALUNO.md'):
            shutil.copy(os.path.join(RAIZ, f), P)
        os.makedirs(P + '/HISTORICO-DISCORD'); os.makedirs(P + '/bin')
        for f in glob.glob(RAIZ + '/HISTORICO-DISCORD/*_23-12_00h47_a_17h19.md'):
            shutil.copy(f, P + '/HISTORICO-DISCORD')
        shutil.copytree(RAIZ + '/copy-ia/2026-12-15-familia-no-ceu-marlowe', P + '/copy-ia/2026-12-15-familia-no-ceu-marlowe')
        open(P + '/.gitignore', 'w').write('ferramentas-painel/fichas/\n__pycache__/\nbin/\n')
        open(P + '/bin/gh', 'w').write('#!/bin/sh\ncat "$(dirname "$0")/privado"\n'); os.chmod(P + '/bin/gh', 0o755)
        open(P + '/bin/privado', 'w').write('true\n')
        env = dict(os.environ, PATH=P + '/bin:' + os.environ['PATH'])
        g = lambda *a: subprocess.run(['git', '-C', P, '-c', 'user.name=t', '-c', 'user.email=t@t', *a], capture_output=True, text=True)
        g('init', '-q', '-b', 'main'); g('add', '-A'); g('commit', '-qm', 'x')
        subprocess.run(['git', 'init', '-q', '--bare', d + '/r.git']); g('remote', 'add', 'origin', d + '/r.git'); g('push', '-q', 'origin', 'main'); g('fetch', '-q', 'origin')

        def py(f, *a, ent=''):
            r = subprocess.run([sys.executable, '-I', 'ferramentas-painel/' + f, *a], cwd=P, capture_output=True, text=True, input=ent, env=env)
            return r.returncode, r.stdout + r.stderr
        env_cmd = lambda c='git add -A && git commit -qm x && git push -q origin main': py('trava_contatos_commit.py', ent=json.dumps({'tool_input': {'command': c}}))

        def esc(f, t, modo='w'):
            os.makedirs(os.path.dirname(os.path.join(P, f)), exist_ok=True); open(os.path.join(P, f), modo, encoding='utf-8').write(t)

        def limpo():
            g('reset', '-q', '--hard', 'origin/main'); g('clean', '-fdq')

        def resp(txt, cmds=(), dele='oi'):
            ls = [{'type': 'user', 'message': {'role': 'user', 'content': dele}}]
            ls += [{'type': 'assistant', 'message': {'role': 'assistant', 'content': [{'type': 'tool_use', 'name': 'Bash', 'input': {'command': c}}]}} for c in cmds]
            ls += [{'type': 'assistant', 'message': {'role': 'assistant', 'content': [{'type': 'text', 'text': txt}]}}]
            open(d + '/t.jsonl', 'w').write('\n'.join(json.dumps(x) for x in ls))
            return py('trava_aviso_hook.py', ent=json.dumps({'transcript_path': d + '/t.jsonl'}))
        face = next(u for u in re.findall(r'https://app\.auraly\S+', open(P + '/FATOS-DO-ALUNO.md', encoding='utf-8').read()) if 'content=FACE' in u and '\\' not in u).rstrip('`.,)')

        # 1. a busca antes de perguntar ou sugerir
        c, s = resp('Posso mudar o horário para as 21h?'); ok('1. pergunta sem busca: barra', c == 2 and 'A BUSCA' in s, s)
        c, s = resp('Eu faria os 2 vídeos às 21h.'); ok('1. sugestão sem busca: barra', c == 2, s)
        c, s = resp('Não achei isso.'); ok('1. "não achei" sem busca: barra', c == 2, s)
        c, s = resp('Posso mudar o horário para as 21h?', ['python3 -I ferramentas-painel/buscar.py "horário" "21h" "treino"']); ok('1. com a busca do assunto: passa', c == 0, s)
        c, s = resp('Posso mudar o horário para as 21h?', ['python3 -I ferramentas-painel/buscar.py "canela" "pote"']); ok('1. busca de outro assunto: barra', c == 2, s)
        c, s = resp('Feito, está no GitHub.'); ok('1. resposta sem pergunta nem sugestão: passa', c == 0, s)
        c, s = resp('Manda assim:\n```\nvc posta qnts por dia?\n```'); ok('1. a pergunta dentro da DM não conta', c == 0, s)
        # 2. o link e os textos do post
        c, s = resp('O link: ' + face); ok('2. o link certo na resposta: passa', c == 0, s)
        c, s = resp('O link: ' + face.replace('dl7zx6ks', 'dl7zx6k5')); ok('2. 1 letra trocada no link: barra', c == 2 and 'O LINK' in s, s)
        pasta = 'copy-ia/2026-12-25-teste'; base = open(P + '/copy-ia/2026-12-15-familia-no-ceu-marlowe/POSTAGEM-E-STORY.md', encoding='utf-8').read()
        novo = base.replace('The secret I left just for you is right here', 'What heaven saved for you this week is waiting').replace('Open it before it vanishes', 'Tap below to see what 2027 is holding for you').replace('peace or luck', 'peace or purpose')

        def post(t, dia='2026-12-25'):
            esc(pasta + '/POSTAGEM-E-STORY.md', t); return py('conferir_post.py', pasta, '--postagem', dia)
        c, s = post(novo); ok('2. os textos certos: passam', c == 0, s)
        c, s = env_cmd(); ok('2. post conferido: o commit passa', c == 0, s)
        esc(pasta + '/POSTAGEM-E-STORY.md', novo.replace('🔮', '✨')); c, s = env_cmd(); ok('2. post mudado depois de conferido: o commit barra', c == 2 and 'conferir_post' in s, s)
        for n, de, para in (('o link do Face cortado', '&aff=dl7zx6ks', ''), ('link na legenda do Insta', 'The secret is waiting in my story', 'open auralyapp.com'),
                            ('o Face pedindo palavra', 'Tell me what you are asking', 'Comment 222 and tell me'), ('6 hashtags no Insta', '#manifestation', '#a1b #manifestation'),
                            ('data na legenda', "who's gone on to heaven", 'before December 28th'), ('o story sem o rótulo de IA', 'rótulo de IA', 'som'), ('o story sem 2027', 'what 2027 is holding', 'what is waiting'),
                            ('o story com as cartas', 'Tap below to see', 'Tap 3 cards to see'), ('luck na pergunta do Face', 'peace or purpose', 'peace or luck')):
            assert de in novo, de
            c, s = post(novo.replace(de, para)); ok(f'2. {n}: barra', c == 1, s)
        c, s = post(base); ok('2. o mesmo comentário do Face a 10 dias: barra', c == 1 and '2 semanas' in s, s)
        limpo()
        # 3. contar tudo
        H = sorted('HISTORICO-DISCORD/' + os.path.basename(f) for f in glob.glob(P + '/HISTORICO-DISCORD/*17h19.md'))
        CO = 'HISTORICO-DISCORD/CONTAR_23-12_00h47_a_17h19.md'
        py('contar_leitura.py', 'preparar', *H); t = open(os.path.join(P, CO), encoding='utf-8').read(); n = t.count('- **C')
        ok(f'3. acha o que chegou na leitura real ({n} itens, com o PDF do Adão e o link do Anderson)', n >= 15 and re.search('Adão Gomes · documento', t) and re.search(r'Anderson lucinda · link', t))
        esc('CLAUDE.md', re.sub(r'(Discord lido até \(a )\d+ª', r'\g<1>99ª', open(P + '/CLAUDE.md', encoding='utf-8').read()))
        c, s = env_cmd(); ok('3. a leitura nova sem a lista feita: o commit barra', c == 2 and 'O QUE CONTAR' in s, s)
        c, s = py('contar_leitura.py', 'conferir', CO); ok('3. itens em branco: não passa', c == 1 and s.count('falta "CONTA:"') == n, s)
        ch = [l + ('CONTA: chegou isto, e serve para a Nora porque sim' if re.search(r'documento|link|prompt|ThaísFrias', l) else 'NADA: dúvida solta, sem nada que ensine') if l.startswith('- **C') else l for l in t.split('\n')]
        esc(CO, '\n'.join(re.sub(r'(documento, prompt.*→ )CONTA', r'\1NADA', l) for l in ch)); c, s = py('contar_leitura.py', 'conferir', CO); ok('3. esconder um documento: não passa', c == 1 and 'sempre CONTA' in s, s)
        esc(CO, '\n'.join(l for l in ch if '**C05**' not in l)); c, s = py('contar_leitura.py', 'conferir', CO); ok('3. apagar um item: não passa', c == 1 and 'C05' in s, s)
        esc(CO, '\n'.join(ch)); c, s = py('contar_leitura.py', 'conferir', CO); ok('3. tudo preenchido: passa', c == 0, s)
        ok('3. depois dela, a trava do que contar sai do commit', 'O QUE CONTAR' not in env_cmd()[1])
        c, s = resp('A leitura está registrada.'); ok('3. a resposta que não conta os itens: barra', c == 2 and 'Adão Gomes' in s and 'ThaísFrias' in s, s)
        c, s = resp('Sobre o vídeo, está pronto. Falta te contar: 5 itens da leitura.'); ok('3. a resposta de outro assunto, com a linha do que falta: passa', c == 0, s)
        c, s = resp('Adão Gomes mandou um PDF, o Tom Creator também, o Anderson Lucinda um código, o Javier pediu ajuda e a ThaísFrias vendeu.'); ok('3. a resposta que conta todos: passa', c == 0, s)
        ok('3. e a pendência some', not os.path.exists(fp + '/fichas/.a_contar.json')); limpo()
        esc('MATERIAIS-AULA-TESTE/LEIA.md', '# Aula\n\nO resumo.\n'); c, s = env_cmd(); ok('3. a aula nova sem "O que contar ao aluno": barra', c == 2, s)
        esc('MATERIAIS-AULA-TESTE/LEIA.md', '# Aula\n\n## O que contar ao aluno\n- **O prompt do gancho lunar:** serve\n'); c, s = env_cmd(); ok('3. com a seção: passa', c == 0, s)
        c, s = resp('A aula está salva.'); ok('3. e a resposta sem o item da aula: barra', c == 2 and 'gancho lunar' in s, s)
        os.path.exists(fp + '/fichas/.a_contar.json') and os.remove(fp + '/fichas/.a_contar.json'); limpo()
        esc('TRANSCRICOES/2026-12-25-aula-nova.md', 'fala'); c, s = env_cmd(); ok('3. a transcrição de aula que nenhum LEIA cita: barra', c == 2, s); limpo()
        # 4. o envio ao GitHub
        ok('4. repositório privado e nada de sensível: passa', env_cmd()[0] == 0)
        esc('../p/bin/privado', 'false\n'); c, s = env_cmd('git push -q origin main'); ok('4. repositório público: barra', c == 2 and 'PÚBLICO' in s, s)
        py('trava_envio.py', '--ok-do-aluno', 'Faz os comits pendentes ai'); c, s = env_cmd('git push -q origin main'); ok('4. público, com a ordem do aluno: passa', c == 0, s)
        esc('.git/envio-ok-do-aluno.json', json.dumps({'head': '0' * 40, 'fala': 'outra'})); c, s = env_cmd('git push -q origin main'); ok('4. público, com a ordem dada para outro commit: barra', c == 2 and 'PÚBLICO' in s, s); os.remove(P + '/.git/envio-ok-do-aluno.json')
        esc('../p/bin/privado', ''); c, s = env_cmd('git push -q origin main'); ok('4. sem conseguir conferir: barra', c == 2, s); esc('../p/bin/privado', 'true\n')
        for n, x in (('chave de API', 'a api da assemblyai: ' + 'a1b2c3d4' * 4), ('chave sk-', 'sk-' + 'Ab1' * 10), ('chave no formato UUID', 'token: ' + '1b2c3d4e-5f60' + '-4a7b-8c9d-0e1f2a3b4c5d'), ('senha', 'senha' + ': ' + 'Teste9876'), ('telefone com +55', '+55 11 9' + '8888-4521'),
                     ('telefone sem o +', '(11) 9' + '8888-4521'), ('CPF', '123.456' + '.789-09'), ('e-mail', 'fulano.teste' + '@gmail.com')):
            esc('NOTA.md', x + '\n'); c, s = env_cmd(); ok(f'4. {n} num arquivo: barra, sem mostrar o valor', c == 2 and 'NOTA.md' in s and x[-9:] not in s, s)
        for n, x in (('link de briefing com "api"', 'https://api.appyoncreators.com/api/drive/files/1b2c3d4e-5f60-4a7b-8c9d-0e1f2a3b4c5d/content'), ('nome de take perto de "secret"', 'the secret stays → d2512-oracao-preta-T09-FACE-1o-comentario')):
            esc('NOTA.md', x + '\n'); c, s2 = env_cmd(); ok(f'4. {n}: passa', c == 0, s2)
        esc('NOTA.md', 'fulano.teste' + '@gmail.com\n'); s = env_cmd()[1]
        cod = re.search(r'código (\w{10})', s).group(1); py('trava_envio.py', '--liberar', cod, 'e-mail de mentira do teste'); ok('4. o alarme falso liberado com o motivo: passa', env_cmd()[0] == 0)
        esc('NOTA.md', '+55 11 9' + '8888-4521\n'); g('add', '-A'); g('commit', '-qm', 'y'); c, s = env_cmd('git push -q origin main'); ok('4. o telefone num commit ainda não enviado: barra o push', c == 2, s); limpo()
        # 5. a hora
        for n, x, q in ((f'hora adiantada no meio do texto', f'nota de {hora(60)} aqui', 2), ('compromisso futuro sem o "~"', 'call em ' + hora(600).replace('~', 'às '), 0), ('a hora de agora', f'- **{hora()}, decisão**', 0),
                        ('citar uma hora antiga no meio', f'decidido (a de {hora(-180)})', 0)):
            esc('NOTA.md', x + '\n'); c, s = env_cmd(); ok(f'5. {n}: {"barra" if q else "passa"}', c == q, s)
        limpo()
        # a entrada atrasada, com o relógio fixo às 15h (de madrugada, 3 horas atrás já é outro dia)
        import importlib.util
        sp = importlib.util.spec_from_file_location('te', fp + '/trava_envio.py'); te = importlib.util.module_from_spec(sp); sp.loader.exec_module(te)
        x = datetime.datetime(2026, 12, 25, 15, 0); h = lambda l, f='NOTA.md', v=(): te.horas([(f, l)], list(v), x)
        ok('5. entrada nova de diário com 3 h de atraso: barra', h('- **25/12/2026 ~12h00, decisão**') and h('## O quadro (25/12/2026 ~12h00)'))
        ok('5. a mesma hora citada no meio da linha: passa', not h('- **25/12/2026 ~14h55, decisão** (a de 25/12/2026 ~12h00)'))
        ok('5. a hora que já estava na linha trocada: passa', not h('- **25/12/2026 ~12h00, decisão nova**', v=['- **25/12/2026 ~12h00, decisão**']))
        ok('5. a hora dentro de uma conversa de outra pessoa: passa', not h('às 25/12/2026 ~18h00', 'HISTORICO-DISCORD/chat.md'))
        # 6. as 4 que mais se repetem
        M = 'referencias-virais/2026-12-24-mineracao'; import random; rnd = random.Random(3); W = [a + b + c for a in 'bdfgklmnprst' for b in 'aiou' for c in 'bdgkmnpt'][:384]
        copias = {k: [rnd.choice(W) for _ in range(120)] for k in 'ABCDEF'}
        vs = 'A A A B B C C D E F'.split(); contas = ['@a', '@b', '@c', '@a', '@d', '@e', '@e', '@f', '@g', '@h']; vw = [10, 90, 50, 20, 30, 40, 60, 900, 800, 700]
        for i, k in enumerate(vs, 1):
            esc(f'{M}/transcricoes/m{i:02d}.txt', '[en; a fala começa em 0 s] ' + ' '.join(copias[k]))
        MR = lambda *a: py('mineracao/mais_repetidas.py', M, *a)
        c, s = MR(); ok('6. vídeo sem a conta: para', c == 1 and 'SEM A CONTA' in s, s)
        esc(f'{M}/contas.tsv', ''.join(f'{i:02d}\t{contas[i - 1]}\t{vw[i - 1]} mil\t{"3 d" if i == 10 else "1 d"}\n' for i in range(1, 11)))
        c, s = MR(); j = json.load(open(os.path.join(P, M, 'MAIS-REPETIDAS.json'))) if c == 0 else {'copias': []}
        ok('6. mineração antiga, sem os lotes: a ordem de antes (contas, vídeos, views)', [x['escolhido'] for x in j['copias']] == ['m02', 'm05', 'm07', 'm08', 'm09'], s)
        ok('6. o de 3 dias fica de fora', 'm10' in s and 'mais de 2 dias' in s, s)
        esc(f'{M}/transcricoes/m09.txt', '[en; x] ' + ' '.join(copias['D'][:60] + copias['E'][60:])); c, s = MR(); ok('6. a copy parecida pela metade: manda ler e decidir', c == 1 and 'm08 e m09' in s, s)
        ok('6. decidida com o motivo: segue', MR('--separar', 'm08=m09', 'outro corpo')[0] == 0)

        def cp(bl, dia='2026-12-25', *x):
            fala = open(os.path.join(P, M, 'transcricoes', bl + '.txt')).read().split('] ', 1)[1].split()
            esc('copy-ia/2026-12-25-t/TAKES-GS-FOCUS-HUB.txt', '\n'.join(' '.join(fala[i:i + 20]) for i in range(0, len(fala), 20)))
            esc('v/2026-12-24-mineracao/' + bl + '.txt', ' '.join(fala)); return py('conferir_copy.py', 'copy-ia/2026-12-25-t', '--viral', f'v/2026-12-24-mineracao/{bl}.txt', '--postagem', dia, *x)
        c, s = cp('m02'); ok('6. a copy da lista, do vídeo certo: passa e diz quantas contas', c == 0 and '3 conta(s) e 3 vídeo(s)' in s, s)
        c, s = cp('m01'); ok('6. a mesma copy, do vídeo com menos views: barra', c == 1 and 'm02' in s, s)
        c, s = cp('m09'); ok('6. a 5ª da lista: barra', c == 1 and 'só as 4' in s, s)
        c, s = cp('m02', '2026-12-28'); ok('6. mineração de 4 dias: barra', c == 1 and '2 dias' in s, s)
        c, s = cp('m09', '2026-12-25', '--fora-da-lista', 'o aluno: "quero essa"'); ok('6. fora da lista por ordem do aluno: passa', c == 0, s)
        # 9.8. a imagem da Nora (24/12/2026): nenhuma aprovada sem os 10 pontos olhados
        img = lambda *a: py('conferir_imagem.py', *a); reg = P + '/ferramentas-painel/fichas/.imagens.json'
        semente = lambda viral: json.dump([{'imagem': 'n.png', 'sha256': 'x', 'codigo': 'ab12', 'viral': viral, 'estado': 'por olhar', 'quando': 0}], open(reg, 'w'))
        c, s = resp('A imagem ficou boa, pode usar.'); ok('9.8. aprovar a imagem sem conferir: barra', c == 2 and 'A IMAGEM DA NORA' in s, s)
        c, s = resp('Me mandei bem: põe no Flow a foto da Nora e o print, e gera a imagem.'); ok('9.8. falar de imagem sem aprovar: passa', 'A IMAGEM DA NORA' not in s, s)
        semente(True); c, s = img('fechar', '--codigo', 'zz99', '--item', '1=ok'); ok('9.8. o código que não está na folha: barra', c != 0 and 'TRAVA' in s, s)
        nove = [x for i in range(1, 10) for x in ('--item', f'{i}=ok')]; c, s = img('fechar', '--codigo', 'ab12', *nove); ok('9.8. um ponto sem resposta: barra', c != 0 and '10.' in s, s)
        c, s = img('fechar', '--codigo', 'ab12', *nove[:12], '--item', '7=não tem: não olhei o cenário', '--item', '8=ok', '--item', '9=ok', '--item', '10=ok'); ok('9.8. na cópia, pular o cenário: barra', c != 0 and 'cópia' in s, s)
        c, s = img('fechar', '--codigo', 'ab12', *nove, '--item', '10=problema: o texto da tela do viral ficou'); ok('9.8. com problema: reprovada', c == 0 and 'REPROVADA' in s, s)
        c, s = resp('A imagem está aprovada.'); ok('9.8. aprovar a reprovada: barra', c == 2 and 'A IMAGEM DA NORA' in s, s)
        semente(True); c, s = img('fechar', '--codigo', 'ab12', *nove, '--item', '10=ok'); ok('9.8. os 10 olhados: aprovada', c == 0 and 'APROVADA: n.png' in s, s)
        c, s = resp('A imagem está aprovada, pode subir no app.'); ok('9.8. aprovar depois de conferir: passa', 'A IMAGEM DA NORA' not in s, s)
        # 9.9. o prompt da imagem na cópia (25/12/2026): só sai com todas as partes do que deu certo
        bom = re.search(r'```\n(Gere uma foto só.*?)```', open(RAIZ + '/copy-ia/2026-12-25-chave-no-limao/PROMPT-IMAGEM.md', encoding='utf-8').read(), re.S).group(1); pr = lambda t: resp('Cola no Muse:\n```\n' + t + '\n```'); X = 'O PROMPT DA IMAGEM'
        c, s = pr(bom); ok('9.9. o prompt do limão, o que deu certo: passa', X not in s, s)
        for n, a, b in (('a folha', 'A primeira imagem é a folha da minha modelo', 'A primeira imagem é a foto da minha modelo'), ('as unhas da outra', 'as mãos, as unhas, ', 'as mãos, '), ('os objetos', 'no mesmo lugar e no mesmo tamanho', 'por perto'), ('o sharpen', '(sharpen)', ''), ('o fundo', 'O fundo aparece nítido, sem desfoque.', '')):
            assert a in bom, a; c, s = pr(bom.replace(a, b)); ok(f'9.9. sem {n}: barra', c == 2 and X in s, s)
        c, s = pr(bom.replace('Pele: a mesma', 'Pele: poros abertos, manchinhas. Pele: a mesma')); ok('9.9. o pedido que deu a casca no rosto: barra', c == 2 and 'casca' in s, s)
        mao = re.search(r'```\n(Gere uma foto só.*?)```', open(RAIZ + '/copy-ia/2026-12-25-chave-no-limao/PROMPT-HOOK.md', encoding='utf-8').read(), re.S).group(1); c, s = pr(mao); ok('9.9. o 1º quadro do hook, só as mãos: passa', X not in s, s)
        c, s = pr(mao.replace('Não copie as mãos, as unhas, o tom', 'Não copie o tom')); ok('9.9. o 1º quadro sem as unhas da outra: barra', c == 2 and X in s, s)
        c, s = resp('Cola no Flow:\n```\n1 video: 8s, vertical 9:16, silent. The hands push the key into the lime.\n```'); ok('9.9. o prompt do hook, que não é imagem: passa', X not in s, s)
        # 3.1b f. o viral inteiro assistido (24/12/2026): o vídeo de mentira tem um quadrado que só aparece dos 6 aos 7 s
        vid = d + '/v.mp4'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=gray:s=180x320:r=10:d=12', '-vf', "drawbox=x=120:y=200:w=50:h=60:color=white:t=fill:enable='between(t,6,7)'", vid])
        av = lambda *a: py('assistir_viral.py', *a); c, s = av('preparar', vid, '--saida', d + '/f'); ok('3.1b f. o movimento do vídeo de mentira: acha os 6 s', c == 0 and '  6 a 7' in s and 'direita' in s, s)
        cod = json.load(open(P + '/ferramentas-painel/fichas/.virais.json'))[-1]['codigos']; vis = 'Every take: she sits still with both hands on the table. She looks into the camera.'; esc('v/vis.txt', vis); esc('copy-ia/2026-12-25-v/x.txt', 'x')
        nomes = 'maos olhar rosto cabeca corpo objetos camera lugar roupa tela'.split(); it = [x for k in nomes for x in ('--item', f'{k}=parado o vídeo todo')]; e6 = ['--evento', '6=a mão levanta e volta']; fr = ['--frase', '1=igual: maos e corpo', '--frase', '2=igual: olhar']
        fe = lambda cd, *x: av('fechar', 'copy-ia/2026-12-25-v', '--codigos', cd, '--visual', 'v/vis.txt', *x); salva = json.dumps({'tool_input': {'command': 'git commit -m x'}})
        bloco = 'A Ideia visual:\n```\n' + vis + '\n```'; c, s = resp(bloco); ok('3.1b f. a Ideia visual sem assistir: barra', c == 2 and 'O VIRAL INTEIRO' in s, s)
        c, s = fe('00', *it, *e6, *fr); ok('3.1b f. sem abrir as folhas (código errado): barra', c != 0 and 'códigos' in s, s)
        c, s = fe(cod, *it[2:], *e6, *fr); ok('3.1b f. um item sem resposta: barra', c != 0 and '"maos"' in s, s)
        c, s = fe(cod, *it[2:], '--item', 'maos=as duas em cima da mesa', *e6, *fr); ok('3.1b f. o item sem o segundo: barra', c != 0 and 'sem o segundo' in s, s)
        c, s = fe(cod, *it, *fr); ok('3.1b f. o movimento dos 6 s sem explicar: barra', c != 0 and '6 s (--evento)' in s, s)
        c, s = fe(cod, *it, *e6, *fr[:2]); ok('3.1b f. uma frase da Ideia visual sem conferir: barra', c != 0 and 'a frase 2' in s, s)
        c, s = fe(cod, *it, *e6, *fr); ok('3.1b f. tudo visto: fecha', c == 0 and 'ASSISTIDO: v.mp4 inteiro' in s, s)
        c, s = resp(bloco); ok('3.1b f. a Ideia visual conferida: passa', 'O VIRAL INTEIRO' not in s, s)
        c, s = resp(bloco.replace('into the camera', 'away for a second')); ok('3.1b f. a frase trocada depois: barra', c == 2 and 'O VIRAL INTEIRO' in s, s)
        esc('copy-ia/2026-12-25-v/COPY.md', bloco.replace('both hands', 'one hand')); c, s = py('trava_copy_commit.py', ent=salva); ok('3.1b f. salvar no git a que não foi conferida: barra', c == 2 and 'viral inteiro' in s, s)
        esc('copy-ia/2026-12-25-v/COPY.md', bloco); c, s = py('trava_copy_commit.py', ent=salva); ok('3.1b f. salvar a conferida: passa', 'viral inteiro' not in s, s); limpo()
        # 3.3. o tamanho do take (24/12/2026: até 25 palavras e 8,5 s de fala)
        def tk(primeiro):
            v = primeiro + ' ' + 'We can go home now.'; esc('v/t.txt', v); esc('copy-ia/2026-12-25-t/TAKES-GS-FOCUS-HUB.txt', primeiro + '\nWe can go home now.'); return py('conferir_copy.py', 'copy-ia/2026-12-25-t', '--viral', 'v/t.txt', '--postagem', '2026-12-25', '--fora-da-lista', 'teste')
        c, s = tk(' '.join(['bad', 'dog'] * 12) + ' ran.'); ok('3.3. take de 25 palavras curtas: passa', c == 0, s)
        c, s = tk(' '.join(['bad', 'dog'] * 12) + ' ran far.'); ok('3.3. take de 26 palavras: barra', c == 1 and '26 palavras' in s, s)
        c, s = tk('Something extremely unusual is manifesting an extraordinary financial opportunity immediately, and everybody around you is going to celebrate it.'); ok('3.3. take de poucas palavras e fala longa: barra pelo tempo', c == 1 and 's de fala' in s, s)
        # 9. quem não tem dinheiro recebe sempre a da metade (02/01/2027): as falas são as da caixa daquele dia
        cab = 'You are responding to a user comment to a post on your Page.\n'; seco = '```\nPlease take care of yourself 💜\n```'; meta = '```\nWhen a card does not cover it, the page can sometimes take a smaller first payment on its own.\n```'
        for fala in ("I truly don’t have the money 💰", 'Sorry, I have absolutely no money right now.', 'im broke with not even 2 pennies to rub together', "I don't have any money on my card", "I do not have the extra funds. I have to figure out how I'm going to pay the remaining of my bills."):
            c, s = resp(seco, dele=cab + fala); ok(f'9. sem dinheiro ("{fala[:28]}") sem a metade: barra', c == 2 and 'A DA METADE' in s, s)
            c, s = resp(meta, dele=cab + fala); ok(f'9. sem dinheiro ("{fala[:28]}") com a metade: passa', 'A DA METADE' not in s, s)
        for fala in ('Stop\nI have no money', 'I have no money and I want to die', '222', 'I sure hope i could use some extra blessing money'):
            c, s = resp(seco, dele=cab + fala); ok(f'9. não é o caso ("{fala[:28]!r}"): passa', 'A DA METADE' not in s, s)
        c, s = resp(seco, dele='to sem dinheiro, no money'); ok('9. não é conversa do Face: passa', 'A DA METADE' not in s, s)
    print('TODOS PASSARAM' if all(R) else f'{R.count(False)} FALTANDO', f'({len(R)} checagens)')
    sys.exit(not all(R))


if __name__ == '__main__':
    main()
