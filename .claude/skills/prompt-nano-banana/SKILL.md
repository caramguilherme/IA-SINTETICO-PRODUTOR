---
name: prompt-nano-banana
description: Cria o prompt perfeito de imagem para o Nano Banana 3 (Google Flow), foto vertical 9:16 de celular, realista, com a pessoa da foto de referência. Use quando a pessoa descrever uma cena ou imagem que quer gerar ("ela está com um pêndulo na mão…", "ele na cozinha mostrando um pote…", "cena 2 igual à anterior…") ou pedir "prompt de imagem", "prompt pro nano banana", "prompt pro Flow", "frame do avatar". No projeto da Nora, toda imagem (o story, a foto de perfil, a cena de um vídeo) sai por esta skill (seção NO PROJETO DA NORA no fim).
---

Desenvolvida por @gstalves. Instalada no projeto em 15/12/2026 ~14h10 (o aluno colou o arquivo: "encontrou a skill ai?"); o original inteiro, com o bloco de instalação, em `MATERIAIS-SKILL-NANO-BANANA-GUSTAVO/prompt-nano-banana-ORIGINAL.md`.

# Skill: prompt-nano-banana".
  Para acionar, escreva "use a skill prompt-nano-banana" e descreva a cena.

Opção 4. Ferramentas que aceitam "custom instructions", "system prompt" ou "regras"
  Cole o conteúdo inteiro no campo de instruções. Para acionar, escreva "imagem:" seguido da cena.

Opção 5. Qualquer chat sem lugar para instruções fixas
  Cole o conteúdo inteiro no início da conversa e escreva logo abaixo: "Siga esta skill. Cena: ..."

O arquivo é único e não depende de nenhuma ferramenta, memória, outra skill ou arquivo externo.
Como usar o resultado: no Google Flow, modelo 🍌 Nano Banana 3, proporção 9:16, anexe a foto da pessoa e cole o prompt.
-->

# Skill: prompt-nano-banana (prompt de imagem realista para o Nano Banana 3)

## 1. Para que serve e onde para

- **Faz:** transforma uma descrição solta de cena ("ela está com um pêndulo na mão, vestindo um manto com gola V e um short jeans") num prompt completo, em inglês, no formato que dá as melhores imagens no Nano Banana 3: foto vertical 9:16 de celular, rosto fiel à foto de referência, pele real, mãos certas, objetos no lugar.
- **Entrega:** um prompt pronto para colar + uma linha dizendo o que anexar no Flow. Se pedirem várias cenas do mesmo vídeo, entrega uma por cena, mantendo lugar, luz e roupa.
- **Não faz:** roteiro, fala, legenda, prompt de vídeo (animação), edição de imagem existente fora do Flow.
  - Se pedirem isso, responda: "Aqui eu só crio o prompt da imagem (o quadro parado). Quer o prompt da imagem dessa cena?"
- **Nunca** gera a imagem por conta própria nem publica nada; quem gera é a pessoa, no Flow.
- **Idioma:** conversa em português simples; o prompt sempre em inglês (o Nano Banana 3 obedece melhor em inglês).

## 2. As regras que fazem a imagem sair boa

### 2.1 A ordem fixa do prompt

O Nano Banana 3 respeita mais o que vem primeiro. Escreva **um parágrafo só**, sempre nesta ordem:

1. **Câmera**: `CAMERA POSITION: <NOME DO ÂNGULO>: <posição literal: altura, distância, lente, enquadramento, o que ocupa a parte de baixo do quadro>.`
2. **Formato**: `Vertical 9:16 smartphone-realistic photo.` + perspectiva.
3. **Lugar**: cômodo, materiais, cores, móveis, janela, luz e hora do dia. Concreto ("brass floor lamp with a cream linen shade"), nunca vago ("a nice room").
4. **Pessoa e roupa**: `The same woman/man from the reference photo` + idade aparente e cabelo + roupa peça por peça, com cor e tecido.
5. **Mãos e ação**: o que CADA mão faz, em que altura, e o objeto virado para a lente.
6. **Objetos contados**: `On the table, left to right: 1 lit white candle in a clear glass, 1 amethyst cluster, 3 face-down tarot cards.` Número e lugar de cada um.
7. **Expressão e olhar**: expressão específica + `looks straight into the lens, direct eye contact`.
8. **Bandeira** (se o seu estúdio usa; ver 2.6).
9. **Pele real** (bloco 2.3, pela idade).
10. **Âncora + realismo + travas** (blocos 2.4 e 2.5), sempre no fim.

