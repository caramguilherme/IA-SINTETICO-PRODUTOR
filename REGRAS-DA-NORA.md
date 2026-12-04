# REGRAS DA NORA (o único documento de regras: aprovado pelo aluno em 26/11/2026 09h, "1- aprovado"; era o `REGRAS-RASCUNHO.md` de 24/11, posto em dia em 25/11 17h35)

**Como vai funcionar, se você aprovar:**
- Este é o **único** documento de regras. Toda regra em vigor está aqui, uma por linha, com a data e de onde veio.
- Os outros arquivos (`CLAUDE.md`, `LICOES`, `FILA`, `FATOS`, Clone, Comunidade) ficam só com o histórico, o porquê e os números. Nenhuma regra mora neles.
- Regra que muda: a linha velha sai daqui e vai para o `HISTORICO-REGRAS.md`, com a data. Nunca duas versões da mesma regra.
- Regra nova só entra com o seu ok. Eu escrevo a linha, você aprova, e ela entra aqui e na conferência do gerador do painel.
- O gerador do painel confere as regras marcadas com **[trava]**. Se uma falhar, o painel não sai.
- **Vale desde 26/11/2026 09h.** As decisões das seções 15 e 16 de 25 e 26/11 foram passadas para as seções certas no pente fino de 01/12, e o texto delas foi para o `HISTORICO-REGRAS.md`. As travas no gerador do painel seguem pendentes comigo, menos a 4b e a 11.9, que já estão no `conferir-painel.js`.

---

## 1. Como eu trabalho (antes de responder e antes de qualquer painel)
1. Antes de afirmar um fato ou de pedir algo, procuro com o `buscar.py` (3 ou mais termos) e leio a parte do `FATOS` sobre o assunto. O que você já mandou, eu não peço de novo. Número se procura também com vírgula, com espaço e por extenso ("30 a 40%", "30, 40%", "trinta"). (07/11, P38 e P47; 25/11)
2. Se não achar, digo "não achei" e onde procurei; nunca "não está registrado" sem procurar. (07/11, P47)
3. Antes de escrever uma hora, rodo o relógio (`date`). (19/11)
4. Antes de todo roteiro, painel ou fala nova, leio inteira a lista do `CLAUDE.md` (seção 0, item 1): **este documento**, a pesquisa oficial do Manifestation, o quadro de testes da `FILA`, a mineração mais recente (o `RECEITA-DA-MAIORIA.md` e o `LEIA.md` da pasta mais nova de `referencias-virais/`), as `LICOES-ATIVAS.md`, o `CLONE-ATIVO.md`, as aulas de copy do Kobata e a aula do Iorhan de 27/11 com os 3 prompts do Copy Hub. No roteiro, escrevo o que li e o que não li. (18/10, 17/11, 24/11, 26/11, 27/11, 28/11)
4b. **Toda copy nova passa pelos 3 prompts da aula de copy com IA (o Iorhan, 27/11), na ordem, antes do painel** (as skills `estrutura-invisivel-copy`, `modelar-copy-vencedora` e `variacoes-copy`; o doc em `MATERIAIS-AULA-27-11-IORHAN/`):
   - (1) a estrutura invisível da copy de base (o viral escolhido ou o nosso vídeo que acertou); (2) a modelagem, com o Gancho A e o Gancho B; (3) as variações, com 20 ganchos, 5 corpos e 2 CTAs, para peneirar;
   - os 3 ficam em `copy-ia/<data>-<base>/` (`1-ESTRUTURA-INVISIVEL.md`, `2-MODELAGEM.md` e `3-VARIACOES.md`), o pacote do painel aponta para a pasta (campo `copyIA`) e você escolhe os ganchos antes do "pode montar";
   - na cópia frase por frase que você pedir, os 3 rodam do mesmo jeito sobre o vídeo copiado, e você escolhe entre a cópia fiel e o que saiu deles;
   - com o corpo repetido (o pacote de um vídeo que acertou), os ganchos novos saem da matriz já salva desse corpo.
   - **(4) desde 04/12, a potencialização** (decisão do aluno, 04/12 ~00h50: "pode rodar ja no nora92 em diante"): a copy final passa pelo prompt de potencialização com a linguagem nativa do nicho e o Manifestation Swipe File (o Iorhan, Copy Hub; `MATERIAIS-COPY-HUB-MANIFESTATION-IORHAN/`), com as nossas travas por cima; o resultado vai para `4-POTENCIALIZACAO.md`, com uma seção `## <painel>` por painel. **[trava no `conferir-painel.js`: do nora92 em diante e nos aquecimentos, o painel sem a sua seção no `4-POTENCIALIZACAO.md` não passa]**

   **[trava no `conferir-painel.js`: do nora90 em diante, o painel sem a pasta e os 3 arquivos não passa]** (decisão sua, 01/12 ~17h: "eu acho interessante da gente usar… isso ta registrado nas regras? vc nao vai esquecer novamente ne?"; de 23/11 a 01/12 os prompts ficaram parados porque estavam só na leitura e no diário, sem regra nem trava)
