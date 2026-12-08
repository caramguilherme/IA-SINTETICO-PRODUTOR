# A copy que mais se repete nas minerações de 17/11 a 05/12 (08/12/2026)

**O pedido do aluno (08/12):** "Sobre a copy do Nora 81, não é mais fácil você olhar todas os vídeos que eu te mandei ultimamente das minerações e pegar as copies que mais se repetem e usar elas… nas últimas 2-3 semanas, eu acho que faz mais sentido." A copy daqui é a do **controle do Dia 2** (o `nora98`, a copy de ameaça contra a copy do Muse do `nora93`, no plano do Muse de 08/12).

## De onde vêm os números
- As transcrições inteiras das 8 minerações e lotes de 16/11 a 05/12 (`TRANSCRICOES/`: 16/11, 17/11 da claire_mayaus, 20/11, 23/11, 26/11, 29/11, 03/12 e 05/12), lidas pelo `analise/parse_min.py` (o `analise/min.json`).
- **Os grupos** (`analise/cluster2.py`, a saída em `analise/clusters-0.80.txt`): o corpo de cada vídeo (da 40ª palavra em diante, para a abertura não pesar) comparado com o de todos os outros da mesma língua; 2 vídeos ficam no mesmo grupo com 80% ou mais de semelhança.
- **Os elementos** (`analise/elementos.py` → `elementos.txt`): em quantos vídeos falados de venda (mais de 150 palavras) aparece cada peça da copy, em inglês e em espanhol.
- **As frases** (`analise/beats.py` → `beats.txt` e `analise/variantes.py` → `variantes.txt`): para cada frase do corpo, em quantas versões dele ela aparece e qual forma se repete mais.

## 1. O corpo que mais se repete: o "corpo A" (o corpo da maioria)
- **É o maior grupo: 23 vídeos com 80% ou mais do corpo igual.** O 2º grupo tem 7 vídeos; o 3º, 6 (em espanhol); o das letras do nome, 5.
- **As datas dos 23:** 3 de 17/11 (a claire_mayaus), 11 de 23/11, 5 de 26/11, 3 de 29/11 e 1 de 05/12. **9 dos 23 são de 26/11 a 05/12**, as 2 últimas semanas.
- **O vídeo do meio do grupo** (o que mais se parece com todos) é o v2 da claire_mayaus de 17/11.
- **As aberturas dos 23:** 13 abrem com "Keep your mouth shut" (10 com "…if this video showed up for you…" e 3 com "…on November […], something very important is going to happen"); 4 com 3 signos e "pay very close attention, don't you dare scroll past this" (26/11); 3 com "There is a woman lying down with her phone in her hand" (23/11 e 29/11); 3 com um ritual (a planta, a calcinha no congelador, o uísque no sal, de 23/11). **O corpo é o mesmo; a abertura muda.**
- **Contando as versões que trocam mais palavras** (a lista do `beats.py`: os 23 menos 1 e mais 9 parecidos), são 31 vídeos com esse corpo.

## 2. As peças da copy nas 3 e nas 2 últimas semanas
| A peça | 3 semanas (17/11 a 05/12): 130 vídeos | 2 semanas (26/11 a 05/12): 66 vídeos |
|---|---|---|
| o pedido de comentário | 121 (93%) | 64 (97%) |
| os selos (salvar, 2 toques) | 110 (85%) | 63 (95%) |
| mandar o vídeo para você mesma | 101 (78%) | 56 (85%) |
| a ameaça (dar as costas, pular, ignorar) | 86 (66%) | 47 (71%) |
| os 7 minutos | 69 (53%) | 36 (55%) |
| as correntes da escassez | 68 (52%) | 33 (50%) |
| São Miguel | 64 (49%) | 34 (52%) |
| a notícia de amanhã a tal hora | 62 (48%) | 34 (52%) |
| o "keep your mouth shut" / "no digas" | 60 (46%) | 34 (52%) |
| a virada da frequência | 53 (41%) | 27 (41%) |
| o universo viu a sua fé | 52 (40%) | 24 (36%) |
| a leitura rápida que revela se você é uma delas | 51 (39%) | 21 (32%) |
| a mulher deitada com o celular | 19 (15%) | 11 (17%) |
| o parente no céu | 16 (12%) | 15 (23%) |
| o "I know it sounds ridiculous" | 15 (12%) | 3 (5%) |
| **as letras do nome** | **9 (7%)** | **4 (6%)** |
| a loteria | 8 (6%) | 8 (12%) |

