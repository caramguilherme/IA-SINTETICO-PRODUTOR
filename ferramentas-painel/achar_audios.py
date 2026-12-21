#!/usr/bin/env python3
"""Os áudios numa conversa do Discord colada, com trava (20/12/2026; o aluno: "eu te mando a conversa, vc vai analisar os
momentos que tem audio meu e da outra pessoa, e vai me devolver com um prompt pra eu colar no claude.ai acessar o discord e
baixar os arquivos… agora se nao tiver audios pra baixar… vc ja responde… isso tem que virar regra, e passar por alguma
trava… nao cometa erros").

O caminho (o 2p do CONTATOS):
  1. A conversa colada vai para um arquivo e passa aqui, com o nome da pessoa:
        python3 -I ferramentas-painel/achar_audios.py conversa.txt --pessoa "<nome do Discord>"
     No copiar e colar do Discord, cada mensagem vem com "Nome — 14:53" (ou "— ontem às 14:53", "— 17/12/2026 14:53")
     e o texto embaixo. Cabeçalho sem texto até o próximo = áudio (ou imagem, figurinha, GIF); linha só com a duração
     ("0:43") = áudio. Vale para as mensagens do aluno e da pessoa.
  2. Se achou: sai o PROMPT pronto para o aluno colar no claude.ai (o Claude no navegador abre a DM e baixa os arquivos),
     e a pessoa fica com "áudios pendentes" na trava. O prompt é gerado daqui, do próprio texto colado (a fonte de cada
     nome e hora é o colado; não escrevo à mão).
  3. Quando os arquivos chegarem e eu transcrever e salvar no CONTATOS:
        python3 -I ferramentas-painel/achar_audios.py --transcritos "<nome do Discord>" "<o que foi transcrito, ou o motivo>"
  4. Se não achou nenhum: a pessoa fica liberada na hora, e eu já respondo sobre a conversa com a volta sugerida.

A trava: o conferir_volta.py para a volta se (a) esta ferramenta não rodou para a pessoa depois da última conversa salva
dela no CONTATOS, ou (b) há áudios pendentes sem o --transcritos.
"""
import importlib.util
import json
import os
import re
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
_spec = importlib.util.spec_from_file_location('ficha_aluno', os.path.join(RAIZ, 'ferramentas-painel', 'ficha_aluno.py'))
fa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fa)

CAB = re.compile(r'^\s*(?:\d+\.\s*)?(?P<nome>[^\n—]{1,60}?)\s*(?:\[[^\]]*\])?\s*,?\s*—\s*(?P<hora>(?:ontem|hoje)?(?: às)?\s*\d{1,2}/\d{1,2}/\d{2,4}\s+\d{1,2}:\d{2}|(?:ontem|hoje)?(?: às)?\s*\d{1,2}:\d{2})\s*$', re.I)
DURACAO = re.compile(r'^\s*\d{1,2}:\d{2}\s*$')
DIA = re.compile(r'^\s*(\d{1,2} de [a-zç]+ de \d{4}|\d{1,2}/\d{1,2}/\d{4})\s*$', re.I)


def ler_marcas():
    return json.load(open(fa.MARCAS)) if os.path.exists(fa.MARCAS) else {}


def gravar_marcas(m):
    os.makedirs(fa.PASTA, exist_ok=True)
    json.dump(m, open(fa.MARCAS, 'w'), ensure_ascii=False, indent=1)


NUM = re.compile(r'^\s*(\d+)\.\s?(.*)$')


