# As fontes do prompt da imagem da fala (25/12/2026)

O arquivo de conferência da regra 1.9b. Os fatos são a pose, os objetos e a roupa do viral; o resto é o pedido da imagem.

    python3 -I ferramentas-painel/conferir_fatos.py copy-ia/2026-12-25-chave-no-limao/PROMPT-IMAGEM.md --fontes copy-ia/2026-12-25-chave-no-limao/PROMPT-IMAGEM-FONTES.md --entre "<!-- IMAGEM: início -->" "<!-- IMAGEM: fim -->"

## regioes
pedido: *Todas as partes do corpo visíveis || FIM

## o formato e as 2 imagens
doc: Gere uma foto só, vertical 9:16. A primeira imagem é a folha da minha modelo: várias vistas da mesma mulher. Não reproduza a folha nem os quadros dela. Coloque essa mulher no mesmo ambiente da segunda imagem, que é a referência, no lugar da mulher que está lá, mantendo exatamente a mesma pose, posição, iluminação e enquadramento da referência
fonte: .claude/skills/prompt-nano-banana/SKILL.md
trecho: foto vertical 9:16 de celular, rosto fiel à foto de referência

## a pose e os objetos
doc: Os objetos ficam iguais aos da referência, no mesmo lugar e no mesmo tamanho: o limão verde com a chave dourada enfiada em cima, na mão esquerda dela, do lado direito da foto; a mão direita apontando o dedo para a câmera; a tábua de madeira e o martelo na bancada, na frente.
fonte: copy-ia/2026-12-25-chave-no-limao/COPY.md
trecho: debruçada na bancada de mármore branco, o limão com a chave na mão esquerda, a direita apontando para a câmera o tempo todo; séria; a câmera parada; a tábua e o martelo na frente.

## a roupa
doc: Mantenha o corpo original da minha modelo, suas proporções físicas, o rosto e o cabelo, e vista ela com esta roupa: suéter preto de tricô, de gola alta e manga comprida até o punho. Use a expressão neutra do retrato de frente da folha.
fonte: copy-ia/2026-12-25-chave-no-limao/COPY.md
trecho: suéter preto de tricô, gola alta, manga comprida
