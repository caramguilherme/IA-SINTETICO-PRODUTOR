# O briefing da Nora para o Muse (06/12/2026), montado a partir dos painéis, dos geradores e da planilha.
# O aluno (06/12 ~17h12): "O muse chegou no Brasil, e eu criei uma conta, diferente da conta que eu uso pra gerar videos e imagens da Nora… eu quero que
# vc gere um documento/resposta pra mandar pra ele, com dados, metricas, as copys que aprovamos e que estao no painel, os hooks, as regras dos hooks, que
# sao em 4/5 videos, tudo tudo."
# - As copies, os hooks, as legendas e o story saem dos geradores dos painéis (build_mineracao_0312.py e build_aquecimento_0312.py) e da ordem de cada
#   PAINEL-NORANN.html: o que está no documento é o que está no painel. Rodar de novo se um painel mudar.
# - O texto fixo está em briefing_muse_modelo.md; as seções que não mudaram desde 05/12 vêm do PROMPT-ANALISE-COPY-05-12.md (a outra IA).
# - O Muse é da Meta (FATOS, 18/11; regra 2.8): fora do documento o @ e o nome completo da Nora, a Página, o celular na nuvem, a proxy, a outra conta do
#   Muse, os links de afiliado e os @ e nomes de terceiros. A trava no fim (PROIBIDO) para com erro se algum deles aparecer.
# Uso (raiz): python3 -I ferramentas-painel/dia-0312/build_briefing_muse.py
import csv, importlib.util, json, pathlib, re, sys

R = pathlib.Path(__file__).resolve().parents[2]
s = importlib.util.spec_from_file_location('ba', R / 'ferramentas-painel/dia-0312/build_aquecimento_0312.py')
A = importlib.util.module_from_spec(s); s.loader.exec_module(A)
M = A.M
MODELO = R / 'ferramentas-painel/dia-0312/briefing_muse_modelo.md'
ANTIGO = R / 'MATERIAIS-ANALISE-COPY-OUTRA-IA/PROMPT-ANALISE-COPY-05-12.md'
SAIDA = R / 'MATERIAIS-ANALISE-COPY-MUSE/BRIEFING-PARA-O-MUSE-06-12.md'
VENDA = ['nora92', 'nora93', 'nora94', 'nora95', 'nora96', 'nora97']
AQS = ['noraaq03', 'noraaq04', 'noraaq05', 'noraaq06', 'noraaq07', 'noraaq08', 'noraaq09']
PALAVRAS_POR_S = 2.5   # a Nora fala ~150 palavras por minuto (medido em 30/11)

# o que não pode ir para o Muse (a Meta): os @, os nomes de terceiros, a infraestrutura, a outra conta e o link
PROIBIDO = ['@', 'http', 'auralyapp', 'aff=', 'rt_ad', 'utm_', 'kensley', 'norakensley', 'geelark', 'proxy', 'mylocation', 'mystikjam', 'cravjulian',
            'saraah', 'wandageorge', 'claire_mayaus', 'claire', 'mayaus', 'soyalma', 'raissazan', 'elenamarlowe', 'jasonmonroe', 'iamlinda', 'felps',
            'caio1094', 'zahzinha', 'thawam', 'tiklojinho', 'contatocaram', 'caram.', 'proton', 'tunnelbear', 'telegram', 'ggsoma', '1 bi ', '1 bilh',
            'appyon', 'auraly', 'aura solene', 'mvm', 'gustavo', 'kobata', 'iorhan', 'copy hub', 'guilherme', 'claude', 'celular na nuvem',
            'cloud phone', 'guia-video', '.md', 'outra ia, o ímã']
# palavras com maiúscula que só podem aparecer assim no cabeçalho (o nome da ferramenta de geração e a do curso)
PROIBIDO_RE = [r'\bFlow\b', r'\bCentral\b', r'\bMuse\b', r'\bFATOS\b', r'\bLICOES\b', r'\bClone\b']
LINHAS_CABECALHO = 6   # o "Muse" só pode aparecer no cabeçalho, que fala com ele


def pacote(nn):
    h = (R / f'PAINEL-{nn.upper()}.html').read_text(encoding='utf-8')
    return json.loads(re.search(r'const PACOTE = (\{.*?\});\s*\n', h, re.S).group(1))