**O que isso diz do nora81:** o pacote do nora81 era "as letras + o corpo da maioria + as 2 frases de reinício" (`BIBLIOTECA-DE-TAKES.md`). O corpo é o que mais se repete, mas **as letras do nome estão em 9 dos 130 (7%)**: a abertura do nora81 não é a da maioria. O aluno tem razão: o controle usa o corpo A com a abertura que mais se repete nele, o "Keep your mouth shut".

## 3. A copy do controle, frase por frase (a forma que mais se repete de cada frase)
O número é quantas das 30 outras versões do corpo A têm a frase parecida (60% ou mais; `beats.txt`) e, entre parênteses, a forma escolhida (`variantes.txt`). As trocas são só as das nossas regras, uma por uma, no fim.

1. "Keep your mouth shut. If this video showed up for you today, don't tell anyone what's about to happen." (a abertura de 13 dos 23; o "today" no lugar da data, como no 23/11 m09, m16 e m23)
2. "I don't know your name or what you did, but the universe saw your faith. A major turnaround is coming your way." (23 de 30)
3. "In the coming days, something very unusual is going to start happening in your life." (19 de 30; a forma mais repetida, 6)
4. "There is money and prosperity and someone incredibly wonderful about to show up unexpectedly." (21 de 30; a forma mais repetida, 10)
5. "But if you turn your back on this message, the blessings will turn their backs on you too. So take this seriously." (24 e 23 de 30)
6. "Saint Michael the Archangel has sent a warning. A season of victory and prosperity is coming into your life." (23 e 24 de 30; "a season…coming into your life", 6)
7. "The worst is finally over. I can already see the chains that kept you trapped in scarcity breaking apart." (24 e 25 de 30)
8. "The doors that wouldn't open for you are finally going to start opening." (15 de 30)
9. "In the next seven minutes, a powerful energy of abundance will wash over you and stay for the rest of your life." (24 de 30)
10. "So send this video to yourself right now, because in seven minutes, you're going to come back and confirm this energetic shift." (26 de 30)
11. "Now save this video, because that will be your first seal. Double tap quickly on the screen." (28 e 28 de 30)
12. "That will be your second seal. Comment two two two so I can see that you did everything." (o 2º selo, 22 de 30; o pedido de comentário, 17 de 30; nas 6 formas mais comuns dele, o "222" está em 6 vídeos, o "amen" em 3, contando o de referência, e o "I believe" em 1)
13. "If you did everything right, tomorrow at eleven you're going to receive incredibly good news confirming the start of this new phase." (15 de 30)
14. "But the universe is warning me this shift will only happen to people whose energy is aligned with the frequency of abundance." (24 de 30)
15. "That's why I left a quick, free reading in my stories that will reveal if you're one of them." (26 de 30)
16. "So tap my profile picture down below and go check it out right now." (12 de 30; a forma mais repetida, 4)
17. "Because you could be one step away from living everything you've ever dreamed of." (24 de 30)

**No Face (regra 4.1: sem a ameaça, os selos, o "mande para você", o dinheiro, os 7 minutos e o "amanhã às tal hora"; como no nora77-FACE):** o T01 gerado de novo (4.2), as frases 2, 3, 6, 7 e 8, o pedido de comentário sem troca ("Comment seven seven seven below if you feel this message was meant for you.", 4.1 de 04/12), a 14 e o fim no 1º comentário ("That's why I left you a quick, free reading. Check the first comment below right now.", 4.3). O "prosperity", o "scarcity" e o "abundance" ficam, como no nora77-FACE: é o teste da 4.8, não regra.

## 4. As trocas mínimas, e por quê
- **Sem data (3.9):** "on Tuesday November 17th" → "today" (a forma do 23/11 m09).
- **A abertura curta antes da vírgula (10.13b):** "There is money, prosperity, and someone…" abriria com "There is money," → "money and prosperity and".
- **Até 22 palavras por take (3.3):** a frase 2 ficou em 2 frases (sem o "and"); a 9 perdeu o "with you" ("stay for the rest of your life"); a 10 perdeu o "for yourself" do fim; a 14 perdeu o "that", o "the" antes de "people", o "properly" e o "universe's" (de 26 para 22 palavras).
- **O Muse lê o que está escrito:** "St." → "Saint"; "11 a.m." → "eleven"; "222" → "two two two".
- **O "free" (2.2):** só no sentido verdadeiro, "a quick, free reading", como na maioria (26 de 30).
- **O que ficou fora:** a data (3.9) e as letras do nome (7%).
