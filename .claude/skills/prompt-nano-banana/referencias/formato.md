# Prompt das imagens no Nano Banana 3: GS Grind Hub (09/12/2026)

> Desenvolvida por @gstalves

> Importante: em 08/12 o Flow tirou o Nano Banana Pro e pôs o Nano Banana 3.
> Com ajustes no prompt, a qualidade ficou ainda melhor do que era antes. Ela vem de 5 camadas:
>
> 1. **Planejador** (IA escreve a descrição de cada imagem com uma "fórmula" fixa)
> 2. **Montagem da cena** (ângulo de câmera na frente + âncora do rosto + bandeira + bloco de realismo)
> 3. **Camadas do motor** na hora de mandar (fidelidade do avatar, mãos, olhar, roupa, "edite a 1ª imagem")
> 4. **Referências anexadas** (foto do avatar; cena 1 como base das outras)
> 5. **Conferência por IA** depois de gerar (reprova e manda "FIX FROM THE PREVIOUS ATTEMPT")
>

---

## 1. Modelo e configuração no Flow

- Modelo: `🍌 Nano Banana 3`. Sem cair para o Nano Banana 2.
- Proporção 9:16. Cada pedido começa com uma etiqueta de rastreio: `[TAG: V85_FRAME_1]`.
- **Nunca** pôr o nome do avatar no prompt (o Flow trata como pessoa real e recusa) → o motor troca o nome por "the woman / the man".

---

## 2. Planejador: a fórmula que a IA segue para escrever cada imagem

### 2a. Saúde / receitas (câmera inspirada nos maiores perfis de receitas saudáveis)

Regras principais (texto em inglês enviado à IA):

```
The AVATAR PHOTO is the ONLY identity authority (face, age, hair, skin, glasses, accessories). Never write any person's name: always refer to the speaker as "the woman" / "the man" / "she" / "he".

CRITICAL CAMERA ANGLE DIRECTION (NON-NEGOTIABLE):
1. SCENE 1: the camera is NEVER a boring flat passport/TV-anchor shot. Either the camera is held HIGH OVERHEAD (~45–55 degrees above the head looking steeply down at the counter/sink/floor while the speaker tilts their chin/eyes UP at the lens and holds/squeezes/crushes the raw hero ingredient right up against the lens in the foreground), OR a giant clear glass mixing bowl / baking tray / sink drain occupies the entire bottom 45–55% of the foreground right against the lens while the speaker leans forward right behind it locking eyes with the lens.
2. PREPARATION SCENES (base "scene1"): steep 45-degree counter/bowl perspective; the bowl, pitcher, loaf pan or skillet fills the lower 45% of the frame; 1 simple, unmistakable physical culinary action per take, looking up into the lens.
3. FINISHED DISH TEXTURE PROOF: plate/tray in the lower foreground, the speaker holds one piece right up toward the lens (fold, break, lift, snap).
4. PAYOFF + CTA: high-angle arm's-length selfie, finished dish beside the cheek, gesturing warmly toward the lens.

- Every scene after scene1 has base "scene1" so the image generator EDITS scene1 and preserves 100% of the kitchen, lighting, flag and wardrobe.
- Each "imagem" must be fully standalone and detailed in this exact order:
  1) exact camera angle & height + main culinary prop held close to the lens;
  2) vertical 9:16 framing and steep perspective of counter/sink/floor;
  3) the kitchen setting in full detail + the mandatory physical US flag on the back wall;
  4) "the same woman/man from the reference photo" with outfit colors;
  5) exact position of both hands, facial expression, and upward/direct eye contact with the lens.
- NEW KITCHEN: one distinctive, bright, modern sunlit kitchen with a clean island/counter and stainless sink, different from the ones already used by this avatar.
```

### 2b. Tarot (fórmula visual inspirada nos maiores perfis de tarot)