def palavras(t):
    return len(t.split())


def ordem(P):
    """As takes de cada rede pela regra dos painéis: Insta = T01 + os dos 2 + o CTA do story; Face = o T01 gerado de novo + os dos 2 + o pedido de
    comentário + o 1º comentário. Confere com a linha "O que vai em cada vídeo" do painel."""
    vs = [(x['rotulo'].split()[0], x['rotulo'], x['fala']) for x in P['videos']]
    t01 = vs[0]
    so_i = [v for v in vs[1:] if 'só Insta' in v[1]]
    so_f = [v for v in vs if 'só Face' in v[1]]
    dois = [v for v in vs[1:] if 'só' not in v[1]]
    f1 = [v for v in so_f if v[2] == t01[2]]
    fc = [v for v in so_f if v[2].startswith('Comment')]
    fd = [v for v in so_f if 'first comment' in v[2]]
    insta = [t01] + dois + so_i
    face = f1 + dois + fc + fd
    assert len(f1) == 1 and len(insta) + len(face) - len(dois) == len(vs), P['roteiro']['id']
    como = P['edicao_linha'][0]['como']
    for rede, lst in (('INSTA', [v for v in insta]), ('FACE', [v for v in face])):
        seq = ', '.join(v[0] for v in lst)
        assert seq in como, (P['roteiro']['id'], rede, seq, como[:300])
    return vs, insta, face


def ordem_aq(P):
    vs = [(x['rotulo'].split()[0], x['rotulo'], x['fala']) for x in P['videos']]
    insta = [v for v in vs if 'só Face' not in v[1]]
    face = [v for v in vs if 'só Face' in v[1]] + [v for v in vs[1:] if 'só' not in v[1]]
    return vs, insta, face


def bloco_falas(vs):
    out = []
    for tn, rot, fala in vs:
        extra = rot[len(tn):].strip()
        out.append(f'  - {tn}{" " + extra if extra else ""}: "{fala}" ({palavras(fala)} palavras)')
    return '\n'.join(out)


def seg(lst):
    n = sum(palavras(v[2]) for v in lst)
    return n, round(n / PALAVRAS_POR_S)


def acao_clip1(h):
    p = h['prompt_clip1']
    m = re.search(r'The camera stays completely still\. (.*?) Her lips stay closed', p)
    return m.group(1) if m else p


SONS_HOOK = ('o riser do 1º quadro até a fala, um whoosh em cada corte, o som da ação de cada clipe (o que a ferramenta gera junto com o clipe), o '
             '"som que sobe" do hook do vídeo minerado do sal no último segundo antes da fala (−3 dB contra a voz) e o impacto no 1º quadro da fala')
SONS_VENDA = {
    'nora92': 'No meio da fala, nenhum. No fim, logo depois do CTA (no Insta, o do story; no Face, o do 1º comentário), a subida curta da música e um impacto, '
              'como no vídeo minerado que deu a cena (a música sobe ~0,4 s antes do impacto).',
    'nora93': 'No meio e no fim, nenhum. O Face vai sem hook e sem efeito.',
    'nora94': 'No meio e no fim, nenhum. O Face vai sem hook e sem efeito.',
    'nora95': 'No meio e no fim, nenhum. O Face vai sem hook e sem efeito.',
    'nora96': 'O hook deste é outro (2 clipes, o do vídeo minerado do sal): um sino aos ~1,9 s (−14 dB contra a voz), um estalo aos ~3,7 s (−1 dB), o som que '
              'sobe de ~4,4 a 4,9 s (−3 dB), o prato raspando no chão (o som do próprio clipe) e o impacto no corte para a fala; a voz do T01 entra ainda no '
              'fim do 2º clipe. No meio, nenhum. No fim, depois do CTA, um impacto (0 dB).',
    'nora97': 'No meio, nenhum. No começo do CTA (no Insta, o "Your first card already knows…"; no Face, o "The next part…"), um riser curto e baixo '
              '(−13 dB). No fim, nenhum.',
}
FACE_HOOK = {
    'nora92': 'No Face, teste A/B nativo: A = o hook com o último plano trocado (abaixo, sem dinheiro) + a fala do Face; B = sem hook, abrindo no T01 gerado de novo.',
    'nora93': 'Só no Insta (o hook mostra dinheiro). O Face vai sem hook, 1 vídeo só.',
    'nora94': 'Só no Insta (o hook mostra dinheiro). O Face vai sem hook, 1 vídeo só.',
    'nora95': 'Só no Insta (o hook mostra dinheiro). O Face vai sem hook, 1 vídeo só.',
    'nora96': 'No Insta e na versão A do teste A/B do Face (o sal não mostra dinheiro); B = sem hook, abrindo no T01 gerado de novo.',
    'nora97': 'No Face, teste A/B nativo: A = o hook com o último plano trocado (abaixo, sem dinheiro) + a fala do Face; B = sem hook, abrindo no T01 gerado de novo.',
}
ROTEIRO_PT = {
    'R1': 'o R1 da mineração de 03/12 (a conta em inglês, 292 mil views, 42x os seguidores: a escorpiana, o pêndulo sobre o tabuleiro do zodíaco)',
    'R2': 'o R2 da mineração de 03/12 (o mais repetido: 2 contas em espanhol, ajoelhada, as mãos em oração, São Miguel no círculo de velas)',
    'R3': 'o R3 da mineração de 03/12 (a de óculos, em espanhol: à mesa, a carta de São Miguel, "No muevas ese dedo")',
    'R4': 'o R4 da mineração de 03/12 (a loira, em espanhol: o papel com 3 signos escritos à mão)',
    'R5': 'o R5 da mineração de 03/12 (uma conta em espanhol, 363 mil views: o único com hook visual, o sal no prato)',
}