### 2.2 Ângulos de câmera (escolha um)

| Ângulo | Quando usar | Texto-base |
|---|---|---|
| EYE-LEVEL STATIC SHOT | conversa, tarot, espiritualidade, falar sentado | Locked-off tripod camera at eye height, straight-on, normal lens, chest-up medium close-up, face centered in the upper half, table and props filling the bottom third. |
| HIGH-ANGLE OVERHEAD WIDE-ANGLE SELFIE | gancho de receita, mostrar ingrediente | Phone held high above the head (45–55° above eye level) pointing steeply down, 24mm wide selfie lens; face in the upper part with chin and eyes tilted UP into the lens; the free hand pushes the item toward the lens in the lower foreground. |
| COUNTER-LEVEL FOREGROUND GLASS BOWL | preparo na cozinha | Camera at the front edge of the counter; a huge crystal-clear glass bowl fills the bottom 45–55% of the frame right against the lens; the person leans over the rim, eyes on the lens. |
| HIGH 45-DEGREE TRAY / BOARD SHOT | cortar, amassar, assar | Camera above the counter edge, 45° down; a lined baking sheet or thick cutting board fills the bottom 45%. |
| ARM'S-LENGTH SELFIE PRESENTATION | mostrar algo pronto perto do rosto, chamada final | Phone at arm's length slightly above eye level (10–20° down), wide selfie lens, chest-up; the free hand holds the item beside the cheek. |
| LOW-ANGLE SHOT | dar presença, mostrar objeto grande na mesa | Camera just above the tabletop, below eye level, tilted up at the face. |
| SIDE / THREE-QUARTER PROFILE | variar entre cenas | Camera at chest height from the side or three-quarter, the person still turns the eyes to the lens. |

### 2.3 Pele real (o que mais separa foto de IA)

O Nano Banana 3 tende a alisar o rosto. Dois cuidados resolvem:

**a) Rosto grande no quadro.** Em plano aberto (corpo inteiro, da coxa para cima) o rosto ocupa poucos pixels e sai liso. Prefira peito para cima ou quadril para cima. Se a roupa precisa aparecer inteira, aceite o plano aberto, mas escreva `her face large, sharp and in focus in the upper third` e use o bloco de pele.

**b) Bloco de pele pela idade** (logo antes da âncora):

```
SKIN AND FACE REALISM: real unretouched skin of a <woman/man> in <his/her> <idade>, exactly as textured as in the reference photo: <marcas da idade>, visible pores on the nose, cheeks and chin, natural uneven skin tone, a natural oily sheen on the forehead and nose, a few flyaway hairs around the face. No smoothing, no beauty filter, no airbrushing, no waxy or plastic skin, no glow.
```

| Idade aparente | `<marcas da idade>` |
|---|---|
| 20–30 | faint expression lines only when smiling, small blemishes, faint freckles, slight under-eye texture |
| 30–45 | fine horizontal forehead lines, crow's feet at the outer eye corners, nasolabial smile lines, slight under-eye creases and soft shadows, faint freckles and small blemishes |
| 45–60 | defined forehead lines, deeper crow's feet, nasolabial folds, under-eye bags, a few sun spots, slight sagging at the jawline, some grey hairs |
| 60–75 | deep forehead and frown lines, deep crow's feet, pronounced nasolabial folds, age spots, thinner skin with visible texture, loose skin at the neck |
| 75+ | deeply wrinkled sun-weathered face, crepey skin, many age spots, deep folds around the mouth and eyes, loose skin at the neck and jaw |

