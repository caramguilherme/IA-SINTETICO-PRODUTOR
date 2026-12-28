# As fontes do prompt da edição para o Claude do th (27/12/2026)

O arquivo de conferência da regra 1.9b para o `PROMPT-EDITAR-IGUAL-AO-VIRAL.txt`. O texto é um pedido: não tem fato do histórico, conta, link nem número da Nora. Os números técnicos saem do nosso preset, da skill de edição e do documento do Jean Lucas.

## regioes
pedido: Você vai ser meu editor de vídeo. || FIM

## o que instalar
doc: Veja o que já tenho e o que falta: Python 3, ffmpeg com ffprobe, numpy, Pillow, opencv-python-headless, faster-whisper (transcrição grátis, roda aqui) e a fonte Montserrat (grátis, do Google Fonts). Me diga o que falta, de onde vem e o tamanho. Só instale depois do meu ok.
fonte: .claude/skills/editar-video-nora/referencias/instrucao-jean-lucas.md
trecho: **Python 3** (com pip) e as bibliotecas: `numpy`, `Pillow`, `opencv-python-headless`.

## a amostra
doc: Faça só os primeiros 10 segundos e me mostre um quadro do viral ao lado de um quadro do meu, no mesmo momento. Espere o meu ok. Se eu pedir mudança, faça outra amostra.
fonte: .claude/skills/editar-video-nora/referencias/instrucao-jean-lucas.md
trecho: me mostre um vídeo-teste de uns 10 s para eu aprovar antes de seguir

## o corte dos silêncios
doc: 3. Corte os silêncios. Comece por cortar só pausa acima de 0,30 segundo, com som abaixo de -30 dB, e deixe 60 ms de folga de cada lado. Se o ritmo do viral for outro, siga o dele. Depois de cortar, confira no áudio que nenhuma palavra perdeu o começo ou o fim.
fonte: .claude/skills/editar-video-nora/SKILL.md
trecho: | Sensibilidade | -30 dB |
trecho: | Só corta a partir de | 0,30 s |
trecho: | Margem de respiro | 60 ms |
pedido: 3

## a emenda sem atraso
doc: 4. A boca tem que bater com a voz até o último segundo. Corte em quadros exatos, com o áudio em WAV, e só gere o arquivo final no fim. Não junte pedaços com "-c copy", porque o atraso soma a cada corte.
fonte: .claude/skills/editar-video-nora/SKILL.md
trecho: Nunca juntar trechos com vídeo e AAC pelo `concat -c copy`: tira o som da boca (04/12).
pedido: 4

## a música
doc: 6. Música baixa, em torno de -15 dB, sem atrapalhar a voz. Se eu não mandar música ou efeito de som, me diga qual o viral usa e em que momento, e eu mando o arquivo.
fonte: ferramentas-painel/ferramentas/presets/nora.json
trecho: "volume_db": -15
pedido: 6

## a saída
doc: 7. Saída em MP4, vertical, 1080x1920, com os mesmos quadros por segundo do meu vídeo e boa qualidade (H.264, crf 17).
fonte: ferramentas-painel/ferramentas/presets/nora.json
trecho: "tela": {"largura": 1080, "altura": 1920, "fps": 24}
trecho: "crf": 17
pedido: 7, H.264, MP4

## o aviso de tempo
doc: - Um vídeo por vez. Se for demorar mais de 5 minutos, me avise antes.
fonte: .claude/skills/editar-video-nora/referencias/instrucao-jean-lucas.md
trecho: Dê uma estimativa de tempo antes de qualquer tarefa que passe de uns 5 minutos.
