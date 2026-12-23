#!/usr/bin/env python3
"""A trava do aviso (19/12/2026; o aluno: "eu te mando as coisas, vc tem a resposta com vc, mas vc responde errado…
isso precisa virar alguma trava… pra vc nao responder mais besteira, e deixar de verificar nos documentos").

O erro que ela evita: em 19/12 eu disse "nunca criar conta do Muse na proxy do Insta", tirado de uma nota MINHA da 44ª
leitura, quando o Gustavo tinha liberado na call de 16/12 (1:27:17) e no chat de 17/12 00h01 ("pode"), e o aluno já
tinha mandado os dois.

Quando rodar: ANTES de todo aviso, "não pode", "cuidado", "risco", "evite", "eu não recomendaria" ou "fica de fora"
dito ao aluno (em qualquer assunto: conta, proxy, Muse, Face, Insta, copy, funil, ferramenta).

O que faz: procura os termos (2 ou mais; em português e como a turma escreve) e mostra, nesta ordem de peso:
  1. as decisões do aluno no FATOS-DO-ALUNO.md (o que ele decidiu vale por cima de tudo);
  2. o que o Gustavo (e os outros professores do MVM) disseram no Discord, com a pergunta a que responderam;
  3. o que as aulas e calls dizem (TRANSCRICOES/), com o minuto.
E marca as linhas que LIBERAM ("pode", "não tem problema", "libera", "tranquilo"…).
As minhas notas (o "Para a Nora" do COMUNIDADE, os "avisos" dos LEIA.md) NÃO entram como fonte: foram a origem do erro.

A regra (CLAUDE.md, seção 0, item 0b): se aparecer uma linha de professor ou do aluno liberando, o aviso não sai;
se aparecer professor proibindo, o aviso sai citando o professor e o minuto, nunca a minha nota. Se não aparecer nada,
o aviso sai dizendo que é opinião minha, sem fonte, e só uma vez (sem repetir em toda resposta).

Uso:  python3 -I ferramentas-painel/conferir_aviso.py proxy muse [insta "mesma proxy"] [--todos]
      --todos: mostra também os trechos com só 1 dos termos (o padrão pede 2 ou mais no mesmo trecho).
"""
import glob, os, re, sys, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROFS = ('Gustavo Alves', 'Luigi Constantino', 'Iorhan', 'Kobata', 'Victor Theotonio', 'Adonias Dantas', 'Ju Santos',
         'Kadu Sousa', 'Pedro Franchin', 'Thamires Ribeiro')
LIBERA = re.compile(r"\b(pode sim|pode|podem|liberad[oa]|libera|n[aã]o (tem|d[aá]) problema|sem problema|tranquilo|de boa|"
                    r"t[aá] liberado|pode usar|pode criar|recomendo)\b", re.I)
PROIBE = re.compile(r"\b(n[aã]o pode|nunca|proibid[oa]|evite|evitem|n[aã]o usem?|n[aã]o fa[cç]am?|cuidado|risco)\b", re.I)


def norm(t):
    return ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn')


def acha(txt, termos):
    n = norm(txt)
    return sum(1 for t in termos if t in n)


