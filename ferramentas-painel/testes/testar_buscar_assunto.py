#!/usr/bin/env python3
"""O teste do buscar_assunto.py (24/12/2026): conversas reais de 23/12, cada uma com o que eu sei que está em OUTRO lugar dos
documentos e tem de voltar; e 6 dicas inventadas, plantadas numa cópia do CONTATOS (no meio, sem nome no título), do FATOS e
do Discord. Roda tudo em paralelo; não grava nada no projeto.
Uso: python3 -I ferramentas-painel/testes/testar_buscar_assunto.py"""
import contextlib, io, os, re, shutil, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import buscar_assunto as B
D = 'MATERIAIS-DMS-COLADAS/2026-12-23-'
CASOS = [
    ('Baran', D + 'baran-17h11.txt', ['90 videos', r'1 semana eu já troco', r'30 videos, d', r'65 videos']),
    ('Lucas Dusi', D + 'lucas-dusi-16h44.txt', [r'Sobre a entrega, o Gustavo', r'Scamalytics']),
    ('Diego Lima', D + 'diego-lima-15h33.txt', [r'360p']),
    ('Larissa vilaca', D + 'larissa-audios-16h44/TRANSCRICAO.md', [r'aconselho a não fazer|só usamos link nos stories|insta é só story|100% stories', r'CTA (cedo|mais cedo)|frase curta|fala do story']),
    # a Larissa testa a automação no INSTA; a 1ª versão deste teste esperava os casos de restrição do Face, e estava errada
    ('Mattias', D + 'mattias-14h26.txt', [r'(sempre que eu configurava|só a DM|so dm)', r'operação inteira|dinheiro']),
    ('Ricardo Júnior', D + 'ricardo-junior-audios-14h47/TRANSCRICAO.md', [r'antes de maio|legacy', r'Avatar 3']),
    ('Marcus', D + 'marcus.txt', [r'fixad', r'cliques']),
    ('Baran', D + 'baran-17h21.txt', [r'hook doido|nojent|repuls']),
    ('Vitor Kretzer', D + 'vitor-kretzer-16h35.txt', [r'sempre que eu configurava|restrição (de mensagem|na DM)', r'so dm|só a DM|sem responder']),
    ('Thiago', D + 'thiago-g.txt', [r'222|palavra']),
    ('Isadora Tolentino', D + 'isadora-tolentino-16h42.txt', [r'(volt|cair|caiu|caem).{0,60}(view|restri)|(view|restri).{0,60}(volt|cair|caiu|caem)']),
    ('Lucas Dusi', D + 'lucas-dusi-16h07.txt', [r'conta é um ativo|gaveta|contas? nov', r'troc\w* (o |de )?avatar']),
]


def roda(nome, arq, saida, raiz=None):
    if raiz:
        B.RAIZ = B.V.RAIZ = B.F.RAIZ = raiz
    B.MARCA = os.path.join(saida, '.assunto.json')
    sys.argv = ['x', nome, arq, '--saida', saida]
    b = io.StringIO()
    with contextlib.redirect_stdout(b):
        B.main()
    return b.getvalue()


def caso(k):
    nome, arq, quer = CASOS[k]
    os.chdir(B.RAIZ)
    if not os.path.exists(arq):
        return k, None, [], ''
    with tempfile.TemporaryDirectory() as d:
        roda(nome, arq, d)
        f = [x for x in os.listdir(d) if x.endswith('.md')][0]
        tx = open(os.path.join(d, f), encoding='utf-8').read()
    # as falas da própria conversa (os títulos e a nossa pergunta) não contam como achado
    corpo = '\n'.join(l for l in tx.split('\n') if l.startswith(('- ', '  · ')))
    return k, len(tx), [q for q in quer if not re.search(q, corpo, re.I)], tx


