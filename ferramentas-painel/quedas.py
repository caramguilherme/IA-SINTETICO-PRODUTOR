#!/usr/bin/env python3
"""As quedas da Página do aluno, antes de falar delas numa volta (30/12/2026 ~17h00; o aluno: "Minha conta nao parou de cair dps
do domingo. Ela caiu ontem, lembra?"). O erro: ele contou a queda de 29/12 no grupo ("desde sexta / so ontem que nao caiu"), eu
anotei "caiu 3 dias seguidos", e 2 voltas (o Thiago e a ThaísFrias) disseram que tinha parado. A lista que vale é a linha
"As quedas da Página" da parte HOJE do FATOS-DO-ALUNO.md; o conferir_volta.py barra toda linha sobre a queda DELE até o
--manter "queda <a linha>|<motivo com a data da última queda, dd/mm>"."""
import os, re, sys, unicodedata
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITULO = 'As quedas da Página'


def _n(s):
    return re.sub(r'\s+', ' ', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')).strip()


def datas(texto=None):
    """As datas da lista, na ordem em que estão. Sem a linha, erro: a trava não pode passar calada."""
    t = texto if texto is not None else open(os.path.join(RAIZ, 'FATOS-DO-ALUNO.md'), encoding='utf-8').read()
    m = re.search(r'\*\*' + TITULO + r'[^*]*\*\*([^\n]*)', t)
    if not m:
        sys.exit(f'TRAVA DAS QUEDAS: falta a linha "**{TITULO}…**" na parte HOJE do FATOS-DO-ALUNO.md.')
    lista = m.group(1).split('|')[0]
    d = re.findall(r'\b\d{2}/\d{2}/\d{4}\b', lista)
    if not d:
        sys.exit(f'TRAVA DAS QUEDAS: a linha "{TITULO}" do FATOS está sem data dd/mm/aaaa.')
    return sorted(d, key=lambda x: (x[6:], x[3:5], x[:2]))


CAI = r'\b(cai|caiu|cair|caindo|caem|cairam|derrub\w*|suspen\w*|voltou|de pe)\b'
DELE = r'\b(minha|meu|meus|minhas|aqui|nela|nele)\b'
DO_OUTRO = r'\b(tua|teu|tuas|teus|sua|seu|suas|seus|vc|vcs)\b'


def da_queda_dele(linha):
    """True se a linha fala da queda da conta do aluno (e não pergunta da conta da pessoa)."""
    l = _n(linha)
    if l.startswith('>>') or not re.search(CAI, l):
        return False
    if re.search(r'\b(comissao|venda|vendas|pix|saque|view|views)\b[^.]{0,20}\bcai|\bcai\w*\b[^.]{0,14}\b(comissao|pix|na conta)\b', l):
        return False
    return bool(re.search(DELE, l) or re.search(r'\b(a|e a|e o) (pagina|conta|face|insta)\b', l)) and not (re.search(DO_OUTRO, l) and not re.search(DELE, l))