def musica(v):
    m = v['musica'].replace(' (eu ponho, regra 12.4)', ' (eu ponho na edição)')
    return re.sub(r',? como no m0\d\)', ')', m).replace(' (como no m06)', '').replace('(~', '(').replace(' ()', '')


def nome_story(nn):
    t, adesivo = M.STORY[nn]
    return f'"{t}" + o adesivo de link "{adesivo}"'


def copies_venda():
    out = []
    for nn in VENDA:
        v = M.V[nn]; h = M.HOOK3[nn]; tx = M._TEXTOS[nn]; P = pacote(nn)
        vs, insta, face = ordem(P)
        ni, si = seg(insta); nf, sf = seg(face)
        onde = {k: x.replace(' (como no m01)', '').replace(' (medido no m01)', '') for k, x in (v.get('numeros_onde') or {}).items()}
        num = ', '.join(t + (f' ({onde[t]})' if onde.get(t) else '') for t, *_ in v['numeros']) if v.get('numeros') else 'nenhum'
        L = [f'### {nn}', '',
             f'- **De onde vem:** a cena (o lugar, a roupa, o objeto) é {ROTEIRO_PT[v["roteiro"]]}; a fala é a copy da outra IA, aprovada pelo dono em 06/12 '
             f'(a mineração deu só a cena; a fala não é copiada de ninguém).',
             f'- **Cena das falas:** {v["lugar_pt"]}; roupa: {v["roupa_pt"]}; na cena: {v["obj_pt"]}. Persona: {v["persona"]}.',
             f'- **Na tela:** a legenda no meio (branca, contorno preto grosso); os números de anjo: {num}; a seta vermelha grande apontando para a foto do '
             f'perfil, do começo do CTA até o fim (só no Insta; no Face, no começo do "The next part…"). Música: {musica(v)}.']
        if h.get('planos'):
            L.append(f'- **O hook visual (5 a 7 s antes da fala; {len(h["planos"])} clipes sem fala, de que eu guardo 1 a 1,5 s de cada):** '
                     f'{h["ia"].split(" (")[0]}. {FACE_HOOK[nn]}')
            L.append(f'  - **Texto do topo, só no Insta e só durante o hook:** "{h["texto"]}"')
            for i, p in enumerate(h['planos'], 1):
                din = ' **[mostra dinheiro]**' if p['dinheiro'] else ''
                sem = ' (sem a Nora)' if not p['ela'] else ''
                img = p['conf'] or 'a própria imagem das falas (o plano volta para a cena onde ela fala)'
                L.append(f'  - Plano {i}{sem}{din}: {img} → {p["conf_clip"]}. Ação no prompt: "{p["acao"]}" Som: {p["som"]}.')
            if h.get('face'):
                f = h['face']
                L.append(f'  - Último plano da versão A do Face (sem dinheiro): {f["conf"]} → {f["conf_clip"]}. Ação: "{f["acao"]}" Som: {f["som"]}.')
            L.append(f'  - **Sons do hook:** {SONS_HOOK}. Corte em J: a voz do T01 entra ainda no último plano. {SONS_VENDA[nn]}')
        else:
            e = h
            L.append(f'- **O hook visual (6 a 8 s antes da fala; 2 clipes sem fala):** o sal no prato, empurrado até a metade para debaixo da cama. '
                     f'{FACE_HOOK[nn]}')
            L.append(f'  - **Texto do topo, só no Insta e só durante o hook:** "{h["texto"]}"')
            L.append(f'  - Clipe 1: {e["conf_a"]} → {e["conf_clip1"]}. Ação no prompt: "{acao_clip1(h)}"')
            L.append(f'  - Clipe 2: {e["conf_b"]} → {e["conf_clip2"]}. Ação no prompt: "{e["acao2"]}" Som: {e["som2"]}.')
            L.append(f'  - **Sons:** {SONS_VENDA[nn]}')
        L += [f'- **A fala (cada take é gerado à parte, ~10 s no máximo; os números são os da ordem de geração):**', bloco_falas(vs),
              f'- **Montagem:** INSTA = {"[o hook] + " if True else ""}{", ".join(v[0] for v in insta)} ({ni} palavras, ~{si} s de fala + ~6 s de hook). '
              f'FACE = {"[o hook, só na A] + " if v["ab"] else ""}{", ".join(v[0] for v in face)} ({nf} palavras, ~{sf} s).',
              f'- **Legenda do Insta:** {tx["insta"].replace(chr(10), " / ")}',
              f'- **Legenda do Face:** {tx["face"].replace(chr(10), " / ")}',
              f'- **Comentário fixado do Insta (sem link):** "{tx["fix_insta"]}" · **Comentário da Página no Face:** "{tx["fix_face"]}[o link do funil]"',
              f'- **Story novo do dia (se for o 1º vídeo de venda do dia):** a imagem das falas, com o texto {nome_story(nn)}; no Face, a mesma imagem com o '
              f'botão de link.', '']
        out.append('\n'.join(L))
    return '\n'.join(out)