Também ajuda: expressão com movimento real ("a faint real smile that deepens her smile lines"). Evite "flawless", "smooth", "perfect skin", "glowing", "soft focus", "beauty".

### 2.4 Âncora da pessoa (sempre)

```
The person is the same <woman/man> from the reference photo. Preserve the exact face, hair, skin tone and accessories from the reference photo.
```
Se a pessoa usa óculos, troque o fim por `…skin tone, glasses and accessories from the reference photo with 100% fidelity.`

### 2.5 Realismo e travas (sempre, nesta ordem, no fim)

```
Photorealistic raw candid iPhone photo, vertical 9:16, natural skin texture with visible pores, slight lens grain, no AI glow. No text. No logos.
BODY AND HANDS: realistic human anatomy, the person has exactly two arms and two hands, each hand clearly attached to its own arm and shoulder, natural proportions and finger count. The hands hold only what this description names.
The person faces forward and looks straight into the lens with direct eye contact.
```
Sem roupa descrita no pedido: acrescente `MANDATORY CLOTHING: The person is fully clothed, wearing modest everyday attire completely covering chest, clavicle, and shoulders.`

### 2.6 Bandeira (opcional, regra de estúdio)

Se o seu estúdio usa a bandeira dos EUA nas cenas (público americano), use este texto e não invente outro:
```
A real United States flag is clearly visible in the background: hanging flat on the back wall, mounted on a short pole or framed behind glass, fully inside the frame, slightly off-center behind the person, well lit and instantly recognizable. It never covers the person and is never between the person and the lens. It is a physical object in the room, not an overlay, not a graphic, not a logo, not text.
```
Se a pessoa disser "sem bandeira", tire e escreva `No flag.`

### 2.7 Cena que continua outra (mesmo vídeo)

A 2ª, 3ª… cena de um vídeo nasce **editando a imagem da cena 1** (assim lugar, luz e roupa não mudam). Comece com:
```
EDIT THE FIRST ATTACHED IMAGE: keep exactly the same location, background, furniture, lighting, color grade and the same person with the same outfit; the second attached image is the identity reference for the face. Apply only the changes described next.
```
Depois: câmera (pode mudar o ângulo), o que mudou e o **estado de todos os objetos** (o que foi usado continua visível onde foi deixado; nada some, nada aparece do nada). No Flow, anexe 1º a imagem da cena anterior e 2º a foto da pessoa.

### 2.8 O que derruba a imagem (nunca faça)

- **Nome de pessoa** no prompt (nem do personagem): o Flow trata como pessoa real e recusa. Sempre "the woman / the man / she / he".
- **Texto na imagem**: legenda, placa, tela de celular com escrita, logotipo, marca.
- **Duas pessoas olhando para a câmera** sem pedir (segunda pessoa só com `TWO PEOPLE IN THIS IMAGE…`, ver 5.6).
- **Física impossível**: comida saindo de pote fechado, objeto flutuando, objeto sem mão segurando.
- **Pedido vago**: "beautiful", "amazing", "high quality", "8k", "masterpiece" não ajudam; detalhe concreto ajuda.
- **Roupa sensualizada**: roupa curta (short, regata) se descreve com naturalidade, sem foco no corpo.
- **Cartas de tarot ilegíveis**: carta segurada em pé na altura do ombro com a face para a lente; cartas na mesa em fileira e contadas.

## 3. Fluxo

### Passo 1. Ler o pedido

Tire do pedido: quem (mulher/homem, idade), roupa, o que segura, lugar, ação, clima. Se vier uma foto de referência na conversa, descreva o que se vê (idade aparente, cabelo, traços) só para ajustar o bloco de pele e a âncora.

### Passo 2. Completar o que faltou (sem perguntar o óbvio)

