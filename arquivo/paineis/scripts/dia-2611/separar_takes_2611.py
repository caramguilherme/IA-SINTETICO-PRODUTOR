#!/usr/bin/env python3
"""nora80 a nora82 (26/11; copiado do separar_takes_2411.py do nora77 e do nora78). Antes: nora77 e nora78 (24/11): o aluno sobe todos os takes de uma vez na FusionZ e manda 1 montado só (os do Face no fim, T14/T15 no
nora77 e T10/T11 no nora78). Aqui eu acho o começo de cada take pelas palavras e gravo:
  - insta: o cortes-extra que tira os takes do Face do fim (o editar_simples_2311.py corta o resto pelos silêncios);
  - face: um montado novo, na ordem da versão do Face, e as palavras dele com o tempo deslocado, mais o cortes-extra das
    palavras que saem dentro de um take (o "money," do T04 no nora77).
Uso: python3 -I separar_takes_2611.py <montado.mp4> <palavras.json> <pasta> <noraNN>
04/12: o montado do Face sai pelo cortar_sincronizado.py (a boca no som); no INICIOS, "|" separa as formas aceitas de um começo.
"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..', 'ferramentas-painel', 'ferramentas'))
import cortar_sincronizado as CS  # noqa: E402  (04/12: a boca no som também no montado do Face)

MONT, PAL, OUT, NN = sys.argv[1:5]
ws = json.load(open(PAL, encoding='utf-8'))
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', MONT],
                           capture_output=True, text=True).stdout)

INICIOS = {
    'nora80': ['if your name', "there's a woman", "i don't know", 'the universe saw', 'but if you', 'st michael the', 'i can already', 'in seven minutes', 'now save this', 'if you did', 'but the universe', "that's why i left a", 'so tap my', 'if your name', "that's why i left you"],
    'nora81': ['if your name', "there's a woman", 'now this part', "i don't know", 'the universe saw', 'but if you', 'st michael the', 'i can already', 'in seven minutes', 'now save this', 'but it gets', 'but the universe', "that's why i left a", 'so tap my', 'if your name', "that's why i left you"],  # 26/11 ~21h15: as 2 frases de reinício
    # 27/11: o nora82, o nora83 e o nora84 são o pacote do nora81 (com as 2 frases de reinício; build_dia_2711.py)
    'nora82': ['if your name', "there's a woman", 'now this part', "i don't know", 'the universe saw', 'but if you', 'st michael the', 'i can already', 'in seven minutes', 'now save this', 'but it gets', 'but the universe', "that's why i left a", 'so tap my', 'if your name', "that's why i left you"],
    'nora83': ['if your name', "there's a woman", 'now this part', "i don't know", 'the universe saw', 'but if you', 'st michael the', 'i can already', 'in seven minutes', 'now save this', 'but it gets', 'but the universe', "that's why i left a", 'so tap my', 'if your name', "that's why i left you"],
    'nora84': ['if your name', "there's a woman", 'now this part', "i don't know", 'the universe saw', 'but if you', 'st michael the', 'i can already', 'in seven minutes', 'now save this', 'but it gets', 'but the universe', "that's why i left a", 'so tap my', 'if your name', "that's why i left you"],
    # 29/11: o nora85 com o pico no T02 (a Central juntou o "Now, this part matters." no mesmo take): 13 takes no Insta + 2 do Face
    'nora85': ['if your name', "you're about to", "i don't know", 'the universe saw', 'but if you', 'saint michael the', 'i can already', 'in seven minutes', 'now save this', 'but it gets', 'but the universe', "that's why i left a", 'so tap my', 'if your name', "that's why i left you"],
    # 30/11: o nora87, a cópia do v1 da astróloga (a carta mágica; build_dia_3011.py): 26 takes no Insta + 2 do Face
    'nora87': ['this is how', 'now that december', 'i was searching', 'she was teaching', 'and it was', 'i wrote about my', 'and i asked for my', 'so grab your', 'but a simple', 'she also teaches', "you won't write", 'for example universe', 'universe thank you', 'write it as', "sometimes you'll read", 'she says she', 'she even wrote', 'the letter puts', 'then at the', 'and you feel', 'this month i had', 'that is so good', "it's a magic letter", 'i just found', "and i'm going", "there's a quick", 'this is how', 'until then check'],
    # 29/11: o nora86 (a avatar nova, no hall de tijolo): a canela no copo + o pacote do nora81 (14 takes no Insta + 2 do Face)
    'nora86': ['put cinnamon in', "there's a woman", 'now this part', "i don't know", 'the universe saw', 'but if you', 'saint michael the', 'i can already', 'in seven minutes', 'now save this', 'but it gets', 'but the universe', "that's why i left a", 'so tap my', 'put cinnamon in', "that's why i left you"],
    # 02/12: a fase do gancho (nora90 a nora97; build_fase_gancho.py): o pacote do nora81 com o T01 novo (14 takes no Insta + o T15 do CTA
    # do comentário e o T16 do gancho de novo, nessa ordem). No nora90, o T09 começa em "an energy" (o Muse embolou o "In seven minutes",
    # cortado nas palavras) e o T10 em "that saved" (o "That" sai no cortes-extra do Insta)
    'nora90': ['if you keep', "there's a woman", 'now this part', "i don't know", 'the universe saw', 'but if you', 'st michael the', 'i can already', 'an energy of', 'save this video', 'but it gets', 'but the universe', "that's why i left a", 'so tap my', "that's why i left you", 'if you keep'],
    # 03/12: o nora91 (o T03 é o pedido "Now save this video…"; o Muse falou "Now pause, save", "brief pause" no T06 e trocou o começo do T07)
    'nora91': ["you're about to", "there's a woman", 'now save this', "i don't know", 'the universe saw', 'but if you', 'saint michael the', 'i can already', 'an energy of', 'then tap the', 'but it gets', 'but the universe', "that's why i left a", 'so follow me', "that's why i left you", "you're about to"],
    # 04/12: o noraaq01, o 1º aquecimento (build_aquecimento_0312.py): 4 takes no Insta + o T05 (o gancho de novo, só do Face)
    'noraaq01': ['aries leo and', "i don't know", 'picture waking up', 'follow me for', 'aries leo and'],
    # 04/12: o noraaq02 (Câncer, o pêndulo; build_aquecimento_0312.py): 4 takes no Insta + o T05 (o gancho de novo, só do Face).
    # Com "|", qualquer uma das formas serve (o Whisper pode escrever "there is" no lugar de "there's").
    'noraaq02': ["there's a cancer|there is a cancer", "you're the one|you are the one", 'picture finally sleeping',
                 'follow me so', "there's a cancer|there is a cancer"],
    # 08/12: o noraaq09 (Libra, Escorpião e Capricórnio, o papel; build_muse_0812.py): 4 takes no Insta + o T05 (o gancho de novo, só do Face)
    'noraaq09': ['libra', 'when', 'three cards are', 'follow me so', 'libra'],
    # 09/12: o noraaq04 (a carta de São Miguel; build_muse_0812.py): 4 takes no Insta + o T05 (o gancho de novo, só do Face)
    'noraaq04': ['saint michael is', 'he shows up', 'courage is not', 'follow me for', 'saint michael is'],
    # 11/12: o noraaq05 (o capítulo novo; build_muse_0812.py): 4 takes no Insta + o T05 (o gancho de novo, só do Face)
    'noraaq05': ['she has been', 'three cards hold', 'picture closing', 'follow me for', 'she has been'],
    # 09/12: o nora92 (a copy v2 do Muse, o pêndulo; build_muse_0812.py): 8 takes no Insta (T08 = o CTA do story) + o T09 (o pedido
    # de comentário), o T10 (o 1º comentário) e o T11 (o gancho de novo), só do Face. O T04 começa no "1111" (o norm tira os
    # algarismos): acha-se pelo "on a clock" e o começo vem do INI_ABS
    'nora92': ["there's a scorpio|there is a scorpio", 'the pendulum stopped', 'stay with me', 'on a clock', 'maybe you keep',
               'you do not need', 'picture putting', 'your first card', 'comment', 'the next part', "there's a scorpio|there is a scorpio"],
    # 10/12: o nora93 (a copy v2 do Muse, ajoelhada com São Miguel; build_muse_0812.py): 8 takes no Insta + o T09 (o pedido de comentário),
    # o T10 (o 1º comentário) e o T11 (o gancho de novo), só do Face. O T04 se acha pelo "on the clock" (o 11:11 em algarismos); o T06
    # começa em "just" (o Muse disse "There is not what these three believe yet," no lugar de "There is nothing to believe yet,": sai)
    'nora93': ['i am kneeling', 'three cards hold', 'give me a', 'on the clock', 'maybe you wake', 'just watch what',
               'imagine waking up', 'your first card', 'comment amen', 'the next part', 'i am kneeling'],
    # 11/12: o nora98 (o controle do Dia 2, o corpo A; build_muse_0812.py): 15 takes no Insta + o T16 (o gancho de novo), o T17 e o T18
    # (Insta) e o T19 e o T20 (Face). O Muse trocou o começo do T02 ("I made your turnaround is coming…"): o T02 começa no "the universe"
    'nora98': ['keep your mouth', 'i made your', 'in the coming', 'there is money', 'but if you turn', 'st michael the', 'the worst is',
               'the doors that', 'in the next', 'so send this', 'now save this', 'that will be your second', 'if you did',
               'but the universe is', "that's why i left a", 'keep your mouth', 'so tap my', 'because you could', 'comment',
               "that's why i left you"],
    'nora77': ['put cinnamon in', "there's a woman", "i don't know", 'the universe saw', 'but if you', 'st michael the',
               'i can already', 'in seven minutes', 'now save this', 'if you did', 'but the universe', "that's why i left a",
               'so tap my', 'if your name', "that's why i left you"],
    'nora78': ['put cinnamon in', "if you're tired", 'and still feeling', "i don't know", 'the hardest stretch', 'a message you',
               'sometimes a big', 'and because this new season opens differently for every woman, i left',
               'now pay attention', 'if your name', 'and because this new season opens differently for every woman, check'],
    # 13/12: o nora99, a Família no céu (a cópia 100% do m06 de 12/12; build_nora99.py): 32 takes no Insta + o T33 ao T35 do Face;
    # o vídeo inteiro numa mensagem ao Muse (o modelo do Vinicius B), em lotes de 6, juntado pela FusionZ
    'nora99': ['someone in your', "they're begging me", "don't move that", 'say nothing and', 'if this video', 'not every woman',
               'if your bank', 'the universe saw', 'the universe chose', 'your aura is', 'leaving this video',
               "you're about to experience", "you'll be in", 'something extremely', "this video didn't", 'and the man',
               "you're going to have|you're gonna have", "if there's any", 'and there will', 'really a lot', "you've been the",
               'now like this', "that's your second", 'comment', 'tomorrow when you', 'put your hand', 'today belongs',
               'i trust the', 'then look at', 'now pay attention', 'so follow me', 'because i left', 'someone you loved',
               'tell me below', 'so check the'],
}[NN]
ORDEM_FACE = {'nora80': [14, 2, 3, 4, 6, 7, 11, 15], 'nora81': [15, 2, 3, 4, 5, 7, 8, 12, 16], 'nora82': [15, 2, 3, 4, 5, 7, 8, 12, 16], 'nora83': [15, 2, 3, 4, 5, 7, 8, 12, 16], 'nora84': [15, 2, 3, 4, 5, 7, 8, 12, 16], 'nora85': [14, 2, 3, 4, 6, 7, 11, 15], 'nora86': [15, 2, 3, 4, 5, 7, 8, 12, 16], 'nora87': [27] + list(range(2, 26)) + [28], 'nora90': [16, 2, 3, 4, 5, 7, 8, 12, 15], 'nora91': [16, 2, 4, 5, 7, 8, 12, 15], 'noraaq01': [5, 2, 3, 4], 'noraaq02': [5, 2, 3, 4], 'noraaq09': [5, 2, 3, 4], 'noraaq04': [5, 2, 3, 4], 'noraaq05': [5, 2, 3, 4], 'nora92': [11, 2, 3, 4, 5, 6, 7, 9, 10], 'nora93': [11, 2, 3, 4, 5, 6, 7, 9, 10], 'nora98': [16, 2, 3, 6, 7, 8, 19, 14, 20], 'nora77': [14, 2, 3, 4, 6, 7, 11, 15], 'nora78': [10, 2, 3, 4, 5, 6, 7, 11], 'nora99': [33, 2, 4, 8, 9, 10, 13, 14, 15, 16, 21, 25, 26, 27, 28, 30, 34, 35]}[NN]
# palavras que saem dentro de um take do Face: (take, palavra)
TIRAR_FACE = {'nora77': [(4, 'money,')], 'nora78': [], 'nora80': [], 'nora81': [], 'nora82': [], 'nora83': [], 'nora84': [], 'nora85': [], 'nora86': [], 'nora87': [], 'nora90': [], 'nora91': [], 'noraaq01': [], 'noraaq02': [], 'noraaq09': [], 'noraaq04': [], 'noraaq05': [], 'nora92': [], 'nora93': [], 'nora98': [], 'nora99': []}[NN]  # 26/11: o "and money," sai pela energia do áudio (LICOES-ATIVAS 8.2)
N_INSTA = {'nora77': 13, 'nora78': 9, 'nora80': 13, 'nora81': 14, 'nora82': 14, 'nora83': 14, 'nora84': 14, 'nora85': 13, 'nora86': 14, 'nora87': 26, 'nora90': 14, 'nora91': 14, 'noraaq01': 4, 'noraaq02': 4, 'noraaq09': 4, 'noraaq04': 4, 'noraaq05': 4, 'nora92': 8, 'nora93': 8, 'nora98': 15, 'nora99': 32}[NN]
# take que o Muse gerou com uma frase a mais no fim: o take termina antes dela (27/11: o T15 do nora81 saiu com "Check the first comment below." depois do "be very careful.")
CORTA_FIM = {'nora81': {15: 'check the first comment'}}.get(NN, {})
# 29/11 (nora85): o fim de um take medido pela energia, quando a 1ª palavra do take seguinte vem colada na última deste no palavras.json
# (o "That's" do T12 marcado em 83,06 s cortava o "-dance" do "abundance" do T11 no Face)
FIM_ABS = {'nora85': {11: 83.45}, 'nora86': {15: 113.55},
           # nora87 (Face): o T23 termina em "It's the universe." (sai o "send it to whoever…") e o T25 em "…that phrase too." (sai o CTA do story)
           'nora87': {23: 174.60, 25: 191.22},  # nora86: o T15 repetiu "but you'll thank me forever" (113,72 a 114,80)
           # nora90 (Face): o T08 termina no silêncio depois do "open." (o "In seven minji of bents" embolado vem logo depois)
           # e o T15 termina no 1º "reading." (106,28): o Muse falou "Check the first comment below to get your reading." 2 vezes
           'nora90': {8: 55.85, 15: 106.40},
           # nora91: o T15 termina no "it." (106,36; o Whisper marcou o "You're" do T16 em 106,40)
           'nora91': {15: 106.45},
           # noraaq01: o T04 termina no corte para o T05 (28,16): a respiração do T05 começa em 28,12
           'noraaq01': {4: 28.16},
           # noraaq02: o T04 termina 0,12 s depois do "you." (a respiração do fim do T04 começa em 32,70)
           'noraaq02': {4: 32.60},
           # noraaq09: o T04 termina 0,06 s depois do "below." (pela energia, 26,98; depois vem um "hm" de 27,58 a 27,98)
           'noraaq09': {4: 27.04},
           # noraaq04: o T04 termina 0,06 s depois do "you." (pela energia, 24,66)
           'noraaq04': {4: 24.72},
           # noraaq05 (11/12): o T04 termina 0,08 s depois do "luck." (pela energia, 29,36)
           'noraaq05': {4: 29.44},
           # nora92: cada take termina 0,12 s depois da última palavra (pela energia); o T01, o T03 e o T06 seguiam mudos depois da fala,
           # com o pêndulo largado no tabuleiro ou fora da mão e a carta levantada (o Muse; regra 10.15): o fim mudo sai
           'nora92': {1: 7.22, 2: 15.30, 3: 20.56, 4: 29.54, 5: 35.26, 6: 43.72, 7: 49.95, 8: 57.66, 9: 63.56, 10: 69.10},
           # nora93 (10/12): cada take termina ~0,1 s depois da última palavra, pela energia (os suspiros e as respirações do Muse depois
           # da fala saem; REGRAS 10.14)
           'nora93': {1: 4.56, 2: 12.72, 3: 19.24, 4: 26.58, 5: 32.98, 6: 40.06, 7: 48.66, 8: 57.16, 9: 61.76, 10: 66.02},
           # nora98 (11/12): os fins pela energia (o T03 sem o "life" repetido; o T10 sem o "and confirm this energetic shift" repetido)
           'nora98': {1: 5.1, 2: 13.6, 3: 19.5, 4: 27.66, 5: 36.4, 6: 43.8, 7: 50.6, 8: 56.78, 9: 66.0, 10: 73.88, 11: 81.72, 12: 87.18, 13: 96.54, 14: 105.0, 15: 112.5, 16: 118.7, 17: 124.92, 18: 132.78, 19: 139.38, 20: 146.38}}.get(NN, {})
# 02/12 (nora90): o começo de um take medido pela energia, quando o Whisper marca a 1ª palavra cedo demais (o "If" do T16 em 108,38,
# em cima do 2º "reading." repetido do T15; a voz do T16 começa em 109,52)
# nora91: o T07 começa em "A season" (45,44; o Muse trocou "Saint Michael the Archangel sent a warning." por "Saint Michael, the victory
# and prosperity is approaching your life.") e a voz do T16 começa em 107,88
# noraaq01: o T02 começa no 1º quadro dele (7,96; sem o fim do T01) e o T05 na voz (29,34; antes, uma respiração de 1 s)
INI_ABS = {'nora90': {16: 109.40},
           # nora99 (Face): o take começa na emenda real, depois do fim do take anterior com o copo baixado (o CORTE_INSTA)
           'nora99': {4: 20.46, 8: 49.75, 14: 89.12, 15: 95.25, 28: 186.79, 30: 200.71, 34: 226.25, 35: 233.17}, 'nora91': {7: 45.44, 16: 107.80}, 'noraaq01': {2: 7.96, 5: 29.34},
           # noraaq02: o T05 começa na voz (33,68; antes, a respiração de 32,70 a 33,40)
           'noraaq02': {5: 33.68},
           # noraaq05: o T05 começa na voz (30,96; antes, uma respiração)
           'noraaq05': {5: 30.96},
           # noraaq09: os começos pela voz (o Whisper marcava cedo: o "Three" em 13,92 e o "Follow" em 21,86; a voz em 14,34 e 22,30)
           'noraaq09': {2: 5.36, 3: 14.28, 4: 22.24, 5: 28.30},
           # noraaq04: os começos pela voz (o "He" em 3,86, o "Courage" em 10,86, o "Follow" em 19,36 e o "Saint" do T05 em 26,16;
           # o Whisper marcava o "Follow" em 18,88)
           'noraaq04': {2: 3.80, 3: 10.80, 4: 19.30, 5: 26.10},
           # nora92: os começos pela voz (o Whisper marcava cedo: o "The" do T02 em 8,26, a voz em 8,83; o "Your" do T08 em 50,04, a voz em 51,05)
           'nora92': {1: 0.95, 2: 8.79, 3: 16.33, 4: 23.45, 5: 30.39, 6: 36.69, 7: 46.27, 8: 50.99, 9: 58.59, 10: 64.65, 11: 69.67},
           # nora93 (10/12): os começos pela voz (o Whisper marcava cedo; antes, as respirações e um suspiro de ~1 s no T03, que saem).
           # O T06 começa no "Just" (36,86): o começo errado do Muse fica fora
           'nora93': {1: 0.06, 2: 6.62, 3: 14.94, 4: 20.58, 5: 28.20, 6: 36.86, 7: 43.90, 8: 51.28, 9: 57.44, 10: 62.26, 11: 66.88},
           # nora98 (11/12): os começos pela energia; o T02 começa no "the universe" (8,92), sem o começo trocado pelo Muse
           'nora98': {1: 0.36, 2: 8.92, 3: 13.94, 4: 21.58, 5: 27.48, 6: 36.96, 7: 44.22, 8: 52.26, 9: 58.7, 10: 66.5, 11: 76.12, 12: 82.13, 13: 88.64, 14: 97.18, 15: 106.24, 16: 113.6, 17: 120.64, 18: 128.16, 19: 134.14, 20: 141.1}}.get(NN, {})
# trecho tirado de dentro de um take do Face, em segundos do montado (o T15 do nora85 veio com um resmungo do Muse entre o "reading." e o "Check")
CORTE_DENTRO = {'nora85': {15: [(110.92, 112.20)]},
                # nora86: o "and money," do T05 (pela energia: 28,10 a 28,64) e o "brief pause" que o Muse falou no T16 (117,82 a 118,30)
                'nora86': {5: [(28.07, 28.80)], 16: [(117.72, 118.55)]},
                # nora87: o "brief pause" que o Muse falou no T09 e no T10 e o "universe" fora do lugar no T11 ("asking for universe something"), pela energia
                'nora87': {9: [(66.02, 66.88)], 10: [(73.70, 74.62)], 11: [(80.38, 80.80)]},
                # nora90: o "and money," do T05, pela energia (o "th" do "faith" acaba em 26,06; o "prosperity" começa em 26,92)
                'nora90': {5: [(26.13, 26.86)]},
                # nora91: a data vencida do T04 ("before Thursday, December third,"; postado depois da 0h de quinta em NY) e o "and money," do T05
                'nora91': {4: [(23.12, 25.34)], 5: [(28.20, 29.16)]},
                # noraaq01: o suspiro do T03 entre o "it." e o "Your" (20,34 a 20,80, pela banda aguda; REGRAS 10.14)
                'noraaq01': {3: [(20.33, 20.83)]},
                # noraaq09: o "turn" repetido pelo Muse no T04 ("miss your turn turn and"; sai o 1º, entre as quedas de 23,89 e 24,19)
                'noraaq09': {4: [(23.89, 24.19)]},
                # noraaq04: a pausa de ~0,8 s do Muse no meio do T03, entre o "fear." (até 13,16) e o "It" (13,96); ficam ~0,15 s de cada lado
                'noraaq04': {3: [(13.30, 13.82)]},
                # nora98: o "saw your faith," repetido no T02 (10,62 a 11,94, pela energia) e o "Brief pause." que o Muse falou no T16
                'nora98': {2: [(10.62, 11.94)], 16: [(114.50, 115.42)]},
                # nora99: o "yet." repetido pelo Muse no fim do T25 (a 1ª, "yet,", acaba em 165,79; a 2ª vai de 166,86 a 167,06, pela energia)
                'nora99': {25: [(165.90, 167.12)]}}.get(NN, {})
# 13/12 (nora99): trechos tirados de dentro dos takes do Insta, em segundos do montado (as repetições do Muse, pela energia do áudio)
CORTE_INSTA = {'nora99': [(146.74, 147.66),   # T22: o "so you have morning." a mais (depois do "tomorrow morning")
                          (151.56, 153.26),   # T23/T24: o "That's your third seal." falado 2 vezes (sai a 2ª)
                          (165.90, 167.12),   # T25: o "yet." repetido
                          # o fim de 14 takes: depois da última palavra, o Muse fez a Nora baixar o copo e a mão (a pose fora da
                          # imagem), e o Whisper marcou a 1ª palavra do take seguinte 0,2 a 0,7 s antes da emenda; achados pela
                          # diferença de cada quadro contra a pose da imagem (sem voz dentro, pela energia)
                          (20.29, 20.46), (25.25, 25.50), (49.29, 49.75), (67.42, 68.12), (75.96, 76.31), (88.71, 89.12),
                          (94.42, 95.25), (113.33, 114.38), (118.29, 119.03), (147.83, 147.95), (185.67, 186.79),
                          (192.37, 192.59), (200.37, 200.71), (207.79, 208.37)]}.get(NN, [])



def norm(t):
    return re.sub(r"[^a-z' ]", '', t.lower().replace('’', "'"))


texto = [norm(w[0]) for w in ws]
achados, k = [], 0
for frase in INICIOS:
    alvos = [norm(f).split() for f in frase.split('|')]  # 04/12: "|" separa as formas aceitas
    while k < len(ws):
        alvo = next((a for a in alvos if texto[k:k + len(a)] == a), None)
        if alvo:
            achados.append(k); k += len(alvo); break
        k += 1
    else:
        sys.exit(f'não achei o começo: {frase!r} (achados até aqui: {len(achados)})')
ini = [ws[i][1] for i in achados]
fim_take = {}
for n, frase in CORTA_FIM.items():
    alvo = norm(frase).split(); lim = achados[n] if n < len(achados) else len(ws)
    for k in range(achados[n - 1], lim):
        if texto[k:k + len(alvo)] == alvo:
            fim_take[n] = ws[k][1] - 0.30; break
    else:
        sys.exit(f'não achei a frase a mais do T{n:02d}: {frase!r}')
print('começo de cada take (s):', ', '.join(f'T{n + 1:02d} {t:.2f}' for n, t in enumerate(ini)))


def faixa(n):
    """take n (1 a N) no montado: de ~0,15 s antes da 1ª palavra até ~0,15 s antes da 1ª palavra do take seguinte."""
    a = INI_ABS.get(n, max(0.0, ini[n - 1] - 0.15))
    b = (ini[n] - 0.15) if n < len(ini) else dur
    b = min(b, fim_take.get(n, b))
    b = FIM_ABS.get(n, b)
    return a, b


# insta: corta do começo do 1º take do Face até o fim
ins_extra = [[round(a, 3), round(b, 3)] for a, b in CORTE_INSTA] + [[round(faixa(N_INSTA + 1)[0], 3), round(dur, 3)]]
json.dump(ins_extra, open(os.path.join(OUT, f'cortes-extra-{NN}-insta.json'), 'w'))

# face: o montado na ordem do Face.
# 04/12: pelo cortar_sincronizado.py (cada corte num quadro inteiro, o áudio em WAV juntado à parte e o AAC feito uma vez só).
# Antes, cada pedaço saía com o AAC e o concat empurrava o som a cada emenda (LICOES, 04/12 ~12h).
tmp = os.path.join(OUT, 'face-trechos'); os.makedirs(tmp, exist_ok=True)
novas, extra_face, acc = [], [], 0.0
pedacos = []
for n in ORDEM_FACE:
    a, b = faixa(n)
    cortes = sorted(CORTE_DENTRO.get(n, []))
    for c1, c2 in cortes:
        pedacos.append((n, a, c1)); a = c2
    pedacos.append((n, a, b))
pedacos = [(n,) + CS.alinhar(MONT, a, b) for n, a, b in pedacos]
mf = os.path.join(OUT, f'{NN}-montado-FACE.mp4')
durs = CS.montar_base([{'src': MONT, 'a': a, 'b': b} for _, a, b in pedacos], mf, 1080, 1920, tmp)
for (n, a, b), d in zip(pedacos, durs):
    for w in ws:
        # 09/12 (noraaq04): a palavra que o Whisper marca um pouco antes do começo do take (o "Courage" em 10,68, a voz em 10,86;
        # o take em 10,80) entra com o começo no take; antes ela sumia das palavras e o editor cortava o trecho como silêncio
        if a <= w[1] < b or (w[1] < a and w[2] - a > 0.15):
            nw = [w[0], round(max(w[1], a) - a + acc, 3), round(min(w[2], b) - a + acc, 3)]
            novas.append(nw)
            for t, palavra in TIRAR_FACE:
                if t == n and norm(w[0]) == norm(palavra):
                    extra_face.append([round(nw[1] - 0.03, 3), round(nw[2] + 0.02, 3)])
    acc += d
json.dump(novas, open(os.path.join(OUT, f'palavras-{NN}-FACE.json'), 'w'), ensure_ascii=False)
json.dump(extra_face, open(os.path.join(OUT, f'cortes-extra-{NN}-face.json'), 'w'))
print('ok insta: cortar', ins_extra, '| face:', mf, f'{acc:.2f}s', 'ordem', ORDEM_FACE, 'tirar', extra_face)
