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

## A régua v3 e a mineração pela extensão do Chrome (11/12/2026 ~18h10)
**O pedido do aluno (~17h55):** conectar o Insta de mineração no Chrome e pedir à extensão do Claude para entrar em cada perfil seguido, olhar os vídeos dos últimos 2 dias e anotar a idade, as views, as curtidas, os comentários, os compartilhamentos, os salvos, os reposts e o link; "deixar ele um pouco mais difícil de passar… para não baixar qualquer vídeo"; e "a conta do Felps… 2 milhões de seguidores. Não vai ter vídeo com 2 milhões de views ou com 4 milhões de views para entrar na regra daquele vezes 1 ou vezes 2".
- **O prompt da extensão:** `PROMPT-EXTENSAO-CHROME.md` (com o `-FONTES.md`; passou na 1.9b). Só leitura, 1 perfil por vez, para no 1º aviso do Insta; num perfil do Chrome só para a mineração (nunca no navegador da Nora, do Meta Business Suite ou do Muse), em lotes de 15 a 20 perfis.
- **A régua v3, no `regua_v3.py`** (roda na tabela da extensão; o site segue na v2, na outra conta, para o uso à mão):
  1. **Fora da curva = 5x o normal da própria conta** (a mediana das views dos 12 Reels mais recentes, sem os fixados, que a extensão calcula na grade), em toda conta. Resolve a conta grande: a do Felps, com o normal de ~100 mil, pede 500 mil (o de 1,5 mi passa), e não 1,8 mi. Os seguidores só entram sem o normal (acima de 500 mil, 0,5x).
  2. **2 números ótimos** entre compartilhamentos (2%), comentários (1%) e salvos (1,5%) para baixar (na v2, 1 bastava); com 1 só visível, ele ótimo e 10x o normal.
  3. **No máximo 2 por conta e 15 no total** (`--top`; eram 10 até 11/12 ~18h30, o aluno: "pode deixar 15 vídeos no máximo"); o resto vira "talvez".
  4. **A mesma legenda em outra conta** (a receita da maioria) soma na força e sobe o "talvez" de 1 número forte.
- **Testado** com os 8 da lista de 03/12 (sem o normal, pelos seguidores), o de 1,5 mi da Alma (com o normal de ~100 mil) e casos inventados: dos 8 de 03/12 (todos "baixar" na v2), **3 passam** (o de 292 mil e o de 83 mil da @mystikjam e o da @cravjulian), 4 viram "talvez" (só 1 número forte) e 1 "não" (a @mireia_vargass1, 129 mil com 13 mil seguidores, abaixo dos 10x); o de 1,5 mi da Alma passa (na v2, com 1x os seguidores, não passava).

### Os lotes (11/12 ~18h20)
O aluno: "salva esse prompt, que depois eu vou te mandar todos os perfis que eu sigo, pra daí você separar em cada prompt… e aí no caso a extensão ela vai devolver em arquivo markdown". Quando a lista chegar:
1. salvar a lista em `referencias-virais/<data>-mineracao/perfis-seguidos.txt`;
2. `python3 -I ferramentas-painel/mineracao/montar_lotes.py <perfis-seguidos.txt> referencias-virais/<data>-mineracao/prompts --por 20` (um `PROMPT-LOTE-NN.md` por lote, com o "Lote NN de MM", a lista e o nome do arquivo `mineracao-lote-NN.md`; o texto é o do prompt conferido, só com a lista dele no lugar);
3. mandar ao aluno um lote por vez; cada `mineracao-lote-NN.md` que volta vai para `referencias-virais/<data>-mineracao/lotes/`;
4. `python3 -I ferramentas-painel/mineracao/nota_geral.py referencias-virais/<data>-mineracao --gravar` (lê os `lotes/*.md`; grava a ordem do 1 ao 15, o `PARA-BAIXAR.tsv` e o `contas.tsv`). O `regua_v3.py` fica só para ver por que um vídeo não entrou.