def copies_aq():
    out = []
    for nn in AQS:
        a = A.AQ[nn]; b = M.V[a['base']]; P = pacote(nn); tx = a['textos']
        vs, insta, face = ordem_aq(P)
        ni, si = seg(insta)
        lugar = b['lugar_pt']; obj = b['obj_pt']
        if nn in ('noraaq07', 'noraaq09'):
            sig = 'Cancer, Virgo e Pisces' if nn == 'noraaq07' else 'Libra, Scorpio e Capricorn'
            obj = obj.replace('Taurus, Gemini e Aquarius', sig)
            obj += f' (aqui o papel diz {sig})'
        if nn == 'noraaq03':
            obj = 'o prato rosa vazio e o pote de vidro cheio de sal rosa no chão, na frente dela'
        tema = re.sub(r'^AQ\d+ \((.*)\)$', r'\1', a['aq_ia'])
        L = [f'### {nn} · {tema}', '',
             f'- **Cena:** a do {a["base"]} ({lugar}), com outra roupa: {a["roupa_pt"]}; na cena: {obj}. Sem hook visual: ela fala desde o 1º quadro. '
             f'Sem oferta, sem story, sem link, sem seta, sem texto no topo e sem som de efeito. Persona: {a["marca"][1]}.',
             f'- **A fala:**', bloco_falas(vs),
             f'- **Montagem:** INSTA = {", ".join(v[0] for v in insta)} ({ni} palavras, ~{si} s). FACE = {", ".join(v[0] for v in face)} (o T01 gerado de novo '
             f'+ o resto igual).',
             f'- **Legenda do Insta:** {tx["insta"].replace(chr(10), " / ")}',
             f'- **Legenda do Face:** {tx["face"].replace(chr(10), " / ")}',
             f'- **Comentário fixado do Insta:** "{tx["fix_insta"]}" · **Face:** nenhum (o aquecimento não leva link nem comentário da Página).', '']
        out.append('\n'.join(L))
    return '\n'.join(out)