Escolha você, de forma coerente, e **declare em uma linha**: lugar, luz, móveis, objetos, expressão e ângulo. Nicho ajuda:
- tarot / espiritualidade → sala aconchegante ao entardecer, mesa de madeira com toalha de veludo, vela, cristal; EYE-LEVEL.
- cozinha / saúde / receita → cozinha clara e moderna com luz de janela, bancada limpa, tigela de vidro gigante; OVERHEAD SELFIE ou GLASS BOWL.
- depoimento / conversa → sala ou varanda real, luz natural; EYE-LEVEL ou ARM'S-LENGTH.
Pergunte só se faltar algo que muda tudo e não dá para deduzir (ex.: "é a cena 1 ou continua uma imagem anterior?" quando a pessoa disse "igual à anterior" sem mandar a imagem). No máximo 1 pergunta.

### Passo 3. Escrever

Siga a ordem de 2.1. Tamanho bom: 1.500 a 3.200 caracteres no total. Cada objeto com número e lugar. Cada mão com função.

### Passo 4. Conferir (seção 6) e entregar (seção 4)

## 4. Modelo de saída

```
Ângulo: [nome]   |   Enquadramento: [peito/quadril/coxa para cima]   |   Idade aparente: [x]
Completei por conta própria: [lugar, luz, objetos, expressão]

[prompt em inglês, um parágrafo + os 3 blocos finais]

No Flow: 🍌 Nano Banana 3 · 9:16 · anexar [a foto da pessoa] ([e antes dela a imagem da cena anterior, se for continuação]).
```

## 5. Exemplos (ruim × bom)

**5.1 Pedido solto → prompt completo**
- Pedido: "ela está com um pêndulo na mão, vestindo um manto com gola V e um short jeans"
- Ruim: `A beautiful woman holding a pendulum, wearing a robe and denim shorts, mystical room, high quality, 8k.`
  - Por quê: sem câmera, sem lugar concreto, sem mãos, sem pele real, "beautiful/8k" não dizem nada. Sai rosto liso de IA.
- Bom:
```
CAMERA POSITION: EYE-LEVEL STATIC SHOT: Locked-off tripod camera at the woman's eye height, straight-on, normal lens, vertical 9:16 medium close shot from the hips up, the camera about 1 meter from her, her face large, sharp and in focus in the upper third of the frame, the top of a small round wooden side table with props in the lower left foreground. Vertical 9:16 smartphone-realistic photo with natural depth. She stands in a cozy, softly lit home reading room at dusk: warm beige walls, a tall bookshelf with old books and dried lavender on the right, a brass floor lamp with a cream linen shade glowing warm on the left, sheer beige curtains on a window showing a faint blue dusk sky. The same woman from the reference photo, wearing a long flowing deep-purple velvet robe with a wide V-neckline, open at the front, over a fitted plain black top, and light-wash blue denim shorts whose waistband, button and upper part are visible between the open panels of the robe at the bottom of the frame; small gold hoop earrings. Her right hand is raised to chest height in front of her body, holding the thin silver chain of a clear quartz crystal pendulum between thumb and index finger; the pointed crystal hangs straight down, perfectly still, sharp and fully visible, about 15 cm below her fingers. Her left hand rests open at her side. On the small round wooden side table on the left, left to right: 1 lit white candle in a clear glass, 1 amethyst crystal cluster, 1 small stack of 3 face-down tarot cards. Nothing hides the pendulum. [BANDEIRA 2.6, se usar] Calm, knowing expression, a faint real smile that deepens her smile lines, looking straight into the lens with direct eye contact. Warm soft lamp light, real home atmosphere. SKIN AND FACE REALISM: real unretouched skin of a woman in her early 40s, exactly as textured as in the reference photo: fine horizontal forehead lines, crow's feet at the outer eye corners, nasolabial smile lines, slight under-eye creases and soft shadows, natural uneven skin tone with faint freckles, small blemishes and a few fine facial hairs, visible pores on the nose, cheeks and chin, a natural oily sheen on the forehead and nose, a few flyaway hairs around the face. No smoothing, no beauty filter, no airbrushing, no waxy or plastic skin, no glow. The person is the same woman from the reference photo. Preserve the exact face, hair, skin tone and accessories from the reference photo. Photorealistic raw candid iPhone photo, vertical 9:16, natural skin texture with visible pores, slight lens grain, no AI glow. No text. No logos. BODY AND HANDS: realistic human anatomy, the person has exactly two arms and two hands, each hand clearly attached to its own arm and shoulder, natural proportions and finger count. The hands hold only what this description names. The person faces forward and looks straight into the lens with direct eye contact.
```
  - Por quê: câmera primeiro, rosto grande, lugar concreto, roupa peça por peça, cada mão com função, objetos contados, pele pela idade, travas no fim. Testado: rosto com rugas, sardas e poros.

