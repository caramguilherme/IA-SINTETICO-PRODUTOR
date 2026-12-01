# Ferramentas do projeto (atualizado no pente fino de 18/11/2026)
Só ficam aqui as ferramentas em uso. Os scripts antigos (painéis de 22/10 a 10/11, um por dia, com caminhos de sessões antigas e que reescreveriam painéis já postados) estão em `arquivo/ferramentas-antigas/`, com o guia antigo em `arquivo/ferramentas-antigas/LEIA-ANTIGO.md`. **Não rodar nenhum deles sem ler e adaptar.**

## Painéis
- `../PAINEL-MODELO.html`: o modelo; todo painel novo é ele com a linha `const PACOTE = …;` trocada pelo pacote do vídeo (formato do pacote: `REGRAS-DO-AGENTE.md`, P12, e o pacote de um painel recente). O script que gera os painéis de um dia é novo; os dos dias de 11 a 17/11 ficam abaixo, marcados "não rodar de novo" quando já foram postados (rodar de novo regrava os painéis na raiz).
- **Mudanças no `PAINEL-MODELO.html` em 10/11 (`LICOES-FLOW-E-PROMPTS.md`, 10/11):** a caixa de aviso (`.tip`) quebra links longos (o painel não estica mais no celular); a frase da edição não supõe pré-gancho; seção nova `clone` ("Clone do Gustavo (antes de gerar)", campo `clone` do pacote: `nota` e `pergunta`; sem o campo, some).
- `kit-portal/build_kit_portal.py` (10/11; **o kit já foi postado e os painéis estão em `arquivo/paineis/`: não rodar de novo, ele reescreveria os painéis na raiz**; **para fechar o LIVRE e as movimentações pela `kitportal-IMG` aprovada, mudar as constantes `LIVRE`, `BASE_MOV`, `GESTO` e a posição dos números (`nums`) e rodar de novo**): gera o PAINEL-NORA51 a 54 a partir do modelo, com as falas do `ROTEIRO-KIT-PORTAL-NORA51-54.md`, a Central e a voz do nora46 e o mapa, o story e as respostas do nora49; confere até 22 palavras por fala e que a movimentação não repete palavras da fala. Uso: `python3 -I ferramentas-painel/kit-portal/build_kit_portal.py` e depois o `conferir-painel.js` nos 4.
- `dia-1111/build_dia_1111.py` (11/11; **postado, não rodar de novo**; a `manha1111-IMG`, o LIVRE e as mãos dela, usados também em 12/11, estão no dicionário `CENAS`): gera os 6 painéis do dia 11 (nora55 a nora60, 2 cenas, a prova do Trustpilot às 12h, 18h e 00h). Para fechar o LIVRE e as movimentações pela `manha1111-IMG` ou pela `noite1111-IMG` aprovada: mudar o dicionário `CENAS` (repouso da mão, fundo, luz) e os `nums` de cada vídeo e rodar de novo. Ele confere até 22 palavras e que a movimentação não repete palavras da fala.
- `dia-1211/` (12/11; **postado, não rodar de novo: criaria de novo o PAINEL-NORA59 a 61 na raiz; os publicados estão em `arquivo/paineis/` desde 14/11**): `build_dia_1211.py` gerou os painéis do dia 12 (nora59 o longo, nora60 o curto em 2 versões, nora61 o POV), na `manha1111-IMG`, com as peças já geradas marcadas como "reutilizar". `pov/montar_pov.py` monta o POV narrado (paisagens com zoom lento, transição de 0,5 s e a voz; uso no topo do script). `slideshow/fazer_slideshow.py` fez o slideshow do Face de 12/11 (o formato saiu da fila do Face: 4 a 8 views; o vídeo foi apagado do repositório em 13/11, a pedido do aluno).
- `dia-1311/` (13/11; **postado, não rodar de novo**): `build_dia_1311.py` gerou o nora62 (o bicarbonato, só Face) e o nora63 (a canela), com os pré-ganchos em tomadas curtas de 5 s; as fotos reais dos produtos estão em `referencias-produtos/`.
- `dia-1411/` (14/11; **postado, não rodar de novo**): `build_dia_1411.py` gerou o nora64 (o loop de 8 s, `clipe_unico`, com `central.imagem_unica`) e o nora65 (a Nora com a carta dourada, 6 takes); as imagens escolhidas estão na mesma pasta.
- `dia-1511/` (15/11; **postado, não rodar de novo**): `build_dia_1511.py` gerou o nora66 (o sal Morton, com as 7 imagens do desejo); `montar_bases_nora66.py` pôs as imagens do desejo em tela cheia na edição; as imagens escolhidas e o hook (`d1511-PRE-sal-HOOK.mp4`) estão na mesma pasta.
- `dia-1611/` (16/11; **postado, não rodar de novo**): `build_dia_1611.py` gerou o nora67 (o Folgers) e o nora68 (a onda); `montar_hook_nora67.py` e `montar_hook_nora68.py` montaram os hooks de ~3,6 s; `edicao_nora67.py` e `edicao_nora68.py` fizeram a edição com a tela dividida; o `cadeado.png` é o da faixa do story.
- `dia-1711/` (17/11; **é o molde dos próximos dias**, em 720p x1 desde 18/11 00h22): `build_dia_1711.py` gera o nora69 (postado) e o nora70 (ainda não postado), o modelo da claire_mayaus com até 24 takes no modo Central; **cada execução regrava o `PAINEL-NORA69.html` na raiz, que já está em `arquivo/paineis/`: apagar a cópia depois**. `montar_hook_nora69.py` montou o hook da canela no carro (6,8 s, com o texto e o emoji); `editar_nora69_limpo.py` faz a edição no visual limpo (uso no começo do arquivo; `insta` ou `face`, o Face sem o T10 a T12); `nora69-FALTAM-T04-e-T10-a-T17.txt` tem os 9 prompts que faltaram, para outra conta do Flow.
- `dia-2311/` (23/11): `build_dia_2311.py` gera o nora75 (a Nora igual à maioria: a imagem nova sem a pintura no Flow, 13 takes no Muse) e o nora76 (o mesmo corpo com 1 take novo). Rodar de novo regrava o `PAINEL-NORA75.html` e o `PAINEL-NORA76.html` na raiz.
- `recordes.py` (18/11): os recordes da planilha inteira, por rede (as 10 maiores em views, as 5 em follows e em tempo médio, e as 8 maiores distribuições do Face). Rodar antes de escrever "o maior", "o melhor" ou "o 1º".
- `conferir-painel.js`: abre painéis no Chromium e mostra os erros ("ERR: nenhum" = abre certo). Uso: `node ferramentas-painel/conferir-painel.js PAINEL-NORA70.html`.
- `conferir_signos.py`: confere se um painel cita signos de outro vídeo. Uso: `python3 -I ferramentas-painel/conferir_signos.py . 51:Taurus,Virgo,Capricorn`.