```
- EYE_LEVEL_STATIC medium close-up: the camera at eye height on a tripod, straight-on, chest-up framing, the person seated behind a wooden table in a warm, softly lit living room (beige curtains, table lamp glow, cozy home), looking straight into the lens. The camera never moves.
- On the table, in the lower foreground: a lit white candle in a glass, <objeto do ritual>, an amethyst crystal cluster; optionally a few tarot cards or a rosary. The person holds the tarot card "<carta>" upright at shoulder height in one hand, the card face clearly visible to the lens.
- Wardrobe: simple dark sleeveless top or a deep purple head wrap and embroidered kaftan (whatever fits the avatar photo), gold hoop earrings. Natural skin, real home lighting, smartphone realism.
- SCENES (2 to 4 stills; scene1 base "", every other scene base "scene1"):
  scene1 master shot holding the card beside the face; scene2 hands on the table / ritual object at chest height;
  scene3 candle close to the chest lighting the face; scene4 leaning toward the lens, open hand (CTA).
- NEW SETTING: one warm home interior per video, different from the ones already used by this avatar.
```

### 2c. Ângulos de câmera (catálogo)

```
OVERHEAD_SELFIE_HIGH_ANGLE: phone held high above the head (about 45–55 degrees above eye level) pointing steeply DOWN, 24mm wide selfie lens, counter/sink/floor recede in steep downward perspective. Face in the upper-left/upper-middle of the 9:16 frame with chin and eyes tilted UP into the lens; the free hand reaches toward the lens in the lower-right foreground holding, squeezing or crushing the hero item inches from the camera.
FOREGROUND_GLASS_BOWL: camera right at the front edge of the counter, slightly above it, a large crystal-clear glass bowl or clear blender pitcher fills the bottom 45–55% of the frame right against the lens. The person stands directly behind it, leaning over the rim, eyes locked on the lens.
OVER_SINK_45: camera at the front edge of a stainless sink looking down ~45°, basin and drain fill the lower 45%.
TRAY_45_SMASH: camera above the front edge of the counter ~45° down, lined baking sheet or thick cutting board fills the bottom 45%.
ARM_LENGTH_SELFIE_HOLD: phone at arm's length slightly above eye level (10–20° down), wide selfie lens, chest-up; free hand holds the finished item beside the cheek or pushed toward the lens.
EYE_LEVEL_STATIC: camera at eye height on a fixed support, straight-on, normal lens.
TOP_DOWN_OVERHEAD / LOW_ANGLE / PROFILE_SIDE.
```

---

## 3. Montagem da cena (o texto que vira o `img_prompt`)

Fórmula (a mesma para saúde, tarot e roteiro próprio):

```
CAMERA POSITION: <ângulo escolhido>.  <descrição da IA (seção 2)>  <ÂNCORA>  <BANDEIRA se a IA esqueceu>  <REALISMO>
```

- **ÂNCORA do rosto:**
  `The person is the same woman from the reference photo. Preserve the exact face, hair, skin tone and accessories from the reference photo.`
  (sem descrição cadastrada do avatar: `... glasses and accessories from the reference photo with 100% fidelity.`)
- **BANDEIRA** (saúde/Modelar):
  `A real United States flag is clearly visible in the background: hanging flat on the back wall, mounted on a short pole or framed behind glass, fully inside the frame, slightly off-center behind the person, well lit and instantly recognizable. It never covers the person and is never between the person and the lens. It is a physical object in the room, not an overlay, not a graphic, not a logo, not text.`
  (tarot: `A real United States flag hangs on the back wall behind the person, slightly off-center, fully inside the frame, well lit and recognizable, never covering the person.`)
- **REALISMO (o bloco que dá a "cara de foto de celular"):**
  `Photorealistic raw candid iPhone photo, vertical 9:16, natural skin texture with visible pores, slight lens grain, no AI glow. No text. No logos.`

---

## 4. Camadas que o motor acrescenta na hora de mandar

Ordem final do pedido:

```
[TAG: Vxx_FRAME_n] <PREFIXO BASE> <DUAS PESSOAS (se coadjuvante)> AVATAR FIDELITY MANDATE ... <img_prompt> <CORPO E MÃOS> <OLHAR> <ROUPA se faltar>
```

- **PREFIXO BASE** (cena que nasce da cena 1):
  `EDIT THE FIRST ATTACHED IMAGE: keep exactly the same location, background, furniture, lighting, color grade and the same person with the same outfit; the second attached image is the identity reference for the face. Apply only the changes described next.`