def achar_numerado(L):
    """O colado numerado do Discord ("7. " sozinho = um anexo: áudio, imagem, vídeo ou figurinha; o "45.  [MVM], " que
    vem logo antes de um cabeçalho é só o selo do cargo, não um anexo; um cabeçalho seguido direto de outro cabeçalho,
    sem nenhuma linha de texto, também é um anexo, como o "2. Matheus baffa — 23/10/2026 00:50" de 20/12)."""
    # 21/12/2026 (o Kaike de Lima e o Allan Mayer): o Discord cola às vezes o nome numa linha e o " — 20/12/2026 07:43" na
    # de baixo; sem juntar, o cabeçalho sumia e a última mensagem parecia ser do aluno (a trava da demora e a dos 14 dias
    # liam errado). Junta o nome com a hora na linha do nome e deixa a linha da hora vazia (os números das linhas ficam).
    L = list(L)
    for i in range(1, len(L)):
        if re.match(r'^\s*—\s*(?:ontem|hoje)?(?: às)?\s*\d', L[i], re.I):
            j = i - 1
            while j >= 0 and not L[j].strip():
                j -= 1
            if j >= 0 and not CAB.match((NUM.match(L[j]).group(2) if NUM.match(L[j]) else L[j]).strip()):
                L[j] = L[j].rstrip() + ' ' + L[i].strip()
                L[i] = ''
    quem, quando, cabs, achados = '?', '?', [], []
    aberto = None  # o cabeçalho que ainda não teve texto: (linha, quem, quando, nº)
    def fecha():
        if aberto:
            achados.append({'linha': aberto[0], 'quem': aberto[1], 'quando': aberto[2] + ' (mensagem nº ' + aberto[3] + ', o cabeçalho sem texto)',
                            'o_que': 'sem texto: anexo (áudio, vídeo, imagem ou figurinha)'})
    for i, l in enumerate(L):
        if not l.strip():
            continue
        n = NUM.match(l)
        resto = n.group(2).strip() if n else l.strip()
        m = CAB.match(resto)
        if m:
            fecha()
            quem, quando = m.group('nome').strip().rstrip(','), m.group('hora').strip()
            cabs.append((i, m, ''))
            aberto = (i + 1, quem, quando, n.group(1) if n else '?')
            continue
        so_selo = bool(resto) and re.fullmatch(r'\[[^\]]*\]\s*,?', resto) is not None  # só o "[MVM], ", com colchetes (sem eles, "Boa irmao" passava por selo)
        if so_selo:
            continue  # o selo do cargo antes do cabeçalho
        if not n:
            aberto = None  # texto do cabeçalho na linha de baixo
            continue
        if not resto:
            fecha()  # o cabeçalho sem texto logo antes já é o 1º anexo (a Lari, 12/11: 3 áudios = o cabeçalho e os 2 itens vazios)
            aberto = None
            achados.append({'linha': i + 1, 'quem': quem, 'quando': quando + ' (mensagem nº ' + n.group(1) + ', depois desta hora)',
                            'o_que': 'sem texto: anexo (áudio, vídeo, imagem ou figurinha)'})
        elif DURACAO.match(resto):
            aberto = None
            achados.append({'linha': i + 1, 'quem': quem, 'quando': quando + ' (mensagem nº ' + n.group(1) + ')', 'o_que': f'áudio de {resto}'})
        else:
            aberto = None
    fecha()
    return cabs, achados


def achar_leitura(L):
    """O formato das leituras e das DMs que o claude.ai entrega (21/12, a DM do th): "## dd/mm/aaaa", depois
    "**HHhMM · Nome**" e o texto; o áudio vem como "Áudio: <arquivo> (<duração>)" e a imagem como "Imagem: …"."""
    dia, cabs, achados = '', [], []
    for i, l in enumerate(L):
        d = re.match(r'##\s+(\d{1,2}/\d{1,2}/\d{4})', l)
        if d:
            dia = d.group(1)
            continue
        h = re.match(r'\*\*(\d{1,2})h(\d{2})\s+·\s+(.+?)\*\*\s*$', l)
        if h:
            m = CAB.match(f'{h.group(3)} — {dia} {h.group(1)}:{h.group(2)}' if dia else f'{h.group(3)} — {h.group(1)}:{h.group(2)}')
            if m:
                cabs.append((i, m, dia))
            continue
        a = re.match(r'\s*Áudio:\s*(\S+)\s*\(([\d:]+)\)', l)
        if a and cabs:
            m = cabs[-1][1]
            achados.append({'linha': i + 1, 'quem': m.group('nome').strip(), 'quando': m.group('hora').strip(),
                            'o_que': f'áudio de {a.group(2)} ({a.group(1)})'})
    return cabs, achados


