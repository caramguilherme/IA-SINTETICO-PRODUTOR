#!/usr/bin/env python3
"""A conferência dos fatos de um texto para outra IA (regra 1.9b do REGRAS-DA-NORA.md).

Nasceu do erro de 06/12/2026: o documento do Muse foi com 21 erros de fato (o tsunami
"com a fala por cima", que era mudo, entre eles), porque o histórico veio de textos meus,
escritos de memória, e a trava só olhava as palavras proibidas
(MATERIAIS-ANALISE-COPY-MUSE/CORRECAO-AO-MUSE-06-12.md).

Uso:
    python3 -I ferramentas-painel/conferir_fatos.py TEXTO.md [--fontes TEXTO-FONTES.md]
        [--entre "INICIO" "FIM"] [--esqueleto] [--mostrar-busca]

O arquivo de conferência (padrão: o TEXTO sem a extensão + "-FONTES.md"):

    ## regioes
    gerado: <começo da 1ª linha da região> || <começo da linha onde ela acaba, ou FIM> || <o gerador>
    pedido: <começo da 1ª linha> || <começo da linha onde acaba, ou FIM>

    ## <nome da entrada>
    doc: <trecho do TEXTO, copiado igual (de preferência a linha inteira)>
    fonte: <arquivo, a partir da raiz do projeto>
    trecho: <trecho do arquivo, copiado igual>
    csv: <id> <coluna> = <valor>            (a célula da METRICAS-NORA.csv)
    csv: <id> <coluna> ~ <texto>            (a célula contém o texto)
    csv: faixa <ig|fb|todas> <coluna> <dd/mm>..<dd/mm> [sem <id>,<id>] [<coluna>~<texto>] = <mín>..<máx>
    csv: contagem <ig|fb|todas> <dd/mm>..<dd/mm> [sem <id>,<id>] [<coluna>~<texto>] [<coluna>!~<texto>] = <n>
    contar: <arquivo> || <regex que abre cada parte> || <regex procurado> = <n> de <m>
    ocorrencias: <arquivo> || <regex> = <n>
    conta: <expressão> = <resultado>
    lista: <valor>, <valor>, ... = <mín>..<máx>   (a faixa de valores já provados na entrada:
                                             cada valor tem que estar na prova; serve de par)
    planilha: (os números da linha são os da planilha, pelos vídeos citados nela)
    busca: <termo> | <termo> | <termo>     (obrigatória em "nunca", "nenhum", "ainda não")
    citacao: sim                            (só quando a fonte é um texto meu para outra IA
                                             e a linha diz o que esse texto disse)
    sem-fato: <por quê>                     (a linha não afirma nada do passado)
    pedido: <os números do pedido>          (o que eu peço à outra IA: "10 hooks")
    nota: <texto livre; não conta como prova>

O que é conferido:
  1. cada "doc:" existe no TEXTO; cada "trecho:" existe na fonte; a fonte não é um texto
     meu para outra IA (sem "citacao: sim"); cada "csv:" bate com a planilha; cada "conta:" fecha;
  2. fora das regiões "gerado" e "pedido", toda linha com conteúdo tem fonte (90% dela coberta
     pelos "doc:"), menos as linhas curtas de abertura ("Os números:");
  3. todo número da linha (desde 07/12, também os menores que 10; todo decimal, %, dinheiro,
     data, hora e duração) está na prova da entrada que cobre a linha (o trecho, a célula, a
     conta) ou bate com a planilha nas linhas dos vídeos citados; nas regiões "pedido", só os números;
  4. "nunca", "nenhum", "jamais" e "ainda não" vão com a "busca:", com uma contagem que dá 0
     ("contar:", "ocorrencias:" ou "csv: contagem") ou com um trecho que diz o mesmo;
  5. (07/12) as faixas ("de 10 a 42", "entre 52 e 292", "de 1:25 a 1:36", "de 13 a 20/11") e as
     partes de um total ("4 de 6", "5 dos 6") valem como par: o par inteiro tem que estar na
     prova (uma "csv: faixa", uma "lista:", um "contar: n de m" ou um trecho com o mesmo par);
     os 2 números soltos, cada um num lugar da fonte, não bastam;
  6. (07/12) o número colado num vídeo ("o nora83 (615", "339 (o nora79-FACE)", "579 no nora47",
     "(o nora55) fez 4.243") não pode ser o de outro vídeo da mesma linha: se ele está na
     planilha do outro e não na deste, é troca.

O que ela NÃO pega (os testes de 07/12, com erros plantados de propósito):
  - um número certo que também está na prova da mesma entrada, posto na frase errada (o 12% de
    uma leitura antiga do aq02 no lugar do 15% de hoje, quando a entrada traz as 2 leituras).
    Para achar esses pontos, o "--mutar" troca cada número da linha pelos outros da prova da
    entrada (e por ±1) e lista os que passariam: cada um se lê contra a fonte antes de mandar,
    ou a entrada se divide, para cada pedaço da linha levar só o seu trecho;
  - uma afirmação sem número ("o melhor período", "o único"): a trava só vê que a linha tem
    entrada e prova; se a prova diz o mesmo, quem lê sou eu.
Sai com o código 1 se houver erro: o gerador do documento não grava o texto.

    --mutar   depois da conferência, a lista dos pontos fracos (só aviso; não muda o resultado)
"""
import ast
import csv
import html
import os
import re
import sys
import unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PADRAO = os.path.join(RAIZ, "METRICAS-NORA.csv")

# Textos meus para outra IA: não valem como fonte do passado (só como "citacao: sim").
PROIBIDAS = [
    r"PROMPT-ANALISE", r"BRIEFING-PARA-", r"MENSAGEM-A-", r"RESPOSTA-A-", r"CORRECAO-AO-",
    r"ENFASE-HOOKS", r"-FONTES\.md$", r"PARA-OUTRA-IA", r"PERGUNTA-AO-CLONE",
]
COLUNAS_METRICA = ["postado", "views", "viewers", "likes", "comentarios", "salvos", "compart",
                   "reposts", "follows", "skip", "ret3s", "tempo", "pais1", "pais2", "pais3",
                   "pais4", "pais5"]
NEGATIVAS = re.compile(r"\b(nunca|nenhum|nenhuma|jamais|ainda nao|ainda não)\b")
COBERTURA_MIN = 0.9