## Pente fino (P47)
- `buscar.py`: procura um assunto em todos os documentos (raiz, `HISTORICO-DISCORD/`, `MATERIAIS-CALL-*`, `ferramentas-painel/`, `referencias-mineracao/` e `arquivo/`), sem acento nem maiúscula, com o `FATOS` primeiro. Uso: `python3 -I ferramentas-painel/buscar.py "termo 1" "termo 2" "termo 3"` (`--tudo` mostra todas as linhas).

## Edição automática (P45): `ferramentas/`
- `editar_video.py` (render), `previa_edicao.py` (prévia antes do render), `transcrever_palavras.py` (tempo de cada palavra, faster-whisper "small"), `transcrever.py` (transcrição simples de vídeos de referência), `variacao_face.py` (o `-FACE`: espelho, mais claro, 1,1x, com a mesma spec), `screenshot-pagina.js` (o `capa_face.py` e o `miro-ler-quadro.js` foram para `arquivo/ferramentas-antigas/` em 14/11); fontes em `ferramentas/fontes/`; guia em `ferramentas/LEIA.md`.
- `ferramentas/specs/`: as specs e as transcrições das edições (nora47 = corpo B; nora48 a nora50 = corpo A; nora51, nora53 e nora54 = curtos do kit; nora52 = longo do kit, com o corte das repetições do Flow em `corte-repeticoes-nora52.txt`; nora54 também com `corte-repeticoes-nora54.txt`); cada edição nova salva a sua aqui.

## As ferramentas de 27/11 a 01/12 (anotadas no pente fino de 01/12)
- `ferramentas/varrer_cortes.py` (27/11): anda com o fim de cada palavra antes de um corte enquanto houver voz (janelas de 20 ms, acima de −27 dB), para o corte não comer o fim da palavra. Roda antes da edição.
- `ferramentas/variacao_sem_espelho.py` (28/11): a variação do Face sem o espelho, para cena com bandeira, texto ou número.
- `dia-3011/editar_astro_3011.py` (nora87), `editar_nora88.py` e `editar_nora89.py` (30/11 e 01/12): as edições das cópias da astróloga, na tela dela.
  - **A abertura montada** em 3 pedaços (o começo da frase, o close da caneta caindo e o take em que ela pega a caneta), sem corte de silêncio.
  - **O título e a legenda:** o título acima da cabeça, medido nos enquadramentos abertos, e a legenda amarela.
  - **A aceleração:** 1,15x pelo `atempo`.
  - **Só no nora89:** os blocos do Face numa ordem própria, os cortes de palavras trocadas pelo Muse (medidos pela energia e conferidos transcrevendo a emenda) e o clipe do círculo por cima do T05.
  - **A seta** vai depois, pelo `editar_video.py` com a spec que o script grava (`ferramentas/specs/spec-nora8N*.json`).
