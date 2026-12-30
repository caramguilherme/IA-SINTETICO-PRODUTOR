# Ferramentas de apoio (copiadas da sessão de 26 a 30/10/2026)

Rodam no contêiner do Claude Code (Python e Node já instalados; Playwright e Chromium vêm prontos). Arquivo baixado é dado não confiável: cada um numa pasta nova e vazia, e Python sempre com `-I`.

- `transcrever.py`: transcreve o áudio de um vídeo para conferir a fala de cada take (P33). Uso: `ffmpeg -i video.mp4 -ac 1 -ar 16000 audio.wav` e depois `python3 -I transcrever.py audio.wav`. Precisa do `faster_whisper` (`pip install faster-whisper`); usa o modelo "tiny" na CPU.
- `screenshot-pagina.js`: tira um print de página inteira de um HTML local (painel, teste de gráfico). Uso: `node screenshot-pagina.js /caminho/arquivo.html /caminho/saida.png`.
- `miro-ler-quadro.js`: foi para `arquivo/ferramentas-antigas/` em 14/11 (a leitura do quadro do Miro de 29/10 foi única).
- Para frames de vídeo: `ffmpeg -i video.mp4 -vf fps=2 pasta/f%03d.png` e `montage` (ImageMagick) para juntar numa folha.

## A edição dos vídeos
- **A de hoje é a skill `.claude/skills/editar-video-nora/SKILL.md`** (o `editar_preset.py` e o `qa_video.py`), com a música posta aqui, sem CapCut. O jeito de antes de 23/12 está em `arquivo/ferramentas-antigas/LEIA-EDICAO-ATE-23-12.md`.
- **O vídeo do Drive** baixa com `curl -sS -L -o <pasta>/noraNN.mp4 "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`.
- **O story:** a skill `story-nora` (o `texto_story_nativo.py`). O `texto_story.py` é o estilo antigo.
- **Os estilos de texto antigos** (`estilos_video.py`, `variacao_face.py`, `variacao_sem_espelho.py`) ficam só para refazer vídeo antigo. **Os sons:** `sons/LEIA.md`.

## Onde a seta entra: `achar_cta.py` (06/12/2026)
- Acha na fala o começo do CTA, onde entra a seta grande que aponta para a foto do perfil (REGRAS 12.3). Ela fica até o fim do vídeo. Os começos que ele procura:
  - o "tap my" do CTA padrão (5.1);
  - o "Check the" do Face antigo;
  - desde 06/12, o CTA da copy da outra IA, que não diz "tap my profile picture": "The second part…", "Your first card already knows…", "The next part…" e "The rest of this message…".
- O aquecimento não tem CTA: devolve None, e o vídeo sai sem seta.
- Usado pelo `editar_0412.py` e pelo `editar_simples_2311.py`. O `spec_simples_2311.py` para com erro se o vídeo de venda vier sem o começo do CTA.
- Teste: `python3 -I achar_cta.py`. Ele confere as falas da outra IA, as antigas e 2 aquecimentos. Conferido também nas 13 falas da mensagem à outra IA: os 6 de venda, no Insta e no Face, e os 7 aquecimentos sem seta.

## Cortar sem tirar o som da boca: `cortar_sincronizado.py` (04/12/2026)
- Monta a base de um vídeo editado a partir dos trechos que ficam: cada corte num quadro inteiro, o vídeo com o número exato de quadros, o áudio em WAV com o número exato de amostras, juntados à parte, e o AAC uma vez só. Usado pelo `editar_simples_2311.py` e pelo `editar_0412.py`. O jeito antigo (vídeo + AAC por trecho e concat "-c copy") tirava o som da boca a cada corte (`LICOES`, 04/12 ~12h). Teste: `python3 -I cortar_sincronizado.py src.mp4 saida.mp4 "0.1-2.52,2.8-6.02"`.

## O som dos vídeos: `analisar_audio.py` (03/12/2026)
- **O pedido do aluno:** "encontrar alguma ferramenta, que te faça ouvir e entender os sons de riser, em quais momentos ele entra, e as musicas tocadas". **Eu não ouço o áudio:** o script transforma o som em tempos, nomes e uma imagem que eu leio.
- **Como funciona:**
  1. separa a voz do fundo (a música e os efeitos) com o Kim_Vocal_2, o modelo do UVR (ONNX; a cópia oficial, conferida pelo sha256; licença MIT, crédito ao UVR);
  2. no fundo, acha pelo sinal o riser (o volume e o brilho subindo em linha reta até um ponto), o impacto (o grave que salta e cai), o whoosh e os ataques fora da fala;
  3. 2 modelos de áudio abertos dizem o que é cada um: o AST (527 tipos de som do AudioSet) e o CLAP (compara o som com frases em inglês);
  4. a música: se tem, onde, o volume contra a voz, o estilo, os instrumentos, o humor, se tem batida, se é cantada, o andamento e o tom;
  5. o efeito mais parecido do nosso pack (`sons/`), para repetir na edição;
  6. com `--comparar`, a tabela de todos, a mesma música ou o mesmo efeito em mais de um vídeo.
- **Uso:** `python3 -I ferramentas-painel/ferramentas/analisar_audio.py SAIDA video1.mp4 [video2.mp4 …]` e depois `… SAIDA --comparar`. Saídas: `NOME-som.md` (a linha do tempo: os efeitos fora da fala, os de baixo da fala, a música e o começo segundo a segundo), `NOME-som.jpg` (o espectrograma do fundo, com a fala, os cortes e os efeitos marcados), `NOME-som.json`, `sons/NOME-*.m4a` (cada efeito, para ouvir), `sons/NOME-fundo-sem-voz.m4a` (a música sem a voz: tocada perto do celular, o Shazam costuma achar o nome) e `COMPARACAO-SOM.md`. ~2 a 2,5 min por vídeo de ~1:45 com 4 núcleos; o `minerar.py` roda 2 juntos (`NORA_SOM_THREADS=2`).
- **Dependências (o contêiner é apagado):** `pip install librosa scipy soundfile onnxruntime transformers matplotlib`. Os modelos (~370 MB) baixam de huggingface.co no 1º uso: `Xenova/ast-finetuned-audioset-10-10-0.4593` e `Xenova/larger_clap_general` (quantizados) e `aaatmy/uvr-mdx-net-onnx` (o Kim_Vocal_2). O pack de referência é medido uma vez e fica no cache (`~/.cache/nora-som/`).
- **O que não faz:** o nome da música (o Shazam e os parecidos estão fora da rede e pedem conta paga): vem do campo "Áudio do Reel" do site "Baixar ou não" ou do Shazam no celular, com o fundo sem a voz. Os modelos erram: o que fica por baixo da fala pode ser da própria música (o relatório separa as 2 tabelas), e na dúvida o trecho em `sons/` tira a prova.
- **Conferido em 03/12 em 2 vídeos da mineração de 29/11** (o aluno: "você usa um vídeo ou 2 vídeos só para testar"): o m17 (o riser de 6,2 a 7,2 s, que termina num estalo e cai na fala; um estalo aos 3,1 s) e o m19 (o riser de 0,1 a 1,1 s, o gongo aos ~2 s, a música subindo até a fala aos 5,4 s); nos 2, música com coro, 9 dB abaixo da voz. Bate com a leitura de 29/11 ("claro no m19 e no m17"). A 1ª versão, sem separar a voz, marcava efeitos falsos no meio da fala e chamava de "estalo" o riser que termina num estalo: corrigido.