def limpa(t):
    t = re.sub(r'\s*\((?:[^()]*?(?:saraah|wandageorge|cravjulian|mystikjam)[^()]*?)\)', '', t)
    t = re.sub(r'o modelo da claire_mayaus', 'o modelo de uma conta grande do nicho', t)
    t = re.sub(r'(?<![\w.])(?:(?:da|do|de) )?@?[a-z][a-z0-9]*(?:[._][a-z][a-z0-9]*)+\b', 'de uma conta do nicho', t)
    return t


NEUTRO = [(r'\s*\(@[\w.]+\)', ''), (r'@[\w.]+', 'uma conta do nicho'), (r' \(?\d+ clipes? novos? no Muse\)?', ''), (r' no Muse\b', ''),
          (r'\bMuse\b', 'a ferramenta de vídeo'), (r'\bdo Iorhan\b', 'do copywriter do curso'), (r'\bIorhan\b', 'o copywriter do curso'),
          (r'\bdo Kobata\b', 'de copy do curso'), (r'\bKobata\b', 'as aulas de copy'), (r'\bdo Gustavo\b', 'do professor'),
          (r'\bGustavo\b', 'o professor'), (r'\bAppyon\b', 'a rede de afiliados'), (r'\bMVM\b', 'o curso'), (r' pela Central\b', ''),
          (r'\bFlow\b', 'outra ferramenta de vídeo'), (r'\bClone\b', 'o assistente do curso'), (r',? \bR\d\d\b', '')]


def neutro(t):
    """As descrições da planilha sem o nome da ferramenta de geração, dos professores, da rede e sem @."""
    for a, b in NEUTRO:
        t = re.sub(a, b, t)
    return t


def pais(r, nome):
    for i in range(1, 6):
        p = r.get(f'pais{i}', '') or ''
        if p.startswith(nome):
            return p.split()[-1]
    return ''


