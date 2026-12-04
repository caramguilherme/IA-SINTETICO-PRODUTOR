# O site "Baixar ou não" (a régua da mineração, 03/12/2026)

**Link (conta tiklojinhodogui):** https://claude.ai/artifact/52yGZpvRzAbNmxt8SKQpVJ (slug `20aaf99b-98b9-40d3-a0f6-196bd9d7579d`). O arquivo é o `index.html` desta pasta; para mudar, editar aqui e republicar com `publish_files` (slug + base_version).

**O pedido do aluno (03/12 ~10h20):** "não quero ficar te mandando qual vídeo baixar e qual vídeo não baixar. Eu queria que tivesse regras… um site rapidão… a página tem tantos seguidores… o vídeo deu X visualizações… já mostra pra mim se é pra baixar ou não"; em conta grande, "não vai ter vídeo de 3 a 5 milhões… outras travas… com base em engajamento"; "não com base em mediana dos últimos vídeos"; "vídeos que foram postados nos últimos 2 dias, não nos últimos 3".

## A régua (v1)
- **Idade:** só vídeos de até 2 dias (a regra do aluno de 03/12; antes eram 3, `FILA`, 26/11).
- **Piso de views:** 20 mil com 1 a 2 dias, 15 mil de 12 a 24 h, 10 mil até 12 h.
- **Alcance pelo tamanho da conta:** até 100 mil seguidores, 5x os seguidores (o Thi Hernandes, dicas de 26/11); de 100 a 500 mil, 1x; acima de 500 mil, 0,5x (as 2 faixas grandes são régua minha). Com menos de 2 dias, a régua cai junto (×0,5 até 12 h; ×0,75 de 12 a 24 h).
- **Ou 3x o normal da conta**, se o aluno preencher o normal de olho na grade (opcional; o critério da mineração de 29/11).
- **Engajamento, em % das views** (a régua do Kallaway, `MATERIAIS-DICAS-INSTA-26-11/LEIA.md`): compartilhamentos ótimo ≥ 2%, médio ≥ 0,75%; curtidas 6% e 3%; salvos 1,5% e 0,5%; reposts 0,3% e 0,1%; comentários 1% e 0,2%. Campo vazio = o post não mostra.
- **O veredito:** passou no alcance = baixar (ou talvez, se todos os números visíveis forem fracos: view sem reação); sem passar, com 40% da régua de alcance: 2 ótimos = baixar; 1 ótimo e 1 médio, ou 1 ótimo sendo o único visível = talvez; o resto = não. "Mesmo roteiro em outra conta" sobe um degrau (a receita da maioria). Conta que vende Appyon: aviso de "modelar a estrutura, nunca copiar a fala" (22/09).
- **A força (0 a 10)** só ordena a lista: o alcance (até 4x a régua), o engajamento (compartilhamentos ×1,5 e comentários ×1,25, a Hayley, 26/11) e o roteiro repetido.
- **Opcionais para a análise:** quem aparece (IA, pessoa real, sem pessoa) e a idade aparente (até 35, 35 a 50, 50+): para a pergunta do aluno sobre a idade da avatar.

## Conferido (03/12, Playwright, 390 px e 1200 px, sem erro no console)
Com os números da mineração de 29/11 (supondo 1 a 2 dias): o de 1,5 mi da @soyalma_navarro e o de 40,2 mil da @itsoliviasinclair_ = baixar; os da @claire_mayaus (87,3 mil) e da @takedanaomi_ (67,9 mil) = não, e baixar com o normal preenchido (21 mil e 22 mil); o v1 da astróloga (431 mil views, salvos 6,4%, comentários 0,33%, reposts 0,12%, numa conta de 1,2 mi suposta) = talvez.

## Como a lista chega
O aluno salva cada vídeo avaliado; a lista fica no navegador dele (localStorage, só como rascunho) e vai para mim pelo botão "Copiar a lista para o Claude", junto com os vídeos baixados (Drive). A régua muda com o uso: anotar aqui cada ajuste, com a data.

