# As fontes do vídeo da geladeira (25/12/2026 ~21h54)

    python3 -I ferramentas-painel/conferir_fatos.py copy-ia/2026-12-25-chave-no-limao/PROMPT-HOOK.md --fontes copy-ia/2026-12-25-chave-no-limao/PROMPT-GELADEIRA-VIDEO-FONTES.md --entre "<!-- GELADEIRA-VIDEO: início -->" "<!-- GELADEIRA-VIDEO: fim -->"

## regioes
pedido: OBRIGATÓRIO: USE O MODELO || OBRIGATÓRIO: USE A IMAGEM

## o modelo, a duração e o formato
doc: 1 video: 4s, vertical 9:16, one single continuous first-person shot, NO CUTS, silent.
fonte: .claude/skills/hooks-visuais/SKILL.md
trecho: Omni, que aceita 4, 6, 8 e 10 segundos
trecho: vertical 9:16, one single video
pedido: 1 video, 4s

## as ações, na ordem do viral
doc: THE DOORS (VERY IMPORTANT): only the LEFT door moves, and only because her left hand is holding its handle. Her left hand never lets go of that handle, from the first frame to the last. The RIGHT door stays closed and still during the whole video. No door ever moves by itself.
doc: 0.0-1.2s: Starts exactly on the attached image. Her left hand pulls the handle and opens the left door towards the left. Behind it, cold white light, glass shelves, a few jars and bottles.
doc: 1.2-2.8s: Her right hand puts the lime, key up, on the clear plastic shelf on the inside of the open left door, and lets go. The lime stays there with the key standing up.
doc: 2.8-4.0s: Her right hand moves away. Her left hand, still on the handle, pushes the left door closed. The video ends with both doors closed and her left hand on the handle.
fonte: copy-ia/2026-12-25-chave-no-limao/COPY.md
trecho: a mão esquerda já no puxador da porta da esquerda
trecho: ela puxa a porta da esquerda
trecho: põe o limão, com a chave para cima, na prateleira de plástico da própria porta
trecho: empurra a porta com a mão esquerda até fechar
trecho: A porta da direita fica fechada o tempo todo.
trecho: luz branca fria, prateleiras de vidro, potes e garrafas
pedido: 0.0-1.2s, 1.2-2.8s, 2.8-4.0s

## o resto é o pedido, sem fato (o molde da skill hooks-visuais)
doc: OBRIGATÓRIO: USE A IMAGEM ANEXADA COMO FRAME INICIAL. O VÍDEO COMEÇA EXATAMENTE NELA.
doc: Point of view: the camera is the woman's own eyes. Only her two hands and forearms are visible, with short natural nails and the sleeves of a black knitted sweater down to the wrists. Nothing else of her is in the shot. The same two hands, the same lime and the same key from start to end.
doc: Place: the same warm kitchen as in the attached image, wooden cabinets, steel fridge with two upper doors.
doc: Style: filmed on a phone at eye height, natural small hand-held movement, real home, natural colours, no cinematic look, no slow motion, fast pace.
doc: No text, words, letters, numbers, captions, logos, emojis or stickers appear anywhere in the image at any moment.
doc: AUDIO
doc: No dialogue, nobody speaks. Close-up ASMR sound only: the fridge door opening, the bottles in the door clinking, the lime touching the plastic shelf, the door closing with a soft thud, crisp and close to the microphone. No music, no captions, no voice.
doc: Depois de gerar, renomeie o vídeo para hook-geladeira.
fonte: copy-ia/2026-12-25-chave-no-limao/COPY.md
trecho: só as mãos dela, do ponto de vista dela, sem o rosto
