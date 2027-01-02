# A edição do nora107 (Gêmeos), passo a passo (01/01/2027 ~23h13; para qualquer conta do Claude)

**Espera:** o vídeo do app, que o aluno manda pelo Drive. **T** = uma pasta nova no scratchpad; os comandos rodam da raiz do projeto.
1. **Antes:** ler a skill `editar-video-nora` e o documento do Jean Lucas (a trava pede nas últimas 24 h), `checar_edicao.py` e `musicas/baixar.py`.
2. **Baixar:** `curl -sS -L -o T/app.mp4 "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"` e conferir com o `ffprobe`.
3. **Os cortes:** os 25 takes saem do app NESTA ordem: **1, 24, 25, 20, 21, 19, 18, 22, 11, 12, 10, 8, 16, 17, 15, 5, 7, 2, 14, 23, 4, 3, 9, 6, 13.** Achar o começo de cada um pela troca de imagem (`ffmpeg -i T/app.mp4 -vf "select='gt(scene,0.02)',showinfo" -an -f null -`) e conferir com a 1ª palavra de cada take na transcrição (AssemblyAI). Têm de dar 24 cortes.
4. **Pôr na ordem da copy:** `python3 -I ferramentas-painel/ferramentas/ordenar_cenas.py T/app.mp4 <24 cortes> 1,24,25,20,21,19,18,22,11,12,10,8,16,17,15,5,7,2,14,23,4,3,9,6,13 T/ordem.mp4`. Ele imprime onde cada take começa agora.
5. **A voz (no perfume, 1 pessoa comentou que ouviu vozes diferentes):** `python3 -I ferramentas-painel/ferramentas/igualar_voz.py T/ordem.mp4 <os cortes novos> T/voz.wav`, e juntar: `ffmpeg -i T/ordem.mp4 -i T/voz.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k T/app-na-ordem.mp4`. Medir de novo com `--so-medir`: todas perto de 195 Hz. Comparar também o volume e as palavras por segundo com o último postado. Cena feita no Flow: o `trocar_voz.py`.
6. **A música:** `python3 -I ferramentas-painel/ferramentas/musicas/esticar.py ferramentas-painel/ferramentas/musicas/11-musica-03.mp3 2 84 165 T/musica03-165.wav` (é a mesma do viral).
7. **O pedido:** copiar o `pedido-nora107.json` daqui para T, trocando `<TRABALHO>` pelo caminho de T. O 11:11 e o 222 aparecem em ~6,3 s, no "Keep your mouth shut": acertar pela fala do vídeo.
8. **A amostra:** `python3 -I ferramentas-painel/ferramentas/editar_preset.py T/pedido-nora107.json --amostra 0-10`, olhar 6 quadros (o estilo é o de sempre: a amostra é só para mim). **O vídeo inteiro,** sem o `--amostra`, em segundo plano (~6 min); o QA roda no fim. Contar os "2" do "222" e olhar as tiras.
9. **Entregar juntos:** o vídeo, `story-0101-gemeos.jpg` e os textos do `POSTAGEM-E-STORY.md` (legenda e fixado do Insta e do Face, o adesivo e os 2 links), lembrando o rótulo de IA.
10. **Registrar:** o pedido em `ferramentas-painel/ferramentas/specs/`, a `BIBLIOTECA-DE-TAKES.md`; depois do post, as 2 linhas na planilha, o Hub (`copies/nora107` e `dias/<dia>`) e o dashboard.

**As datas da fala:** valem até ~2h de Brasília de 02/01/2027 (ainda 1º de janeiro em Nova York). Passou disso **e o vídeo ainda não foi gerado**, trocar antes: "January 1st or 2nd" por "January 2nd or 3rd", e "before January 3rd" (3 vezes) por "before January 4th"; passar de novo no `conferir_copy.py`. Gerado e não postado: perguntar a ele.
