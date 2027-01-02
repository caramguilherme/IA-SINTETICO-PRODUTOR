#!/usr/bin/env python3
"""O foco das voltas aos alunos (31/12/2026 ~16h14; o aluno, à pergunta "Posso deixar esses 5 no topo da lista, com o assunto novo?": "Pode").
Os 12 ★ de 19 eram prioridade demais: nas 15 voltas de 30/12, o comentário fixado, o que menos sabemos, não foi perguntado nenhuma vez.
Aqui fica a ordem de agora; a ficha_aluno.py mostra o que falta nela e o conferir_volta.py para a volta que só pergunta de fora do foco.
Em 02/01/2027 entraram as métricas, em 1º (o aluno: "um dos assuntos prioritarios novo").
Mudou o foco (só com o ok do aluno): trocar aqui, no 2h10 do CONTATOS e no topo do "O QUE FALTA, POR ASSUNTO" do COMUNIDADE."""
import re

# (posição, os números do assunto na ficha, o nome curto, a pista na pergunta que NÓS fazemos)
FOCO = [
    (1, ('20',), 'as métricas: por que tanto checkout e pouca venda', r'\bcheckouts?\b|\bcliques?\b.{0,60}(vend|checkout)|\bvend\w*.{0,60}\bcliques?\b|\bconver(te|tia|teu|ter|sao)\b'),  # 02/01/2027, o pedido do aluno
    (2, ('15', '17'), 'a Página de pé, mesmo com a DM ligada', r'\bcai(u|ram|r)?\b|\bderrub\w*|\bsuspen\w*|restri[cç]\w*|de pe\b|so de adm|outro perfil|\bmotivo\b|recomendac\w*|status da pagina|\bpagina\b.{0,40}(perfil pessoal|voltou|segue)|rotulo|automa\w*|\bdms?\b.{0,40}(ligad|muda|igual|por dia)'),
    (3, ('19',), 'o que fazem depois que um vídeo estoura', r'\brepet\w*|\brepit\w*|\breplic\w*|\brepost\w*|\bespelh\w*|\bregrav\w*|(viraliz|estour|bomb|deu bom|da bom|deu certo|foi bem)\w*.{0,70}(faz|posta|troca|muda|depois|dps|dnv|de novo|msm|mesm)|msm (gancho|copy|video)|mesm[ao] (gancho|copy|video)'),
    (4, ('16',), 'o Avatar 3 do HeyGen', r'heygen|avatar ?(3|4|5|6|iii|iv)\b|\bno (3|4)\b'),
    (5, ('9b',), 'o texto do comentário fixado', r'fixad|fixa\b|fixar'),
    (6, ('18',), 'os países da Página', r'\btiers?\b|\bpais(es)?\b|mundo todo|aberta (pra|para) todos'),
]
# Os macetes do Avatar 3 (31/12/2026 ~16h21; o aluno: "pra escalar vou precisar usar ele, e ai a qualidade tem que ser ok, entao temos que aprender os
# macetes. Se corta em 30s, se faz o video todo, prompts, etc"). O "já tocou" do 16 não basta: com quem usa o HeyGen, a ficha diz quais ela já contou.
MACETES = [
    ('corta a fala em partes ou roda o vídeo inteiro', r'\b(20|25|30) ?s(eg\w*)?\b|(quebr|divid|cort)\w*.{0,40}(fala|audio|parte|cena|take|video)|(cenas?|partes?|takes?) de|(fala|video|texto) (inteir|tod|diret)\w*|direto|repet\w*.{0,30}movimento|movimento.{0,30}repet'),
    ('o prompt e o jeito da foto (boca, distância, mãos)', r'\bprompt|\bboca\b|\bmaos?\b|\bangulo|foto (base|boa)|(imagem|foto).{0,50}(perto|longe|realis|contraste|elemento|qualidade|flow|iphone)|poucos elementos'),
    ('a voz (do HeyGen, do ElevenLabs ou clonada)', r'\bvoz(es)?\b|eleven|clon\w*'),
    ('a qualidade do arquivo (4k, melhorar no CapCut ou no Claude)', r'\b4 ?k\b|1080|720|aprimor|upscal|exporta'),
    ('quanto gasta e quantos faz por dia', r'credito|(videos|vids) por dia|\bplano\b|limite'),
    ('se vende e quantas views faz', r'\bvend\w*|\bviews?\b|viraliz'),
]
NUMEROS = tuple(n for _, ns, _, _ in FOCO for n in ns)


def posicao(num):
    """A posição do assunto no foco (1 a 6), ou None."""
    return next((p for p, ns, _, _ in FOCO if num in ns), None)


def no_foco(pergunta_norm):
    """Os itens do foco em que a pergunta (já sem acento, em minúsculas) toca."""
    return [p for p, _, _, pad in FOCO if re.search(pad, pergunta_norm)]


def macetes(linhas_norm):
    """([os que ela já contou], [os que faltam]) do Avatar 3, nas linhas dela que falam do HeyGen e nas 2 vizinhas; ([], []) se ela não usa."""
    ids = [i for i, l in enumerate(linhas_norm) if re.search(r'hey ?gen|avatar ?(3|4|5|6|iii|iv)\b', l)]
    if not ids: return [], []
    perto = ' \n '.join(linhas_norm[i] for i in sorted({j for i in ids for j in range(max(0, i - 2), min(len(linhas_norm), i + 3))}))
    ja = [n for n, pad in MACETES if re.search(pad, perto)]
    return ja, [n for n, _ in MACETES if n not in ja]


def faltando(linhas_da_ficha):
    """[(posição, nome curto)] do que a ficha marca "NADA AINDA" (na DM ou em lugar nenhum), na ordem do foco."""
    vazios = {m.group(1) for l in linhas_da_ficha for m in [re.search(r'NADA AINDA(?: NA DM)? \(\d+\) · (2n|9b|\d{1,2})\.', l)] if m}
    return [(p, nome) for p, ns, nome, _ in FOCO if any(n in vazios for n in ns)]


def com_a_linha_de_cima(perguntas_norm, texto_norm):
    """Cada pergunta junto da linha de cima: "e o texto da tua dm / vc troca em todo video?" é do foco, e a 2ª linha sozinha não diz."""
    L = [l.strip() for l in texto_norm.split('\n') if l.strip() and not l.lstrip().startswith('>')]
    return [' / '.join([L[i - 1]] * (i > 0) + [q]) if (i := next((k for k, l in enumerate(L) if q.strip() and q.strip()[:60] in l), 0)) else q for q in perguntas_norm]


def fora_do_foco(perguntas_norm, linhas_da_ficha):
    """O que falta do foco, se a volta tem pergunta e nenhuma toca nele; senão, []."""
    if not perguntas_norm or any(no_foco(q) for q in perguntas_norm): return []
    return faltando(linhas_da_ficha)