def marca(txt):
    m = []
    if LIBERA.search(txt):
        m.append('LIBERA')
    if PROIBE.search(txt):
        m.append('PROÍBE/AVISA')
    return ('[' + ' · '.join(m) + '] ') if m else ''


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    todos = '--todos' in sys.argv
    if len(args) < 2 and not todos:
        print(__doc__)
        sys.exit(2)
    termos = [norm(a) for a in args]
    minimo = 1 if (todos or len(termos) == 1) else 2
    total = 0

    print('=' * 100)
    print('1. AS DECISÕES DO ALUNO (FATOS-DO-ALUNO.md): valem por cima de tudo')
    print('=' * 100)
    for i, l in enumerate(open(os.path.join(RAIZ, 'FATOS-DO-ALUNO.md'), encoding='utf-8'), 1):
        if acha(l, termos) >= minimo:
            total += 1
            print(f'  FATOS:{i}: {marca(l)}{l.strip()[:600]}')

    print('\n' + '=' * 100)
    print('2. OS PROFESSORES NO DISCORD (HISTORICO-DISCORD/), com a pergunta a que responderam')
    print('=' * 100)
    vistos = set()
    # desde 23/12/2026, também o grupo do WhatsApp (se um professor falar lá)
    for f in sorted(glob.glob(os.path.join(RAIZ, 'HISTORICO-DISCORD', '*.md'))) + sorted(glob.glob(os.path.join(RAIZ, 'MATERIAIS-GRUPO-WPP-APPYON', '*', 'conversa.md'))):
        nome = os.path.basename(f) if 'MATERIAIS-GRUPO' not in f else 'GRUPO DO WHATSAPP, leitura de ' + os.path.basename(os.path.dirname(f))
        if nome.startswith(('resumo-', 'PROMPT-', 'PARA-A-')):
            continue
        txt = open(f, encoding='utf-8', errors='ignore').read()
        dia = ''
        antes = []  # as mensagens de antes: a resposta curta ("pode", "sim") só faz sentido com a pergunta
        for b in re.split(r'\n(?=\*\*\d\dh\d\d\s·\s|## \d\d/\d\d)', txt):
            if b.startswith('## '):
                dia = b[3:13].strip()
                continue
            m = re.match(r'\*\*(\d\dh\d\d)\s·\s([^*]+)\*\*\n(.*)', b, re.S)
            if not m:
                continue
            corpo = m.group(3).strip()
            ctx = ' '.join(antes[-6:])
            antes.append(m.group(2).strip() + ': ' + corpo[:400])
            if not any(p in m.group(2) for p in PROFS):
                continue
            if acha(corpo, termos) < minimo and not (len(corpo) < 160 and acha(corpo + ' ' + ctx, termos) >= minimo):
                continue
            if acha(corpo, termos) < minimo:
                corpo = corpo + '   ⟵ (resposta curta; as mensagens de antes: ' + ctx[-500:] + ')'
            chave = (dia, m.group(1), m.group(2).strip(), corpo[:80])
            if chave in vistos:
                continue
            vistos.add(chave)
            total += 1
            print(f'  {nome} · {dia} {m.group(1)} · {m.group(2).strip()}: {marca(corpo)}{" / ".join(corpo.splitlines())[:600]}')
        # Os outros 2 formatos das leituras (20/12/2026, o mesmo furo achado na ficha_aluno.py): o de 29/10 a 02/11
        # ("- **11:00 Gustavo Alves (Gerente Appyon)** (resp. X): texto") e o colado numerado ("2. Nome,  — 14:53").
        dia2, L2 = '', txt.split('\n')
        for k, l in enumerate(L2):
            h = re.match(r'## (\d\d/\d\d)', l)
            if h:
                dia2 = h.group(1)
                continue
            mb = re.match(r'- \*\*(\d{1,2}):(\d\d) ([^*]+?)\*\*(.*)', l)
            mc = re.match(r'\s*\d+\.\s*([^—\n]{1,60}?)\s*,?\s*—\s*(?:(\d\d)/(\d\d)/\d{4}\s+)?(\d{1,2}):(\d\d)\s*$', l)
            md = re.match(r'## Mensagem \d+ · (\d\d)/(\d\d)/\d{4} (\d\d)h(\d\d) · (.+)', l)
            if md:
                fim = next((j for j in range(k + 1, len(L2)) if L2[j].startswith('## ')), len(L2))
                autor2, hora2, dia2 = md.group(5), f'{md.group(3)}h{md.group(4)}', f'{md.group(1)}/{md.group(2)}'
                corpo2 = ' / '.join(x.strip() for x in L2[k + 1:fim] if x.strip())
            elif mb:
                autor2, hora2, corpo2 = mb.group(3), f'{int(mb.group(1)):02d}h{mb.group(2)}', mb.group(4)
            elif mc:
                autor2, hora2 = mc.group(1), f'{int(mc.group(4)):02d}h{mc.group(5)}'
                corpo2 = ' / '.join(x.strip() for x in L2[k + 1:k + 8] if x.strip() and not re.match(r'\s*\d+\.\s*[^—]{1,60}—', x))
            else:
                continue
            if not any(p in autor2 for p in PROFS) or acha(corpo2, termos) < minimo:
                continue
            chave = (dia2, hora2, autor2.strip(), corpo2[:80])
            if chave in vistos:
                continue
            vistos.add(chave)
            total += 1
            print(f'  {nome} · {dia2} {hora2} · {autor2.strip()}: {marca(corpo2)}{corpo2[:600]}')

    print('\n' + '=' * 100)
    print('3. AS AULAS E CALLS (TRANSCRICOES/), com o minuto')
    print('=' * 100)
    for f in sorted(glob.glob(os.path.join(RAIZ, 'TRANSCRICOES', '*'))):
        if not os.path.isfile(f):
            continue
        L = open(f, encoding='utf-8', errors='ignore').read().split('\n')
        ult = -99
        for i in range(len(L)):
            jan = ' '.join(L[i:i + 6])
            if i > ult + 5 and acha(jan, termos) >= minimo and acha(L[i], termos) >= 1:
                ult = i
                total += 1
                print(f'  {os.path.basename(f)}:{i + 1}: {marca(jan)}{" ".join(x.strip() for x in L[i:i + 6])[:600]}')

    os.makedirs(os.path.join(RAIZ, 'ferramentas-painel', 'fichas'), exist_ok=True)
    open(os.path.join(RAIZ, 'ferramentas-painel', 'fichas', '.ultimo_aviso'), 'w').write(' '.join(sys.argv[1:]))  # a marca que a trava automática (trava_aviso_hook.py) confere
    print('\n' + '-' * 100)
    if total == 0:
        print('NADA ACHADO. Se for dar o aviso, diga que é opinião minha, sem fonte de professor nem decisão do aluno, e só uma vez.')
    else:
        print(f'{total} trecho(s). LER CADA UM antes de responder. Linha de professor ou do aluno com [LIBERA] sobre o mesmo ponto:'
              ' o aviso NÃO sai. Com [PROÍBE/AVISA]: o aviso sai citando o professor e o minuto.')
    print('As minhas notas (o "Para a Nora" do COMUNIDADE, os avisos dos LEIA.md) não contam como fonte.')


if __name__ == '__main__':
    main()
