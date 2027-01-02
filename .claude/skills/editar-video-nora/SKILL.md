---
name: editar-video-nora
description: Use quando o Guilherme mandar um vídeo da Nora para editar (o vídeo final do GS Focus Hub, os takes soltos ou um .zip, em arquivo ou link do Google Drive), pedir uma amostra ou mudar a legenda, a caixa do topo, a música ou o estilo. É a edição inteira por código, sem CapCut, no jeito do documento do Jean Lucas.
---

# A edição da Nora, inteira pelo Claude (sem CapCut)

O aluno, 23/12/2026 ~19h30: "não é para você escolher uma coisa ou outra, eu quero usar tudo que está no documento… as edições vão ser com base nesse documento… eu quero usar assim a edição do Claude inteira, igual o menino mandou no grupo". **O documento inteiro, como veio: `referencias/instrucao-jean-lucas.md`. Ler antes da 1ª edição da sessão.** Aqui está cada parte dele, com o que já vale na Nora. O jeito antigo (o painel, a P45, a versão -FACE) está no `referencias/HISTORICO-ate-23-12.md`, só para consulta.

**Onde roda:** no container do Claude na nuvem, não no notebook dele (fraco, e nada precisa ser instalado lá). Ele só manda o vídeo e aprova.

## Parte 1. O que eu faço
Corto os silêncios, ponho a legenda palavra por palavra, a música, a seta, os números, a caixa do topo e os sons, e entrego o MP4 pronto para postar. O arquivo dele nunca é alterado: só leio.