### A conversa da extensão que some (31/12/2026 ~20h04)
A barra nova da extensão é uma sessão do Cowork, e a conversa fica no histórico da conta: dá para abrir de novo no claude.ai, no aplicativo do computador ou no celular (https://claude.com/changelog/chrome-side-panel-is-cowork; só pelo resumo da busca; no plano Pro, ainda chegando aos poucos). Na barra antiga ("classic"), há relatos de que não salva. **Baixar cada `mineracao-lote-NN.md` assim que ele sai.** Para parar e continuar: `referencias-virais/2026-12-31-mineracao/prompts/PROMPT-PARAR.md` e `PROMPT-CONTINUAR.md`.

### ★ Os Reels, eu baixo (31/12/2026 ~20h25): o aluno não baixa mais nada pelo SnapInsta
`python3 -I ferramentas-painel/mineracao/baixar_reels.py referencias-virais/<data>-mineracao/PARA-BAIXAR.tsv <pasta>` e depois o `minerar.py <pasta> …` (aceita a pasta daqui no lugar do Drive). Sem login: lê a página pública de incorporar. Testado com 17 (7 s). "BLOQUEADO <endereço>" = outro endereço do Instagram: pedir a liberação (`update_environment`). "SEM VIDEO" = só o aluno. Entre 06/11 e 31/12 isso não funcionava ("o Insta não entrega reel sem login para este servidor"); se parar de novo, o SnapInsta segue de reserva.
**A ordem da mineração, desde então:** ele exporta e roda a extensão; o resto é meu.

### O prompt único (24/12/2026 ~11h39)
O aluno: "vai ser um prompt só, com todos os perfis. pode ser? pq ai nao preciso ficar enviando varios prompts, de varios lotes". É o jeito de hoje; os lotes ficam como reserva (saem iguais aos de antes, conferidos byte a byte).
1. `python3 -I ferramentas-painel/mineracao/montar_lista.py <following.json> referencias-virais/<a última>-mineracao referencias-virais/<data>-mineracao <dd/mm>` (24/12/2026): faz o `perfis-seguidos.txt` sem as contas pessoais, as 3 do curso e as que não abriram na última vez; acha quem trocou de nome, pela hora em que o aluno seguiu, e leva o histórico junto; põe quem já deu vídeo primeiro e os fracos no fim. O `following.json` inteiro não vai para o git (tem as contas pessoais);
2. `python3 -I ferramentas-painel/mineracao/montar_lotes.py <perfis-seguidos.txt> referencias-virais/<data>-mineracao/prompts --unico`: um `PROMPT-UNICO.md` com a lista inteira e o `-FONTES.md` (passou na 1.9b com os 142 de 16/12);
3. a extensão salva **um arquivo a cada 25 perfis** (`mineracao-lote-01.md`, `02`…), para não perder o que já foi feito se a conversa parar; se parar, o aluno escreve "continue";
4. os arquivos vão para `lotes/` e para o `nota_geral.py --gravar`.
**O consumo:** medido só uma vez, 14% do limite de 5 h para 18 perfis (11/12); já com a versão econômica; por essa conta, 142 perfis passariam de um limite inteiro. **Mas em 16/12 os mesmos 142 rodaram em ~2h30, em 5 conversas, sem parada anotada**, e o gasto não foi medido: a conta pode estar alta. Numa conversa só, cada passo relê o que já passou, então pode gastar mais que os 5 lotes. Anotar aqui o de hoje e, se for demais, dividir em 2 prompts.

## Ler o Insta da Nora como visitante (24/12/2026 ~17h43; o aluno: "a extensao do claude podia entrar no perfil da nora e fazer a analise do insta dela ne… como se fosse um convidado")
- O prompt: `PROMPT-PERFIL-DA-NORA.md` (as fontes no `-FONTES.md`), colado na extensão do Chrome, no perfil secundário (o da mineração). Volta um `perfil-da-nora.md` com 3 partes: o topo, todos os Reels (link e views) e os 20 mais novos abertos (data e hora, curtidas, comentários, compartilhamentos, legenda).
- **Para que serve:** as views de hoje de todos os posts e os números que faltam no `METRICAS-NORA.csv` (o nora93, o nora98, o aq05, o nora99 e o nora100). São os totais do dia da leitura, não os de 24 h: anotar com a data, sem trocar o de 24 h.
- **O que o visitante não vê:** a retenção, o tempo médio, os países, as visitas ao perfil, os seguidores ganhos e o alcance; e a Página do Face, que só abre nos 5 países liberados. Isso segue pelo print do aluno.

## O último passo: o Hub (25/12/2026 ~03h21; a de 24/12 ficou de fora e o aluno cobrou)
Mineração analisada = Hub atualizado no mesmo turno: os cartões `mineracao/<data>-mNN` (o link e as views do `PARA-BAIXAR.tsv`), as copies que mais se repetem no banco (`refs/aN`, e a que já existe ganha os números novos), os ganchos novos (`refs/gN`) e, com vídeo feito, `copies/noraNNN` e `dias/<data>`. Escrever no `hub/banco/`, rodar o `hub_troca.py`, gravar com o `db_write_files`, ler de novo até "TUDO IGUAL".

## O corte de 24 h, medido (26/12/2026 ~09h39; o aluno decidiu em 26/12/2026 ~09h43: "Até 48 h exatas")
O aluno: "a mineração vai ser das ultimas 24h. se aparecer 1 dia atras, nao vamos mais analisar, pq pode ser video postado a 25h ou a 47h… oq vc acha?"
- **A hora exata sai do link do Reel** (o código depois de `/reel/`), sem abrir nada. Nas 3 últimas minerações, bate com a idade da tela em 349 de 351. O `medir_corte.py` faz a conta. O "1 d" vai mesmo de 24 a ~49 h, e o "2 d", de 48 a 72 h.
- **Quantos passam na régua v3** (até 15, 2 por conta):

| Corte | 14/12 | 16/12 | 24/12 |
|---|---|---|---|
| até 24 h | 1 | 3 | 4 |
| até 36 h | 2 | 8 | 8 |
| até 48 h | 7 | 15 | 15 |
| até 72 h (o de hoje, com o "2 d") | 14 | 15 | 15 |
- **Os 2 vídeos da volta vieram de virais de mais de 24 h** na hora da mineração: o nora102 (o maior no Face), ~46 h; o nora101 (o maior falado do Insta), ~66 h. São 2 casos.
- **O que vale:** 48 h exatas pelo link (os de até 24 h na frente valeram até 01/01/2027, quando a nota entrou). O `nota_geral.py` faz sozinho; no `regua_v3.py`, se nenhum Reel mostrar horas, dizer a hora da leitura com `--lida "26/12/2026 14:30"`.

## ★ A nota de conjunto (a 13.3b; aprovada pelo aluno em 01/01/2027 ~10h54: "Sim")
**O caminho de toda mineração:** os lotes em `lotes/` → `nota_geral.py <pasta> --gravar` → `baixar_reels.py <pasta>/PARA-BAIXAR.tsv <scratchpad>` → `minerar.py` → `mais_repetidas.py <pasta>` (no empate, com o `--funil`, desde 02/01/2027: o trecho do CTA e o do funil) (as copies na ordem) → a resposta ao aluno, com a nota e os números de cada uma.
- Os pesos, a escala e o empate estão no começo do `nota_geral.py`. Mudar um peso só com o ok do aluno.
- **O que a régua v3 perdia:** sem salvos na tela, as "2 reações fortes" viravam comentário e compartilhamento, sempre os 2; em 31/12 isso deixou fora o de 2,0 mi.
- **O teste:** `python3 -I ferramentas-painel/testes/testar_nota_geral.py` (14 checagens). Em 24/12 a regra dá as letras (o mesmo vídeo que a Nora copiou), a chave no limão (o outro vídeo da mesma conta, o de 1,0 mi) e a loteria (o mesmo).