def tabela():
    rows = list(csv.DictReader(open(R / 'METRICAS-NORA.csv', encoding='utf-8-sig')))
    L = ['| vídeo | rede | postado | views | 3 s % | skip % | tempo médio (s) | follows | coment. | salvos | compart. | EUA | Índia | o que era |',
         '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    n = 0
    for r in rows:
        if not (r['funil'].startswith('Manifestation') or r['funil'].startswith('Aquecimento')):
            continue
        nome = r['id'].rsplit('-', 1)[0]
        rede = 'IG' if r['id'].endswith('-ig') else 'FB'
        desc = r['video'].split(' · ', 1)[-1]
        desc = neutro(limpa(desc))
        if len(desc) > 130:
            desc = desc[:127].rsplit(' ', 1)[0] + '…'
        desc = desc.replace('|', '/')
        quando = re.sub(r'\s*\(.*?\)', '', r['postado']).strip()
        L.append(f'| {nome} | {rede} | {quando} | {r["views"]} | {r["ret3s"]} | {r["skip"]} | {r["tempo"]} | {r["follows"]} | {r["comentarios"]} | '
                 f'{r["salvos"]} | {r["compart"]} | {pais(r, "United States")} | {pais(r, "India")} | {desc} |')
        n += 1
    return '\n'.join(L), n


def secao_antiga(ini, fim=None):
    """As linhas do PROMPT-ANALISE-COPY-05-12.md de um título '## ' até o próximo título da lista."""
    t = ANTIGO.read_text(encoding='utf-8').split('\n')
    i = next(k for k, l in enumerate(t) if l.startswith(ini))
    j = next((k for k, l in enumerate(t) if k > i and fim and l.startswith(fim)), len(t))
    return '\n'.join(t[i:j]).strip()


REMAP = {'8': '9', '9': '12', '10': '13', '11': '14', '12': '15', '14': '16', '15': '17'}


def troca_exata(t, pares):
    """Troca cada texto o número de vezes esperado (1, se não disser): se o texto antigo mudou, para com erro em vez de deixar passar."""
    for par in pares:
        velho, novo = par[0], par[1]
        n = par[2] if len(par) > 2 else 1
        assert t.count(velho) == n, ('troca_exata', velho[:90], t.count(velho), n)
        t = t.replace(velho, novo)
    return t


def renumera(t):
    return re.sub(r'(seç(?:ão|ões) )(\d+)', lambda m: m.group(1) + REMAP.get(m.group(2), m.group(2)), t)


def main():
    m = MODELO.read_text(encoding='utf-8')
    tab, n = tabela()
    s2 = secao_antiga('## 2. O FUNIL', '## 3.')
    s6 = secao_antiga('## 6. O QUE JÁ FOI TESTADO', '---')
    s7 = secao_antiga('## 7. O QUE O MERCADO FAZ AGORA', '**A mineração anterior')
    s7b = secao_antiga('**A mineração anterior', '---')
    s9 = secao_antiga('## 9. A PESQUISA OFICIAL', '## 10.')
    s10 = secao_antiga('## 10. AS 5 AULAS', '## 11.')
    s11 = secao_antiga('## 11. AS 12 AULAS', '## 12.')
    s12 = secao_antiga('## 12. A AULA DO IORHAN', '## 13.')
    s8b = secao_antiga('### nora90', '## 8c.')
    s8c = secao_antiga('### noraaq01', '### noraaq03')
    troca = {
        '{{SECAO_2}}': troca_exata(renumera(s2), [('pesquisa oficial da Appyon', 'pesquisa oficial da rede de afiliados'),
                                                   (' ("Aura Solene, Psychic")', '')]),
        '{{SECAO_6}}': troca_exata(renumera(s6), [
            ('## 6. O QUE JÁ FOI TESTADO (o mapa formato × ângulo × persona)', '## 6. O QUE JÁ FOI TESTADO (o mapa formato × ângulo × persona, até 03/12)'),
            ('| nora85 | 111;', '| nora85 | 114;')]),  # o CSV fechou em 114
        '{{SECAO_7_1}}': renumera(s7).replace('## 7. O QUE O MERCADO FAZ AGORA (a mineração de 03/12)', '### 7.1 A mineração de 03/12 (de onde saem as cenas dos 6 de venda)')
                         .replace('Daqui saem os 6 vídeos de venda nora92 a nora97.', 'Daqui saem as cenas (o lugar, a roupa, o objeto) dos 6 vídeos de venda, nora92 a nora97; desde 06/12 a fala deles é outra (seção 9).'),
        '{{SECAO_7_ANTES}}': s7b,
        '{{SECAO_12}}': troca_exata(renumera(s9), [
            ('## 9. A PESQUISA OFICIAL DO NICHO (da Appyon, dona do funil;', '## 12. A PESQUISA OFICIAL DO NICHO (da rede de afiliados, dona do funil;'),
            ('(Atenção: o "corpo da maioria", que as contas que vendem usam e que a Nora usa no Insta, quebra a parte da promessa de dinheiro, do prazo e da '
             'ameaça. Ver a seção 16.)',
             '(Atenção: o "corpo da maioria", que as contas que vendem usam e que a Nora usou no Insta até o nora91, quebra a parte da promessa de dinheiro, '
             'do prazo e da ameaça. As falas novas da seção 9 seguem esta regra; 4 dos 6 textos do topo dos hooks falam de dinheiro. Ver a seção 16.)')]),
        '{{SECAO_13}}': troca_exata(renumera(s10), [
            ('## 10. AS 5 AULAS DO SPRINT DESTA SEMANA (30/11 a 04/12, ao vivo, do professor do curso, o Gustavo)',
             '## 13. AS 5 AULAS DO SPRINT DE 30/11 A 04/12 (ao vivo, do professor do curso)'),
            (' Ele prefere vídeo do Flow ("mais realistas, mais dinâmicos") ao Muse.', '')]),
        '{{SECAO_14}}': troca_exata(renumera(s11), [('## 11. AS 12 AULAS DE COPY DO KOBATA (Missão 3 do curso;', '## 14. AS 12 AULAS DE COPY DO CURSO (Missão 3;')]),
        '{{SECAO_15}}': troca_exata(renumera(s12), [
            ('## 12. A AULA DO IORHAN (27/11, copywriter do curso) E OS 3 PROMPTS (as skills que eu rodo em toda copy nova)',
             '## 15. A AULA DO COPYWRITER DO CURSO (27/11) E OS PROMPTS DE COPY (que eu rodo em toda copy nova)'),
            ('(Copy Hub, 03/12)', '(do material de copy do curso, 03/12)'),
            ('O swipe file de Manifestação (Copy Hub), o essencial', 'O swipe file de Manifestação (do material de copy do curso), o essencial')]),
        '{{POSTADOS_VENDA}}': troca_exata(limpa(renumera(s8b)), [
            ('16 clipes no Muse, todos com a mesma imagem e pela Central.', '16 clipes, todos com a mesma imagem.', 2),
            (' (o reel de teste não existe na conta da Nora, FATOS 02/12)', ' (o reel de teste não existe na conta da Nora)'),
            ('; a sessão caiu e o horário da 0h00 passou', '')]),
        '{{POSTADOS_AQ}}': troca_exata(limpa(renumera(s8c)), [
            ('o jeito 1 do GUIA-VIDEO-DE-AQUECIMENTO.md, o mais repetido nos materiais', 'o jeito mais repetido nos materiais do curso', 2),
            ('A marca no CSV (13.3b)', 'A marca na planilha', 2),
            ('5 clipes no Muse, todos com a mesma imagem e pela Central.', '5 clipes, todos com a mesma imagem.', 2),
            ('; regra 4.1 de 04/12)', ')', 2),
            ('gancho “COM hook visual (o 07 da outra IA, o ímã e os clipes) + falado desde o 1º quadro, sem hook visual (signo + cena)”',
             'gancho “falado desde o 1º quadro, sem hook visual (signo + cena)”'),
            # o aq02 foi ao ar com Câncer e sem hook (BIBLIOTECA-DE-TAKES, ## noraaq02); o painel guardava o Escorpião do R1
            ('persona “Escorpião”', 'persona “Câncer”'),
            ('No Face, sem texto no topo depois do hook.', 'No Face, sem texto no topo.')]),
        '{{COPIES_VENDA}}': copies_venda(),
        '{{COPIES_AQ}}': copies_aq(),
        '{{TABELA_POSTS}}': tab,
        '{{N_LINHAS}}': str(n),
    }
    for k, v in troca.items():
        assert k in m, k
        m = m.replace(k, v)
    assert '{{' not in m, re.findall(r'\{\{\w+\}\}', m)
    # as seções antigas já terminam com '---', e o modelo põe outro depois delas
    m = re.sub(r'\n---\n\n---\n', '\n---\n', m)
    baixo = m.lower()
    achados = [p for p in PROIBIDO if p in baixo]
    corpo = '\n'.join(m.split('\n')[LINHAS_CABECALHO:])
    for rx in PROIBIDO_RE:
        for x in re.finditer(rx, corpo):
            print('PROIBIDO', rx, '→', corpo[max(0, x.start() - 90):x.end() + 60].replace('\n', ' '))
            achados.append(rx)
    if achados:
        for p in achados:
            for linha in m.split('\n'):
                if p in linha.lower():
                    print('PROIBIDO', repr(p), '→', linha[:200])
                    break
        sys.exit('ERRO: o documento tem o que não pode ir para o Muse')
    SAIDA.parent.mkdir(exist_ok=True)
    SAIDA.write_text(m, encoding='utf-8')
    print(SAIDA.relative_to(R), len(m.encode('utf-8')), 'bytes;', n, 'linhas na tabela')
    # a reserva, se o Muse cortar o arquivo inteiro (~170 KB): 3 partes, a 1ª até a seção 8, a 2ª a seção 9 e a 3ª da 10 ao fim
    cortes = ['\n## 9. ', '\n## 10. ']
    pos = [m.index(c) for c in cortes]
    assert all(m.count(c) == 1 for c in cortes) and pos == sorted(pos)
    pedacos = [m[:pos[0]], m[pos[0]:pos[1]], m[pos[1]:]]
    for i, p in enumerate(pedacos, 1):
        topo = (f'**PARTE {i} DE 3.** ' + ('Guarde e não responda ainda: as partes 2 e 3 vêm a seguir.' if i == 1 else
                'Continue guardando: a parte 3 vem a seguir.' if i == 2 else
                'Esta é a última. Agora leia as 3 partes juntas e responda como pede a seção 17.') + '\n\n')
        arq = SAIDA.with_name(SAIDA.stem + f'-PARTE-{i}-DE-3.md')
        arq.write_text(topo + p.lstrip('\n'), encoding='utf-8')
        print(' ', arq.name, len((topo + p).encode('utf-8')), 'bytes')


if __name__ == '__main__':
    main()