5. Painel só depois de um "pode montar" seu. Pergunta sobre o painel não é liberação. (13/11)
6. Todo painel novo diz, antes de montar, qual teste do quadro da `FILA` ele leva e como se mede. (24/11)
7. Painel vivo: se o post muda de dia ou de horário, releio o painel inteiro (o "tonight", o "today" e o mês pela costa leste dos EUA, Brasília −2 h; desde 04/12 a fala não leva data com prazo, regra 3.9) e republico sozinho. (19/11)
8. Toda resposta do Clone passa pela conferência com as aulas; se houver contradição ou citação errada, a próxima pergunta já vai pronta, com até ~4.000 caracteres. (15/11, 19/11)
9. Número, limite ou regra que eu passar vem com a fonte. O que é relato de 1 pessoa ou opinião, eu digo que é. O que não consegui conferir, digo que não consegui. (23/11)
10. Não invento: na cópia da maioria, copio **um vídeo real que se repete**, item por item; nunca monto uma cena com peças de vídeos diferentes. (23/11)
11. Quando você pergunta "por quê", só respondo o porquê; não mudo nada sem você pedir. (11/11)
12. Nunca suponho que não vai dar tempo: dou o prazo real e deixo tudo pronto do meu lado. (16/11)
13. Na resposta: começo pelo que você faz agora; texto para copiar pronto; digo qual arquivo anexar e de onde. (05/11)
14. Tudo o que você conta da sua vida que mexe no projeto vai para o `FATOS` no mesmo turno. (17/11)
14b. **Texto para você copiar vai sempre na ÚLTIMA mensagem da resposta, depois de todas as ferramentas.** O que eu escrevo antes de rodar uma ferramenta pode não aparecer para você. (26/11 ~17h30: 2 vezes no mesmo dia você não recebeu o texto, a resposta ao th e a pergunta da comissão: "vc nao me mandou", "vc nao me sugeriu a mensagem")
14c. **Tudo o que eu escrevo para você vai em português, inclusive os avisos curtos entre uma ferramenta e outra.** Em inglês, só o que vai para o vídeo, a legenda, o Muse e a Central. (26/11 ~21h20: "para de escrever em inglês… eu sou brasileiro… eu não tô entendendo nada"; eu tinha mandado em inglês os avisos de andamento do curto e do nora81)
15. Material novo (aula, doc, print, link): guardo o original inteiro, escrevo o `LEIA.md` (o que li e o que não deu para ler), levo as ideias para a `FILA` e faço o commit, no mesmo turno. (15/11)
16. Commit e push a cada mudança, na branch `claude/lucid-planck-zz5ob8`. A `main` só com o seu ok. (desde outubro)

- **Proposta de regra nova nunca fica parada esperando.** Ela vai para a seção 16 e, na mesma resposta, como pergunta direta a você, com a trava pronta. Enquanto você não responde, o painel novo já sai com ela quando ela só muda a forma do prompt (não a copy), e eu digo isso na resposta. (02/12 ~03h: a 16.1, a regra contra os erros do Muse, ficou parada desde 01/12 03h, e o nora90 errou exatamente nos takes que ela pegaria. O seu "se é uma regra, tem que ser lida antes de fazer as coisas")

## 2. Honestidade e segurança (nunca; não vira teste)
1. Nunca: depoimento, resultado de cliente, número de atendidas, celebridade, credencial ou preço inventados. Prova só real (Trustpilot de `provas-trustpilot/`). (HONESTIDADE; P42)
2. Nunca: nome do app, preço, comissão, afiliado. (P15, P41; Appyon) **O "free" saiu do "nunca" em 27/11 ~14h10, por decisão do aluno** ("o funil ta validado… a questão é fazer as pessoas chegarem nele. entao usar o free, eu nao vejo problema"): não é falso, porque a VSL abre com "Congratulations on requesting your free card reading" e o pago (US$ 19 e depois US$ 29 por mês) é a guia de 2026, oferecida aos 16:00. Vale só no sentido verdadeiro ("a quick, free reading in my stories"); nunca "completely free", "no cost" nem "free forever". A regra oficial da Appyon diz "NUNCA NO VÍDEO: … 'grátis'" (pesquisa oficial), então a entrada é medida como teste: o checkout e a venda por clique (`FILA`, 27/11).
3. Nunca afirmar um atributo pessoal dela (pobre, dívida, religião, saúde). A condicional ("If you…") pode. (aula 35, 0:25:07; 16/11)
4. Nada de saúde ou cura. (P15) **O "falar em nome de parente falecido" saiu em 29/11 ~11h40, decisão do aluno** ("pode tirar essa regra. se tiver que usar, vamos usar"): na mineração de 29/11, 5 vídeos de 4 contas abrem com o parente no céu.
5. Nada a partir de foto de pessoa real, **exceto** a avatar de perfil novo pelo FaceBlend (2 fotos do Pinterest ou Pexels), conferindo que o rosto final não lembra nenhuma das duas. (03/11; 24/11)
6. Não copiar a fala de quem vende Appyon: modelar a estrutura e reescrever. (aviso oficial de 22/09)
7. Insta e Face da Nora nunca vinculados. Nunca ligar a monetização do Face. (outubro)
8. A conta do Muse isolada de tudo o que é da Nora e seu na Meta: e-mail só dela, sem o seu celular, nunca entrar com Face ou Insta, nunca pela proxy da Nora, o Muse nunca posta. (18/11)
9. No Insta: nunca direct com link; nunca rajada de ações (curtir, comentar, seguir em sequência); depois de uma verificação, 24 h sem curtir, comentar, seguir ou responder. (17/11; R62)
10. Antes de abrir o Insta, conferir o IP e os EUA no mylocation.org; com a proxy fora, não abrir a conta por outro IP. (17/11, 19/11)
11. Post fraco fica no ar: nunca apagar. (aula 35)
12. Não contornar o filtro de política (do Flow ou do Muse) com truque; trocar a palavra ou o gesto que barrou. (24/10)

