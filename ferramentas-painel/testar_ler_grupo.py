#!/usr/bin/env python3
"""O teste das travas da leitura do grupo (23/12/2026): uma conversa inventada, nos 2 formatos do WhatsApp (iPhone e
Android), lida certinho até o "PASSOU", e depois os erros plantados um a um. Todo erro tem de ser barrado.
Roda numa pasta temporária, sem tocar no projeto:  python3 -I ferramentas-painel/testar_ler_grupo.py
(A transcrição de verdade não roda aqui: o texto dos 2 modelos entra pronto, para o teste levar segundos.)
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
T = tempfile.mkdtemp(prefix='teste-grupo-')
R = os.path.join(T, 'raiz')
B = os.path.join(R, 'MATERIAIS-GRUPO-WPP-APPYON')
os.makedirs(B)
ENV = {**os.environ, 'GRUPO_RAIZ': R}
falhas = []


def roda(*a, prog='ler_grupo.py', entrada=None):
    p = subprocess.run([sys.executable, '-I', os.path.join(AQUI, prog), *a], capture_output=True, text=True, env=ENV, input=entrada)
    return p.returncode, p.stdout + p.stderr


def diz(ok, nome, extra=''):
    print(('PEGOU   ' if ok else 'FALHOU  ') + nome + ('' if ok else '\n' + extra[-900:]))
    if not ok:
        falhas.append(nome)


def imagem(c, texto, tam=(700, 900)):
    from PIL import Image, ImageDraw
    im = Image.new('RGB', tam, 'navy')
    ImageDraw.Draw(im).text((40, 40), texto, fill='white')
    im.save(c)


IPHONE = '''[22/12/2026, 12:20:11] Players Appyon: \u200eAs mensagens e as ligações são protegidas com a criptografia de ponta a ponta.
[22/12/2026, 12:20:30] Players Appyon: \u200eBH adicionou você
[22/12/2026, 12:21:02] Felps: o BH adicionou o cara aqui
[22/12/2026, 12:21:40] ~ Yago: kkkkkk
[22/12/2026, 12:25:00] Felps: posto 4 vídeos por dia em cada conta
o hook eu troco só o objeto
[22/12/2026, 12:26:00] Felps: \u200e<anexado: 00000006-AUDIO-2026-12-22-12-26-00.opus>
[22/12/2026, 12:27:00] +55 11 98888-4521: olha o print
\u200e<anexado: 00000007-PHOTO-2026-12-22-12-27-00.jpg>
[22/12/2026, 12:28:00] ~ Yago: https://www.loom.com/share/abc123 e me chama no +55 21 97777-1234
[22/12/2026, 12:29:00] Felps: \u200eimagem ocultada
[22/12/2026, 12:30:00] ~ Yago: vlw demais @5511988884521'''
ANDROID = '''22/12/2026 12:20 - As mensagens e ligações são protegidas com a criptografia de ponta a ponta.
22/12/2026 12:20 - BH adicionou você
22/12/2026 12:21 - Felps: o BH adicionou o cara aqui
22/12/2026 12:21 - Yago: kkkkkk
22/12/2026 12:25 - Felps: posto 4 vídeos por dia em cada conta
o hook eu troco só o objeto
22/12/2026 12:26 - Felps: PTT-20261222-WA0001.opus (arquivo anexado)
22/12/2026 12:27 - +55 11 98888-4521: IMG-20261222-WA0002.jpg (arquivo anexado)
olha o print
22/12/2026 12:28 - Yago: https://www.loom.com/share/abc123 e me chama no +55 21 97777-1234
22/12/2026 12:29 - Felps: <Mídia oculta>
22/12/2026 12:30 - Yago: vlw demais @5511988884521'''


def monta(nome, txt, chat, extras=()):
    d = os.path.join(T, nome)
    os.makedirs(d)
    open(os.path.join(d, chat), 'w', encoding='utf-8').write(txt)
    for a in re.findall(r'[\w-]+\.(?:opus|jpg)', txt):
        if a.endswith('.jpg'):
            imagem(os.path.join(d, a), 'conversao 0,81%')
        else:
            open(os.path.join(d, a), 'wb').write(b'OggS' + a.encode())
    for n, c in extras:
        open(os.path.join(d, n), 'wb').write(c)
    z = os.path.join(T, nome + '.zip')
    with zipfile.ZipFile(z, 'w') as w:
        for a in sorted(os.listdir(d)):
            w.write(os.path.join(d, a), a)
    return z


def codigos_da_tela(p, i):
    """No teste, o código vem trocado por um conhecido (na leitura de verdade, só dá para ler na tela)."""
    import hashlib
    f = os.path.join(p, 'inventario.json')
    inv = json.load(open(f, encoding='utf-8'))
    inv['midias'][i]['codigos'] = [hashlib.sha256(b'aaaa').hexdigest() for _ in inv['midias'][i]['codigos']]
    json.dump(inv, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
    return 'aaaa' * len(inv['midias'][i]['codigos'])


def leitura_certa(z, dia):
    p = os.path.join(B, dia)
    c, o = roda('preparar', z, '--leitura', dia)
    assert c == 0, o
    f = os.path.join(p, 'inventario.json')
    inv = json.load(open(f, encoding='utf-8'))
    x = inv['midias']['A001']
    a, b = 'a conta que não passa de 200 views eu descarto', 'a conta que passa de 200 views eu descarto'
    x.update(modelos={'m1': a, 'm2': b}, divergencias=[{'a': 'que [não] passa', 'b': '', 'critica': True}], falta_fim=False, repete=False, transcricao=a, segundos=9)
    json.dump(inv, open(f, 'w', encoding='utf-8'), ensure_ascii=False)
    return p


def notas(p, dia):
    txt = open(os.path.join(p, 'midia', 'blocos', 'bloco-01.md'), encoding='utf-8').read()
    cod = '-'.join(re.findall(r'\[\[código, \dª parte: (\w+)\]\]', txt))
    return f'''CODIGO: {cod}
M0001-M0004 | conversa
M0005 | processo | Felps | "posto 4 vídeos por dia em cada conta" | 4 vídeos por dia em cada conta | QUADRO
M0006 | dica | Felps | "a conta que não passa de 200 views eu descarto" | descarta a conta que não passa de 200 views | QUADRO + FILA
M0007 | numero | th | "conversao 0,81%" | a conversão no print | LEIA
M0008 | link | Yago Huann | "https://www.loom.com/share/abc123" | um vídeo do Loom | nada: aula que já temos
M0009 | conversa | imagem que a exportação não trouxe
M0010 | conversa | só um obrigado ao th
'''


try:
    ref = 'G2212'
    for nome, txt, chat, dia in (('iphone', IPHONE, '_chat.txt', '2026-12-22'), ('android', ANDROID, 'Conversa do WhatsApp com Players Appyon.txt', '2026-12-22b')):
        r = ref + dia[10:]
        for d in ('COMUNIDADE-E-ESTRATEGIA.md', 'FILA-DE-IDEIAS-E-TESTES.md'):
            open(os.path.join(R, d), 'w', encoding='utf-8').write(f'# x\n## O QUADRO VIVO DO QUE OS ALUNOS FAZEM\n- o Felps ({r}-M0005; {r}-M0006)\n')
        if nome == 'android':  # a 2ª leitura não pode reaproveitar a 1ª: outro celular, outro formato
            shutil.rmtree(os.path.join(B, '2026-12-22'))
        if os.path.exists(os.path.join(B, 'QUEM-E-QUEM.md')):
            os.remove(os.path.join(B, 'QUEM-E-QUEM.md'))
        z = monta(nome, txt, chat)
        p = leitura_certa(z, dia)
        inv = json.load(open(os.path.join(p, 'inventario.json'), encoding='utf-8'))
        ms = {m['id']: m for m in inv['mensagens']}
        diz(len(ms) == 10 and ms['M0001']['autor'] is None and ms['M0002']['autor'] is None and ms['M0005']['texto'].count('\n') == 1
            and ms['M0007']['midias'] == ['I001'] and 'olha o print' in ms['M0007']['texto'] and ms['M0009']['midias'] == ['N001'],
            f'{nome}: 10 mensagens, os avisos do grupo sem autor, a mensagem de 2 linhas, o print com a legenda e a imagem que não veio', json.dumps(ms, ensure_ascii=False, indent=1))
        diz('@[final 4521]' in ms['M0010']['texto'] and '97777' not in open(os.path.join(p, 'conversa.md'), encoding='utf-8').read() and '98888' not in open(os.path.join(p, 'inventario.json'), encoding='utf-8').read()
            and 'loom.com/share/abc123' in open(os.path.join(p, 'conversa.md'), encoding='utf-8').read(), f'{nome}: os 2 telefones saíram do texto e o link ficou')
        diz(ms['M0003']['autor'] == 'felps', f'{nome}: "o BH adicionou o cara" segue sendo do Felps, e não aviso do grupo')
        c, o = roda('conferir', p)
        diz(c == 1 and 'TRAVA quem é quem' in o and 'TRAVA mídias sem ler' in o and 'TRAVA links sem ver' in o, f'{nome}: nada lido, não passa', o)
        c, o = roda('blocos', p)
        diz(c != 0 and 'sem o nome' in o, f'{nome}: não corta os blocos sem saber quem é quem', o)
        c, o = roda('audio', p, 'A001', '--texto', 'a conta eu descarto')
        diz(c != 0 and 'faltou pedaço' in o, f'{nome}: áudio resumido', o)
        c, o = roda('audio', p, 'A001', '--texto', 'a conta que não passa de 2000 views eu descarto')
        diz(c != 0 and '2000' in o, f'{nome}: número que nenhum modelo ouviu', o)
        c, o = roda('audio', p, 'A001', '--texto', 'a conta que não passa de 200 views eu descarto')
        assert c == 0, o
        c, o = roda('ver', p)
        assert c == 0, o
        open(os.path.join(B, 'QUEM-E-QUEM.md'), 'w', encoding='utf-8').write(
            '| Como aparece no grupo | Nome no Discord | O que sabemos |\n|---|---|---|\n| Felps | Felps | top 3 |\n| ~ Yago; Yago | Yago Huann | |\n| final 4521 | th | |\n')
        c, o = roda('blocos', p)
        diz(c != 0 and 'sem ler' in o, f'{nome}: não corta os blocos com imagem sem ler', o)
        c, o = roda('olhei', p, 'I001', '--codigo', 'zzzz', '--descricao', 'print do painel com a conversão do dia', '--git', 'sim')
        diz(c != 0 and 'códigos não batem' in o, f'{nome}: dizer que olhou a imagem sem abrir', o)
        cod = codigos_da_tela(p, 'I001')
        c, o = roda('olhei', p, 'I001', '--codigo', cod, '--descricao', 'um print', '--git', 'sim')
        diz(c != 0 and 'curta demais' in o, f'{nome}: descrição de imagem preguiçosa', o)
        c, o = roda('olhei', p, 'I001', '--codigo', cod, '--descricao', 'print do painel com a conversão do dia', '--texto', 'conversao 0,81%', '--git', 'sim')
        assert c == 0, o
        c, o = roda('resolver', p, 'N001', '--motivo', 'a exportação não trouxe esta imagem')
        assert c == 0, o
        c, o = roda('link', p, 'L001', '--estado', 'aberto', '--nota', 'a aula 35, que já temos')
        assert c == 0, o
        md = os.path.join(T, 'chat.md')  # a exportação do computador, que diz a quem cada um respondeu
        open(md, 'w', encoding='utf-8').write('# Exportação\n\n## 22 de dezembro de 2026\n\n[12:20] __+55 11 98888-0000 adicionou Você__\n\n'
            '[12:21] **~ Yago:**\n> _Felps: o BH adicionou\no cara aqui_\nkkkkkk\n\n[12:25] **Felps:** posto 4 vídeos por dia em cada conta\no hook eu troco só o objeto\n\n'
            '[12:27] **+55 11 98888-4521:**\n> _Felps: me manda no 11 97777-5555_\n[Imagem] olha o print\n\n[12:29] **Felps:** isto não existe na outra exportação\n')
        c, o = roda('respostas', p, md)
        conv = open(os.path.join(p, 'conversa.md'), encoding='utf-8').read()
        diz(c == 0 and '3 mensagens casadas de 5' in o and '2 com a resposta' in o and 'Sem par: 1' in o and '> respondendo a: @Felps o BH adicionou o cara aqui\n[M0004] kkkkkk' in conv
            and '97777' not in conv, f'{nome}: as respostas da exportação do computador entram na mensagem certa, sem telefone', o + conv)
        c, o = roda('blocos', p)
        assert c == 0, o
        N, LE = os.path.join(p, 'notas', 'bloco-01.md'), os.path.join(p, 'LEIA.md')
        n0 = notas(p, dia)
        l0 = (f'# a leitura\n- Felps: "a conta que não passa de 200 views eu descarto" (M0006)\n- th: a conversão (M0007; {r}-M0007)\n'
              '- Yago Huann: o Loom (M0008)\n- N001: a exportação não trouxe a imagem\n## O que contar ao aluno\n- L001: o Loom do Yago; é a aula que já temos\n## Fim\n')
        open(N, 'w', encoding='utf-8').write(n0)
        open(LE, 'w', encoding='utf-8').write(l0)
        c, o = roda('conferir', p)
        diz(c == 0 and 'PASSOU: todas' in o, f'{nome}: a leitura certa passa', o)
        open(N, 'w', encoding='utf-8').write(n0.replace('M0010 | conversa | só um obrigado ao th', 'M0010 | conversa | só um obrigado ao th\nM0007 | dica | th | "me manda no" | x y | LEIA'))
        c, o = roda('conferir', p)
        diz(c == 1 and 'o trecho não existe em M0007' in o, f'{nome}: o trecho citado na resposta não vira fala de quem respondeu', o)
        open(N, 'w', encoding='utf-8').write(n0)
        c, o = roda('conferir', p)
        assert c == 0, o

        def erro(nome_e, arq, a, b, espera):
            t = open(arq, encoding='utf-8').read()
            assert a in t, (nome_e, a)
            open(arq, 'w', encoding='utf-8').write(t.replace(a, b, 1))
            c, o = roda('conferir', p)
            diz(c == 1 and espera in o, f'{nome}: {nome_e}', o)
            open(arq, 'w', encoding='utf-8').write(t)
        erro('mensagem pulada', N, 'M0010 | conversa | só um obrigado ao th\n', '', 'mensagens sem nota')
        erro('áudio jogado como conversa, sem motivo', N, 'M0006 | dica | Felps | "a conta que não passa de 200 views eu descarto" | descarta a conta que não passa de 200 views | QUADRO + FILA', 'M0006 | conversa', 'conversa com sinal de conteúdo')
        erro('dica escondida no meio das piadas', N, 'M0001-M0004 | conversa\nM0005 | processo | Felps | "posto 4 vídeos por dia em cada conta" | 4 vídeos por dia em cada conta | QUADRO', 'M0001-M0005 | piada', 'conversa com sinal de conteúdo')
        erro('trecho inventado', N, '"posto 4 vídeos por dia em cada conta"', '"posto 6 vídeos por dia em cada conta"', 'o trecho não existe')
        erro('número trocado no resumo', N, '| 4 vídeos por dia em cada conta |', '| 40 vídeos por dia em cada conta |', 'número no resumo')
        erro('dica na boca da pessoa errada', N, 'M0006 | dica | Felps', 'M0006 | dica | th', 'quem falou')
        erro('nota que não chegou no documento', N, 'QUADRO + FILA', 'QUADRO + PLANO', 'não achei')
        erro('bloco sem ler até o fim', N, 'CODIGO: ', 'CODIGO: x', 'o código da leitura não bate')
        erro('citação mudada no relatório', LE, 'eu descarto', 'eu insisto', 'a citação não está')
        erro('o que não deu para ler, escondido', LE, '- N001: a exportação não trouxe a imagem\n', '', 'N001')
        erro('o que chegou e eu não ia contar ao aluno', LE, '- L001: o Loom do Yago; é a aula que já temos\n', '', 'mesmo se não servir')
        erro('sem a lista do que contar ao aluno', LE, '## O que contar ao aluno\n', '', 'falta a seção')
        erro('pessoa com dica fora do relatório', LE, '- th: a conversão', '- alguém: a conversão', 'th tem nota')
        erro('telefone no relatório', LE, '# a leitura', '# a leitura (11) 98888-4521', 'parece telefone')
        shutil.copyfile(os.path.join(p, 'midia', 'arquivos', sorted(a for a in os.listdir(os.path.join(p, 'midia', 'arquivos')) if a.endswith('.jpg'))[0]), os.path.join(p, 'solta.jpg'))
        c, o = roda('conferir', p)
        diz(c == 1 and 'não foi liberado' in o, f'{nome}: imagem não liberada indo para o git', o)
        os.remove(os.path.join(p, 'solta.jpg'))

        # o commit e a resposta final
        subprocess.run(['git', 'init', '-q', R], check=True)
        if os.path.exists(os.path.join(R, '.gitignore')):
            os.remove(os.path.join(R, '.gitignore'))
        ent = json.dumps({'tool_input': {'command': 'git commit -m x'}})
        c, o = roda('commit', prog='trava_grupo.py', entrada=ent)
        diz(c == 2 and 'não vai para o git' in o, f'{nome}: os originais com telefone indo para o git', o)
        open(os.path.join(R, '.gitignore'), 'w').write('MATERIAIS-GRUPO-WPP-APPYON/*/midia/\n')
        c, o = roda('commit', prog='trava_grupo.py', entrada=ent)
        diz(c == 2 and 'LEIA.md' in o, f'{nome}: commit do relatório sem o PASSOU', o)
        fala = os.path.join(T, 'fala.jsonl')

        def resposta(t):
            open(fala, 'w', encoding='utf-8').write(json.dumps({'type': 'user', 'message': {'role': 'user', 'content': 'e aí'}}) + '\n' +
                                                    json.dumps({'type': 'assistant', 'message': {'role': 'assistant', 'content': [{'type': 'text', 'text': t}]}}) + '\n')
            return roda('resposta', prog='trava_grupo.py', entrada=json.dumps({'transcript_path': fala}))
        c, o = resposta('Pronto, li tudo do grupo do WhatsApp.')
        diz(c == 2 and 'Placar' in o, f'{nome}: dizer "li tudo" com a leitura aberta', o)
        _, pl = roda('placar', p)
        c, o = resposta('Li uma parte do grupo do WhatsApp.\n\n' + pl.strip())
        diz(c == 0, f'{nome}: com o placar certo na resposta, passa', o)
        c, o = roda('conferir', p)
        assert c == 0, o
        c, o = roda('commit', prog='trava_grupo.py', entrada=ent)
        diz(c == 0, f'{nome}: com o PASSOU, o commit sai', o)
        c, o = resposta('Pronto, li tudo do grupo do WhatsApp.')
        diz(c == 0, f'{nome}: com a leitura fechada, posso dizer que li', o)
        open(LE, 'a', encoding='utf-8').write('mais uma linha\n')
        c, o = roda('commit', prog='trava_grupo.py', entrada=ent)
        diz(c == 2, f'{nome}: relatório mudado depois do PASSOU', o)
        open(LE, 'w', encoding='utf-8').write(l0)

        if nome == 'iphone':  # a exportação seguinte: traz tudo de antes e 1 mensagem nova; e uma com buraco
            z2 = monta('iphone2', txt + '\n[23/12/2026, 09:00:00] Felps: hoje fiz 12 vendas', chat)
            c, o = roda('preparar', z2, '--leitura', '2026-12-23')
            diz(c == 0 and '1 novas' in o and 'BURACO' not in o, 'a exportação seguinte: só a mensagem nova entra', o)
            shutil.rmtree(os.path.join(B, '2026-12-23'))
            # a mesma mensagem com 1 minuto de diferença (o celular x o computador) não volta; a repetida de verdade entra
            z2b = monta('iphone2b', txt.replace('12:25:00] Felps: posto', '12:24:59] Felps: posto') +
                        '\n[22/12/2026, 12:31:00] ~ Yago: vlw demais @5511988884521', chat)
            c, o = roda('preparar', z2b, '--leitura', '2026-12-23')
            diz(c == 0 and ' 1 novas' in o, 'a mensagem com 1 minuto de diferença já lida; a repetida depois do fim entra', o)
            shutil.rmtree(os.path.join(B, '2026-12-23'))
            # o arquivo com acento no nome, gravado como o iPhone grava (UTF-8 sem avisar no .zip)
            z2c = monta('iphone2c', txt + '\n[23/12/2026, 09:00:00] Felps: \u200e<anexado: 00000050-Instruções.md>', chat)
            with zipfile.ZipFile(z2c, 'a') as w:
                w.writestr('00000050-Instrucoes.md', b'oi')
            certo = unicodedata.normalize('NFD', '00000050-Instruções.md').encode('utf-8')
            z2d = os.path.join(T, 'iphone2d.zip')
            with zipfile.ZipFile(z2c) as a, zipfile.ZipFile(z2d, 'w') as w:
                for it in a.infolist():
                    nm = 'X' * len(certo) if it.filename == '00000050-Instrucoes.md' else it.filename
                    w.writestr(nm, a.read(it))
            b = open(z2d, 'rb').read()
            open(z2d, 'wb').write(b.replace(b'X' * len(certo), certo))
            c, o = roda('preparar', z2d, '--leitura', '2026-12-23')
            iv = json.load(open(os.path.join(B, '2026-12-23', 'inventario.json'), encoding='utf-8')) if c == 0 else {'midias': {}}
            diz([x['tipo'] for x in iv['midias'].values()] == ['documento'] and all(x['mensagem'] for x in iv['midias'].values()),
                'o arquivo com acento no nome é achado', o)
            shutil.rmtree(os.path.join(B, '2026-12-23'))
            z3 = monta('iphone3', '[25/12/2026, 09:00:00] Felps: feliz natal', chat)
            c, o = roda('preparar', z3, '--leitura', '2026-12-25')
            diz('BURACO' in o, 'a exportação que não emenda com a anterior', o)
            shutil.rmtree(os.path.join(B, '2026-12-25'))
            z4 = monta('iphone4', txt.replace('00000007-PHOTO', '00000099-PHOTO'), chat)
            with zipfile.ZipFile(z4) as a, zipfile.ZipFile(z4 + 'b', 'w') as w:
                for it in a.infolist():
                    if '00000099' not in it.filename:
                        w.writestr(it, a.read(it))
                w.writestr('IMG-perdida.jpg', b'x')
            shutil.rmtree(os.path.join(B, '2026-12-22'))
            c, o = roda('preparar', z4 + 'b', '--leitura', '2026-12-22')
            iv = json.load(open(os.path.join(p, 'inventario.json'), encoding='utf-8'))
            diz(any(x['tipo'] == 'nao-veio' and '00000099' in (x['arquivo'] or '') for x in iv['midias'].values()) and any(x['arquivo'] == 'IMG-perdida.jpg' for x in iv['midias'].values()),
                'o arquivo citado que não veio e o que veio sem ser citado', o)
    print(f'\n{"TUDO PEGO" if not falhas else str(len(falhas)) + " FALHA(S): " + "; ".join(falhas)}')
finally:
    shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if falhas else 0)
