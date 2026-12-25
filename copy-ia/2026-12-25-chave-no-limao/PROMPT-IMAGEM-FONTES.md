# As fontes do prompt da imagem da fala (25/12/2026)

O arquivo de conferência da regra 1.9b. Os fatos são a pose, os objetos e a roupa do viral; o resto é o pedido da imagem.

    python3 -I ferramentas-painel/conferir_fatos.py copy-ia/2026-12-25-chave-no-limao/PROMPT-IMAGEM.md --fontes copy-ia/2026-12-25-chave-no-limao/PROMPT-IMAGEM-FONTES.md --entre "<!-- IMAGEM: início -->" "<!-- IMAGEM: fim -->"

## regioes
pedido: *Todas as partes do corpo visíveis || FIM

## o formato e as 2 imagens
doc: Gere uma foto só, vertical 9:16. A primeira imagem é a folha da minha modelo: várias vistas da mesma mulher. Não reproduza a folha nem os quadros dela. A segunda imagem é a cozinha de referência, e a silhueta cinza marca só o lugar, o tamanho e a posição do corpo. Troque a silhueta inteira por essa mulher, sem sobrar nada cinza, e mantenha a cozinha, a iluminação, o enquadramento e os objetos exatamente como estão na referência.
fonte: .claude/skills/prompt-nano-banana/SKILL.md
trecho: foto vertical 9:16 de celular, rosto fiel à foto de referência

## a pose e os objetos
doc: Pose: ela está debruçada na bancada de mármore branco, com os antebraços apoiados, bem perto da câmera, com o rosto na altura da lente. Olha direto para a câmera, séria, com a boca fechada. A mão direita dela, do lado esquerdo da foto, aponta o dedo indicador para a câmera, perto da lente. A mão esquerda dela, do lado direito da foto, segura o limão verde com a chave dourada enfiada em cima, no mesmo lugar e no mesmo tamanho da referência, com os dedos em volta do limão. A tábua de madeira e o martelo continuam na bancada, na frente dela.
fonte: copy-ia/2026-12-25-chave-no-limao/COPY.md
trecho: debruçada na bancada de mármore branco, o limão com a chave na mão esquerda, a direita apontando para a câmera o tempo todo; séria; a câmera parada; a tábua e o martelo na frente.

## a roupa
doc: Mantenha o corpo original da minha modelo, suas proporções físicas, o rosto e o cabelo, e vista ela com esta roupa: suéter preto de tricô, de gola alta e manga comprida até o punho. Use a expressão neutra do retrato de frente da folha.
fonte: copy-ia/2026-12-25-chave-no-limao/COPY.md
trecho: suéter preto de tricô, gola alta, manga comprida