# ---------------------------------------------------------------- normalização
def norm(s):
    s = unicodedata.normalize("NFC", s)
    s = (s.replace("“", '"').replace("”", '"').replace("„", '"').replace("‘", "'")
         .replace("’", "'").replace("–", "-").replace("—", "-").replace("−", "-")
         .replace("…", "...").replace(" ", " ").replace(" ", " "))
    s = s.replace("**", "").replace("__", "").replace("`", "").replace("\\", "")
    s = re.sub(r"\s+", " ", s)
    return s.strip().casefold()


def alnum(s):
    return sum(1 for c in s if c.isalnum())


# ---------------------------------------------------------------- números
def num_pt(txt):
    """'1.410' -> 1410; '54,2' -> 54.2; '13,70' -> 13.7. Devolve (valor, casas)."""
    t = txt.strip().lstrip("+").replace(" ", "")
    neg = t.startswith("-")
    t = t.lstrip("-")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", t):
        t = t.replace(".", "")
    if "," in t:
        inteiro, dec = t.split(",", 1)
        v, casas = float(inteiro + "." + dec), len(dec)
    elif re.fullmatch(r"\d+\.\d+", t):  # número da planilha (54.2)
        v, casas = float(t), len(t.split(".")[1])
    else:
        v, casas = float(t), 0
    return (-v if neg else v), casas


ISENTOS = [
    r"[\w./-]+\.(?:md|py|csv|png|jpe?g|mp4|m4a|html|js|txt|json|zip|wav|mp3)\b",
    r"\bnora(?:aq|curto)?\d+[\w-]*",
    r"\b(?:aq|ini|tsu|face|slide|emp)\d+[\w-]*",
    r"\b[tmrfashvwgpcbnd]\d{1,3}[a-z]?\b",
    r"(?<!/)\b20[2-3]\d\b",  # o ano sozinho; numa data inteira (03/12/2026) a data vale
    r"\b\d+\s?[ªº°]",
    r"\b(?:seção|seções|secao|regra|regras|parte|partes|item|itens|aula|aulas|passo|etapa|etapas|"
    r"resposta|leitura|rodada|versão|versao|prompt|prompts|ângulo|angulo|roteiro|roteiros|tarefa|"
    r"missão|missao|sprint|bloco|ponto|pontos|linha|linhas|cena|cenas|clipe|clipes|take|takes|"
    r"vídeo|video|semana|tensão|tensões|pergunta|perguntas|proposta|propostas|nota|tier)"
    r"\s+(?:#\s?)?\d+(?:[.,]\d+)?[a-e]?\b",
    r"\b\d{1,2}\.\d{1,2}[a-e]?\b",
    r"\b\d{1,2}[a-e]\b",
    r"#\s?\d+",
    r"\b(\d)\1{2,3}\b",
    r"\b(?P<hh>\d\d):(?P=hh)\b",
    r"\b(?P<qq>\d\d)(?P=qq)\b",
    r"^\s*(?:[-*+>]\s+)*(?:#+\s*)?\(?\d+[a-z]?[.)]\s",
]
ISENTOS_RE = [re.compile(p) for p in ISENTOS]
TOKEN_RE = re.compile(
    r"(?P<din>(?:us\$|r\$|\$)\s?\d{1,3}(?:\.\d{3})*(?:,\d+)?)"
    r"|(?P<data>\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b)"
    r"|(?P<diaini>\b\d{1,2}(?=\s+(?:a|e|ou|até)\s+\d{1,2}/\d{1,2}\b))"
    r"|(?P<hora>\b\d{1,2}h\d{2}\b|\b\d{1,2}h\b)"
    r"|(?P<dur>\b\d{1,2}:\d{2}\b)"
    r"|(?P<pct>\d+(?:,\d+)?\s?%)"
    r"|(?P<mult>[+-]?\d+(?:,\d+)?x\b)"
    r"|(?P<num>\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:[.,]\d+)?)"
)


def spans_isentos(linha):
    out = []
    for rx in ISENTOS_RE:
        for m in rx.finditer(linha):
            out.append((m.start(), m.end()))
    return out


def tokens(linha, todos=False):
    """Os números de uma linha normalizada: [(início, fim, tipo, valor, casas, texto)].
    tipo: 'num' (inclui %, dinheiro e x), 'data' (d, m), 'hm' (a, b)."""
    isentos = spans_isentos(linha)
    out = []
    for m in TOKEN_RE.finditer(linha):
        a, b = m.start(), m.end()
        if any(x <= a < y or x < b <= y for x, y in isentos):
            continue
        k = m.lastgroup
        t = m.group()
        if k == "data":
            d, mes = t.split("/")[:2]
            out.append((a, b, "data", (int(d), int(mes)), 0, t))
        elif k == "diaini":
            mm = re.match(r"\s+(?:a|e|ou|até)\s+\d{1,2}/(\d{1,2})", linha[b:])
            out.append((a, b, "data", (int(t), int(mm.group(1))), 0, t))
        elif k == "hora":
            hh, _, mm = t.partition("h")
            out.append((a, b, "hm", (int(hh), int(mm or 0)), 0, t))
        elif k == "dur":
            x, y = t.split(":")
            out.append((a, b, "hm", (int(x), int(y)), 0, t))
        else:
            limpo = re.sub(r"[^\d.,+-]", "", t)
            if not re.search(r"\d", limpo):
                continue
            try:
                v, casas = num_pt(limpo)
            except ValueError:
                continue
            if not todos and k == "num" and casas == 0 and abs(v) < 10:
                continue  # contagem pequena: a linha já precisa de fonte
            out.append((a, b, "num", v, casas, t))
    return out


CONECTOR_FAIXA = re.compile(r"^\s*~?\s*(a|até|-|\.\.|e)\s*~?\s*$")
CONECTOR_PARTE = re.compile(r"^\s+(?:de|dos|das)\s+$")


def ordem(k, v):
    """O valor para comparar: a data vai por (mês, dia)."""
    return (v[1], v[0]) if k == "data" else v