## 3. Copy no Insta
1. **Fazer igual à maioria das contas da Auraly** (`RECEITA-DA-MAIORIA.md`): no Insta, a receita passa na frente das regras de copy da P42. (decisão sua, 23/11 15h34)
2. A mesma copy pode voltar, mas cada post do Insta é **gerado de novo do 1º ao último take**, com outra roupa ou outro cenário. Nunca reaproveitar o arquivo de outro post. **[trava: roupa diferente do post anterior]** (decisão sua, 24/11 11h10; nora76 parado em ~135)
2b. **No Insta, a abertura (os 2 a 3 primeiros segundos) nunca repete a do post anterior.** **[trava]** (aprovada em 25/11; a canela no copo d'água foi 3 vezes e o skip subiu a cada uma: 55,9%, 64,0% e 67,8%)
3. Até 22 palavras por take, inglês dos EUA. **[trava]** (P6, P41) **Fala traduzida de um vídeo em português passa pela revisão do inglês dos EUA antes do painel** ("cash", "New Year's Eve", "get specific" e as frases que soam traduzidas). (a 16.2, aprovada pelo aluno em 02/12 ~14h40: "3- sim")
4. Na fala gerada, nunca a palavra "link" (o filtro barra; a fala diz "check my story" ou "the first comment"). **[trava]** (13/11)
5. **As cartas liberadas (04/12, decisão do aluno: "pode liberar cartas sim"; a decisão S2 do sprint):** cartas no hook visual e na fala, como nos vídeos da mineração (as 2 cartas com o "1" e o "2" em cima, e quem assiste escolhe e comenta o número). A regra antiga ("sem cartas na fala antes do quiz", Gustavo, 03/11) foi para o `HISTORICO-REGRAS.md`; a trava de palavra do gerador já não barra "card".
6. Com a carta ou um objeto parecido com cartão na mão: sem "receive", "lock in" e "claim" na fala. (14/11)
7. O pedido de comentário do Insta muda a cada post, nunca o mesmo duas vezes seguidas. **[trava]** (17/11, 24ª leitura)
7b. **No Insta, a fala pede engajamento: comentar, salvar, mandar para alguém e seguir.** "do nora91 em diante, a gente precisa que a pessoa engaje no vídeo. comente, salve, encaminha pra alguém. ja descobrimos que isso faz o vídeo ser mostrado pra mais pessoas. se ngm interage, o insta nao entrega o video" (decisão sua, 02/12 ~03h; o "Me siga" do CTA da aula 2 do sprint, 01/12). No pacote do nora81: o envio para outra mulher no T09 ("send this video to a woman who needs this blessing too"), os selos, o toque duplo e o "amen" no T10, e o "So follow me and tap my profile picture" no CTA. O A/B "sem nenhum pedido × os selos" (o "Guidelines" do Insta, 27/11) saiu da fila. No Face, nada muda (4.1).
8. Quando a fala for a copy leve (não a da maioria): a 2ª frase (dos 4 aos 8 s) valida a rotina ou o sintoma dela antes da promessa; o CTA diz para quem é, o que ela ganha, o que tem do outro lado e por que clicar; sem medo nem ameaça. (R48; aula 64, 0:14:59; P42)
9. **Sem data com prazo no vídeo e no post, no Insta e no Face:** na fala, na caixa do topo, nas legendas, nos comentários e no story, nada de mês com dia ("December seventh", "DECEMBER 7TH"), dia da semana com prazo ("before Saturday", "this Sunday") nem data em número ("12/12"); o mês sozinho só no próprio mês do post ("the best December" em dezembro). No lugar, a urgência que não vence: "If this video appeared to you today" (o Ângulo 02 da pesquisa oficial, "Se este vídeo te encontrou hoje"), "this week", "in the next 7 days", "Not every woman will see this video today" (as aulas do Kobata), "this message won't find you twice". Na cópia da mineração, a data do original vira uma dessas, com o mesmo sentido. Vídeo cujo tema é uma data (o portal 12:12, a lua nova) só com o seu ok, como exceção. **[trava no `conferir-painel.js`, do nora92 em diante e nos aquecimentos]** (decisão sua, 04/12 ~20h40: "pode sim, isso vira regra"; o Caio1094 em DM, 04/12 10h00: "gera escassez na hora blz, mas quando passa a data não entrega mais… Já tive vídeo viralizado pra 1M depois de 3 meses"; o seu "quem assistir dps, vai ver de data e nao vai mais fazer sentido"; o nora92, o nora93, o nora95 e o nora97 já foram trocados às ~20h10)

## 4. Copy no Face
1. A versão do Face sai **sem**: selos, "mande para você", promessa de dinheiro, os 7 minutos, o "amanhã às 10" e **ameaça por não interagir**. **[trava]** (P42 vale no Face; 23/11; 24/11 17h50, depois da Hawllie Hill) **[04/12 ~00h, decisão do aluno: o Face volta a pedir comentário, nunca em troca de algo.** "os videos no face precisam voltar a pedir comentario, se na aula o gustavo falou da dm automatica la, é pq o video pede um comentario… nao precisa pedir pra comentar em troca de algo, 'comente 222 se vc acredita no que eu falei'; 'comente amen se vc tem fé que vai receber essa benção'". A palavra pedida é a da DM automática do Face; muda a cada vídeo (3.7). Nos aquecimentos, o Face leva o mesmo pedido de seguir e comentar do Insta.]
2. A versão do Face abre com um **Take 1 gerado novo** (não o do Insta); o mesmo corpo pode ir no mesmo dia. **[trava]** (decisão sua, 24/11 10h59; nora76-FACE 1,6 mil)
3. A fala do Face termina mandando para o 1º comentário ("Check the first comment below to get your reading."). (decisão sua, 24/11 11h51)
4. Variação só de edição (espelho, filtro, 1,1x, recorte) não entra no Face: toda peça leva uma parte gerada nova. (21/11: 4 de 6 travaram)
5. Post só de texto fica fora do Face. (R54)
6. Texto e números entre 8% e 92% da largura (o Face corta as laterais no iPhone). **[trava na edição]** (P43)
7. O Arcanjo Miguel pode no Face. (decisão do aluno, 25/11 17h20: "mantem no face, pq deu certo"; o nora75-FACE ao nora77-FACE)
8. **Em teste, não regra:** sem "prosperity", "abundance" e "scarcity" no Face (e sem a #abundance). (25/11; 33ª leitura: Páginas de manifestação derrubadas; o aluno: os que foram bem no Face tinham essas palavras)

## 5. CTA, legenda, comentário fixado e respostas
1. CTA falado padrão: "Now pay attention: tap my profile picture and check my story. Three quick questions, and your private reading is ready." (o da maioria é a exceção, no braço que copia a maioria). (R78 a R80, 19/11)
2. Legenda do Insta: o gancho + "Your private reading is waiting in my story." + o pedido de comentário do dia + 3 a 5 hashtags do nicho, em inglês. (R17, R20; 11/11)
3. Legenda do Face: sem pedido de comentário; aponta para o 1º comentário. (24/11)
4. Comentário fixado do Insta: sem link. (P41)
5. Comentário da Página no Face: com o link FACE **inteiro**, terminando em `&aff=dl7zx6ks`, sem a prévia, fixado pelo app no celular. **[trava: o link confere letra por letra com o do `FATOS`]** O texto da frente muda a cada vídeo, e um texto só volta 2 semanas depois do último uso. (14/11, 17/11; 25/11, depois da Zahzinha na 33ª leitura)
6. Respostas aos comentários: em público, à mão, nunca o mesmo texto duas vezes seguidas, apontando para o story (Insta) ou para o comentário da Página (Face). "Scam" e ataque: ocultar. (03/11)
7. Directs parados desde 13/11; se voltarem, em 2 passos (a 1ª sem link). (12/11, 13/11)

## 6. Story e links
1. **Story novo todo dia (desde 04/12; decisão do aluno: "story novo todo dia sim, aprovado"; a aula 4 do sprint), congruente com o vídeo de venda do dia, postado com o vídeo das 21h:** uma tela só, a imagem do painel do dia, o texto curto em inglês com a mesma promessa do vídeo, o adesivo de link com texto próprio, um emoji apontando, música calma e o rótulo de IA; no Face, a mesma imagem com o botão de link. Antes: o mesmo story repostado antes de vencer. Sempre com o link (adesivo). (R1, R2; Gustavo, 03/12: "não pode ter uma conta sem story")
2. Link só no story (STORYIG no Insta, FACE no Face) e no comentário da Página. Nunca na bio, nunca encurtador. **[trava]** (11/11)
3. Story no estilo do texto nativo do Instagram (caixas do próprio app no meio da tela, adesivo com texto próprio). (18/11)
4. Eu lembro você de repostar antes de vencer. (rotina)

## 7. Postagem e volume
0. **O rótulo de IA em todo post e em todo story, no Insta e no Face** (desde 04/12; o aluno: "rotulo de ia nos posts eu vou começar a colocar, no perfil/pagina ja tem"; o aviso do Gustavo de 03/12 11h12 e o "Conteúdo realista de IA sem rótulo" do Face).
1. **[De 03 a 05/12, decisão do aluno (03/12 ~11h): 5 por dia no Insta, 3 aquecimentos (de dia e às 18h; o 1º de hoje "assim que der… muito antes das 18h") e 2 vendas (21h e 0h, o nora92 ao nora97). Os horários dos aquecimentos são o teste do horário (`METRICAS-NORA-LEIA.md`, 03/12 ~10h50).]** **Insta: 3 por dia, às 17h, 20h30 e 0h00 (3h30 entre um e outro), cada um com abertura e formato diferentes e gerado inteiro de novo.** (decisão do aluno, 26/11 09h20: "pode ser 3 por dia no insta… 17h, 20h30 e 00h"; no lugar dos 2 por dia de 14/11 e da regra das 4 h entre posts, que era opinião do Clone, R36; as aulas falam em 4 a 6 por conta: aula 11, 1:15:40; aula 51, 1:06:41)
2. **Face: 4 por dia, às 12h, 17h, 20h30 e 0h00** (decisão do aluno, 26/11 09h20): às 17h, 20h30 e 0h00, os 3 vídeos do Insta na versão do Face; às 12h, um corpo que já rodou no Face com um Take 1 novo, gerado. (Antes: 16h, 19h30, 21h30 e 0h00, de 25/11 01h20, R92.) Até 6 por dia se estiver estourando (aula 11, 1:15:40: "mais que 6 eu não acho inteligente"). (R38, R92)
3. Sempre ao vivo, nunca agendado (na Nora). (leituras de outubro; o agendado é teste só em conta nova)
4. Atrasou: posta assim que der, e o próximo respeita o espaço da grade. (11/11)
5. Aquecimento antes de postar: não precisa; se você quiser, só passivo. (aula 14, 1:43:23; R62)
6. Eu lembro você perto de cada horário do Face, com a peça e onde ela está. (17/11)

## 8. Avatar, roupa, cenário e bandeira
1. **Desde o nora86 (29/11), a avatar é a nova, a da `MATERIAIS-NORA-V4/nora-v4-blueprint.png`** (decisão do aluno: "JA VOU USAR ELA NO NORA86 EM DIANTE"; o rosto saiu do FaceBlend). Antes: a personagem desta conta não troca (avatar nova só em conta nova, ou depois de ~3 semanas de flop, por decisão sua). Sem a pintura no rosto pode. (R19, R21, R79; call de 18/11) **[04/12 ~13h40, decisão do aluno: "a partir do nora92, e do aq02": a Nora com ~40 anos, a `MATERIAIS-NORA-V5/nora-v5-blueprint.png` (o caminho A da outra IA; os 2 prompts em `MATERIAIS-NORA-V5/PROMPTS.md`); o nora91 e o aq01 ficaram na v4b.]**
2. Roupa lisa de casa, sem estampa, diferente da do post anterior do Insta. **[trava]** (receita da maioria; 24/11) **Na cópia com a roupa e o cômodo iguais aos do vídeo de referência, eu confiro as cores contra o post anterior da Nora antes de montar.** (a 16.3, aprovada em 02/12 ~14h40)
3. A bandeira dos EUA em toda cena nova: num quadro com moldura ou pendurada na vertical, maior, nunca colada chapada na parede; sem tapar rosto nem mãos. (16/11; 24/11 17h54) Na peça só do Face, nenhuma bandeira posta na edição: a restrição de país da Página já filtra; no vídeo que vai ao Insta também, a bandeira vai junto para o Face (decisão sua, 25/11 16h35 e 16h36).
4. Um cenário por vídeo, o mesmo em todos os takes. (pesquisa oficial; receita)
5. **Cada vídeo num lugar que a Nora nunca usou: outra parede, outra luz e outro jeito de mostrar a bandeira** (no quadro, pendurada na vertical, no mastro, na varanda, no broche). Nada de repetir a parede bege ou creme com a bandeira no quadro, que foi a cena do nora77 ao nora85. A cópia de um vídeo da mineração copia a ação, o objeto e a fala; o cenário muda sempre. (o aluno, 29/11 ~12h30: "vc viu os videos de mineraçao fazendo 5 videos iguais, no mesmo lugar? nao viu, eles mudam o cenario todo")
6. Produto de marca (a canela, o sal, o café) sempre com o rótulo real de frente e legível, com a foto do produto de `ferramentas-painel/referencias-produtos/` anexada na imagem. (13/11; o aluno, 29/11 ~12h30: "faltou a marca no pote de canela")

## 9. Imagens (no Muse, só com a folha da avatar: desde o nora86, a `nora-v4-blueprint`; antes, Flow, Nano Banana Pro, x4, 0 crédito)
0. **As imagens saem no Muse**, na conversa da Nora, só com o blueprint anexado, 1 por vez. O aluno gostou depois de ~2 dias e tirou a reserva no Flow dos painéis. (o Flow bateu o limite em 26/11; decisão do aluno, 27/11 ~18h50: "to gerando as imagens no muse, ja faz uns 2 dias, e to gostando muito")
1. Prompt em inglês, detalhado: enquadramento, cada mão com o lado da imagem, o objeto em cm, o que NÃO aparece. (P16, P32)
2. Imagem nova da Nora = EDIÇÃO de uma imagem dela já aprovada + a folha, pedindo "same woman, same face". (14/11)
3. Todo prompt de imagem leva a frase do iPhone (foto casual de celular, pele natural, sem estúdio). (Felps, 10/11)
4. Sem brilho, estrela ou luz feitos pela IA em objeto ("shining", "glowing" fora). (15/11)
5. Texto escrito em objeto na mesa sai virado: não insistir mais que 1 rodada; eu giro na edição. (18/11)
6. O prompt do vídeo só fecha depois de ver a imagem escolhida (a mão que segura e a mão livre pela imagem). (14/11)
7. Carta na mão: na altura do peito, a um palmo do rosto. (aula 25)

## 10. Vídeos no Muse
1. Cada prompt pede "exactly ONE video clip, only one version". (18/11)
2. **O aviso do Muse dá o nome do arquivo de cada clipe**, e a mensagem dos clipes 07 em diante repete os nomes. **[trava]** (23/11 18h52; 24/11 18h35)
3. Todo prompt leva o perfil de voz LIVRE da Nora + o texto de consistência de voz (`voz_consistencia.py`). **[trava]** (19/11, 23/11)
4. Ordem: o corpo primeiro; depois o T01; por último os takes só do Face; tudo na mesma conversa da Nora. **[trava]** (24/11 18h02)
5. Take extra (só do Face ou reserva) leva o número depois do último take (T14, T15…), com "FACE" no nome. **[trava]** (24/11 18h30)
6. Movimentação sem nenhuma palavra da fala; a SPEECH RULE (só as palavras do take, uma vez, e boca fechada no fim). **[trava]** (P32, P33)
7. Se recusar: "Generate prompt X again, exactly as written"; nunca deixar o Muse reescrever a fala; a troca é a reserva do painel. (18/11)
8. Sem limite por dia conhecido; se aparecer o erro de limite, você avisa e eu ajusto o horário. (23/11)
9. Nunca perguntar o saldo de créditos ou de tokens: você avisa quando acabar. (16/11)
11. **[VALE DESDE 26/11 ~18h35: deu certo no nora80 (a Central dividiu os 15 takes certo e o Muse gerou os 15 com a fala certa, conferida palavra por palavra); substitui a 10.10.]** **Todo take passa pela Central de animação, com todos os campos preenchidos** (o LIVRE, a voz, o prompt de consistência de voz, a movimentação de cada take), inclusive os só do Face e os avulsos: os do Face vão no fim da mesma colagem, e o Muse gera tudo de uma vez. Nada de prompt de take escrito à mão. (decisão do aluno, 26/11 ~17h15: "se der certo, isso vira regra… pra parar de gerar manual. sempre passando pela central de animação, preenchendo todos os campos")

12. **Nada de clipe de mão desenhando ou escrevendo** (o B-roll do passo a passo), salvo pedido seu. O Muse faz o traço aparecer sozinho. (decisão sua, 01/12 ~02h20: "eu nao vou fazer mais esses hook visuais nao… fica me dando prompt porco, sem detalhes, e dps eu tenho que ficar refazendo video 2h20 da manha")

13. **A fala de cada take do Muse:** (a) nenhuma palavra de conteúdo repetida entre 2 frases do mesmo take ("seal… seal", "reading… reading", "write… / I'm writing…"): troco a palavra ou junto numa frase; (b) nenhuma abertura de até 3 palavras sozinha antes da vírgula ("In seven minutes,", "One more thing,", "You're not crazy,"): as mesmas palavras em outra ordem; (c) o aviso do Muse dá a contagem de palavras, a 1ª e a última palavra e os segundos de fala de cada Prompt. **[trava: o `conferir-painel.js` e o gerador, do nora91 em diante]** (proposta em 01/12 ~03h, depois do nora89, e parada na seção 16 esperando o seu ok; o nora90 errou exatamente nesses takes. Em vigor desde 02/12 ~03h: "tem que entrar, se é uma regra, tem que ser lida antes de fazer as coisas")

14. **Sem suspiro e com a boca colada na fala, em todo take do Muse** (aprovado por você em 03/12 ~02h50: "sim, pode"; o nora91 saiu com suspiros entre as frases e a boca fora da fala em partes; regra desde 04/12 ~01h10, a pedido seu: "isso virou regra/trava? na hr de montar os paineis"): (a) o aviso do Muse leva "No sighs, no audible breaths between sentences, no breathy sounds before the first word: she starts speaking on the first frame. Her lips are perfectly synced to every word, opening and closing exactly with each syllable."; (b) o prompt de consistência de voz da Central leva a pausa como "(silent: no sighs, no audible breaths)" e o mesmo texto no fim; (c) na edição, o começo é medido pelo som da voz, não pela 1ª palavra que o Whisper marca. **[trava no `conferir-painel.js`: do nora92 em diante e nos aquecimentos, o painel sem o (a) e o (b) não passa]**

## 11. Painel
1. Sempre do `PAINEL-MODELO.html`, enxuto, conferido com o `conferir-painel.js` e com a conferência das regras. **[trava]** (11/11; 24/11)
2. Republicar sempre no mesmo link (o do `CLAUDE.md`, seção 1); nunca criar um 2º. **[trava]** (24/11 17h46)
3. O passo a passo é uma ordem só, de cima para baixo; cada passo diz o take que gera, a imagem a anexar e o nome para salvar; nenhuma 2ª numeração. (24/11 18h20)
4. A lista de renomear diz as primeiras palavras de cada take. (24/11 18h27)
5. Seção "Montar no CapCut": a linha "O que vai em cada vídeo" (os takes do Insta, os do Face e os que ficam fora, com o motivo). **[trava]** (24/11 18h30)
6. O Resumo diz o que o vídeo testa e como se mede. (24/11)
7. Tudo pelo painel: prompts, imagens, montagem, legendas, story. No chat, só o link e o que mudou. Prompt sempre inteiro, nunca "troque a linha X". (30/10, 10/11)
8. Antes de dizer que está pronto: varrer o pacote por palavras de outros vídeos (cena antiga, nomes de arquivo, horários vencidos). (23/11)
9. **Painel com mais de uma colagem (a Central usada mais de uma vez) segue o formato do nora88 e do nora89. [trava no `conferir-painel.js`]** (decisão do aluno, 30/11 ~23h35: "o painel virou regra agora… quando tiver mais de uma colagem… separado por partes, com prompts de aviso separados, e por ai vai")
   - uma colagem por imagem de 1º quadro: cada "Colagem N de M" tem só os takes que começam na mesma imagem, e o título diz quais takes e qual imagem;
   - **um aviso do Muse por colagem** (`agente.avisos`), cada um com a imagem a anexar e os nomes dos arquivos só dos takes dela, colado antes do bloco da Central daquela colagem; nunca o aviso de uma colagem com os prompts de outra;
   - os campos da Central ("Cole sua copy aqui", "Movimentação" e "Conferir") dizem quantos takes tem cada colagem, nunca "1 colagem só";
   - o passo a passo numa ordem só, por partes: a imagem → a colagem 1 (Central + Muse com o aviso 1) → as peças sem fala (as etapas da seção das imagens, pelo número e pelo nome) → a colagem 2 (Central + Muse com o aviso 2) → a conferência de 0,1 em 0,1 s → os nomes; cada passo diz a seção, a imagem, o aviso e os nomes dos arquivos, nunca "item N" de outro lugar;
   - numa colagem com 2 takes de falas diferentes, a 1ª frase do 2º não pode caber no 1º (a Central junta): escrever com vírgula ("Oops, okay, …").
10. **A checagem do Take 1, antes do painel, com a resposta no Resumo** (Robert McKeaveney, vídeo 10; aprovada em 25/11; os acréscimos de 26/11 ~11h20 a ~14h, aprovados): faz uma pergunta? tem gancho visual, falado e escrito juntos? é um formato de gancho que já viralizou? o escrito não repete o falado e não entrega a resposta? a 1ª frase diz de que se trata (o assunto, nunca a resposta), dentro de um conflito, nunca "today I'm going to talk about…"? a Nora faz algo com as mãos desde o 1º quadro? E a 2ª frase (3 a 10 s) re-engancha, porque é onde mais gente sai.

## 12. Montagem e edição
1. Você: sobe todos os takes de uma vez na FusionZ (−30 dB, 0,40 s, margem 90 ms, "Juntar tudo" ligado, corte seco), põe só a música no CapCut (a de sempre, −18 dB) e exporta sem texto como `noraNN-montado`. Acima de 30 MB, pelo Drive. (P27, P45)
2. Eu: transcrevo, corto palavra repetida, separo a versão do Insta e a do Face, ponho os textos e os sons e devolvo `noraNN-final` e `noraNN-final-FACE`. (P45) **[04/12: os cortes caem em quadros inteiros e o áudio é juntado em WAV, pelo `cortar_sincronizado.py`; o jeito antigo tirava o som da boca a cada corte (`LICOES`, 04/12 ~12h).]**
3. Estilo "simples" (a caixa do topo × sem caixa está em teste no Insta, decisão de 25/11; na cópia de um vídeo real, vale a tela do vídeo copiado, como no nora87 a nora89): caixa do topo branca com letra preta e a palavra-chave em vermelho, só no gancho (3 a 5 s); legenda simples (Inter branca, até ~6 palavras, 2 linhas no máximo) **no meio da tela (52% da altura), com o contorno preto grosso (4 px), até ficar legível em cima de qualquer roupa** (a aula 2 do sprint, 01/12: "legenda legível, na altura dos olhos… no meiozinho da tela"; aprovado por você, 02/12 ~03h: "sair sempre a legenda no meio da tela, com a letra branca. se nao der pra ler, coloca o contorno preto grosso, ate ficar legivel"; até 01/12 era a 77,5%, com contorno fino); 222 e 11:11 brancos nos cantos de cima; seta vermelha grande embaixo à esquerda (tamanho 44, X −285 no Insta e −250 no Face, Y −400). (18/11 23h30; 24/11 11h33)
4. **Riser e impact só quando houver um gancho de ação antes da fala** (o riser termina no corte para a fala e o impact bate no 1º quadro dela), postos por mim, alternando os sons entre posts seguidos. **Com a Nora falando desde o 1º quadro, sem riser.** (12/11; posta em dia em 29/11 10h26, aprovada pelo aluno: "pode ser". O aluno viu nas contas do nicho o riser só quando há algo antes da fala.) **[04/12 ~08h20, decisão do aluno: nas cópias de vídeos da mineração, os sons do meio entram iguais aos do vídeo copiado** ("pode copiar também os sons que tem no meio dos vídeos. entender primeiro… aonde que esses sons entram, se é antes do CTA, se é depois, se é durante o corpo… e aí a gente pode fazer igual sim"): o mapa de cada vídeo em `referencias-virais/<mineração>/som/ONDE-ENTRAM-OS-SONS.md` (o efeito, a frase antes e a frase depois), e o som do nosso pack mais parecido.]
4b. **Toda mineração passa pela análise do som e vira galeria, e a edição põe os sons pelo mapa** (pedido do aluno, 04/12 ~09h: "criar os sons iguais ao que o pessoal já usa nos vídeos de mineração, pra gente usar igual também, copiar eles… toda vez que eu te mandar esses vídeos de mineração, já… travar uma regra pra você sempre analisar… em que momento que os sons entram, qual som é, pra gente poder ter ele na galeria… quando for fazer o vídeo, na hora da edição, você já sabe certinho onde colocar"):
   - o `minerar.py` roda sozinho o `analisar_audio.py` e o `galeria_sons.py` (com `--mineracao referencias-virais/<AAAA-MM-DD>-mineracao`; a pasta da copy-ia de uma mineração tem o mesmo nome, `copy-ia/<AAAA-MM-DD>-mineracao`);
   - cada efeito fora da fala (o quê, quando, a frase dita antes e depois, o volume contra a voz do original) vai para o `referencias-virais/<mineração>/som/ONDE-ENTRAM-OS-SONS.md`, e o som, recortado do fundo sem a voz, para a galeria `ferramentas-painel/ferramentas/sons/galeria-mineracao/<data>/` (índice `GALERIA.md`);
   - **só entra o que se ouve:** um efeito mais de 25 dB abaixo da voz fica fora (o detector acha, mas é o silêncio entre as frases: o erro do mapa de 04/12 08h30, corrigido às ~10h);
   - ao montar o painel de uma cópia, eu escrevo a linha dele na seção "Na Nora" do mapa (cada som, o take e o db, ou "nenhum som"); na edição, os sons entram pela linha, no volume do original (o db da galeria).
   **[trava: o `conferir-painel.js` não passa o painel de uma mineração sem o mapa, a linha dele no "Na Nora" e a mineração na galeria; o `editar_video.py` não renderiza o final dele sem os "sons" da linha (ou "nenhum som" na linha; `"sons_mineracao": "<motivo>"` libera uma versão que não leva, como o Face sem aqueles takes)]** (04/12)
4c. **O hook visual se faz em 3 ou 4 imagens e 3 ou 4 clipes, e eu junto num hook só, com muito som** (decisão do aluno, 04/12: "hooks visuais a gente gera umas 3 ou 4 imagens, uns 3 ou 4 videos, se necessario, pra ter os cortes certinhos do hook, e juntar em um hook só. pq ai evita erros e imperfeições. e abusar do riser, e demais sons, no hook visual, que é o som que causa tensao, suspense, 'oq vai acontecer?'"): as imagens do hook saem editadas da imagem das falas (o mesmo cenário, o objeto fica na cena da fala); cada clipe tem uma ação simples, sem fala; os clipes não passam na FusionZ nem no CapCut; eu escolho os pedaços e monto 5 a 8 s, com o riser do 1º quadro até a fala, um whoosh em cada troca, o impacto no 1º quadro da fala e o som da ação (o sino, o estalo), no Insta e no Face. Os hooks saem da lista da outra IA (`MATERIAIS-HOOKS-VISUAIS/`), 1 por vídeo, e cada um vai marcado no CSV. (04/12)
5. Confiro um quadro de cada trecho antes de mandar; tiro a borda preta do Muse com um zoom leve. (P45; 23/11)
6. **Reels sempre abaixo de 3 min, e sem marca d'água de outra ferramenta** (o "Guidelines" do próprio Insta: acima de 3 min e com marca d'água de terceiros, o vídeo não é recomendado para quem não segue). **[trava: duração do final < 3:00]** (27/11)

## 13. Métricas e testes
1. Régua com ~24 h, nunca com 3 h. A medida final é o clique no Tracker. (outubro; R67)
2. Toda leitura compara com a planilha inteira; antes de "o maior" ou "o recorde", rodar `recordes.py`. (18/11)
3. Uma variável por vez, salvo decisão sua. (Allan)
3b. **O teste é 1 por dia; o resto dos vídeos usa o que vem dando certo**, modelando e mantendo, sem parar o que funciona para testar. Hoje o que vem dando certo é **as letras do nome + o corpo da maioria** (nora76-FACE 4.516, nora77-FACE 3.625), mudando só a roupa e o cenário. Mudança na copy só com uma palavra ou frase, pelas dicas do Robert e da maioria, para segurar os 3 primeiros segundos e despertar curiosidade. **[trava: no Resumo, só 1 vídeo do dia diz "o que este vídeo testa"]** (decisão do aluno, 26/11 ~16h00: "o teste é 1 por dia, o resto é usar o que vem dando certo (letra + corpo da maioria)") **[Suspensa de 01 a 03/12 pela fase do gancho, decisão do aluno de 01/12 ~17h55: o nora90 ao nora97, 8 vídeos, cada um com um gancho novo (o T01) sobre o corpo e o CTA do pacote do nora81; no Insta, cada vídeo em 3 reels de teste que mudam só o texto na tela (o mesmo arquivo nas 3, exceção à 3.2 e à 3.2b só nesses reels); no Face, 1 versão. Os ganchos saem do `copy-ia/2026-12-01-nora81/`.] [**03/12 ~11h15: a fase do gancho fechou no nora91** (decisão do aluno: "prefiro ir com base na mineração, que é o que vem dando certo. a gente precisa achar o que da certo na conta da nora. qual corpo, se tem ou nao hook visual… cada conta atinge um publico, e nao descobrimos o nosso publico ainda"): o nora92 ao nora97 são refeitos pela mineração nova (o formato, o cenário, a roupa, o ângulo, a persona e o gancho), e cada vídeo é marcado no CSV pelo formato, o gancho (com ou sem visual), o corpo, o cenário e a persona, para a leitura dizer o que pega.]**
3c. **Um vencedor só vira a base depois de ganhar 2 vezes.** O teste que ganha vai para 2 dos 3 posts do Insta do dia seguinte, e o 3º vai com a base anterior. Se ganhar de novo, vira a base dos 3; se perder, o acerto foi sorte e a base anterior volta. Esse dia de confirmação é o teste do dia. (O 70/30 do Bifi, 2:08:16; aprovado em 28/11: "sim". O caso: o nora81 fez 1.352 e foi direto para os 3 vídeos de 27/11, e o nora82 fez 116.)
4. Quando duas fontes discordam, vira teste A/B na `FILA`, salvo segurança e honestidade. (17/11)
5. **Toda leitura de Insights diz onde a curva cai e o conserto** (Robert, vídeo 10; aprovada em 25/11): no gancho (os primeiros segundos: fazer uma pergunta, juntar o gancho visual, o falado e o escrito, copiar um formato que já viralizou), no meio (reforçar a pergunta, não enrolar, gancho novo a cada poucos segundos) ou no fim (responder a pergunta e estar no fim).

## 14. Clone, Discord e contatos
1. Toda leitura do Discord termina com "quem responder" e os textos prontos; o marcador "Discord lido até" fica no `CLAUDE.md`. (P44)
2. Mensagens a outros alunos no seu jeito de escrever, uma por vez, nunca duas sem resposta. (P44)

## 15. Decisões de 25 e 26/11 (já passadas para as seções certas em 01/12)
- O texto das escolhas está no `HISTORICO-REGRAS.md` (pente fino de 01/12). Foram para as seções: a 4.7 (o Arcanjo no Face), a 4.8 (as palavras de abundância, em teste), a 5.5 (o comentário que muda), a 3.2b (a abertura que não repete), a 11.10 (a checagem do Take 1), a 13.5 (a leitura da curva), a 1.1 (a busca de número) e a 12.3 (a caixa do topo em teste). Foram para o histórico: a abertura de 17/11 com a carta, a P15 e a P20, as regras do Flow para vídeo, as P que já não valem e a troca da avatar por flop (substituída pela 8.1, a avatar nova de 29/11).

## 16. Regras novas que eu proponho (01/12; só entram com o seu ok)
1. ~~A fala do Muse sem palavras que se repitam~~ → **em vigor desde 02/12 ~03h: a 10.13.**
2. ~~A revisão do inglês dos EUA~~ → **em vigor desde 02/12 ~14h40: na 3.3.**
3. ~~As cores contra o post anterior~~ → **em vigor desde 02/12 ~14h40: na 8.2.**
