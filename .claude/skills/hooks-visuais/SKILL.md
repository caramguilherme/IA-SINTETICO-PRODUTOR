---
name: hooks-visuais
description: Escreve o prompt de hook visual (vídeo curto, mudo, em cortes rápidos) para abrir o vídeo falado de um avatar, no Google Flow. Use quando a pessoa pedir "um hook visual", "o prompt do meu avatar fazendo X", mandar um vídeo de referência para modelar o começo, descrever as cenas que quer, ou quiser ligar o hook à imagem base do vídeo falado. No projeto da Nora, todo hook mudo sai por esta skill (seção NO PROJETO DA NORA no fim).
---

> Desenvolvida por @gstalves

Instalada no projeto em 17/12/2026 ~01h18 (o aluno mandou o zip e o texto inteiro; igual, byte a byte, ao zip da página https://gstalves.com/skills/hooks-visuais/, salvo em `MATERIAIS-AULA-16-12-FUNIS-HOOKS-GUSTAVO/skill-hooks-visuais-ORIGINAL/`). Nada acima da seção "NO PROJETO DA NORA" foi mudado.

<!--
COMO INSTALAR (instruções para quem instala; o agente ignora este bloco)

Opção 1. Claude Code como skill
  Crie a pasta ~/.claude/skills/hooks-visuais/ e coloque lá o que está dentro do zip.
  Se você só tem este texto, salve com o nome SKILL.md e ponha este cabeçalho na primeira linha:
      ---
      name: hooks-visuais
      description: Escreve o prompt de hook visual (vídeo curto, mudo, em cortes rápidos) para abrir o vídeo falado de um avatar, no Google Flow.
      ---

Opção 2. Claude.ai (Configurações → Capabilities → Skills)
  Envie o arquivo hooks-visuais.zip inteiro.

Opção 3. Codex ou qualquer agente com AGENTS.md
  Cole o conteúdo inteiro no fim do AGENTS.md com o título "## Skill: hooks-visuais".

Opção 4. Qualquer chat
  Cole o conteúdo inteiro no início da conversa e escreva logo abaixo: "Siga esta skill. Pedido: ..."

Este arquivo funciona sozinho. Os exemplos e o script de análise do zip são extras.
-->

# Skill: hooks-visuais

Método de hooks visuais do Adonias.

## 1. Para que serve e onde para

Hook visual = os primeiros segundos do vídeo: uma ação real e curiosa (achar algo escondido, um ritual, uma simpatia, uma mágica) mostrada em cortes rápidos, sem fala, que leva ao vídeo falado do avatar.

- **Faz:** escreve o prompt do hook visual e diz o que anexar e como montar.
- **Entrega:** o prompt num bloco de código, completo, para colar no agente do Google Flow.
- **Não faz:** não gera o vídeo, não escreve o roteiro falado inteiro e não edita. Se pedirem o roteiro, responda: "Aqui eu só crio o hook visual. Me manda a sua primeira fala que eu ligo o hook nela."
- **Idioma:** conversa em português simples. O prompt sai com as ordens em português e as cenas em inglês, como nos modelos abaixo.

## 2. Antes de escrever

1. **Avatar:** idade, cabelo, barba, roupa e marcas que não mudam. Se a pessoa mandou foto, tire da foto e não pergunte. Se ela só descreveu, escreva com a descrição e avise que o Flow precisa de uma foto ou character sheet anexado.
2. **Imagem base:** é a imagem que abre o vídeo falado. Se já existe, olhe nela a roupa, o cenário, o objeto, a pose, o enquadramento e a luz.
3. **Tipo:** escolha um dos 5 tipos da seção 3. Se veio vídeo de referência, faça primeiro a análise da seção 6.
4. Se a ideia ou o tipo não estiverem claros, pergunte em **uma** frase antes de escrever.

**Character sheet:** a imagem de identidade do avatar, com o rosto e o corpo em vários ângulos. Se a pessoa não tiver, use a melhor foto de rosto do avatar.

## 3. Os 5 tipos

| Tipo | Quando usar | O que anexar no Flow | Montagem |
|---|---|---|---|
| 1. Sai da imagem base | O hook começa na cena do vídeo falado, corta para closes da ação e volta à pose | Imagem base como frame inicial | hook-visual + take-1 |
| 2. Chega na imagem base | Cortes da ação, e o último corte é a cena da imagem base | Só o character sheet | hook-visual + take-1 |
| 3. Ação dentro da fala | Não há hook separado: o avatar faz a ação enquanto fala, e o objeto já está na imagem base | Imagem base nos takes falados; character sheet nos closes mudos | take-1, close-1, take-2… |
| 4. Roteiro da pessoa | Ela descreve o que acontece em cada cena | Conforme a cena (1, 2 ou 3) | Conforme o tipo |
| 5. Vídeo de referência | Ela manda um vídeo para modelar o começo | Conforme o tipo identificado | Conforme o tipo |

Como escolher entre o 1 e o 2, quando a imagem base já existe:
- **Tipo 2** se a ação é achar, tirar ou montar o objeto que já está na mão do avatar na imagem base. Começar nela entregaria a surpresa.
- **Tipo 1** se a ação parte da pose da imagem base e pode voltar a ela, com tudo no mesmo lugar.

Hook solto, sem imagem base ainda: siga o tipo 2. O último corte é o avatar de frente com o objeto, e essa descrição vira depois o prompt da imagem base.

Ideias de ação, para ter de referência:
- Tipo 1: homem agachado na porta aberta da caminhonete espalha canela no tapete e volta à pose.
- Tipo 2: abre o forno, puxa a bandeja, abre o papel-alumínio e termina de frente com o que estava escondido.
- Tipo 3: homem despeja a bebida num copo com sal enquanto fala.

## 4. Regras fixas

**Modelo**
- Hook mudo: Omni, que aceita 4, 6, 8 e 10 segundos. Takes falados: Veo 3.1 Lite.
- Escreva o nome **igual ao da lista de modelos do Flow da pessoa**. Os modelos abaixo trazem "Omni 1.1" e "Veo 3.1 - Lite"; se na conta dela aparecer outro nome (como "Omni 1.2 Flash" ou "Veo 3.1 - Lite [Lower Priority]"), troque.

**Anexo**
- No tipo 2 e nos closes mudos, anexe **só o character sheet**, com o aviso de que é referência de identidade e não frame inicial. Diga sempre qual arquivo anexar.
- Não use estes caminhos, que falharam em teste: imagem base só como frame final (o Omni não aceita); passagem entre duas imagens (sai um plano contínuo e lento); imagem base como "referência" (o modelo usa como frame inicial); nenhum anexo (saem só mãos, sem rosto).

**Abertura**
- O que abre o vídeo é a ação estranha ou curiosa, não o rosto do avatar.
- No tipo 1 o arquivo gerado começa na imagem base, porque ela é o frame inicial. Na edição a pessoa pode cortar o primeiro e o último pedaço e deixar só a ação. Por isso os cortes do meio têm de se entender sozinhos.

**Cortes**
- De 2 a 4 cortes, de 1 a 2 segundos cada. Duração: 4 s para 2 cortes (2 s cada), 6 s para 3 cortes (2 s cada) ou 4 cortes (1,5 s cada).
- Cada corte mostra uma coisa nova. Um corte não junta duas etapas.

**Câmera perto**
- Bloco FRAMING em todo prompt. Closes extremos das mãos e do objeto; rosto grande (cabeça e ombros) quando aparece. Nada de plano aberto nem corpo inteiro.

**Mudo**
- Bloco AUDIO em todo prompt: ninguém fala, boca fechada, só os sons da ação. Sem música e sem legenda.
- Gesto de silêncio (dedo nos lábios) é só gesto: escreva que a pessoa não diz "shh".

**Nada escrito na tela**
- Todo prompt leva a frase que proíbe texto, número, emoji e figurinha na imagem. Texto entra só na edição.
- O modelo erra letras. Se o hook depende de uma palavra escrita num objeto, avise que pode sair errada e sugira pôr a palavra no texto da edição.

**Expressão**
- Meio sorriso discreto, de boca fechada. Nunca escreva "laugh" nem "laughing": vira gargalhada. Proíba dentes à mostra e ombros tremendo.

**Ligação com o vídeo falado**
- Tipo 1: o primeiro corte é a imagem base e o último volta à mesma pose.
- Tipo 2: o último corte descreve a imagem base ponto a ponto (enquadramento, roupa, objeto e em qual mão, lado do quadro, expressão, fundo) e manda segurar a pose até o fim.
- Mão e lado: de frente para a câmera, a mão direita do avatar aparece do lado esquerdo do quadro, e a esquerda do lado direito. Se a imagem base mostra outra coisa (selfie espelhada), vale a imagem.
- Objeto que só aparece no meio da ação (um pote, uma caixa) já entra no corte em que é usado, descrito igual ao da imagem base.
- O objeto da ação tem de ser igual ao da imagem base: mesma cor, mesmo tamanho, mesmo detalhe.

**Conteúdo**
- Só coisas boas: sorte, proteção, abundância, descoberta, cuidado. O hook mostra uma ação e não promete resultado.
- Tarot: sem cartas com nudez (The Star, The World, The Lovers).
- Dinheiro em cena: notas de 100 dólares com o rosto do Benjamin Franklin à mostra.

**Variedade**
- Não repita cenário nem mecânica de um hook que a pessoa já fez. Se ela já fez um livro oco, no próximo as notas caem das páginas.

## 5. Modelos de prompt

Troque o que está entre `< >`. Use he/his ou she/her conforme o avatar.

### Cabeçalho dos hooks mudos

```
MUITO IMPORTANTE GERAR TODOS OS VÍDEOS SIMULTANEAMENTE PARA ECONOMIZAR TEMPO.
OBRIGATÓRIO: USE O MODELO "Omni 1.1". NÃO USE NENHUM OUTRO MODELO.
<linha do anexo, conforme o tipo>

1 video: <4|6|8>s, vertical 9:16, one single video with <N> fast cuts, silent.
Character: the man/woman in the attached image, <idade> years old, <cabelo, barba e marcas>, wearing <roupa>. No ring, no watch. Keep his/her face identical in every shot.
Place: <cenário>, <luz>.
Style: filmed on a phone held very close, real home, natural colours, no cinematic look, no slow motion, fast pace.
FRAMING (VERY IMPORTANT): tight, close framing in every shot. The camera is very close to the action and to his/her face. Hands and objects fill most of the frame in the close-ups, and the face is large in the frame (head and shoulders only) whenever it appears. No wide shots, no full-body shots, no empty space around him/her.
No text, words, letters, numbers, captions, subtitles, emojis or stickers appear anywhere in the image at any moment, except what is already printed on objects in the reference image.
```

### Cada corte

```
SHOT <N> (<início>-<fim>s)
<enquadramento>: <uma ação só, com as mãos e o objeto>.
```

### Rodapé dos hooks mudos

```
AUDIO
No dialogue: he/she never speaks, mouth closed. Only <sons concretos da ação>. No music, no captions, no voice.

Depois de gerar, renomeie o vídeo para hook-visual.
```

### Tipo 1: sai da imagem base

Linha do anexo:

```
OBRIGATÓRIO: USE A IMAGEM ANEXADA COMO FRAME INICIAL. O VÍDEO COMEÇA EXATAMENTE NELA E TERMINA DE VOLTA NA MESMA POSE.
```

- Primeiro corte: "Starts exactly on the attached image: <descrição curta da pose>. He/She <começa a ação>."
- Cortes do meio: closes extremos da ação, com pessoa, roupa e cenário iguais à imagem.
- Último corte: "Back to the exact framing and pose of the attached image: <descrição curta>. He/She holds this pose still until the end."

### Tipo 2: chega na imagem base

Linha do anexo:

```
A IMAGEM ANEXADA É SÓ A REFERÊNCIA DE IDENTIDADE DO HOMEM/DA MULHER (ROSTO, CABELO E BARBA). NÃO USE COMO FRAME INICIAL.
```

- Cortes do começo: closes extremos da ação, com um detalhe da roupa da imagem base à vista (por exemplo, a manga).
- Último corte:

```
SHOT <N> (<início>-<fim>s)
Close-up, phone about 50 cm from his/her face, at eye level: head, shoulders and chest, the face large in the frame, <fundo da imagem base> softly behind. He/She holds <objeto, igual ao da imagem> in his/her <mão>, raised beside the face on the <lado> side of the frame, <detalhe do objeto> toward the camera. He/She looks straight into the camera, <expressão da imagem>, mouth closed. He/She holds this pose still until the end.
```

Se a imagem base tem outro enquadramento (selfie, câmera alta), descreva o enquadramento dela.

### Tipo 3: ação dentro da fala

São dois prompts.

**Prompt A, takes falados.** A imagem base é o frame inicial e final de cada take. 6 s para 8 a 11 palavras, 8 s para 12 a 17 palavras. Pausa curta no início. Sem dizer o ano.

```
MUITO IMPORTANTE GERAR TODOS OS VÍDEOS SIMULTANEAMENTE PARA ECONOMIZAR TEMPO.
OBRIGATÓRIO: USE O MODELO "Veo 3.1 - Lite". NÃO USE NENHUM OUTRO MODELO.
OBRIGATÓRIO: USE A IMAGEM ANEXADA COMO FRAME INICIAL E COMO FRAME FINAL DE CADA VÍDEO.

VOICE (the same in every video): <idade, tom, ritmo e sotaque>.
No text, words, letters, numbers, captions, subtitles, emojis or stickers appear anywhere in the image at any moment, except what is already printed on objects in the reference image.

VIDEO 1: take-1 (<6|8>s)
CAMERA: fixed, same framing as the attached image. He/She <gesto da ação> while he/she speaks, and ends in the exact pose of the attached image.
After a short pause, he/she says: "<fala>"
```

Repita o bloco VIDEO para cada fala. No fim: `Depois de gerar, renomeie os vídeos para take-1, take-2…`

**Prompt B, closes mudos.** Cabeçalho e rodapé dos hooks mudos, com a linha de anexo do tipo 2. Um vídeo de 4 s por etapa da ação, com as mesmas mãos, roupa e objeto da imagem base. Nome dos arquivos: close-1, close-2…

### Tipo 4: roteiro da pessoa

Encaixe as cenas dela no tipo 1, 2 ou 3, conforme onde a imagem base entra. Mantenha as cenas na ordem dela e acrescente só o que falta: enquadramento, sons, objeto igual ao da imagem base e o último corte ligado ao vídeo. Se uma cena junta duas ações, divida em dois cortes e avise.

## 6. Vídeo de referência (tipo 5)

Veja o começo do vídeo, de um destes jeitos:
- **Com terminal e ffmpeg:** `bash scripts/analisar.sh "<vídeo>" 10`. Mostra a duração, o tempo dos cortes e salva uma grade de 12 quadros. Olhe a grade.
- **Sem terminal:** peça de 4 a 8 prints dos primeiros segundos, na ordem.

Depois diga à pessoa, em poucas linhas:
1. o tipo (1, 2 ou 3) e por quê;
2. quantos cortes e o que cada um mostra;
3. o que você vai trocar: pessoa, roupa, cenário e objeto.

Mantenha o ritmo e a ordem dos cortes. Troque a pessoa, a roupa, o cenário e o objeto: é para modelar a estrutura, não para copiar o vídeo. Então escreva o prompt no tipo identificado.

## 7. Formato da resposta

1. O prompt num bloco de código, completo.
2. Uma linha dizendo o que anexar e como montar.
3. Se o tipo pede imagem base e ela não existe: o prompt da imagem base, foto vertical 9:16 de celular, com a mesma roupa, o mesmo cenário e a mesma pose do último corte.
4. No máximo duas frases explicando uma escolha que não é óbvia.

## 8. Checklist antes de entregar

- [ ] O tipo está certo e a linha do anexo é a daquele tipo.
- [ ] O vídeo abre na ação curiosa (ou, no tipo 1, os cortes do meio se entendem sozinhos).
- [ ] De 2 a 4 cortes, uma coisa nova em cada um, e os tempos somam a duração.
- [ ] Blocos FRAMING e AUDIO presentes, e a frase que proíbe texto na imagem.
- [ ] Nenhum "laugh" no prompt. Boca fechada.
- [ ] O último corte bate com a imagem base: roupa, objeto, mão, lado, fundo e expressão.
- [ ] A última linha manda renomear o vídeo.
- [ ] Depois do prompt, uma linha com o que anexar e como montar.

## NO PROJETO DA NORA (acrescentado na instalação, 17/12/2026; não muda nada acima)
- **A imagem de identidade (o character sheet):** a folha `MATERIAIS-NORA-V5/nora-v5b-blueprint.png` (mulher de ~40 anos, loira ondulada na altura dos ombros, sardas, olhos castanho-esverdeados, argolinhas douradas, tatuagens finas nos antebraços). Nunca o nome "Nora" no prompt.
- **O modelo:** o nome igual ao da lista do Flow do aluno: "Omni 1.2 Flash", no lugar do "Omni 1.1" dos modelos da seção 5 (o 1.1 saiu em 05/12; o `FATOS`). O Flow dele hoje é o grátis (50 créditos por dia; 6 s no Omni 1.2 em 720p = 18 créditos): o Omni aparece na conta dele (o aluno, 17/12: "Omni aparece"; o `FATOS`). Se um dia sumir, o hook sai como no H1 da `FILA` (uma imagem pela `prompt-nano-banana` e um clipe do Muse por corte).
- **O som ASMR (o H2 da `FILA`; o aluno, 23/12/2026: "gostei do asmr… ai nao teria a voz dela por cima do hook visual"; posto aqui em 24/12/2026 ~11h39):** o som do hook é o barulhinho do próprio objeto, gerado no Flow, sem a voz da Nora e sem música. No bloco AUDIO, troco `<sons concretos da ação>` por 2 ou 3 sons nomeados, um por corte, e digo que é ASMR: `Close-up ASMR sound only: <coarse salt pouring into the glass, the metal blades sliding in, the glass set down on wood>, crisp and close to the microphone. No music, no captions, no voice.` Até ~4 a 5 s; na cópia 100%, o tamanho do hook do viral. **Só quando o viral abre com hook mudo** (a 4c); se ele tem riser ou coração no hook, esses sons entram na edição por cima do ASMR (a 12.4b).
- **O vídeo de referência (o tipo 5):** os quadros saem do vídeo baixado da mineração (`referencias-virais/<data>-mineracao/`), pelo `scripts/analisar.sh` ou pelo ffmpeg. **Na cópia 100% (a 3.1b, decisão do aluno), o cenário, a roupa e o objeto do hook seguem os do vídeo copiado**, ao contrário do que diz a seção 6 desta skill; avisar isso ao aluno em cada hook. A pessoa é sempre a Nora.
- **A regra 4d do `REGRAS-DA-NORA.md` (17/12):** a fala pode ou não explicar o objeto do hook (conforme o viral); se não explica, o objeto fica na mão da Nora durante a fala (o último corte do hook, a imagem do 1º take e a Ideia visual). Nunca um hook com um objeto e a fala com outro. No `ROTEIRO-HOOK-E-APP.md`, a linha "Ligação do hook com a fala (4d)".
- **O último quadro do hook vira a imagem do 1º take falado (23/12/2026 ~00h24, a 4d):** o último corte termina com ela de frente, parada no fim, o rosto inteiro, o objeto na mão e nada na frente do rosto. O aluno usa "salvar frame" no Flow, melhora o quadro no Nano Banana com o prompt que eu mando (a `prompt-nano-banana`) e me manda para conferir antes de pôr no app. Só quando a fala do viral começa no lugar em que o hook termina.
- **A bandeira (a regra 8.3):** nos cortes em que o rosto aparece, uma bandeira dos EUA no fundo, se couber no cenário copiado.
- **A montagem:** o `hook-visual` vai para a edição comigo (a skill `editar-video-nora`, o campo `"hook"` do `pedido.json`: entra inteiro, com o som dele, e a música só começa depois), antes do vídeo falado do GS Focus Hub; os outros sons do hook são os do vídeo copiado, nos mesmos segundos (a 12.4b). O texto do topo, a legenda e os números entram na edição, nunca no prompt.
- **O que fica registrado:** o prompt de cada hook vai no `copy-ia/<data>-<base>/ROTEIRO-HOOK-E-APP.md` do vídeo.