## Parte 2. O que precisa estar instalado (conferir no começo de cada sessão, porque o container novo vem limpo)
`python3 -I ferramentas-painel/ferramentas/checar_edicao.py` diz o que tem e o que falta. **O que falta, só com o ok do aluno, dizendo o nome, a origem e o tamanho.** O que ele já aprovou está em "Aprovado para instalar", no fim desta skill.
- **A transcrição é a AssemblyAI** (escolha do aluno; US$ 0,21 por hora de áudio, modelo `assemblyai-stt-3-7`). A chave fica no segredo do ambiente de cada conta do Claude, salva por ele no formulário seguro, com o Prefixo vazio (com "Bearer" na frente, a consulta passa e o envio do áudio dá 401): o proxy a põe no pedido, e ela nunca aparece aqui, nem em arquivo, mensagem ou memória. Se der erro, o editor usa sozinho a grátis (o `faster-whisper` large-v3-turbo) e avisa na tela: contar ao aluno e conferir com mais atenção o começo de cada palavra da legenda, onde a grátis erra mais. Conferir no começo: `curl -sS -o /dev/null -w "%{http_code}" -H "Content-Type: application/octet-stream" --data-binary @<um áudio pequeno> https://api.assemblyai.com/v2/upload`.
- **As pastas do documento, aqui:** `copies\` é a `copy-ia/<data>-<base>/`; `presets\` é a `ferramentas-painel/ferramentas/presets/`; `trabalho\` e `Videos prontos\<dd_mm>\` ficam no scratchpad, e o vídeo pronto vai para ele pelo SendUserFile (vídeo não entra no git). As músicas: `ferramentas-painel/ferramentas/musicas/` (rodar o `baixar.py` dela antes de editar; o `LEIA.md` diz qual entra: a mesma do viral, que o `que_musica.py --parecida` acha, e senão a mais parecida que ele aponta; não tem música padrão; o volume é -15 dB na própria música, como no CapCut; a que demora a entrar vai com o `"musica_ini"`).

## Parte 3. O estilo (o preset)
O documento pede de 2 a 5 vídeos já editados do jeito que ele gosta. Analiso quadro a quadro e pelo som, devolvo a lista para ele confirmar, monto o preset, mostro ~10 s e ajusto até ele aprovar. Estilo novo = preset novo.

| Item | O que vale na Nora hoje | Quem decidiu |
|---|---|---|
| Legenda: letra, cor, contorno | **a B, a do joao:** Merriweather bem pesada, branca (um pouco cinza embaixo), com sombra e sem contorno. A antiga (Inter com contorno) está guardada no preset, na `"legenda_A"` | ele, 23/12/2026 ("Instalar com legenda B") |
| Legenda: posição | no meio da tela (52% da altura); o editor acha o rosto e desce até sair de cima da boca (no máximo 60%); cobriu a boca, não renderiza | ele, 02/12; o ajuste é meu |
| Legenda: palavras por vez | até 4, quebrando onde a frase quebra; o "222" do comentário sai inteiro | meu, aprovado na amostra de 23/12 |
| Como a palavra entra | **surge na hora em que é dita** e fica até o bloco trocar. O aluno, 23/12: "o som da fala nao acompanhava mto bem a legenda na tela" (as 4 palavras surgiam juntas, até 1 s antes da voz); com a voz: "ficou bom agora" | ele, 23/12 |
| Palavra falada em outra cor | não | ele, 18/11 |
| Caixa do topo | branca, letra preta Poppins, a palavra principal em vermelho, só nos ~4 s do gancho | ele, 18/11 |
| Números | 222 e 11:11 (ou os do viral), brancos | ele, 18/11 |
| Seta | vermelha, grande, embaixo à esquerda, do começo do CTA ao fim | ele, 24/11 e 06/12 |
| Música | a do viral, ou a mais parecida das 17 dele, a -15 dB no volume da música (24/12/2026), sumindo no último segundo; sem subida antes do CTA | ele (o volume); a subida é opção |
| Ritmo | velocidade 1.0x; a pausa que sobra, até ~0,3 s; zoom nos cortes desligado | a FusionZ, abaixo |
| Sons | cópia 100% = os do viral, no mesmo segundo, menos no hook, que leva sempre o som aprovado (a Parte 5); fora dela, o `PADROES-DOS-SONS.md` (12.4b). Nunca: som inventado por mim, ou o `riser-nora.wav` | ele, 15/12 |

**Na cópia 100% de um viral, a caixa, os números e a seta seguem a tela do vídeo copiado** (o `"mudar"` do pedido). O que é só da Nora e não muda: a legenda e o volume da música. **Mudou o estilo? Uma amostra de ~10 s antes do vídeo inteiro:** `--amostra 0-10` (o gancho) e uma do CTA. Velocidade diferente de 1.0x e zoom nos cortes ainda não estão no editor: se uma referência pedir, eu faço e testo antes.

## Parte 4. As regras do dia a dia
- **O nome:** `noraNN-final.mp4`, um só, o mesmo no Insta e no Face.
- **De onde vem:** o vídeo do GS Focus Hub (os silêncios já cortados), os takes soltos ou o .zip. A ordem: o número primeiro, depois a letra (6, 6A, 6B).
- **Defeito que veio no vídeo** (texto queimado, take trocado, frase repetida): aviso e edito mesmo assim.
- **Faço sozinho:** ordem, corte, legenda, volume, posição, sons da linha do viral. **Pergunto antes:** mudar o estilo, a qualidade, o nome, o método, ou qualquer coisa que custe dinheiro ou crédito.
- **Ao terminar:** o vídeo e a lista do que foi escolhido e do que falta, juntos, no fim da resposta.
- **A copy que ele mandar** fica guardada como veio, na `copy-ia/`.

## Parte 5. Cada vídeo, sempre nesta ordem
1. **Baixar** para uma pasta nova no scratchpad. Drive: `curl -sS -L -o <pasta>/noraNN.mp4 "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`. Conferir com o `ffprobe`; borda preta do Muse: `cropdetect` e um zoom de ~2%.
2. **Escrever o `pedido.json`** (o modelo está no começo do `editar_preset.py`): as entradas, a copy, a caixa, os números, a frase do CTA, os sons com o `sons_de` e a música. **Com hook mudo (o do Flow, com o ASMR), ele vai no campo `"hook"`, nunca em `"entradas"`; o som do hook vai com `"som_do_hook": true` (os 2 risers do aluno subindo o hook inteiro e o estalo no fim dele, a 12.4a), na cópia 100% também** (24/12/2026 ~11h39): entra inteiro no começo, com o som dele, sem corte de silêncio e sem música por cima; o editor diz a altura do som contra a voz e avisa se está longe (`"hook_db": -6` acerta) ou se há fala nele. `"musica_no_hook": true` só se o viral copiado tem música ali. Os tempos da caixa e dos sons contam desde o começo do hook.
   **O que o pedido também aceita (25/12/2026, o nora101):** o número com emoji, como no viral (`"t": "11:11 ✨"`); a seta de figurinha que pula (`"mudar": {"seta": {"borda": "#FFFFFF", "pula": {"cada": 0.6, "altura": 0.029}}}`); a palavra da legenda que um corte à mão mudou (`"palavra_certa"`). **A música que acaba antes do vídeo:** `musicas/esticar.py`, que emenda ela nela mesma no acorde mais parecido.
   **E, desde o nora102 (25/12/2026 ~22h08):** o texto fixo do viral (`"textos"`: branco com contorno, no hook ou no CTA) e o clarão branco na virada do hook (`"clarao": true`). **A voz e os olhos contra o ÚLTIMO vídeo postado, sempre, também no vídeo que vem pronto do app (o aluno, 25/12/2026: "nao parece a voz do video que postei essa madrugada"; "a cor do olho… ta diferente"):** o `preparar_clipes.py` mede e corrige os 2 (o `cor_dos_olhos.py` tira o amarelo da íris). **O som do hook é o que o aluno aprovou em 24/12, inteiro, também na cópia 100% (25/12/2026 ~22h29: "nao parece com os sons de hook que eu te falei que tinha aprovado"):** `"som_do_hook": true` com `"estalo_mais": 5` ("o estalo tem que ser maior"), no lugar das subidas e do estalo do viral; o ASMR do próprio hook fica (`"hook_db": -5`). Antes de mandar, medir contra o teste aprovado. **Clipes soltos (o app parou, ou o Flow fez uma parte):** o mesmo `preparar_clipes.py`, antes do editor, para igualar o volume (o Flow vem ~10 dB mais baixo), o ritmo (o Muse a 3,0 palavras por segundo e o Flow a 3,9, contra ~3,4 do viral) e o enquadramento (o Flow vem 4% mais aberto), e olhar os quadros atrás de objeto flutuando ou porta que abre sozinha. **Olhar o que o "relógio" ou a "batida" do mapa dos sons é na imagem:** no m05 de 24/12 eram as marteladas.
   **★ UMA VOZ SÓ EM TODAS AS CENAS, SEMPRE, com trava (02/01/2027 ~8h57; o aluno, do perfume: "ja vi varias comentando da voz e eu ocultei… nao pode acontecer isso"):** o Muse inventa a voz de novo em cada clipe, e igualar o tom não basta: o timbre segue mudando (no perfume, a nota contra a voz da Nora ia de 0,63 a 0,88; ela com ela mesma dá ~0,93). A ordem: `cortes_das_cenas.py` (acha as viradas), `voz_unica.py trocar` (refaz a fala de cada cena com a voz da Nora do limão, sem mexer na boca) e `voz_unica.py medir` no vídeo que vai para o editor; o `editar_preset.py` para sem essa prova. Vale também para o vídeo todo do Muse.
   **Clipes de outro gerador (o Flow no lugar do Muse): a voz é outra, mesmo com o tom e o brilho iguais** (o aluno, 29/12/2026, no nora104: "nao achei a voz igual a da nora, ta um pouco diferente sim"). Depois do `preparar_clipes.py`, o `trocar_voz.py` refaz a fala com a voz de um vídeo já postado, sem mexer na boca. Fazer isso **antes** da 1ª amostra.
   **O ritmo (25/12/2026, o aluno: "ritmo do viral… muito melhor"):** o ajuste "Velocidade do vídeo final" do app fica em 1,05 (vinha em 1,15, e ela falava ~10% mais rápido que o viral). Conferir na chegada: as palavras por segundo sem as pausas, contra o viral (~3,3), e o código do arquivo (`md5sum`) contra o anterior, quando ele remontar.
   **O relógio do som (erro meu, 25/12/2026 ~03h03, no nora101):** no vídeo do app, o som passa ~10 ms da imagem em cada clipe colado (0,23 s no fim, com 24 clipes). Eu media o silêncio contando as amostras e cortava na hora marcada: o corte comeu "now", "that" e "yet", e o QA disse "pode ser o transcritor". Hoje o editor acerta o relógio de toda entrada (`acertar_relogio`), confere cada pedaço cortado contra o original (`conferir_base`) e reprova; o `qa_video.py` reprova a palavra que some ao lado de um corte. **Diferença "pequena" eu ouço, não presumo.** A palavra a mais também para o render até eu ouvir ("You You need": `"palavra_certa"` com `"fica": ""` se foi o transcritor).
   **Contar os números falados:** o Muse fala um "two" a mais no "2 2 2" (a cena 18 do nora101 saiu "two two two two"); a comparação com a copy diz isso em "olhar:". Tiro o a mais no `"cortes_a_mao"`, de silêncio a silêncio, e transcrevo a amostra de novo.