def pares(linha, tk=None):
    """As faixas ("de 10 a 42", "entre 52 e 292", "de 1:25 a 1:36", "de 13 a 20/11") e as partes
    de um total ("4 de 6", "5 dos 6") de uma linha normalizada: [(i, j, tipo, v1, v2)], com i e j
    os índices dos 2 números em tokens(linha, todos=True). O "e" só é faixa depois de "entre"."""
    tk = tokens(linha, todos=True) if tk is None else tk
    out = []
    for i in range(len(tk) - 1):
        x, y = tk[i], tk[i + 1]
        meio = linha[x[1]:y[0]]
        m = CONECTOR_FAIXA.match(meio)
        if m and x[2] == y[2]:
            if m.group(1) == "e" and not re.search(r"\bentre\s*~?\s*$", linha[:x[0]]):
                continue
            if ordem(x[2], x[3]) < ordem(y[2], y[3]):
                out.append((i, i + 1, "faixa-" + x[2], x[3], y[3]))
        elif (CONECTOR_PARTE.match(meio) and x[2] == y[2] == "num" and x[4] == y[4] == 0
              and not re.search(r"[%x$]", x[5] + y[5]) and x[3] <= y[3]):
            out.append((i, i + 1, "parte", x[3], y[3]))
    return out


def decimal_pt(s):
    """A planilha escreve 53.8 e 54.0; o texto, 53,8. Sem isto, o 53.8 cairia na isenção
    dos números de regra (10.13) e não entraria na prova."""
    return re.sub(r"(?<![\d.,/])(\d{1,3})\.(\d{1,2})(?![\d.,/])", r"\1,\2", s)


class Prova:
    def __init__(self):
        self.nums, self.datas, self.hms = set(), set(), set()
        self.pares = set()
        self.explicitos = set()  # (tipo, valor) vindos de trecho, célula, conta, contagem e lista

    def junta_texto(self, texto, planilha=False, implicita=False):
        t = norm(texto)
        if planilha:
            t = decimal_pt(t)
        tk = tokens(t, todos=True)
        for _, _, k, v, _, _ in tk:
            self.junta(k, v, implicita)
        for i, j, tp, v1, v2 in pares(t, tk):
            self.junta_par(tp, v1, v2)

    def junta(self, k, v, implicita=False):
        if k == "num":
            self.nums.add(round(float(v), 6))
        elif k == "data":
            self.datas.add(tuple(v))
        else:
            self.hms.add(tuple(v))
            if v[0] < 10:
                self.nums.add(float(v[0] * 60 + v[1]))
        if not implicita:
            self.explicitos.add((k, round(float(v), 6) if k == "num" else tuple(v)))

    def junta_par(self, tp, v1, v2):
        f = (lambda v: round(float(v), 6)) if tp in ("faixa-num", "parte") else tuple
        self.pares.add((tp, f(v1), f(v2)))

    def tem(self, k, v, casas):
        if k == "num":
            return any(abs(round(e, casas) - v) < 1e-6 for e in self.nums)
        if k == "data":
            return tuple(v) in self.datas
        return tuple(v) in self.hms or (v[0] < 10 and float(v[0] * 60 + v[1]) in self.nums)

    def tem_par(self, tp, v1, v2, c1=0, c2=0):
        for t, a, b in self.pares:
            if t != tp:
                continue
            if tp in ("faixa-num", "parte"):
                if abs(round(a, c1) - v1) < 1e-6 and abs(round(b, c2) - v2) < 1e-6:
                    return True
            elif a == tuple(v1) and b == tuple(v2):
                return True
        return False


# ---------------------------------------------------------------- planilha
class Planilha:
    def __init__(self, caminho=CSV_PADRAO):
        with open(caminho, encoding="utf-8-sig") as f:
            self.linhas = list(csv.DictReader(f))
        self.por_id = {r["id"].strip().lower(): r for r in self.linhas}

    def ids_da_linha(self, texto):
        """Os ids da planilha dos vídeos citados num texto normalizado."""
        achados = set()
        for m in re.finditer(r"\bnora(\d+)(?:-var(\d+))?(-face)?\b", texto):
            n, var, face = m.groups()
            if var:
                achados.add(f"nora{n}var{var}-fb")
            elif face:
                achados.add(f"nora{n}-fb")
            else:
                achados.update({f"nora{n}-ig", f"nora{n}-fb"})
        for m in re.finditer(r"\b(?:noraaq|aq)(\d+)(-face)?\b", texto):
            n = m.group(1).zfill(2)
            achados.update({f"noraaq{n}-fb"} if m.group(2) else {f"noraaq{n}-ig", f"noraaq{n}-fb"})
        for m in re.finditer(r"\b(noracurto\d+|ini\d+|tsu\d+|face\d+|slide\d+|emp\d+)\b", texto):
            achados.update({m.group(1) + "-ig", m.group(1) + "-fb"})
        return [i for i in achados if i in self.por_id]

    def prova_das_linhas(self, ids, prova):
        for i in ids:
            r = self.por_id[i]
            for c in COLUNAS_METRICA:
                if r.get(c):
                    prova.junta_texto(r[c], planilha=True, implicita=True)

    @staticmethod
    def data_postado(r):
        m = re.search(r"(\d{1,2})/(\d{1,2})", r.get("postado", ""))
        return (int(m.group(2)), int(m.group(1))) if m else None

    def filtra(self, rede, d1, d2, sem, filtros):
        """filtros: [(campo, '!' ou '', texto)]: a célula contém (ou não, com '!') o texto."""
        a = (d1[1], d1[0])
        b = (d2[1], d2[0])
        out = []
        for r in self.linhas:
            i = r["id"].strip().lower()
            if (rede != "todas" and not i.endswith("-" + rede)) or i in sem:
                continue
            dp = self.data_postado(r)
            if dp is None or not (a <= dp <= b if a <= b else dp >= a or dp <= b):  # "28/12..03/01" atravessa o ano (30/12/2026)
                continue
            ok = True
            for campo, nao, texto in filtros:
                tem = norm(texto) in norm(r.get(campo, "") or "")
                if tem == bool(nao):
                    ok = False
            if ok:
                out.append(r)
        return out


def valor_celula(txt):
    try:
        return num_pt(txt)[0]
    except ValueError:
        return None