def achar(texto):
    L = texto.split('\n')
    if sum(1 for l in L if re.match(r'\*\*\d{1,2}h\d{2}\s+·\s+', l)) >= 2:
        return achar_leitura(L)
    if sum(1 for l in L if NUM.match(l)) >= max(3, len([l for l in L if l.strip()]) // 2):
        return achar_numerado(L)
    dia = ''
    cabs = []
    for i, l in enumerate(L):
        d = DIA.match(l)
        if d:
            dia = d.group(1)
            continue
        m = CAB.match(l)
        if m:
            cabs.append((i, m, dia))
    achados = []
    for k, (i, m, dia) in enumerate(cabs):
        fim = cabs[k + 1][0] if k + 1 < len(cabs) else len(L)
        corpo = [l for l in L[i + 1:fim] if l.strip() and not DIA.match(l)]
        quem, hora = m.group('nome').strip(), m.group('hora').strip()
        quando = (dia + ', ' if dia and not re.search(r'\d/\d', hora) else '') + hora
        if not corpo:
            achados.append({'linha': i + 1, 'quem': quem, 'quando': quando, 'o_que': 'sem texto: áudio (ou imagem, figurinha, GIF)'})
        elif all(DURACAO.match(l) for l in corpo):
            achados.append({'linha': i + 1, 'quem': quem, 'quando': quando, 'o_que': f'áudio de {corpo[0].strip()}'})
    return cabs, achados


def achar_encaminhadas(texto, cabs):
    """As mensagens encaminhadas (21/12/2026, o erro do th: o áudio das 68 contas era da Larissa vilaca, encaminhado
    por ele, e eu pus na conta dele). No .md do claude.ai vêm como "(encaminhada)"; no colado do Discord, como uma
    linha "Encaminhada" (ou "Encaminhado"/"Forwarded"). Devolve quem mandou, a hora e o começo do que vem depois."""
    L = texto.split('\n')
    linhas_cab = sorted(c[0] for c in cabs)
    achadas = []
    for i, l in enumerate(L):
        x = re.sub(r'^\s*\d+\.\s*', '', l).strip().lower()
        if x in ('(encaminhada)', '(encaminhado)', 'encaminhada', 'encaminhado', 'forwarded', '(forwarded)'):
            ant = [c for c in cabs if c[0] < i]
            quem = ant[-1][1].group('nome').strip() if ant else '?'
            hora = ant[-1][1].group('hora').strip() if ant else '?'
            depois = ' / '.join(y.strip() for y in L[i + 1:i + 3] if y.strip())[:160]
            achadas.append(f'{quem}, {hora}: {depois}')
    return achadas


def prompt(pessoa, achados):
    # O "Como baixar" (21/12/2026; o aluno: "o claude fica abrindo minha pasta de downloads e eu tenho que clicar pra salvar…
    # o claude que tem que baixar e salvar no zip, e nao depender de mim"): o jeito da skill leitura-discord-mvm (a URL
    # assinada, o Python da sandbox ou o fetch em base64), nunca o botão de baixar nem a janela de salvar.
    linhas = '\n'.join(f'- {a["quem"]}, {a["quando"]} ({a["o_que"]})' for a in achados)
    return f'''Abra o Discord no navegador, no servidor MVM Legacy, e entre na conversa privada (DM) com {pessoa}.

Nessa conversa, ache as mensagens abaixo (o nome de quem mandou e a hora, como aparecem no Discord) e baixe o arquivo de cada uma:
{linhas}

Para cada uma:
- se for um áudio (mensagem de voz), baixe o arquivo de áudio;
- se for uma imagem, figurinha ou GIF, baixe a imagem (ou anote "figurinha" ou "GIF", sem baixar);
- dê a cada arquivo o nome de quem mandou + o dia + a hora (ex.: {re.sub(r"[^A-Za-z0-9]+", "-", pessoa).strip("-")}_17-12_14h02.ogg).

Como baixar, sem depender de mim: não use o botão de baixar do Discord nem a janela "Salvar como" do computador (eu não vou estar aqui para clicar em salvar). Pegue o endereço de cada arquivo na própria página do Discord (o link do anexo, inteiro, com o "?ex=...&is=...&hm=..."), baixe pelo seu ambiente (Python na sua sandbox) ou, se não der, leia o arquivo na própria página com fetch e passe o conteúdo em base64 para a sandbox; junte tudo no .zip lá e me entregue o .zip pronto. Se a janela de salvar do computador abrir, feche e use esse caminho. Se a sua sandbox der bloqueio no cdn.discordapp.com, pare e me diga para liberar em Configurações > Capacidades > Sites permitidos > Gerenciar (adicionar cdn.discordapp.com); depois eu te aviso e você baixa.

Me entregue um arquivo .zip com todos e uma lista: o nome do arquivo, quem mandou, o dia, a hora e a duração de cada áudio.
Só baixe: não responda nada na conversa, não clique em link, não mande mensagem e não mexa em mais nada.'''


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    marcas = ler_marcas()
    if a[0] == '--transcritos':
        if len(a) < 3:
            sys.exit('uso: --transcritos "<nome>" "<o que foi transcrito, ou o motivo>"')
        chave = fa.slug(a[1])
        m = marcas.get(chave)
        if not m or 'audios' not in m:
            sys.exit(f'não há áudios registrados para "{a[1]}": rode antes com a conversa colada e --pessoa.')
        m['audios']['pendentes'] = []
        m['audios']['transcritos'] = a[2]
        gravar_marcas(marcas)
        print(f'áudios de "{a[1]}" marcados como transcritos: {a[2]}')
        return
    if '--pessoa' not in a:
        sys.exit('falta --pessoa "<nome do Discord>" (a trava é por pessoa).')
    pessoa = a[a.index('--pessoa') + 1]
    arq = a[0]
    cabs, achados = achar(open(arq, encoding='utf-8').read())
    chave = fa.slug(pessoa)
    m = marcas.get(chave)
    if not m:
        sys.exit(f'TRAVA: não há ficha de "{pessoa}". Salve a conversa no CONTATOS, rode a ficha_aluno.py e depois esta.')
    if fa.impressao(m['nomes']) != m['impressao']:
        sys.exit(f'TRAVA: o CONTATOS de "{pessoa}" mudou depois da ficha. Rode a ficha_aluno.py de novo e depois esta.')
    m['audios'] = {'conferido_em': m['impressao'], 'arquivo': os.path.abspath(arq), 'mensagens': len(cabs),
                   'pendentes': [f'{x["quem"]}, {x["quando"]}' for x in achados]}
    enc = achar_encaminhadas(open(arq, encoding='utf-8').read(), cabs)
    m['audios']['encaminhadas'] = enc
    gravar_marcas(marcas)
    if enc:
        print(f'ENCAMINHADAS ({len(enc)}): a mensagem NÃO é de quem mandou (o 2s do CONTATOS). Ache o autor de cada uma '
              '(a fonte que o Discord mostra embaixo, o chat da leitura, a voz) e rode o conferir_volta.py com '
              '--encaminhadas "<de quem é cada uma>":')
        for e in enc:
            print('  ·', e)
    print(f'{len(cabs)} mensagens com cabeçalho; {len(achados)} sem texto (áudio, imagem, figurinha ou GIF):')
    for x in achados:
        print(f'  linha {x["linha"]}: {x["quem"]}, {x["quando"]}: {x["o_que"]}')
    if not cabs:
        print('NENHUM cabeçalho "Nome — hora" achado: o colado veio em outro formato. Ler à mão e dizer ao aluno.')
    if achados:
        print('\nÁUDIOS PENDENTES: a volta está travada até o --transcritos. O PROMPT para o aluno colar no claude.ai:\n')
        print('-' * 80)
        print(prompt(pessoa, achados))
        print('-' * 80)
    else:
        print('\nSem áudio: a pessoa está liberada; já dá para responder sobre a conversa e sugerir a volta.')


if __name__ == '__main__':
    main()