3. **`python3 -I ferramentas-painel/ferramentas/editar_preset.py pedido.json --amostra 0-10`**, tirar 6 quadros e olhar. Estilo novo ou mudado: mandar a amostra ao aluno e esperar.
4. **O vídeo inteiro** (o mesmo comando sem `--amostra`, em segundo plano; dizer antes quanto demora: ~5 min para 2:20). O editor confere os takes contra a copy (falta, sobra, repetição), corta os silêncios e mede no áudio; **se reprovar, não renderiza**: conserto o corte (`"cortes_a_mao"`) ou digo a ele qual take refazer.
5. **O QA obrigatório** roda sozinho no fim (`qa_video.py`): a fala do vídeo pronto contra a copy, o pico abaixo de 0 dB, a tela preta, a imagem congelada, o som do tamanho da imagem, o buraco sem fala, menos de 3 min. **Reprovou, não entrego.** Passou, ainda abro com o Read a tira do vídeo todo e a das emendas, e leio a fala inteira: a mesma pessoa, sem "TAKE N" nem texto queimado, a legenda e a seta no lugar e sem cobrir o rosto.
6. **Entregar** pelo SendUserFile e dizer o que foi escolhido, o que falta e o que eu só conferi com os olhos.
7. **Registrar:** o `pedido.json` em `ferramentas-painel/ferramentas/specs/pedido-noraNN.json`, a linha na `BIBLIOTECA-DE-TAKES.md` e o commit. Postou: a skill `metricas-nora`.