def confere_csv(linha, pl, prova):
    """Devolve a mensagem de erro, ou None. Junta na prova os números conferidos."""
    m = re.fullmatch(r"(faixa|contagem)\s+(ig|fb|todas)\s+(?:(\w+)\s+)?(\d{1,2}/\d{1,2})\.\.(\d{1,2}/\d{1,2})"
                     r"((?:\s+sem\s+[\w,-]+)?)((?:\s+\w+!?~[^=~]+?)*)\s*=\s*(.+)", linha.strip())
    if m:
        tipo, rede, col, d1, d2, sem, filtros, esperado = m.groups()
        d1 = tuple(int(x) for x in d1.split("/"))
        d2 = tuple(int(x) for x in d2.split("/"))
        sem = {s.strip().lower() for s in sem.replace("sem", "", 1).split(",") if s.strip()} if sem.strip() else set()
        fl = re.findall(r"(\w+)(!?)~([^~]+?)(?=\s+\w+!?~|$)", filtros.strip())
        rows = pl.filtra(rede, d1, d2, sem, fl)
        prova.junta("data", (d1[0], d1[1]))
        prova.junta("data", (d2[0], d2[1]))
        if tipo == "contagem":
            n = len(rows)
            if n != int(esperado.strip()):
                return f"contagem {rede} {d1}..{d2}: a planilha tem {n}, não {esperado.strip()}"
            prova.junta("num", n)
            prova.junta_par("faixa-data", (d1[0], d1[1]), (d2[0], d2[1]))
            return None
        if not col:
            return "faixa sem a coluna"
        vals = [valor_celula(r.get(col, "")) for r in rows]
        vals = [v for v in vals if v is not None]
        if not vals:
            return f"faixa {rede} {col}: nenhuma linha com número entre as datas"
        mn, mx = min(vals), max(vals)
        e1, _, e2 = esperado.partition("..")
        try:
            v1, v2 = num_pt(e1)[0], num_pt(e2)[0]
        except ValueError:
            return f"faixa: não entendi o valor '{esperado}'"
        if abs(v1 - mn) > 1e-6 or abs(v2 - mx) > 1e-6:
            fora = sorted(((valor_celula(r.get(col, "")), r["id"]) for r in rows if valor_celula(r.get(col, "")) is not None))
            return (f"faixa {rede} {col} {e1.strip()}..{e2.strip()}: a planilha dá {fmt(mn)}..{fmt(mx)} "
                    f"(menor: {fora[0][1]}; maior: {fora[-1][1]})")
        prova.junta("num", mn)
        prova.junta("num", mx)
        prova.junta_par("faixa-num", mn, mx)
        prova.junta_par("faixa-data", (d1[0], d1[1]), (d2[0], d2[1]))
        return None
    m = re.fullmatch(r"([\w-]+)\s+(\w+)\s*(=|~)\s*(.+)", linha.strip())
    if not m:
        return f"csv: não entendi '{linha.strip()}'"
    rid, col, op, esperado = m.groups()
    r = pl.por_id.get(rid.lower())
    if r is None:
        return f"csv: a linha '{rid}' não existe na planilha"
    if col not in r:
        return f"csv: a coluna '{col}' não existe"
    cel = r.get(col, "") or ""
    if op == "~":
        if norm(esperado) not in norm(cel):
            return f"csv: {rid} {col} não contém '{esperado.strip()}' (a célula: '{cel[:120]}')"
        prova.junta_texto(esperado)  # só o pedaço conferido entra na prova
        return None
    vc, ve = valor_celula(cel), None
    try:
        ve = num_pt(esperado.strip().rstrip("%"))[0]
    except ValueError:
        pass
    if vc is not None and ve is not None:
        if abs(vc - ve) > 1e-6:
            return f"csv: {rid} {col} = {cel}, não {esperado.strip()}"
    elif norm(cel) != norm(esperado):
        return f"csv: {rid} {col} = '{cel[:80]}', não '{esperado.strip()}'"
    prova.junta_texto(cel, planilha=True)
    pl.prova_das_linhas([rid.lower()], prova)
    return None


def fmt(v):
    return str(int(v)) if float(v).is_integer() else str(v).replace(".", ",")


