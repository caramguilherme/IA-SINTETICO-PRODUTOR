#!/usr/bin/env python3
"""O teste das 3 proteções da troca da ordem (24/12/2026): a lista de quem apareceu, o começo do CONTATOS sempre lido e o nome
trocado ou repetido, mais a trava do commit. Roda numa cópia em links; não grava nada no projeto.
Uso: python3 -I ferramentas-painel/testes/testar_quem_apareceu.py"""
import datetime
from zoneinfo import ZoneInfo
import json, os, re, shutil, subprocess, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI)); sys.path.insert(0, AQUI)
import testar_buscar_assunto as T
import ficha_aluno as F, quem_apareceu as Q, conferir_volta as V
LEIT = [f for f in sorted(os.listdir(os.path.join(F.RAIZ, 'HISTORICO-DISCORD'))) if f.endswith('_23-12_00h47_a_17h19.md') and not f.startswith('resumo')]
PLANTA = [('CONTATOS-ALUNOS.md', 'fim', '\n## RECEBIDO (24/12/2026 ~00h10; Zeca Teste (zecateste), uma resposta inventada pelo teste)\n- **Recebido (00h05):** "vendi 3 hj".\n', '', ''),
          ('HISTORICO-DISCORD/chat-geral_23-12_00h47_a_17h19.md', 'fim', '\n\n**16h00 · Zeca Teste**\nvoltei a vender\n\n**16h01 · ZecaTestee**\ntroquei de nome aqui\n', '', '')]
R = []


def ok(n, c):
    R.append(bool(c)); print(('ok   ' if c else 'FALTA ') + n)