## Parte 6. Os cuidados
- Um vídeo por vez, em prioridade baixa (o editor já faz). Tarefa de mais de ~5 min: dizer o tempo antes.
- Chave de API: nunca em arquivo, mensagem ou memória. Baixar: só depois de dizer nome, origem e tamanho.
- **Conferência fraca eu digo que é fraca.** "É a mesma pessoa", "a boca bate com o som" e "não cobre o rosto" são pelos meus olhos nas tiras, não por medida.
- Nunca juntar trechos com vídeo e AAC pelo `concat -c copy`: tira o som da boca (04/12). A base sai sempre do `cortar_sincronizado.py`, que o editor já usa.

## A FusionZ (só para takes fora do GS Focus Hub, se o aluno quiser juntar lá)
O app já corta e junta. Fora dele, ou ele me manda os takes soltos (eu corto com os mesmos números), ou preenche assim (a 12.1):

| Campo | Pôr |
|---|---|
| Como cortar | 01 Remover o silêncio |
| Sensibilidade | -30 dB |
| Só corta a partir de | 0,30 s |
| Margem de respiro | 60 ms |
| Zoom nos cortes | desligado |
| Juntar tudo | ligado |
| Transição | corte seco |

Se o fim de alguma palavra sair comido, a margem sobe para 90 ms. Quem usa o quê e o teste: o quadro vivo do `COMUNIDADE-E-ESTRATEGIA.md`, "A produção".

## Testes
`python3 -I ferramentas-painel/ferramentas/testar_qa.py <vídeo bom.mp4> <copy.txt> <pasta>` planta 8 erros e confere se o QA pega cada um. Rodar sempre que mexer no `qa_video.py`.

## Aprovado para instalar
O container novo vem sem eles: instalar no começo de cada sessão de edição, sem perguntar de novo (o ok do aluno, 23/12/2026 ~20h04 e ~20h10).
- **opencv:** `pip install "opencv-python-headless==4.14.0.94"` (PyPI, 62 MB). A versão 5 não traz o localizador de rosto.
- **assemblyai:** `pip install assemblyai` (PyPI, 0,2 MB). O editor fala direto com o serviço e não depende dele; fica instalado porque o aluno pediu.
- **Merriweather** (Google Fonts, licença livre OFL, 4,6 MB): já no repositório, em `ferramentas-painel/ferramentas/fontes/`.
- **Chatterbox** (Resemble AI, licença MIT; Hugging Face, `onnx-community/chatterbox-ONNX`, 1,1 GB): o ok do aluno em 29/12/2026 ("Baixar o conversor"). Só baixar quando a voz precisar: `trocar_voz.py baixar <pasta>`.
- **Não aprovada, porque não é usada:** a Montserrat.