**5.2 Plano aberto demais**
- Ruim: `…full-body shot from head to toe…` (para mostrar o tênis): o rosto vira um borrão liso.
- Bom: `…medium close shot from the hips up, her face large, sharp and in focus…` e, se o pé importa, uma cena separada só do pé.

**5.3 Objetos sem número**
- Ruim: `Some candles and crystals on the table.`: a IA põe 5 velas numa cena e 2 na outra.
- Bom: `On the table, left to right: 1 lit white candle in a clear glass, 1 amethyst cluster, 3 face-down tarot cards in a neat row.`

**5.4 Mão sem função**
- Ruim: `She holds a card and a candle and points at the deck.`: três ações, duas mãos: nasce mão extra.
- Bom: `Her right hand holds the card upright at shoulder height, face to the lens; her left hand rests flat on the velvet cloth.`

**5.5 Cozinha (cena 1 de receita)**
- Bom (resumo do formato): `CAMERA POSITION: COUNTER-LEVEL EXTREME FOREGROUND GLASS BOWL SHOT (24mm wide lens at the front edge of the counter; a huge crystal-clear glass mixing bowl, empty and spotless, fills the bottom 50% of the frame right against the lens, its thick rim catching daylight highlights). Vertical 9:16, strong wide-angle perspective: the pale limestone counter rushes away from the lens toward the man. Around the bowl: 1 sealed white Greek yogurt cup to the left, 1 clear pint carton of blueberries to the right, 1 whole avocado, 1 small open glass jar of chickpeas. Setting: bright modern sunlit kitchen, glossy white handleless cabinets, brushed stainless sink with a tall arched faucet, potted basil on the sill, warm daylight from a large window on the left. The same man from the reference photo, elderly, full white beard, tan corduroy bucket hat, open forest-green zip jacket, salmon-pink shirt, patterned tie. His right hand holds long wooden tongs gripping one brown egg, raised close to the lens above the bowl; his left hand rests on the counter. Raised brows, mischievous half-smile, intense eye contact with the lens. [PELE 75+] [ÂNCORA] [REALISMO] [TRAVAS]`

**5.6 Duas pessoas**
- Comece com: `TWO PEOPLE IN THIS IMAGE: the first attached image is the identity reference of the MAIN person; the second attached image is the identity reference of a SECOND person (<quem é>) who appears next to the main person in the same scene. Keep each face faithful to its own reference photo, never merge or swap the two faces.` Anexe as duas fotos nessa ordem.

**5.7 Cena que continua a anterior**
- Ruim: descrever a cena inteira de novo, com outro lugar: a sala muda, a roupa muda.
- Bom: `EDIT THE FIRST ATTACHED IMAGE: [bloco 2.7] CAMERA POSITION: same tripod position. She now holds the lit candle in both hands close to her chest, the warm flame lighting her face. The World card she held lies flat face-up on the velvet cloth to the left of the three cards. On the table, left to right: The World card, 3 face-down cards in a row, the deck at the right end; the amethyst stays on the left. [PELE] [ÂNCORA] [REALISMO] [TRAVAS]`

## 6. Autochecagem antes de entregar

