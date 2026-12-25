# As fontes do prompt do vídeo do hook (25/12/2026 ~15h11)

    python3 -I ferramentas-painel/conferir_fatos.py copy-ia/2026-12-25-chave-no-limao/PROMPT-HOOK.md --fontes copy-ia/2026-12-25-chave-no-limao/PROMPT-HOOK-VIDEO-FONTES.md --entre "<!-- HOOK-VIDEO: início -->" "<!-- HOOK-VIDEO: fim -->"

As 4 ações e a ordem são as do viral (o `COPY.md`, "O hook (0 a 8,6 s)": enfia a chave no limão; põe na tábua, pega o martelo e bate; leva até a geladeira e abre; põe na porta e fecha), com os tempos encolhidos de 8,6 para 8 s. O modelo e o bloco de som são os da skill `hooks-visuais`.

## regioes
pedido: OBRIGATÓRIO: USE O MODELO || OBRIGATÓRIO: USE A IMAGEM

## o modelo, a duração e o formato
doc: 1 video: 8s, vertical 9:16, one single continuous first-person shot, NO CUTS, silent.
fonte: .claude/skills/hooks-visuais/SKILL.md
trecho: o nome igual ao da lista do Flow do aluno: "Omni 1.2 Flash", no lugar do "Omni 1.1"
trecho: Omni, que aceita 4, 6, 8 e 10 segundos
trecho: vertical 9:16, one single video
pedido: 1 video, 8s

## as 4 ações, na ordem do viral (os tempos são o pedido: 8,6 s viram 8)
doc: 0.0-2.0s: Starts exactly on the attached image. Her right hand pushes the brass key straight down into the top of the lime until it stands up by itself, and lets go. Her left hand keeps holding the lime.
doc: 2.0-4.5s: The view tilts down. Her left hand sets the lime on the wooden cutting board and holds it still, with the key standing up. Her right hand picks up the hammer and taps the top of the key two times. The key goes a little deeper.
doc: 4.5-6.2s: Her right hand puts the hammer down and lifts the lime with the key in it. The view turns to the steel fridge on the right, and her left hand pulls the fridge door open. Cold white light inside, a few jars and bottles.
doc: 6.2-8.0s: Her right hand places the lime, key up, on a shelf of the open door and lets go. Her left hand closes the fridge door.
fonte: copy-ia/2026-12-25-chave-no-limao/COPY.md
trecho: enfia a chave no limão
trecho: põe na tábua, pega o martelo e bate na chave
trecho: leva até a geladeira e abre
trecho: põe na porta da geladeira e fecha
pedido: 0.0-2.0s, 2.0-4.5s, 4.5-6.2s, 6.2-8.0s

## o resto é o pedido, sem fato (o molde da skill hooks-visuais)
doc: OBRIGATÓRIO: USE A IMAGEM ANEXADA COMO FRAME INICIAL. O VÍDEO COMEÇA EXATAMENTE NELA.
doc: Point of view: the camera is the woman's own eyes. Only her two hands and forearms are visible, coming from the bottom of the frame, with short natural nails and the sleeves of a black knitted sweater down to the wrists. Her face, hair and body never appear. The same two hands, the same lime and the same key from start to end.
doc: Place: the same warm kitchen as in the attached image, wooden cabinets, light stone counter, steel fridge on the right.
doc: Style: filmed on a phone at eye height, natural small hand-held movement, real home, natural colours, no cinematic look, no slow motion, fast pace.
doc: FRAMING (VERY IMPORTANT): the hands and the lime are always large and in the centre of the frame, never cropped out.
doc: No text, words, letters, numbers, captions, subtitles, emojis or stickers appear anywhere in the image at any moment.
doc: AUDIO
doc: No dialogue, nobody speaks. Close-up ASMR sound only: the key pushing into the lime peel, the hammer tapping the metal key, the fridge door opening and closing, crisp and close to the microphone. No music, no captions, no voice.
doc: Depois de gerar, renomeie o vídeo para hook-visual.
fonte: copy-ia/2026-12-25-chave-no-limao/COPY.md
trecho: só as mãos dela, do ponto de vista dela, sem o rosto