# As dicas inventadas (o Zeca não existe): (onde entra, o texto, a conversa que tem de trazer). A 1ª fica no meio de uma seção
# que não tem o nome dele no título, que é onde a ficha não olhava.
PLANTADAS = [
    ('CONTATOS-ALUNOS.md', 'meio', '- **Zeca Teste (13/12):** quando as views caem depois da restrição, ele para 2 dias e volta com vídeo curto', 'Isadora Tolentino', D + 'isadora-tolentino-16h42.txt'),
    ('CONTATOS-ALUNOS.md', 'fim', '\n## RECEBIDO (24/12/2026 ~00h10; Zeca Teste (zeca), uma resposta inventada pelo teste)\n- **Recebido (00h05):** "a extensão de postar sozinho derrubou 3 paginas minhas, hj posto na mão".\n', 'Isadora Tolentino', D + 'isadora-tolentino-16h51.txt'),
    ('FATOS-DO-ALUNO.md', 'meio', '- **O 360p, o Zeca do teste:** o 360p fica só para testar gancho, porque a retenção cai na tela grande', 'Diego Lima', D + 'diego-lima-15h33.txt'),
    ('HISTORICO-DISCORD/chat-appyon_teste.md', 'novo', '## 20/12\n\n**10h10 · Zeca Teste**\nscamalytics acima de 30 eu ja troco a proxy isp, dos eua msm\n', 'Lucas Dusi', D + 'lucas-dusi-16h44.txt'),
    ('MATERIAIS-GRUPO-WPP-APPYON/teste/conversa.md', 'novo', '## 20/12\n\n**10h10 · Zeca Teste**\n[M9999] troquei o avatar com 35 videos sem vingar e ai vendeu\n', 'Baran', D + 'baran-17h11.txt'),
    ('TRANSCRICOES/2026-12-24-teste.md', 'novo', '[0:01:00] o Zeca aqui aluga conta do HeyGen com o avatar 3 ilimitado, e tem que conferir o limite de videos por dia da conta\n', 'Ricardo Júnior', D + 'ricardo-junior-audios-14h47/TRANSCRICAO.md'),
]