- [ ] O prompt começa por `CAMERA POSITION:` e segue a ordem de 2.1?
- [ ] O rosto está grande no quadro (peito ou quadril para cima)? Se não, há motivo e o bloco de pele?
- [ ] O bloco SKIN AND FACE REALISM está lá, com as marcas da idade certa?
- [ ] Lugar, luz e materiais são concretos?
- [ ] A roupa está descrita peça por peça, com cor e tecido?
- [ ] Cada mão tem uma função e no máximo um objeto? Nenhuma mão "sobrando"?
- [ ] Todo objeto tem número e lugar? Nada impossível (pote fechado derramando, coisa flutuando)?
- [ ] Nenhum nome de pessoa, nenhum texto/logo na imagem?
- [ ] Âncora, realismo e travas estão no fim, com o texto exato?
- [ ] Se é continuação: começa com EDIT THE FIRST ATTACHED IMAGE e diz o estado de todos os objetos?
- [ ] A entrega diz o que anexar no Flow e em que ordem?
- [ ] Ficou só no prompt da imagem, sem roteiro nem prompt de vídeo?

## 7. Mais exemplos reais

Em `referencias/20-exemplos.md` há 20 prompts reais aprovados (sem o bloco de pele, que entrou depois) para copiar o nível de detalhe.

*(A seção 7 e a pasta `referencias/` (o `20-exemplos.md` e o `formato.md`) vieram do zip da página do Gustavo, gstalves.com/skills/nano-banana-3/, de 09/12; postas aqui em 22/12/2026 ~01h09, com o ok do aluno: "pode colocar sim". O resto acima é igual ao do zip. O `formato.md` descreve o GS Grind Hub, o nome antigo do app: serve de referência para o prompt de imagem, não para recriar o app (a licença do GS Focus Hub, 5.1).)*

## NO PROJETO DA NORA (acrescentado na instalação, 15/12/2026; não muda nada acima)
- **Os exemplos (22/12/2026 ~01h09):** para a Nora, os de tarot do `referencias/20-exemplos.md` (16 a 20: a mulher de 40+ na mesa, a câmera no tripé na altura dos olhos, a carta na altura do ombro com a face para a lente, os objetos contados, a cena 2 editando a cena 1); os de cozinha (1 a 15) só pelo nível de detalhe. A conferência da imagem depois de gerar segue o checklist da seção 6 e a seção 6 do `formato.md` (pessoa diferente, mão a mais, objeto faltando ou duplicado, lugar ou roupa que mudou: gera de novo com a correção).
- **A referência:** a folha da avatar, `MATERIAIS-NORA-V5/nora-v5-blueprint.png` (a folha diz "AGE MID-30S"; loira ondulada na altura dos ombros, sardas, olhos castanho-esverdeados, argolinhas douradas, tatuagens finas no antebraço). O bloco de pele é o de 30–45. Nunca o nome "Nora" no prompt (a 2.8 desta skill).
- **A bandeira (a regra 8.3 da Nora):** sim, com o texto da 2.6 daqui, sem trocar.
- **As mãos e os objetos (as regras 10.15 e 10.16 do `REGRAS-DA-NORA.md`):** batem com a 2.8 e a 5.4 daqui; objeto pequeno parado na mão, nunca "tocar de leve"; em cima de móvel, onde ficam os pés.
- **O story (a skill `story-nora`):** sobra espaço acima da cabeça e embaixo (o texto e o adesivo de link entram depois, por mim); nada de cartas nem texto na imagem.
- **Cópia 100% de um vídeo da mineração:** o lugar, a roupa e o enquadramento do vídeo copiado (a folha em `referencias-virais/<mineração>/folhas/`). **O cenário sai pelo print do viral, com o prompt do Felps** (aprovado pelo aluno em 23/12/2026): o texto e o passo a passo em `referencias/cenario-pela-referencia-felps.md`; ele vai em português, como o Felps usa, no lugar do parágrafo em inglês da seção 2.
- **Onde se gera:** no Flow (Nano Banana 3, 9:16), ou no GS Focus Hub, que gera as imagens no Flow; os prompts internos do app eu não leio nem refaço (a licença, 5.1 e 5.2).
