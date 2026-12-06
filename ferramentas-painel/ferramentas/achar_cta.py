#!/usr/bin/env python3
"""O começo do CTA na fala, onde a seta entra: a seta vermelha grande, embaixo à esquerda, apontando para a foto do perfil
(regra 12.3; tamanho 44, X -285 no Insta e -250 no Face, Y -400, pelo spec_simples_2311.py). Ela fica até o fim do vídeo.

Até 05/12, a seta entrava no "tap my profile picture" (o CTA padrão da 5.1, no Insta) ou no "Check the first comment" (o Face,
desde 24/11). Desde 06/12, do nora92 ao nora97, a fala é a copy da outra IA, que não diz "tap my profile picture" (o aluno, 06/12
~11h10: "2- A. Mas com a seta visivel apontando pra foto nos videos do insta"): a seta entra no começo do CTA dela.
  Insta: "The second part of this message is waiting in my Stories…" ou "Your first card already knows…"
  Face:  "The next part (of this message) is… in the first comment" ou "The rest of this message is waiting…" (o nora96)
Sem nenhuma dessas frases (o aquecimento, que não manda para o story), devolve None: sem seta.

Uso como módulo: achar_cta(words), com words = [(texto, ini, fim), ...]; devolve o ini da 1ª palavra do CTA, ou None.
Teste: python3 -I achar_cta.py (confere as falas da copy da outra IA, as antigas e os aquecimentos)."""

# na ordem de antes: o "tap my" primeiro, depois o "Check the", depois os CTAs da outra IA
FRASES = (
    ('tap', 'my'),
    ('check', 'the'),
    ('the', 'second', 'part', 'of'),
    ('your', 'first', 'card', 'already'),
    ('the', 'next', 'part'),
    ('the', 'rest', 'of', 'this'),
)


def _limpa(t):
    return ''.join(c for c in t.strip().lower() if c.isalpha() or c == "'")


def achar_cta(words):
    lw = [_limpa(w[0]) for w in words]
    for frase in FRASES:
        n = len(frase)
        for i in range(len(lw) - n + 1):
            if tuple(lw[i:i + n]) == frase:
                return words[i][1]
    return None


if __name__ == '__main__':
    def palavras(fala):  # 1 palavra por 0,3 s, como o palavras.json do Whisper
        return [(w, round(i * 0.3, 2), round(i * 0.3 + 0.25, 2)) for i, w in enumerate(fala.split())]

    def inicio(fala, cta):  # o tempo da 1ª palavra do CTA, contado na própria fala
        antes = fala[:fala.index(cta)].split()
        return round(len(antes) * 0.3, 2)

    corpo = "Love, abundance, peace, purpose. Which one matters most? Eleven eleven on the clock, two two two on a receipt."
    casos = [  # (nome, fala, o começo do CTA ou None)
        ('venda insta, "The second part"', corpo + " The second part of this message is waiting in my Stories. Go before it disappears.",
         'The second part'),
        ('venda insta, "Your first card"', corpo + " Your first card already knows. Pick three in my Stories.", 'Your first card'),
        ('venda face, "The next part of"', corpo + " Comment two two two below if you believe this message found you for a reason. "
         "The next part of this message is in the first comment. Go there now.", 'The next part'),
        ('venda face, "The next part is"', corpo + " Comment amen below if this message speaks to your hopes for twenty twenty-seven. "
         "The next part is waiting in the first comment. Go there now.", 'The next part'),
        ('venda face, "The rest of this"', corpo + " Comment yes below if you're ready to make room for a new chapter. "
         "The rest of this message is waiting in the first comment. Go there now.", 'The rest of'),
        ('o CTA padrão (5.1)', corpo + " Now pay attention: tap my profile picture and check my story.", 'tap my'),
        ('o Face antigo', corpo + " Check the first comment below to get your reading.", 'Check the'),
        ('aquecimento aq03', "After watching this video, don't say a word. Sometimes a song in the car brings back someone in heaven, "
         "and for a second, you feel her right beside you. Three cards hold a message for twenty twenty-seven; eleven eleven, "
         "two two two, or déjà vu may make you pause. Follow me for her next message, and leave a heart in the comments if you "
         "felt this one.", None),
        ('aquecimento aq09', "Libra Scorpio and Capricorn, pay close attention and don't you dare skip this video. When eleven "
         "eleven appears on the clock, two two two on a receipt, or déjà vu returns, pause. Three cards hold a message for twenty "
         "twenty-seven. Love, abundance, peace, or purpose, what would you like to change first? Follow me so you don't miss your "
         "turn, and comment the first letter of your name if you're one of these signs.", None),
    ]
    erros = 0
    for nome, fala, cta in casos:
        t = achar_cta(palavras(fala))
        esperado = None if cta is None else inicio(fala, cta)
        ok = t == esperado
        erros += not ok
        print(('ok  ' if ok else 'ERRO'), nome, '->', t, '(esperado', esperado, ')')
    raise SystemExit(1 if erros else 0)
