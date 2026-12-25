# A folha nova da Nora, a v5b (24/12/2026 ~21h38)

**Por quê (o aluno, 24/12/2026 ~21h37):** "O certo era ter anexado o blueprint ne, e nao aquela foto base da nora. Ou entao gerar um novo blueprint, com o prompt atualizado, eh uma boa tb. A dica do Lucas deveria ter sido usada. E fazer os outros 3 pontos que vc citou". É a mesma Nora da v5 (a 8.1 não muda): só a pele nítida, o cabelo menos arrumado e a roupa usada.
**O que a folha v5 tem que a foto não tem:** no detalhe do nariz e da boca, os poros finos e as sardas em pontinhos separados; na foto v5 elas já são um borrão, com ruga e vermelho, e a imagem das letras do nome herdou isso.
**O que muda no prompt do Gustavo** (`MATERIAIS-NORA-V4/prompt-blueprint-central-gustavo.txt`): o retrato de frente vira o maior quadro (na v5 o rosto dele tem ~130 pontos de largura); entram as mãos e as tatuagens; sai o fim que pedia "natural blemishes… fine lines and natural skin creases… 8K hyperreal", que envelhece; entram o "flash / sharpen" do Lucas Dusi (23/12 16h42) e o cabelo e a roupa.

## A comparação com o prompt do Gustavo (25/12/2026 ~14h20, o texto mandado pelo aluno)
O que ele mandou é igual, palavra por palavra, ao de 02/12 (`MATERIAIS-NORA-V4/prompt-blueprint-central-gustavo.txt`) e à página "GS Blueprint" do site (`MATERIAIS-SITE-GSTALVES-22-12/paginas/tools__blueprint.txt`), e foi com ele que a folha v5 saiu em 04/12. **Fica:** a trava de identidade, as vistas e a lista do que não pode. **Muda:**
1. **O último parágrafo sai** ("natural blemishes… fine lines and natural skin creases… 8K hyperreal"): é o mesmo tipo de pedido do retoque que o aluno recusou em 24/12 ("parece que ta com casca no rosto inteiro"). Entra só poro fino e as sardas dela.
2. **De estúdio para celular:** saem "studio lighting" e "high-end fashion"; entram a foto comum de celular (o Felps) e o "flash / sharpen" (o Lucas Dusi), só para a nitidez; a luz continua a do dia.
3. **De 24 quadros para 17**, com o rosto no maior (na v5 ele tem ~130 pontos de largura), mais as mãos e as tatuagens, que o do Gustavo não pede.
4. **Sem rótulo nenhum:** na v5 eles saíram trocados, e um diz "MID-30S".
5. **O cabelo menos arrumado.**
**A foto vem antes da folha** porque a folha copia a pele da foto, e na foto v5 as sardas são um borrão.

## Prompt 1: a foto (salvar como `nora-v5b-foto`)
No Muse, numa conversa nova. Anexar, nesta ordem: 1º a `nora-v5-blueprint.png`; 2º a `nora-v5-foto.png`.
<!-- FOTO: início -->
```
Generate exactly ONE photorealistic vertical 9:16 photo. The attached images are: first, the character sheet of this woman; second, her approved photo. Keep exactly the same woman: the same face shape, her warm hazel-brown eyes (never blue, gray or green), eyebrows, nose, lips, her golden blonde wavy shoulder-length hair with slightly darker roots, her small gold hoop earrings and her thin gold necklace. Keep her age exactly as in the character sheet, around 40, not older.
SKIN: copy it from the nose close-up and the lips close-up of the character sheet. Fine, even pores on the nose, cheeks and forehead, and the same small, separate, light brown freckles, no more than in the sheet. Do not add spots, blotches, wrinkles, eye bags, redness or blemishes. The skin is healthy and hydrated, never dry, flaky or leathery, and never smoothed or airbrushed.
HAIR: not styled. A little frizzy, uneven waves, several flyaway strands around the face, like at the end of a normal day.
CLOTHING: a simple sage-green knit sweater that has been worn all day, with real creases at the shoulders and sleeves, no logo and no text.
PHOTO: taken by an ordinary person with a phone. Phone flash quality, sharpen: crisp focus on the eyes, the skin and the hair, and the room behind her also in focus, no background blur, slight grain. The light itself stays the soft natural window light of the second image: no hard flash shadow, no shiny flash spots on the skin. No studio light, no glow, no beauty filter.
FRAMING: from the chest up, her face large in the upper middle, about half of the image width, looking straight into the camera, calm and slightly serious, lips closed. The same lived-in living room of the second image. No text anywhere.
```
<!-- FOTO: fim -->

**As 4 opções (25/12/2026 ~14h25, `nora-v5b-4-opcoes.webp`, um print com ~326 pontos de largura cada):** as 4 são a mesma Nora, com ~40 anos, a sala nítida e o suéter com vinco. **A escolhida, a 2:** o rosto maior e de frente, e as sardas mais em pontinhos; na 3 e na 4 elas se juntam mais em mancha, e na 1 o rosto está menor. O tom da pele, medido, é quase o mesmo nas 4 e um pouco mais vermelho que o da folha v5.
**A foto fechada (25/12/2026 ~14h29): a `nora-v5b-foto.png`**, a opção 2 em 1K, feita no Flow (Nano Banana 3, x4, sem gastar o Muse). **Erro meu:** eu disse que faltava o colar; no tamanho inteiro ele está lá. O nariz e a bochecha vieram mais vermelhos que os da folha v5; tirei aqui só o vermelho espalhado da pele (a cor, sem gerar de novo: a bochecha de 22 para 18, o nariz de 25,7 para 20,5), e os poros e as sardas ficaram. Passou nos 10 pontos (as mãos fora do quadro). **Baixar sempre em 1K:** a 2K do Flow é "aprimorada" e redesenha a pele (e derreteu uma folha em 19/10).