def main():
    with tempfile.TemporaryDirectory() as d:
        T.copia_com(d, [])  # os links; os arquivos plantados abaixo, porque aqui o HISTORICO-DISCORD já existe
        for arq, _, txt, *_ in PLANTA:
            topo = os.path.join(d, arq.split('/')[0])
            if os.path.islink(topo):
                real = os.path.realpath(topo); os.unlink(topo)
                if os.path.isdir(real):
                    os.makedirs(topo)
                    for x in os.listdir(real):
                        os.symlink(os.path.join(real, x), os.path.join(topo, x))
                else:
                    shutil.copy(real, topo)
            c = os.path.join(d, arq)
            t = open(c, encoding='utf-8').read()
            if os.path.islink(c):
                os.unlink(c)
            open(c, 'w', encoding='utf-8').write(t + txt)
        cl = os.path.join(d, 'CLAUDE.md'); t = open(cl, encoding='utf-8').read(); os.unlink(cl); open(cl, 'w', encoding='utf-8').write(t)
        g = lambda *a: subprocess.run(['git', '-C', d, '-c', 'user.name=t', '-c', 'user.email=t@t', *a], capture_output=True, text=True)
        g('init', '-q'); g('add', 'CLAUDE.md'); g('commit', '-qm', 'x')
        open(os.path.join(d, '.git', 'info', 'exclude'), 'w').write('*\n')  # só o CLAUDE.md conta: o resto não é arquivo novo (a trava_envio.py)

        def py(f, *a, ent=''):
            r = subprocess.run([sys.executable, '-I', 'ferramentas-painel/' + f, *a], cwd=d, capture_output=True, text=True, input=ent)
            return r.returncode, r.stdout + r.stderr
        hook = lambda: py('trava_contatos_commit.py', ent=json.dumps({'tool_input': {'command': 'git commit -m x'}}))
        H = ['HISTORICO-DISCORD/' + f for f in LEIT]
        # 1. a lista
        c, s = py('quem_apareceu.py', *H[:-1], '--saida', d)
        ok('faltou 1 arquivo da leitura: não deixa', c and LEIT[-1] in s)
        c, s = py('quem_apareceu.py', *H, '--saida', d)
        tx = open(os.path.join(d, 'apareceram.md'), encoding='utf-8').read()
        quem = set(re.findall(r'(?m)^### (.+?) \(', tx))
        ok('as 12 pessoas da leitura real e a plantada estão na lista', {'Caio1094', 'Vinicius B', 'Maycon Douglas', 'ThaísFrias', 'Zeca Teste'} <= quem and len(quem) >= 13)  # o CONTATOS cresce: a mesma leitura antiga passa a achar mais gente (27/12/2026)
        bloco = lambda n: tx.split(f'### {n} (', 1)[1].split('\n### ', 1)[0]
        ok('quem respondeu e está sem volta aparece como a nossa vez', 'A vez: NOSSA: a pessoa respondeu' in bloco('Zeca Teste'))
        ok('a volta salva dentro do RECEBIDO não dá alarme falso (Vinicius B)', 'A vez: da pessoa' in bloco('Vinicius B'))
        ok('a conversa fechada aparece como fechada (Maycon)', 'A vez: FECHADA' in bloco('Maycon Douglas'))
        ok('o que a pessoa disse na leitura está lá (Caio1094)', bloco('Caio1094').count('- 23/12') == 4)
        # 2. as regras do começo do CONTATOS, inteiras
        topo = open(os.path.join(d, 'CONTATOS-ALUNOS.md'), encoding='utf-8').read().split('\n## ', 1)[0].strip()
        ok(f'as regras do começo do CONTATOS entram inteiras ({len(topo) // 1000} KB)', topo in re.sub(r'\[CÓDIGO DA LISTA, parte 1 de 2: \w+\]\n', '', tx))
        # 3. o nome trocado e o repetido
        ok('quem trocou de nome dá o alerta', re.search(r'- ZecaTestee \(1\): \*\*PODE SER Zeca Teste \(@zecateste', tx))
        ok('o @ no lugar do nome acha a pessoa', any('Pedro' in x for x in F.parecidos('pspedro.br')) and any('Isadora' in x for x in F.parecidos('asingular')))
        ok('nome só parecido não dá alarme (Gabriella, Mariana)', not F.parecidos('Gabriella Galdino') and not F.parecidos('Mariana Souza'))
        n = ['marcelo']; ok('os 2 Marcelos dão "nome repetido"', len(F.repetido(n, F.secoes(n))) == 2)
        ok('quem tem 1 só @ não dá "nome repetido"', not any(F.repetido([x], F.secoes([x])) for x in ('baran', 'diego lima', 'larissa vilaca', 'isadora tolentino', 'pedro', 'th')))
        open(os.path.join(d, 's.txt'), 'w').write('oi, tudo certo?\nvc posta qnts por dia?\n')
        py('ficha_aluno.py', 'ZecaTestee')
        s1, s2 = py('conferir_volta.py', 'ZecaTestee', 's.txt', '--saida', d)[1], py('conferir_volta.py', 'ZecaTestee', 's.txt', '--saida', d, '--pessoa-nova', 'outro @')[1]
        if '-v' in sys.argv: print(s1[-600:], '\n---\n', s2[-600:])
        ok('a volta a quem pode ter trocado de nome trava, e passa com a conferência', 'TRAVA DO NOME' in s1 and 'TRAVA DO NOME' not in s2)
        # 4. a trava do commit
        ok('sem mudar o número da leitura, o commit passa', hook()[0] == 0)
        open(cl, 'w', encoding='utf-8').write(re.sub(r'(Discord lido até \(a )\d+ª', r'\g<1>99ª', t))
        ok('a leitura nova com a lista feita e não lida: barra', hook()[0] == 2)
        ok('o código errado não marca como lida', py('quem_apareceu.py', '--lido', 'zzzzzz')[0] != 0 and hook()[0] == 2)
        cod = ''.join(re.findall(r'CÓDIGO DA LISTA, parte \d de 2: (\w+)', tx))
        json.dump({'quando': datetime.datetime.now(ZoneInfo('America/Sao_Paulo')).strftime('%Y-%m-%d %H:%M')}, open(os.path.join(d, 'ferramentas-painel', 'fichas', '.contar.json'), 'w'))  # a outra trava da leitura (contar_leitura.py), aqui já feita
        ok('com o código certo, o commit passa', py('quem_apareceu.py', '--lido', cod)[0] == 0 and hook()[0] == 0)
        m = os.path.join(d, 'ferramentas-painel', 'fichas', '.apareceram.json'); j = json.load(open(m)); j['lido'] = '2026-12-01 10:00'; json.dump(j, open(m, 'w'))
        ok('a lista de uma leitura antiga não vale para a nova', hook()[0] == 2)
    print('TODOS PASSARAM' if all(R) else f'{R.count(False)} FALTANDO', f'({len(R)} checagens)')
    sys.exit(not all(R))


if __name__ == '__main__':
    main()