def copia_com(d, plantas):
    """Uma cópia do projeto em links, com os arquivos plantados de verdade; o projeto não muda."""
    import shutil
    for x in os.listdir(B.RAIZ):
        if x not in ('.git', 'ferramentas-painel'):
            os.symlink(os.path.join(B.RAIZ, x), os.path.join(d, x))
    # 31/12/2026: o conferir_volta.py soma 1 no marcador do quadro; pelo link, a soma caía no COMUNIDADE de verdade
    c = os.path.join(d, 'COMUNIDADE-E-ESTRATEGIA.md')
    if os.path.islink(c):
        os.unlink(c); shutil.copy(os.path.join(B.RAIZ, 'COMUNIDADE-E-ESTRATEGIA.md'), c)
    os.makedirs(os.path.join(d, 'ferramentas-painel', 'fichas'))
    for x in os.listdir(os.path.join(B.RAIZ, 'ferramentas-painel')):
        if x.endswith('.py'):
            shutil.copy(os.path.join(B.RAIZ, 'ferramentas-painel', x), os.path.join(d, 'ferramentas-painel', x))
    shutil.copy(os.path.join(B.RAIZ, 'ferramentas-painel', 'fichas', '.corpus.json'), os.path.join(d, 'ferramentas-painel', 'fichas', '.corpus.json'))
    for arq, onde, txt, *_ in plantas:
        topo = os.path.join(d, arq.split('/')[0])
        if os.path.islink(topo):
            real = os.path.realpath(topo)
            os.unlink(topo)
            if os.path.isdir(real):
                os.makedirs(topo)
                for x in os.listdir(real):
                    os.symlink(os.path.join(real, x), os.path.join(topo, x))
            else:
                shutil.copy(real, topo)
        c = os.path.join(d, arq)
        os.makedirs(os.path.dirname(c), exist_ok=True)
        t = open(c, encoding='utf-8').read() if os.path.exists(c) else ''
        if onde == 'meio':
            # numa seção RECEBIDO: a busca pula de propósito as minhas SUGERIDO (24/12, o arquivo cresceu e o meio caiu numa delas)
            p = t.find('\n## RECEBIDO', len(t) // 2)
            m = t.index('\n- ', p if p > 0 else len(t) // 2)
            t = t[:m] + '\n' + txt + t[m:]
        else:
            t += txt
        open(c, 'w', encoding='utf-8').write(t)


def planta(x):
    d, k = x
    _, _, txt, nome, arq = PLANTADAS[k]
    os.chdir(d)
    with tempfile.TemporaryDirectory() as s:
        roda(nome, arq, s, raiz=d)
        corpo = '\n'.join(l for f in os.listdir(s) if f.endswith('.md') for l in open(os.path.join(s, f), encoding='utf-8') if l.startswith(('- ', '  · ')))
    return k, 'zeca' in corpo.lower()


def travas(d):
    """A volta sem a busca do assunto, com a busca e sem o código, e com o código certo; e a citação no meio da frase."""
    import json, subprocess
    P = lambda *a: subprocess.run([sys.executable, '-I', *a], cwd=d, capture_output=True, text=True).stdout + subprocess.run(['true'], capture_output=True, text=True).stdout
    def V_(*a):
        r = subprocess.run([sys.executable, '-I', 'ferramentas-painel/conferir_volta.py', 'Zeca Teste', 'sug.txt', '--saida', d, *a], cwd=d, capture_output=True, text=True, env={**os.environ, 'HOME': casa})
        return r.stdout + r.stderr
    casa = tempfile.mkdtemp()  # fora do projeto de mentira, que tem o .claude ligado ao de verdade
    def li_de_verdade(*nomes):  # 30/12/2026: a prova da leitura é o registro da sessão; aqui, um de mentira, com os arquivos lidos
        os.makedirs(os.path.join(casa, '.claude/projects/t'), exist_ok=True)
        with open(os.path.join(casa, '.claude/projects/t/s.jsonl'), 'w', encoding='utf-8') as g:
            for n in nomes:
                g.write(json.dumps({'message': {'content': [{'type': 'tool_result', 'content': open(os.path.join(d, n), encoding='utf-8').read()}]}}) + '\n')
    open(os.path.join(d, 'sug.txt'), 'w').write('boa irmao\nvc postava pelo celular antes?\n')
    # a hora de agora (25/12/2026): com a data fixa de 24/12, depois de 24 h a trava da demora parava antes da leitura
    import datetime, zoneinfo
    q = lambda m: (datetime.datetime.now(zoneinfo.ZoneInfo('America/Sao_Paulo')) - datetime.timedelta(minutes=m)).strftime('%d/%m/%Y %H:%M')
    open(os.path.join(d, 'zeca.txt'), 'w').write(f'Guilherme [MVM] — {q(20)}\ne como vc posta hj?\n\nZeca Teste — {q(10)}\na extensão de postar sozinho derrubou 3 paginas minhas, hj posto na mão\n')
    os.makedirs(os.path.join(d, 'MATERIAIS-PRINTS-DMS-teste')); shutil.copy(os.path.join(d, 'zeca.txt'), os.path.join(d, 'MATERIAIS-PRINTS-DMS-teste', 'zeca-teste.txt'))
    P('ferramentas-painel/ficha_aluno.py', 'Zeca Teste')
    P('ferramentas-painel/achar_audios.py', 'zeca.txt', '--pessoa', 'Zeca Teste')
    V_()
    li = ''.join(re.findall(r'CÓDIGO DE LEITURA, parte \d de 3: (\w+)', open(os.path.join(d, 'conversa-zeca-teste.md'), encoding='utf-8').read()))
    li_de_verdade(); r0 = V_('--li', li)
    li_de_verdade('conversa-zeca-teste.md'); r5 = V_('--li', li)
    li_de_verdade('conversa-zeca-teste.md', 'discord-zeca-teste.md'); r1 = V_('--li', li)
    P('ferramentas-painel/buscar_assunto.py', 'Zeca Teste', 'zeca.txt', '--saida', d)
    r2 = V_('--li', li)
    ca = ''.join(re.findall(r'CÓDIGO DO ASSUNTO, parte \d de 2: (\w+)', open(os.path.join(d, 'assunto-zeca-teste.md'), encoding='utf-8').read()))
    r4 = V_('--li', li, '--assunto', ca)
    li_de_verdade('conversa-zeca-teste.md', 'discord-zeca-teste.md', 'assunto-zeca-teste.md'); r3 = V_('--li', li, '--assunto', ca)
    # 30/12/2026: a volta de ponta a ponta, até a prova do que eu entendi (o entendi.py)
    open(os.path.join(d, 'sug.txt'), 'w', encoding='utf-8').write('>> a extensão de postar sozinho derrubou 3 paginas minhas, hj posto na mão\ncaramba, 3 de uma vez\ne o fixado, vc troca em todo video?\n')
    li_de_verdade('conversa-zeca-teste.md', 'discord-zeca-teste.md', 'assunto-zeca-teste.md')
    fim = ('--li', li, '--assunto', ca, '--quadro-em-dia', 'nada novo')
    e1 = V_(*fim)
    pr = lambda t: open(os.path.join(d, 'prova.txt'), 'w', encoding='utf-8').write(t)
    pr('E: posta na mão | "hj posto na mão"\nP: vc troca em todo video? | nada dito | fixado, extensao, troca\n'); e2 = V_(*fim, '--entendi', 'prova.txt')
    pr('E: posta na mão | "hj posto na mão"\nP: vc troca em todo video? | nada dito | fixado, fixar, troca\n'); e3 = V_(*fim, '--entendi', 'prova.txt')
    if 'TRAVA DO ENTENDI' not in e1 or 'passou:' not in e3:
        print(e1[-1200:], '\n-----\n', e3[-600:])
    return [('a volta inteira sem a prova do que entendi, trava', 'TRAVA DO ENTENDI: falta' in e1), ('dizer "nada dito" do que ela já disse, trava', 'ELA JÁ FALOU DISSO' in e2), ('com a prova certa, passa e mostra o que entendi', 'passou:' in e3 and 'O que eu entendi:** posta na mão' in e3),
            ('a DM lida e o Discord não, trava', 'TRAVA DO DISCORD' in r5), ('só o código da conversa, sem ler, trava', 'TRAVA DA LEITURA (a prova)' in r0), ('só o código do assunto, sem ler, trava', 'TRAVA DO ASSUNTO (a prova)' in r4),
            ('sem a busca do assunto, trava', 'TRAVA DO ASSUNTO: falta procurar' in r1), ('com a busca e sem ler, trava', 'TRAVA DO ASSUNTO: leia inteiro' in r2),
            ('com o código certo, passa adiante', 'assunto: procurado em tudo e lido' in r3), ('a citação no meio da frase entra', B.V.cita_no_meio('Baran', 'tu ve o Baran falando demorou')),
            ('outra pessoa com o mesmo 1º nome não entra', not B.V.cita_no_meio('Pedro', 'o Pedro Ferraz vendeu ontem')),
            ('os áudios no formato "Áudio 1" entram', len(B.V.falas_da_transcricao('- **Áudio 1 (9 s):** "oi"\n- **a_1.ogg (x, 26 s):** ó\n- **b.ogg**: ei\n> ah')) == 4),
            ('o áudio do aluno fica de fora', not B.V.falas_da_transcricao('- **2026_Guilherme.ogg**: oi'))]


def main():
    B.tudo()  # o cache pronto antes de abrir em paralelo
    ruins = 0
    with tempfile.TemporaryDirectory() as d, ProcessPoolExecutor(4) as ex:
        copia_com(d, PLANTADAS)
        casos = ex.map(caso, range(len(CASOS)))
        for k, tam, falta, tx in casos:
            nome, arq, quer = CASOS[k]
            if tam is None:
                print(f'SEM ARQUIVO {arq}'); ruins += 1; continue
            print(f'{"ok  " if not falta else "FALTA"} {nome}, {os.path.basename(arq)}: {len(quer) - len(falta)}/{len(quer)}, {tam // 1000} KB' + (f' · não voltou: {falta}' if falta else ''))
            ruins += len(falta)
        k0, ok0 = ex.submit(planta, (d, 0)).result()  # o 1º refaz o cache da cópia; os outros já o usam
        for k, ok in [(k0, ok0)] + list(ex.map(planta, [(d, k) for k in range(1, len(PLANTADAS))])):
            print(f'{"ok  " if ok else "FALTA"} plantada em {PLANTADAS[k][0]} ({PLANTADAS[k][1]}) → {PLANTADAS[k][3]}')
            ruins += not ok
        for n, ok in ex.submit(travas, d).result():
            print(f'{"ok  " if ok else "FALTA"} {n}')
            ruins += not ok
    print('TODOS PASSARAM' if not ruins else f'{ruins} FALTANDO')
    sys.exit(bool(ruins))


if __name__ == '__main__':
    main()
