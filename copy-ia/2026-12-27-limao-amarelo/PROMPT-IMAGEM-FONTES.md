# As fontes do prompt da imagem da fala (27/12/2026)

O arquivo de conferência da regra 1.9b. Os fatos são a pose, os objetos e a roupa do viral; o resto é o pedido da imagem.

    python3 -I ferramentas-painel/conferir_fatos.py copy-ia/2026-12-27-limao-amarelo/PROMPT-IMAGEM.md --fontes copy-ia/2026-12-27-limao-amarelo/PROMPT-IMAGEM-FONTES.md --entre "<!-- IMAGEM: início -->" "<!-- IMAGEM: fim -->"

## regioes
pedido: *Todas as partes do corpo visíveis || FIM

## o formato e as 2 imagens
doc: Gere uma foto só, vertical 9:16. A primeira imagem é a folha da minha modelo: várias vistas da mesma mulher. Não reproduza a folha nem os quadros dela. Coloque essa mulher no mesmo ambiente da segunda imagem, que é a referência, no lugar da mulher que está lá, mantendo exatamente a mesma pose, posição, iluminação e enquadramento da referência
fonte: .claude/skills/prompt-nano-banana/SKILL.md
trecho: foto vertical 9:16 de celular, rosto fiel à foto de referência

## a pose e os objetos
doc: Os objetos ficam iguais aos da referência, no mesmo lugar e no mesmo tamanho: o meio limão amarelo, com a parte cortada virada para a câmera e a chave prateada enfiada em pé nele, na mão esquerda dela, do lado direito da foto; a mão direita, do lado esquerdo da foto, apontando o dedo para a câmera; a bancada de mármore claro vazia na frente.
fonte: copy-ia/2026-12-27-limao-amarelo/COPY.md
trecho: debruçada na bancada de mármore claro, o meio limão amarelo com a chave prateada em pé na mão esquerda, do lado direito da foto, a direita apontando o dedo para a câmera; séria; a câmera parada; a bancada vazia na frente

## a roupa
doc: Mantenha o corpo original da minha modelo, suas proporções físicas, o rosto e o cabelo, e vista ela com esta roupa: suéter preto de tricô, de gola alta e manga comprida até o punho. Use a expressão neutra do retrato de frente da folha.
fonte: copy-ia/2026-12-27-limao-amarelo/COPY.md
trecho: suéter preto de tricô, gola alta, manga comprida