## O campo "Áudio do Reel" (03/12 ~16h, versão 1796310671-80aa, no mesmo link)
- **Por quê:** o nome da música não sai da análise do som (o `ferramentas/analisar_audio.py` diz onde entra o riser, se tem música e de que tipo, mas não o nome). O Reel mostra o nome embaixo do perfil, com a notinha: "Áudio original" ou "Música · Artista".
- **Como:** campo opcional; vai na lista e no texto copiado para mim ("áudio: …"); limpa a cada vídeo salvo. Testado no Chromium (salva, aparece na lista, vai no texto; sem erro no console).

## A régua v2 (03/12 ~16h25, versão 1796325851-27a4, no mesmo link)
**O pedido do aluno:** "deixar ele um pouco mais difícil para aprovar um vídeo… eu não quero, tipo, olhar 10 contas e… ter 15 vídeos para baixar… pegar realmente o vídeo que tá bem… com views… com engajamento… fora da curva".
- **Piso de views:** 30 mil com 1 a 2 dias, 22,5 mil de 12 a 24 h e 15 mil até 12 h (eram 20, 15 e 10 mil).
- **Fora da curva pelos seguidores:** até 100 mil, 10x (eram 5x); de 100 a 500 mil, 2x (era 1x); acima de 500 mil, 1x (era 0,5x). Com o normal da conta preenchido, vale 5x o normal (eram 3x) no lugar da regra dos seguidores.
- **O engajamento ficou obrigatório:** para baixar, 1 número ótimo entre compartilhamentos, comentários e salvos (ou 2 ótimos quaisquer). Sem nenhum preenchido, o máximo é "talvez"; com só médio, "talvez"; com tudo fraco, "não". Saiu o caminho de baixar sem passar no alcance.
- **No máximo 2 por conta:** da mesma @, só os 2 mais fortes ficam em "baixar"; o 3º em diante vira "talvez" na lista e no texto copiado. O contador avisa quando passa de 10.
- **Testado no Chromium (sem erro no console):**
  - o de 1,5 mi da @soyalma_navarro dá "talvez" sem engajamento e "baixar" com os comentários;
  - o da @claire_mayaus (87,3 mil, com o normal de 21 mil) dá "não", porque precisava de 105 mil;
  - uma conta de 20 mil seguidores com 90 mil views (4,5x) dá "não";
  - o 3º vídeo forte da mesma conta vira "talvez".

## A idade como o Insta mostra (03/12 ~17h, versão 1796327994-d6f7, no mesmo link)
- **O pedido do aluno:** "no insta os videos aparecem 'x horas atras' se for até 23h atras… 24h, aparece 1 dia atras… 2 dias atras… se for 3 dias atras eu nem olho".
- **Os botões:** até 12 h (a régua × 0,5), 13 a 23 h (× 0,75), "1 dia atrás" e "2 dias atrás" (a régua inteira). Saiu o "mais de 2 dias". Testado no Chromium, sem erro.
- **A lista salva não se perde:** ela fica no navegador do aluno, com a mesma chave (`mineracao-nora-v1`) desde a 1ª versão; republicar não mexe nela. Os vídeos salvos antes guardam o veredito e a idade escrita da hora em que foram salvos.
- **O site está público desde ~17h** (o aluno abriu o compartilhamento): republicar pede `shared_live: "public"` e o título "Baixar ou não".

## Os sons viram galeria (04/12/2026; regra 12.4b, com trava)
Depois da análise do som, o `minerar.py` roda o `../ferramentas/galeria_sons.py`: os efeitos fora da fala de cada vídeo vão, sem a voz, para `../ferramentas/sons/galeria-mineracao/<data>/`, e o mapa de onde entram (a frase antes e depois, o volume contra a voz) para o `som/ONDE-ENTRAM-OS-SONS.md`. Rodar com `--mineracao referencias-virais/<AAAA-MM-DD>-mineracao` para o mapa ir direto para a pasta da mineração. Efeito mais de 25 dB abaixo da voz fica fora (é o silêncio entre as frases).