## Prompt 2: a folha (salvar como `nora-v5b-blueprint`)
No Flow, no mesmo projeto da foto: Nano Banana 3, deitada (16:9), x4, e baixar em 1K. Anexar, nesta ordem: 1º a `nora-v5b-foto.png` (a acertada aqui, não a do Flow); 2º a `nora-v5-blueprint.png`.
<!-- FOLHA: início -->
```
Create a professional, ultra-photorealistic CHARACTER CONSISTENCY SHEET of the woman in the uploaded images. The FIRST image is the definitive identity reference: her face, her skin, her hair and her age come from it. The SECOND image is her previous sheet: use it only for the profiles, the back view, the body, the small script tattoos on her forearms, her thin gold necklace and her small gold hoop earrings.

IMPORTANT, IDENTITY LOCK: Reproduce the EXACT SAME PERSON throughout the entire character sheet. Do NOT redesign, beautify, reinterpret, replace or age the character. Preserve with maximum accuracy:
exact facial identity
facial structure and proportions
eyes, eye shape and iris color
eyebrows and natural brow shape
nose shape and proportions
lips, mouth shape and fullness
cheeks, jawline and chin
skin tone and natural skin texture
age appearance
hairline
exact hair color, length, texture and hairstyle
body proportions and physique
distinctive facial characteristics

CHARACTER SHEET LAYOUT: Create one clean reference-board image containing:
LARGE FRONT PORTRAIT / FACE CLOSE-UP, the biggest panel, about one third of the sheet, the whole face in sharp focus
3/4 LEFT VIEW
3/4 RIGHT VIEW
LEFT PROFILE
RIGHT PROFILE
BACK VIEW
FULL-BODY FRONT VIEW
FULL-BODY BACK VIEW
SOFT SMILE
NATURAL SMILE
EYE CLOSE-UP
NOSE AND CHEEK CLOSE-UP
LIPS CLOSE-UP
HAIR CLOSE-UP
HANDS CLOSE-UP
TATTOOS / FOREARM DETAIL
ACCESSORIES CLOSE-UP

CONSISTENCY: Every panel must show the SAME person. Keep facial identity, proportions, hairstyle, skin tone and physical characteristics consistent across every angle, pose and expression. Do not invent major distinguishing features.

PRESENTATION: Clean editorial layout. Neutral light background. Soft natural daylight. Clean thin borders between panels. No labels, no titles, no age and no text anywhere on the sheet. Accurate human anatomy. Consistent camera perspective.

PHOTOREALISM: Real photos of a real, ordinary woman, taken with a phone. Phone flash quality, sharpen: crisp focus, slight grain, but lit by the daylight, with no hard flash shadow. No CGI appearance. No plastic skin. No doll-like face. No artificial beauty-face replacement.

SKIN: fine, even pores visible under zoom on the nose, cheeks and forehead, and the same small, separate, light brown freckles of the first image, no more than there. The same even skin tone as the first image, with no redness on the nose, cheeks or chin. Healthy, hydrated skin with a light natural sheen. No smoothing, no airbrush, and also no added spots, blotches, wrinkles, eye bags, redness, dry or leathery texture.

HAIR: not styled, a little frizzy, uneven waves, individual flyaway strands, the same in every panel.

NEGATIVE PROMPT: different person, different face, face morphing, identity drift, older face, altered facial structure, different eyes, different nose, different lips, different jawline, different skin tone, different hairstyle, inconsistent body proportions, duplicate person, distorted anatomy, plastic skin, waxy skin, leathery skin, peeling skin, age spots, CGI, 3D render, cartoon, anime, illustration, over-beautification, excessive makeup, unrealistic eyes, blurry face, low detail, extra fingers, missing fingers, malformed hands, bad anatomy.

OUTPUT: One complete, highly detailed CHARACTER CONSISTENCY SHEET in a single image, suitable as a master reference for generating consistent images and videos of this character.
```
<!-- FOLHA: fim -->

## A folha fechada (25/12/2026 ~14h38): a `nora-v5b-blueprint.png`
Das 4 do Flow (Nano Banana 3, 16:9, 1K), **a teste 2**. Ela tem os 17 quadros, os 2 perfis e as 2 vistas de 3/4 certas, o corpo inteiro até os pés e as mãos com 5 dedos. A 1 corta o corpo na canela e tem um quadro meio suéter, meio cabelo; a 3 tem o maior rosto, mas repete o perfil no lugar das vistas de 3/4; a 4 tem a boca de perto com mais linhas e o braço mais manchado. **O vermelho voltou nas 4** (a bochecha em ~24, contra ~20 da foto acertada): tirado aqui, só na cor (a bochecha de 23,4 para 17,9; o nariz de 24,8 para 18,9), com a boca e os olhos protegidos. Passou nos 10 pontos. No quadro das mãos a manga cobre as tatuagens, que estão no quadro ao lado.

## Depois
A conferência é minha: a mesma Nora da v5, com ~40 anos e não mais; as sardas em pontinhos; nenhuma casca nem mancha nova; as mãos e as tatuagens certas. Aprovada, a `nora-v5b-blueprint` entra na regra 8.1 e na 9.0, na skill `prompt-nano-banana` e em Avatares, no GS Focus Hub.
