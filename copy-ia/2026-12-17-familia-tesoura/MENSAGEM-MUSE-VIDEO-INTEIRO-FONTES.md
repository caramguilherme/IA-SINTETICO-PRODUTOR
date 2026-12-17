# As fontes da mensagem do vídeo inteiro ao Muse (regra 1.9b; 17/12/2026)

O texto entre os marcadores COLAR de `MENSAGEM-MUSE-VIDEO-INTEIRO.md`. O pedido (o que eu peço ao Muse) vem do jeito do Wendell Vieira (`CONTATOS-ALUNOS.md`, 17/12 ~15h10) e do limite de 6 clipes por mensagem (`BIBLIOTECA-DE-TAKES.md`, o nora99); a voz e as 30 falas saem inteiras do gerador (a voz do `voz_consistencia.py`; as falas do `TAKES-GS-FOCUS-HUB.txt`, a fala do m03 de 16/12, 100% igual, com as datas de 17/12).

A conferência:

    python3 -I ferramentas-painel/conferir_fatos.py copy-ia/2026-12-17-familia-tesoura/MENSAGEM-MUSE-VIDEO-INTEIRO.md --fontes copy-ia/2026-12-17-familia-tesoura/MENSAGEM-MUSE-VIDEO-INTEIRO-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## regioes
pedido: I am attaching 1 photo. || VOICE (the same in every clip)
gerado: VOICE (the same in every clip) || FIM || ferramentas-painel/muse/build_video_inteiro.py (a voz do voz_consistencia.py e as 30 falas do TAKES-GS-FOCUS-HUB.txt, iguais)

## o pedido, a 1ª linha
doc: I am attaching 1 photo. Make 1 complete talking video of the woman in this photo: 30 clips of 10 seconds each, one clip for each line below, in this order. When all 30 clips are ready, join them in order with straight cuts into 1 final vertical 9:16 video and send me the final file.
pedido: 1, 30, 10, 9:16
nota: 30 = as 30 linhas do TAKES-GS-FOCUS-HUB.txt; 10 s por clipe e juntar no fim, o jeito do Wendell (`CONTATOS-ALUNOS.md`, 17/12 ~15h10); 9:16, o vertical do Reels.

## o pedido, os 6 por mensagem
doc: If you can only make 6 clips per message, make them in order and I will reply "continue" until all 30 are done; then join them all into the final video.
pedido: 6, 30
fonte: BIBLIOTECA-DE-TAKES.md
trecho: "A ferramenta de vídeo só permite gerar 6 clipes por mensagem"