- **Cenário real enviado pelo usuário:**
  `EDIT THE FIRST ATTACHED IMAGE, which is the real environment: keep exactly this place, interior, materials, colors, window view and lighting, do not invent another place. Place in it the person from the second attached image (the only identity reference for the face, hair and skin), as described next.`
- **FIDELIDADE DO AVATAR** (quando o avatar tem descrição cadastrada):
  `AVATAR FIDELITY MANDATE: <descrição do avatar> Her or his facial expression is not fixed: it follows what this scene describes.`
- **CORPO E MÃOS:**
  `BODY AND HANDS: realistic human anatomy, the person has exactly two arms and two hands, each hand clearly attached to its own arm and shoulder, natural proportions and finger count. The hands hold only what this description names.`
- **OLHAR:**
  `The person faces forward and looks straight into the lens with direct eye contact.`
  (podcast: `The person looks toward the interviewer sitting off-camera on the camera-left side, not into the lens.`)
- **ROUPA** (só se o texto não falar de roupa):
  `MANDATORY CLOTHING: The avatar is fully clothed, wearing modest everyday attire completely covering chest, clavicle, and shoulders.`
- **Produto na cena:** `The person uses the product the correct way, one hand holding the product: <uso>.`
- **Coadjuvante:**
  `TWO PEOPLE IN THIS IMAGE: the first attached image is the identity reference of the MAIN person; the next attached image is the identity reference of a SECOND person (<quem>) who appears next to the main person in the same scene, exactly as described below. Keep each face faithful to its own reference photo, never merge or swap the two faces.`

## 5. Referências anexadas

- Cena 1: foto MASTER do avatar (+ foto do produto se a cena mostra produto; + foto do coadjuvante).
- Cenas seguintes: **1ª = imagem da cena 1** (base), **2ª = foto do avatar** (só rosto).

---

## 6. Conferência por IA depois de gerar

A IA recebe: foto do avatar (IMAGEM 1), imagem gerada (IMAGEM 2), cena base (IMAGEM 3) e o blueprint (o prompt da cena).

```
You are a strict but fair quality gate for an AI video pipeline. A still image was generated and will be animated next.
Reject (aprovado=false) for clear problems only:
- the main person in IMAGE 2 is visibly a different person from IMAGE 1 (different face, age, skin tone, hair style/color, missing or added glasses);
- extra or missing arms/hands, merged fingers, deformed body or objects that melt into each other;
- visible text, captions, logos or watermarks that were not asked for; more than one person facing the camera;
- it does NOT match the SCENE BLUEPRINT in something that matters: a key object that is missing, wrong or duplicated; the wrong place/setting; the wrong outfit; the wrong action/pose/camera framing described; an object in a physically impossible state (e.g. food coming out of a closed jar);
- compared with IMAGE 3 the place, furniture, lighting or outfit changed when the blueprint did not ask for it.
Do NOT reject for: left/right mirroring, which hand holds something, exact positions of objects on a table, slightly different camera angle, small decorations, a flag or prop partly cut by the frame edge.
problema: if rejected, one short instruction IN ENGLISH saying exactly what to fix in the next attempt.
```

Reprovou → o pedido novo vai igual + `FIX FROM THE PREVIOUS ATTEMPT: <problema>`. Reprovou 3 vezes → a cena para.

---

## 7. Exemplos reais (o `img_prompt` inteiro, antes das camadas da seção 4)

### Exemplo A: cena 1 (tarot, mulher 40+)

