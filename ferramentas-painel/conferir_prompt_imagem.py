#!/usr/bin/env python3
"""A trava do prompt da imagem da Nora na cópia de um viral (25/12/2026; o aluno, vendo a imagem da cozinha do limão: "é isso que eu quero /
vai aprendendo e salvando ai, nas regras/travas / ta bem realista"; a 9.9 do REGRAS-DA-NORA.md). O prompt só sai para o aluno com todas as
partes do que deu certo, e sem o pedido que já estragou a pele. A trava_resposta.py chama o falta() em cada bloco da resposta final.
Uso solto: python3 -I ferramentas-painel/conferir_prompt_imagem.py <arquivo.md ou .txt>
O que ela NÃO garante: que a imagem sai boa; para isso, os 10 pontos do conferir_imagem.py."""
import re, sys, unicodedata
norm = lambda s: re.sub(r'\s+', ' ', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn'))
PARTES = [('a folha da avatar como 1ª imagem', r'primeira imagem e a folha da minha modelo'),
          ('"não reproduza a folha nem os quadros"', r'nao reproduza a folha'),
          ('a pose, a luz e o enquadramento da referência', r'mesma pose, posicao, iluminacao e enquadramento'),
          ('a linha dos objetos: cada um, em que mão, de que lado, "no mesmo lugar e no mesmo tamanho"', r'no mesmo lugar e no mesmo tamanho'),
          ('a roupa do viral, peça por peça', r'com esta roupa: ?[a-z]'),
          ('o tom de pele dela', r'preserve exatamente o tom de pele'),
          ('não copiar o rosto, o cabelo, as mãos e as unhas da outra pessoa', r'nao copie o rosto, o cabelo, as maos, as unhas'),
          ('a pele pelos detalhes de perto da folha', r'pele: a mesma dos detalhes de perto da folha'),
          ('nada de mancha, ruga ou vermelho a mais', r'nao acrescente mancha'),
          ('nada de pele lisa', r'nada de pele lisa'),
          ('o cabelo não arrumado', r'cabelo: nao esta arrumado'),
          ('a roupa usada, com vinco', r'roupa: ja usada'),
          ('o flash / sharpen do Lucas, com a luz da referência', r'sharpen.{0,60}luz da segunda imagem'),
          ('o fundo nítido', r'fundo aparece nitido')]
# o 1º quadro de um hook em 1ª pessoa, só com as mãos dela: não tem rosto, então as partes são outras
MAOS = [('"em primeira pessoa", só as mãos e os antebraços (ou só o pé e a mão, desde 31/12/2026)', r'primeira pessoa.{0,140}(so|somente) (as duas maos|o pe descalco)'),
        ('as mãos, a pele e as unhas da imagem da Nora', r'primeira imagem.{0,80}as maos.{0,60}unhas'), PARTES[3],
        ('não copiar as mãos e as unhas da outra pessoa', r'nao copie as maos, as unhas'), ('cinco dedos em cada mão', r'cinco dedos'),
        ('tirar o que está escrito por cima da referência', r'tire tudo o que esta escrito'), PARTES[12], PARTES[13]]
RUINS = [('mancha, vermelho ou olheira pedidos (o retoque recusado em 24/12: "parece que ta com casca no rosto inteiro")', r'(manchinhas|manchas irregulares|vermelho desigual|olheiras leves|poros abertos|linhas em volta d)'),
         ('um espaço < > sem preencher', r'<[^>\n]{3,80}>')]


def e_prompt(b):
    n = norm(b); return 'folha da minha modelo' in n or ('minha modelo' in n and 'segunda' in n and 'referencia' in n and 'rosto' in n)


def falta(b):
    """O que falta (ou o que não podia estar) num prompt de imagem da cópia; [] se está certo ou se o bloco não é um."""
    if not e_prompt(b): return []
    n = norm(b); return ['falta ' + t for t, r in (MAOS if 'em primeira pessoa' in n else PARTES) if not re.search(r, n)] + ['não podia ter ' + t for t, r in RUINS if re.search(r, n)]


if __name__ == '__main__':
    t = open(sys.argv[1], encoding='utf-8').read(); bl = [b for b in (re.findall(r'```\w*\n(.*?)```', t, re.S) or [t]) if e_prompt(b)]
    if not bl: sys.exit('nenhum prompt de imagem da cópia nesse arquivo')
    er = [e for b in bl for e in falta(b)]; print('\n'.join('- ' + e for e in er) or f'PASSOU: {len(bl)} prompt(s) com as {len(PARTES)} partes.'); sys.exit(bool(er))