def confere_conta(expr, prova):
    esq, sinal, dir_ = expr.rpartition("=")
    if not sinal:
        return f"conta sem '=': {expr}"
    e = esq.replace("×", "*").replace("÷", "/").replace("−", "-").replace("x", "*")
    e = re.sub(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+,\d+|\d+", lambda m: repr(num_pt(m.group())[0]), e)
    try:
        arv = ast.parse(e.strip(), mode="eval")
        for no in ast.walk(arv):
            if not isinstance(no, (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant, ast.Add,
                                   ast.Sub, ast.Mult, ast.Div, ast.USub, ast.UAdd)):
                return f"conta com algo que não é número: {expr}"
        v = eval(compile(arv, "<conta>", "eval"))
    except Exception:
        return f"conta inválida: {expr}"
    alvo = dir_.strip().lstrip("~≈").strip().rstrip("%").strip()
    try:
        ve, casas = num_pt(alvo)
    except ValueError:
        return f"conta: não entendi o resultado '{dir_.strip()}'"
    if abs(round(v, casas) - ve) > 1e-6:
        return f"conta: {esq.strip()} dá {round(v, max(casas, 2))}, não {dir_.strip()}"
    prova.junta_texto(esq)
    prova.junta("num", ve)
    return None


def confere_arquivo(tipo, v, prova):
    """contar: <arquivo> || <regex que abre cada parte> || <regex procurado> = <n de m>
    ocorrencias: <arquivo> || <regex> = <n>
    As regex valem sem acento e sem maiúscula."""
    esq, sinal, dir_ = v.rpartition("=")
    partes = [p.strip() for p in esq.split("||")]
    if not sinal or len(partes) < 2:
        return f"{tipo}: falta '||' ou '='"
    rel = partes[0].strip("`")
    cam = os.path.join(RAIZ, rel)
    if not os.path.isfile(cam):
        return f"{tipo}: o arquivo '{rel}' não existe"
    with open(cam, encoding="utf-8", errors="replace") as f:
        texto = sem_acento(f.read())
    try:
        if tipo == "ocorrencias":
            n = len(re.findall(sem_acento(partes[1]), texto))
            total = None
        else:
            if len(partes) < 3:
                return "contar: falta a regex procurada"
            abre = re.compile(sem_acento(partes[1]), re.M)
            cortes = [m.start() for m in abre.finditer(texto)] + [len(texto)]
            pedacos = [texto[cortes[i]:cortes[i + 1]] for i in range(len(cortes) - 1)]
            total = len(pedacos)
            n = sum(1 for p in pedacos if re.search(sem_acento(partes[2]), p))
    except re.error as ex:
        return f"{tipo}: regex inválida ({ex})"
    esperado = dir_.strip()
    m = re.fullmatch(r"(\d+)(?:\s+de\s+(\d+))?", esperado)
    if not m:
        return f"{tipo}: o resultado tem que ser 'n' ou 'n de m', não '{esperado}'"
    if int(m.group(1)) != n or (m.group(2) and total is not None and int(m.group(2)) != total):
        return f"{tipo}: {rel} dá {n}" + (f" de {total}" if total is not None else "") + f", não {esperado}"
    prova.junta("num", n)
    if total is not None:
        prova.junta("num", total)
        prova.junta_par("parte", n, total)
    return None


# ---------------------------------------------------------------- o número colado num vídeo
ID_RE = re.compile(r"\b(?:nora\d+(?:-var\d+)?(?:-face)?|noraaq\d+(?:-face)?|aq\d+(?:-face)?"
                   r"|noracurto\d+|ini\d+|tsu\d+|face\d+|slide\d+|emp\d+)\b")
DEPOIS_ID = re.compile(r"\s*\)?\s*(?:\(|:|,\s*com\b|com\b|fez\b|teve\b|ficou com\b)\s*(?:só\s+)?~?\s*")
ANTES_ID = re.compile(r"^(?:\s*(?:views\s*)?\(\s*(?:o\s+|a\s+)?|\s+(?:no|do|da|em)\s+(?:o\s+|a\s+)?)$")


def ligacoes(linha, tk, pl):
    """{índice do token: [ids]}: o número logo depois do vídeo ("o nora83 (615", "o nora55) fez
    4.243") ou logo antes ("339 (o nora79-face)", "579 no nora47")."""
    out = {}
    inicios = {t[0]: n for n, t in enumerate(tk)}
    for m in ID_RE.finditer(linha):
        ids = pl.ids_da_linha(m.group())
        if not ids:
            continue
        d = DEPOIS_ID.match(linha, m.end())
        if d and d.end() in inicios:
            out.setdefault(inicios[d.end()], ids)
        antes = [n for n, t in enumerate(tk) if t[1] <= m.start()]
        if antes and ANTES_ID.match(linha[tk[antes[-1]][1]:m.start()]):
            out.setdefault(antes[-1], ids)
    return out


def vizinhos(k, v, casas):
    """As trocas por ±1 (na casa do número; o minuto; o dia)."""
    if k == "num":
        p = 10 ** -casas
        return [round(v + p, casas), round(v - p, casas)]
    if k == "hm":
        h, mi = v
        return [(h, mi + 1) if mi < 59 else (h + 1, 0), (h, mi - 1) if mi > 0 else (max(h - 1, 0), 59)]
    d, mes = v
    return [(d + 1, mes) if d < 31 else (1, mes % 12 + 1), (d - 1, mes) if d > 1 else (28, (mes - 2) % 12 + 1)]


def parecido(k, v, w):
    """A troca que passa por engano: o mesmo tipo e um tamanho parecido (a metade ao dobro;
    a data a até 15 dias; a hora e a duração a até a metade)."""
    if k == "num":
        if v == 0 or w == 0:
            return abs(v - w) <= 1
        return 0.5 <= abs(w) / abs(v) <= 2
    if k == "data":
        return abs((w[1] * 31 + w[0]) - (v[1] * 31 + v[0])) <= 15
    a, b = v[0] * 60 + v[1], w[0] * 60 + w[1]
    return a > 0 and 0.5 <= b / a <= 2


def mostra(k, v):
    if k == "num":
        return fmt(v)
    if k == "data":
        return f"{v[0]:02d}/{v[1]:02d}"
    return f"{v[0]}h{v[1]:02d}"


# ---------------------------------------------------------------- busca (como o buscar.py)
def arquivos_do_projeto():
    fora = {".git", "node_modules", "__pycache__", ".claude"}
    for raiz, dirs, nomes in os.walk(RAIZ):
        dirs[:] = sorted(d for d in dirs if d not in fora)
        for n in sorted(nomes):
            if n.endswith((".md", ".csv", ".txt")):
                yield os.path.join(raiz, n)


def sem_acento(s):
    t = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def busca(termos, mostrar=False, ignorar=()):
    termos = [sem_acento(t.strip()) for t in termos if t.strip()]
    achados = []
    for c in arquivos_do_projeto():
        rel = os.path.relpath(c, RAIZ)
        if rel in ignorar:
            continue
        try:
            with open(c, encoding="utf-8", errors="replace") as f:
                for i, l in enumerate(f, 1):
                    s = sem_acento(l)
                    if all(t in s for t in termos):
                        achados.append((rel, i, l.strip()[:220]))
        except OSError:
            continue
    if mostrar:
        for rel, i, l in achados[:40]:
            print(f"      {rel}:{i}: {l}")
        if len(achados) > 40:
            print(f"      … e mais {len(achados) - 40}")
    return achados


# ---------------------------------------------------------------- o arquivo de conferência
def le_fontes(caminho):
    regioes, entradas, atual = [], [], None
    with open(caminho, encoding="utf-8") as f:
        for n, l in enumerate(f, 1):
            l = l.rstrip("\n")
            if l.startswith("## "):
                nome = l[3:].strip()
                atual = {"nome": nome, "n": n, "itens": []} if norm(nome) not in ("regioes", "regiões") else "R"
                if atual != "R":
                    entradas.append(atual)
                continue
            if atual is None or not l.strip():
                continue
            chave, sep, valor = l.partition(":")
            chave = chave.strip().lower()
            if not sep:
                if atual != "R" and atual["itens"]:  # continuação da linha anterior
                    k, v, nn = atual["itens"][-1]
                    atual["itens"][-1] = (k, v + " " + l.strip(), nn)
                continue
            if atual == "R":
                if chave in ("gerado", "pedido"):
                    partes = [p.strip() for p in valor.split("||")]
                    regioes.append((chave, partes, n))
                continue
            atual["itens"].append((chave, valor.strip(), n))
    return regioes, entradas


def proibida(rel):
    return any(re.search(p, rel) for p in PROIBIDAS)


def acha_linha(linhas_norm, inicio, comeco):
    alvo = norm(comeco)
    achou = [i for i in range(inicio, len(linhas_norm)) if linhas_norm[i].startswith(alvo)]
    return achou


# ---------------------------------------------------------------- principal
def conferir(caminho_texto, caminho_fontes, entre=None, esqueleto=False, mostrar_busca=False,
             caminho_csv=CSV_PADRAO, mutar=False):
    erros, avisos = [], []
    with open(caminho_texto, encoding="utf-8") as f:
        bruto = f.read().split("\n")
    ini, fim = 0, len(bruto)
    if entre:
        a = [i for i, l in enumerate(bruto) if entre[0] in l]
        b = [i for i, l in enumerate(bruto) if entre[1] in l]
        if len(a) != 1 or len(b) != 1 or b[0] <= a[0]:
            print(f"ERRO: os marcadores --entre não aparecem 1 vez cada, na ordem ({len(a)} e {len(b)})")
            return 1
        ini, fim = a[0] + 1, b[0]
    linhas = bruto[ini:fim]
    ln = [norm(l) for l in linhas]
    # o texto achatado, com o mapa de cada caractere para a linha
    flat, dono, comeco = [], [], []
    pos = 0
    for i, l in enumerate(ln):
        comeco.append(pos)
        flat.append(l)
        dono.extend([i] * len(l))
        pos += len(l)
        flat.append(" ")
        dono.append(-1)
        pos += 1
    flat = "".join(flat)

    if not os.path.isfile(caminho_fontes):
        print(f"ERRO: não achei o arquivo de conferência {os.path.relpath(caminho_fontes, RAIZ)}")
        regioes, entradas = [], []
        sem_fontes = True
    else:
        regioes, entradas = le_fontes(caminho_fontes)
        sem_fontes = False
    pl = Planilha(caminho_csv)

    # regiões
    tipo_linha = ["estrita"] * len(ln)
    for tipo, partes, n in regioes:
        if len(partes) < 2:
            erros.append(f"regiões, linha {n}: falta o '||' com o fim da região")
            continue
        a = acha_linha(ln, 0, partes[0])
        if len(a) != 1:
            erros.append(f"regiões, linha {n}: o começo '{partes[0][:60]}' aparece {len(a)} vezes no texto")
            continue
        if partes[1].strip().upper() == "FIM":
            b = len(ln)
        else:
            bb = acha_linha(ln, a[0] + 1, partes[1])
            if not bb:
                erros.append(f"regiões, linha {n}: o fim '{partes[1][:60]}' não aparece depois do começo")
                continue
            b = bb[0]
        if tipo == "gerado" and (len(partes) < 3 or not partes[2]):
            erros.append(f"regiões, linha {n}: a região gerada sem o nome do gerador")
        for i in range(a[0], b):
            tipo_linha[i] = tipo

    # as entradas
    cobertura = [False] * len(flat)  # o caractere está num "doc:"
    vaos = []  # (início, fim, entrada)
    provas = []
    for k, e in enumerate(entradas):
        prova = Prova()
        provas.append(prova)
        itens = e["itens"]
        docs = [v for c, v, _ in itens if c == "doc"]
        tem_prova = False
        citacao = any(c == "citacao" and norm(v) in ("sim", "s") for c, v, _ in itens)
        fonte_atual = None
        texto_fonte = None
        listas = []
        if not docs:
            erros.append(f"entrada '{e['nome']}' (linha {e['n']}): sem 'doc:'")
        for c, v, n in itens:
            if c == "doc":
                alvo = norm(v)
                if not alvo:
                    continue
                p = flat.find(alvo)
                if p < 0:
                    erros.append(f"entrada '{e['nome']}' (linha {n}): o 'doc:' não está no texto: '{v[:90]}'")
                while p >= 0:
                    for j in range(p, p + len(alvo)):
                        cobertura[j] = True
                    vaos.append((p, p + len(alvo), k))
                    p = flat.find(alvo, p + 1)
                pl.prova_das_linhas(pl.ids_da_linha(alvo), prova)
            elif c == "fonte":
                rel = v.strip().strip("`")
                cam = os.path.join(RAIZ, rel)
                fonte_atual = rel
                texto_fonte = None
                if not os.path.isfile(cam):
                    erros.append(f"entrada '{e['nome']}' (linha {n}): a fonte '{rel}' não existe")
                    continue
                if proibida(rel) and not citacao:
                    erros.append(f"entrada '{e['nome']}' (linha {n}): '{rel}' é um texto meu para outra IA "
                                 f"e não vale como fonte do passado (só com 'citacao: sim', quando a linha diz o que ele disse)")
                with open(cam, encoding="utf-8", errors="replace") as f:
                    bruto_fonte = f.read()
                if rel.endswith((".html", ".js", ".py", ".json")):
                    bruto_fonte = html.unescape(bruto_fonte).replace('\\"', '"').replace("\\n", " ")
                texto_fonte = norm(bruto_fonte)
            elif c == "trecho":
                if texto_fonte is None:
                    erros.append(f"entrada '{e['nome']}' (linha {n}): 'trecho:' sem uma 'fonte:' válida antes")
                    continue
                if norm(v) not in texto_fonte:
                    erros.append(f"entrada '{e['nome']}' (linha {n}): o trecho não está em {fonte_atual}: '{v[:100]}'")
                    continue
                prova.junta_texto(v)
                tem_prova = True
            elif c == "csv":
                msg = confere_csv(v, pl, prova)
                if msg:
                    erros.append(f"entrada '{e['nome']}' (linha {n}): {msg}")
                else:
                    tem_prova = True
                    if re.match(r"\s*contagem\b", v) and re.search(r"=\s*0\s*$", v):
                        e["zero"] = True  # a contagem que dá 0 é a busca feita
            elif c == "conta":
                msg = confere_conta(v, prova)
                if msg:
                    erros.append(f"entrada '{e['nome']}' (linha {n}): {msg}")
                else:
                    tem_prova = True
            elif c in ("contar", "ocorrencias"):
                msg = confere_arquivo(c, v, prova)
                if msg:
                    erros.append(f"entrada '{e['nome']}' (linha {n}): {msg}")
                else:
                    tem_prova = True
                    if re.search(r"=\s*0(?:\s+de\s+\d+)?\s*$", v):
                        e["zero"] = True  # a contagem que dá 0 é a busca feita
            elif c == "planilha":
                tem_prova = True
                e["planilha"] = True
            elif c == "busca":
                termos = [t for t in v.split("|") if t.strip()]
                if len(termos) < 1:
                    erros.append(f"entrada '{e['nome']}' (linha {n}): 'busca:' sem termos")
                    continue
                ignorar = {os.path.relpath(caminho_texto, RAIZ), os.path.relpath(caminho_fontes, RAIZ)}
                if mostrar_busca:
                    print(f"   busca da entrada '{e['nome']}': {' + '.join(t.strip() for t in termos)}")
                achados = busca(termos, mostrar_busca, ignorar)
                avisos.append(f"entrada '{e['nome']}': a busca ({' + '.join(t.strip() for t in termos)}) "
                              f"achou {len(achados)} linha(s); leia antes de afirmar")
                e["busca"] = True
                tem_prova = True
            elif c == "sem-fato":
                e["sem_fato"] = v
                tem_prova = True
                for d in docs:
                    dn = norm(d)
                    if tokens(dn, todos=True) or pl.ids_da_linha(dn):
                        erros.append(f"entrada '{e['nome']}' (linha {n}): marcada 'sem-fato', mas o 'doc:' tem número ou vídeo")
            elif c == "pedido":
                # os números que são parte do pedido à outra IA ("me dê 10 hooks")
                prova.junta_texto(v)
                tem_prova = True
            elif c == "lista":
                listas.append((v, n))
            elif c in ("nota", "citacao"):
                pass
            else:
                avisos.append(f"entrada '{e['nome']}' (linha {n}): chave desconhecida '{c}'")
        for v, n in listas:
            # lista: v1, v2, ... = mín..máx (cada valor já provado na entrada)
            esq, sinal, dir_ = v.rpartition("=")
            vals = tokens(norm(esq), todos=True)
            alvo = tokens(norm(dir_).replace("..", " a "), todos=True)
            tipos = {t[2] for t in vals}
            if not sinal or len(vals) < 2 or len(alvo) != 2 or len(tipos) != 1 or alvo[0][2] not in tipos:
                erros.append(f"entrada '{e['nome']}' (linha {n}): 'lista:' tem que ser 'v1, v2, ... = mín..máx'")
                continue
            k_ = vals[0][2]
            faltam = [t[5] for t in vals if not prova.tem(k_, t[3], t[4])]
            if faltam:
                erros.append(f"entrada '{e['nome']}' (linha {n}): na 'lista:', sem prova na entrada: {', '.join(faltam)}")
                continue
            mn = min(vals, key=lambda t: ordem(k_, t[3]))[3]
            mx = max(vals, key=lambda t: ordem(k_, t[3]))[3]
            if k_ == "num":
                difere = abs(round(mn, alvo[0][4]) - alvo[0][3]) > 1e-6 or abs(round(mx, alvo[1][4]) - alvo[1][3]) > 1e-6
            else:
                difere = ordem(k_, mn) != ordem(k_, alvo[0][3]) or ordem(k_, mx) != ordem(k_, alvo[1][3])
            if difere:
                erros.append(f"entrada '{e['nome']}' (linha {n}): a lista vai de {mostra(k_, mn)} a {mostra(k_, mx)}, "
                             f"não {alvo[0][5]}..{alvo[1][5]}")
                continue
            prova.junta_par("faixa-" + k_, mn, mx)
            tem_prova = True
        if docs and not tem_prova:
            erros.append(f"entrada '{e['nome']}' (linha {e['n']}): sem prova (trecho, csv, conta, planilha, busca ou sem-fato)")

    # as linhas do texto
    sem_fonte, sem_prova, fracos = [], [], []
    cache_id = {}

    def prova_do_id(ids_):
        chave = tuple(sorted(ids_))
        if chave not in cache_id:
            p_ = Prova()
            pl.prova_das_linhas(list(chave), p_)
            cache_id[chave] = p_
        return cache_id[chave]

    def donos_de(j):
        return [kk for a_, b_, kk in vaos if a_ <= j < b_]

    for i, l in enumerate(ln):
        if not l or re.fullmatch(r"[-*_=|: ]+", l) or l.startswith("<!--") or l.startswith("```"):
            continue
        tipo = tipo_linha[i]
        if tipo == "gerado":
            continue
        toks = tokens(l, todos=True)
        ids = pl.ids_da_linha(l)
        c0 = comeco[i]
        # a abertura (marcador de lista, título numerado) não conta
        m = re.match(r"^\s*(?:[-*+>]\s+)*(?:#+\s*)?(?:\(?\d+[a-z]?[.)]\s+)?", l)
        corpo_ini = m.end() if m else 0
        corpo = l[corpo_ini:]
        if tipo == "estrita":
            titulo = l.startswith("#")
            abertura = corpo.endswith(":") and len(corpo.split()) <= 8 and not re.search(r"\d", corpo)
            if (titulo and not toks and not ids) or abertura or alnum(corpo) == 0:
                pass
            else:
                total = alnum(corpo)
                cob = sum(1 for j, ch in enumerate(corpo) if ch.isalnum() and cobertura[c0 + corpo_ini + j])
                if total and cob / total < COBERTURA_MIN:
                    sem_fonte.append((i, cob / total))
                elif NEGATIVAS.search(corpo):
                    x0, x1 = c0 + corpo_ini, c0 + len(l)
                    ks = {k for a_, b_, k in vaos if a_ < x1 and b_ > x0}
                    ok = False
                    for k in ks:
                        e = entradas[k]
                        if e.get("busca") or e.get("zero"):
                            ok = True
                        for c, v, _ in e["itens"]:
                            if c == "trecho" and NEGATIVAS.search(norm(v)):
                                ok = True
                    if not ok:
                        erros.append(f"linha {ini + i + 1}: diz 'nunca/nenhum/ainda não' sem a busca: {linhas[i].strip()[:120]}")
        # os números (a planilha pelos vídeos da linha vale para qualquer número da linha)
        prova_pl = Prova()
        pl.prova_das_linhas(ids, prova_pl)
        prs = pares(l, toks)
        lig = ligacoes(l, toks, pl)

        def na_prova(idx, v):
            a, _, k, _, casas, _ = toks[idx]
            donos = donos_de(c0 + a)
            return any(provas[kk].tem(k, v, casas) for kk in donos) or prova_pl.tem(k, v, casas)

        def par_ok(pi, pj, tp, w1, w2):
            if tp != "parte" and not ordem(tp[6:], w1) < ordem(tp[6:], w2):
                return False
            return any(provas[kk].tem_par(tp, w1, w2, toks[pi][4], toks[pj][4])
                       for kk in donos_de(c0 + toks[pi][0]))

        def troca(idx, v):
            """O outro vídeo da linha que tem este número na planilha, se o vídeo ligado não tem."""
            if idx not in lig:
                return None
            _, _, k, _, casas, _ = toks[idx]
            if prova_do_id(lig[idx]).tem(k, v, casas):
                return None
            for o in ids:
                if o not in lig[idx] and prova_do_id([o]).tem(k, v, casas):
                    return o
            return None

        for idx, (a, b, k, v, casas, t) in enumerate(toks):
            donos = donos_de(c0 + a)
            if not na_prova(idx, v) and (donos or tipo != "estrita"):
                sem_prova.append((i, t, ", ".join(entradas[kk]["nome"] for kk in donos) if donos else None))
            o = troca(idx, v)
            if o:
                erros.append(f"linha {ini + i + 1}: o número '{t}' está colado no {'/'.join(lig[idx])}, mas na planilha "
                             f"é do {o}: {linhas[i].strip()[:110]}")
        for pi, pj, tp, v1, v2 in prs:
            if donos_de(c0 + toks[pi][0]) and not par_ok(pi, pj, tp, v1, v2):
                erros.append(f"linha {ini + i + 1}: '{l[toks[pi][0]:toks[pj][1]]}' não está na prova como par "
                             f"({'a faixa' if tp != 'parte' else 'a parte de um total'}: uma 'csv: faixa', uma 'lista:', "
                             f"um 'contar: n de m' ou um trecho com o mesmo par): {linhas[i].strip()[:100]}")
        if mutar:
            for idx, (a, b, k, v, casas, t) in enumerate(toks):
                donos = donos_de(c0 + a)
                if not na_prova(idx, v):
                    continue
                # as trocas: ±1 (nos números de 10 ou mais) e os outros números da prova da entrada;
                # os números da própria linha ficam fora (a troca de ordem entre eles eu leio)
                da_linha = {(k2, round(w2, 6) if k2 == "num" else tuple(w2)) for _, _, k2, w2, _, _ in toks}
                cand = list(vizinhos(k, v, casas)) if (k != "num" or abs(v) >= 10 or casas) else []
                for kk in donos:
                    for k2, w in provas[kk].explicitos:
                        if k2 == k:
                            cand.append(round(w, casas) if k == "num" else w)
                vistos_c, passam = set(), []
                for w in cand:
                    if not parecido(k, v, w):
                        continue  # a troca absurda (1920 no lugar de 8 s) não é o erro que eu cometo
                    chave = (round(w, 6) if k == "num" else tuple(w))
                    if chave in vistos_c or chave == (round(v, 6) if k == "num" else tuple(v)) or (k, chave) in da_linha:
                        continue
                    vistos_c.add(chave)
                    if not na_prova(idx, w) or troca(idx, w):
                        continue
                    ok = True
                    for pi, pj, tp, v1, v2 in prs:
                        if idx in (pi, pj) and not par_ok(pi, pj, tp, w if idx == pi else v1, w if idx == pj else v2):
                            ok = False
                    if ok:
                        passam.append(mostra(k, w))
                if passam:
                    fracos.append((i, t, passam))

    # relatório
    for i, frac in sem_fonte:
        erros.append(f"linha {ini + i + 1}: sem fonte ({int(frac * 100)}% coberta): {linhas[i].strip()[:140]}")
    for i, t, nome in sem_prova:
        onde = f"na entrada '{nome}'" if nome else "sem entrada"
        erros.append(f"linha {ini + i + 1}: o número '{t}' não está na prova ({onde}) nem bate com a planilha: "
                     f"{linhas[i].strip()[:110]}")
    rel_t = os.path.relpath(caminho_texto, RAIZ)
    print(f"conferir_fatos: {rel_t}" + (f" (entre as linhas {ini + 1} e {fim})" if entre else ""))
    print(f"   {len(entradas)} entradas, {len(regioes)} regiões")
    for a in avisos:
        print("   AVISO: " + a)
    if esqueleto and (sem_fonte or sem_prova):
        print("\n# --- esqueleto das linhas sem fonte (copiar para o arquivo de conferência e preencher) ---")
        vistos = set()
        for i, _ in sem_fonte + [(i, 0) for i, _, _ in sem_prova]:
            if i in vistos:
                continue
            vistos.add(i)
            texto = re.sub(r"^\s*(?:[-*+>]\s+)*", "", linhas[i].strip())
            sugest = "planilha:" if pl.ids_da_linha(ln[i]) else "fonte: \ntrecho: "
            print(f"\n## L{ini + i + 1}\ndoc: {texto}\n{sugest}")
        print()
    if mutar:
        print(f"\n   PONTOS FRACOS ({len(fracos)}): o número da esquerda poderia virar um dos da direita sem a trava ver")
        print("   (cada um se lê contra a fonte, ou a entrada se divide para levar só o trecho daquele pedaço):")
        for i, t, passam in fracos:
            print(f"   - linha {ini + i + 1}: '{t}' -> {', '.join(passam[:8])}{' …' if len(passam) > 8 else ''}"
                  f"  | {linhas[i].strip()[:90]}")
        print()
    if erros:
        print(f"   {len(erros)} ERRO(S):")
        for e in erros:
            print("   - " + e)
        print("   RESULTADO: NÃO PASSOU. O texto não vai para a outra IA assim.")
        return 1
    if sem_fontes:
        return 1
    print("   RESULTADO: PASSOU (toda linha com fato tem fonte; todo número, faixa e parte de um total está na prova\n"
          "   ou na planilha; nenhum número colado num vídeo é o de outro).")
    return 0


def main(argv):
    args = list(argv)
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    texto = None
    fontes = None
    entre = None
    esqueleto = "--esqueleto" in args
    mostrar = "--mostrar-busca" in args
    mutar = "--mutar" in args
    args = [a for a in args if a not in ("--esqueleto", "--mostrar-busca", "--mutar")]
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--fontes":
            fontes = args[i + 1]
            i += 2
        elif a == "--entre":
            entre = (args[i + 1], args[i + 2])
            i += 3
        else:
            texto = a
            i += 1
    if not texto:
        print("Falta o texto.")
        return 2
    texto = os.path.abspath(texto)
    if not fontes:
        base, _ = os.path.splitext(texto)
        fontes = base + "-FONTES.md"
    return conferir(texto, os.path.abspath(fontes), entre, esqueleto, mostrar, mutar=mutar)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
