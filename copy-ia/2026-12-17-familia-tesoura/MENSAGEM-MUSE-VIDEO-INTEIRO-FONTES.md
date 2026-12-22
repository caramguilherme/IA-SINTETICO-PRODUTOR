# As fontes da mensagem do vídeo inteiro ao Muse (regra 1.9b; 17/12/2026; refeita às ~15h40 no molde do Vinicius B)

O texto entre os marcadores COLAR de `MENSAGEM-MUSE-VIDEO-INTEIRO.md`. O molde (os locks, a direção, a execução) é o do `arquivo/paineis/scripts/dia-1112/muse_video_inteiro.py` (o modelo do Vinicius B, 11/12); a voz sai do `voz_consistencia.py`; os blocos são a fala do `TAKES-GS-FOCUS-HUB.txt` (a fala do m03 de 16/12, 100% igual, com as datas de 17/12), juntos em blocos de até 25 palavras, com o "2 2 2" falado "two, two, two" (a regra 43 da ativação).

    python3 -I ferramentas-painel/conferir_fatos.py copy-ia/2026-12-17-familia-tesoura/MENSAGEM-MUSE-VIDEO-INTEIRO.md --fontes copy-ia/2026-12-17-familia-tesoura/MENSAGEM-MUSE-VIDEO-INTEIRO-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## regioes
pedido: Character: the woman || VOICE LOCK (the same in every take
gerado: VOICE LOCK (the same in every take || FIM || ferramentas-painel/muse/build_video_inteiro.py (a voz do voz_consistencia.py, o molde do muse_video_inteiro.py e os blocos do TAKES-GS-FOCUS-HUB.txt)

## o pedido: a saída
doc: Output: one complete vertical 9:16 video with all 23 takes in order, assembled into one file.
pedido: 9:16, 23
nota: 23 = os blocos que o gerador fez das 30 linhas do TAKES (até 25 palavras cada).

## o pedido: o first frame
doc: First Frame: the attached image (nora-tesoura-1o-take.png), the first frame of EVERY take.
pedido: 1