```
CAMERA POSITION: EYE-LEVEL STATIC SHOT: Locked-off tripod camera at eye height, straight-on, vertical 9:16 medium close-up, chest-up framing, face centered in the upper half, wooden table with velvet cloth and props filling the bottom third, US flag on the back wall to the right, fully in frame. Vertical 9:16 smartphone-realistic photo. The woman from the avatar photo, early 40s, long wavy layered dark brown hair past the shoulders, light olive skin, hazel-green eyes, natural lines, minimal makeup, wearing a simple black V-neck top and small gold hoop earrings. She sits behind a small round wooden table in a cozy attic reading nook at dusk: sloped white-painted wooden ceiling, a brass floor lamp with a cream linen shade glowing warm on the left, a mustard knitted throw over an armchair back, a small window with sheer beige curtains showing a faint blue dusk. A real United States flag hangs on the back wall to the right of her head, slightly off-center, fully inside the frame, softly lit, never covering her. She looks straight into the lens, serious and knowing, and holds the tarot card The World upright at shoulder height in her right hand, the card face clearly turned to the lens. On the table, a deep burgundy velvet cloth covers the center: a tarot deck stacked at the right end of the cloth, three face-down tarot cards in a neat horizontal row across the center of the cloth, the left end of the cloth empty. Off the cloth: a lit white candle in a clear glass and an amethyst crystal cluster on the left side of the table, an Archangel Michael statue on the right side behind the deck. Nothing hides the cards. Warm soft lamp light, natural skin texture, real home atmosphere The person is the same woman from the reference photo. Preserve the exact face, hair, skin tone and accessories from the reference photo. Photorealistic raw candid iPhone photo, vertical 9:16, natural skin texture with visible pores, slight lens grain, no AI glow. No text. No logos.
```

### Exemplo B: cena 1 (saúde, idoso de chapéu)

```
CAMERA POSITION: COUNTER-LEVEL EXTREME FOREGROUND GLASS BOWL SHOT (24mm wide lens placed right at the front edge of the counter so a large, crystal-clear glass mixing bowl or clear blender pitcher fills the entire bottom 45% to 55% of the vertical 9:16 frame right against the lens). The speaker stands directly behind the clear glass bowl, leaning slightly forward over the top rim, locking intense eye contact with the lens while both hands hold, pour, grate, or crack the raw hero ingredients directly into the transparent bowl in the foreground. Counter-level extreme foreground glass bowl shot with a 24mm wide lens placed right at the front edge of the counter. A huge crystal-clear glass mixing bowl, empty and spotless, fills the entire bottom 50% of the vertical 9:16 frame right against the lens, its thick rim catching sparkling daylight highlights. Vertical 9:16 framing with strong wide-angle perspective: the pale limestone counter rushes away from the lens toward the man, and the bowl looks giant. Around the bowl on the counter: 1 sealed white Greek yogurt cup to the left, 1 clear pint carton of fresh blueberries to the right, 1 whole avocado, 1 small open glass jar of chickpeas, 1 closed sardine tin, and 1 pair of long wooden salad tongs. Setting: bright modern sunlit kitchen with glossy white handleless cabinets, pale honed limestone counters and backsplash, a fluted light-oak island, a brushed stainless undermount sink with a tall arched faucet, potted basil on the sill, warm natural daylight pouring from a large window on the left. A real United States flag hangs flat on the back wall, fully inside the frame, slightly off-center to the right behind the man, well lit and instantly recognizable, never covering him. The same man from the reference photo: elderly, full fluffy white-gray beard and mustache, white side hair, ruddy fair skin, light eyes, tan corduroy bucket hat, open forest-green zip jacket, salmon-pink button-up shirt, multicolor abstract patterned tie, brown trousers, his unlit dark wooden pipe tucked into the jacket breast pocket. He stands directly behind the glass bowl, leaning slightly forward over the rim. His right hand holds the long wooden salad tongs, gripping one brown egg delicately like a precious jewel, raised close to the lens just above the bowl; his left hand rests on the counter beside the bowl. Raised brows, mischievous half-smile, intense direct eye contact with the lens, mouth fully visible The person is the same man from the reference photo. Preserve the exact face, hair, skin tone and accessories from the reference photo. Photorealistic raw candid iPhone photo, vertical 9:16, natural skin texture with visible pores, slight lens grain, no AI glow. No text. No logos.
```

---

## Resumo do que mais pesa na qualidade

1. **Ângulo de câmera ABRINDO o prompt** (é o que o gerador mais respeita).
2. **Descrição longa e literal em ordem fixa**: câmera → enquadramento → lugar com materiais e luz → pessoa com roupa → mãos, expressão e olhar.
3. **Objetos contados** ("1 sealed yogurt cup, 1 avocado…") e posição de cada um.
4. **Bloco de realismo de celular** no fim (poros, grão de lente, "no AI glow", sem texto).
5. **Cena 1 como base editada** das outras (mesmo lugar, luz e roupa) + foto do avatar só para o rosto.
6. **Sem nome do avatar**, mãos e anatomia travadas, conferência por IA com correção.