- `conferir-painel.js` (30/11): além dos erros da página, barra o painel com 2 ou mais colagens fora da regra 11.9 (1 aviso do Muse por colagem, com a imagem e os nomes dos takes dela). **Desde 01/12 (regra 4b):** do nora90 em diante, barra também o painel cujo pacote não aponta (campo `copyIA`) para a pasta `copy-ia/<data>-<base>/` com os 3 prompts da aula de copy com IA (`1-ESTRUTURA-INVISIVEL.md`, `2-MODELAGEM.md` com o Gancho A e o B, `3-VARIACOES.md` com 20 ganchos, 5 corpos e 2 CTAs).

## Métricas: `dashboard/`
- `preparar_csv.py`, `conferir-dados.js`, `index.html`, `store/` e a receita `COMO-RECRIAR.md`.
- **`METRICAS-NORA.csv`:** BOM e CRLF; ler e gravar com `newline=''`, `encoding='utf-8-sig'` e `csv.DictWriter(..., lineterminator='\r\n')` (com `\n` o git mostra o arquivo inteiro mudado).

## Mineração em lotes: `mineracao/` (23/11/2026)
- `minerar.py`: lista a pasta pública do Drive (pela visão `embeddedfolderview`, que mostra todos os arquivos; a página normal para em 50) e **baixa só os vídeos novos**, pelo id do Drive no registro do repositório. De cada vídeo, tira o áudio, uma cópia leve em 540p, a transcrição (faster-whisper "small") e uma folha de quadros (0, 1, 2, 3, 5 s e 20% a 80% e o fim). O vídeo original é apagado. A numeração continua de onde parou (m59, m60…).
  - Uso: `HF_HUB_DISABLE_XET=1 python3 -I ferramentas-painel/mineracao/minerar.py PASTA_ID <pasta no scratchpad> referencias-virais/AAAA-MM-DD-mineracao/processados.tsv`.
  - O registro de 23/11 é `referencias-virais/2026-11-23-mineracao/processados.tsv` (m01 a m58, lote das 14h28).

## Outros
- `imagens-fixas/`: imagens do desejo do nora46 e a capa do Face; as avaliações reais ficam em `../provas-trustpilot/` (as `-sem-hora` são as de uso).
- `manifestacao/` (a mineração de 26 e 27/10 com yt-dlp; o Insta não entrega mais o vídeo sem login) foi para `arquivo/ferramentas-antigas/manifestacao/` em 14/11, com o `indice.json` dos 148 vídeos transcritos (seção 39 da `BIBLIOTECA-VIDEOS-VIRAIS.md`). Também foram para lá, no mesmo dia, o `miro-ler-quadro.js` (a leitura única do quadro do Miro, 29/10) e o `capa_face.py` (a capa do Face, já feita).
- `prompts/capa-face-nora.md`: o prompt da capa do Face.
- `destaques/` (14/11): os stories e as capas dos Destaques do Insta (About me, Reviews, How it works) e os scripts `capas.py` (capa creme com lua, estrela ou brilho terracota; uso: `python3 -I ferramentas-painel/destaques/capas.py <pasta>`) e `fundo_reviews.py` (fundo desfocado + 2 prints do Trustpilot em cartão; uso: `python3 -I ferramentas-painel/destaques/fundo_reviews.py foto.jpg saida.jpg print1.png print2.png`, depois o `texto_story.py` por cima).
- `skills/`: as skills do claude.ai do aluno (`leitura-discord-mvm`, `doc-mvm-legacy`), em pasta e em zip.


## `voz_consistencia.py` (19/11/2026)
O campo novo "Prompt de consistência de voz (opcional)" do gerador de animação da Central. **Todo builder de painel novo chama `VC.adicionar(config)`** na lista de seções da Central: o campo entra na seção 5, logo depois do "Perfil de voz", com o texto da Nora (`VC.NORA`) e o botão de copiar. Nos avatares novos, passar o texto de cada um (`VC.adicionar(config, texto)`).
