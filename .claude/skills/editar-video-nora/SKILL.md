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
- **A transcrição** tem 2 caminhos, e ele escolhe: o `faster-whisper` (grátis, roda aqui) ou a AssemblyAI (na nuvem, com conta e chave). A chave, só pelo formulário seguro (`request_credential`, o host api.assemblyai.com): nunca em arquivo, mensagem ou memória.
- **As pastas do documento, aqui:** `copies\` é a `copy-ia/<data>-<base>/`; `presets\` é a `ferramentas-painel/ferramentas/presets/`; `trabalho\` e `Videos prontos\<dd_mm>\` ficam no scratchpad, e o vídeo pronto vai para ele pelo SendUserFile (vídeo não entra no git). As músicas: `ferramentas-painel/ferramentas/musicas/`, com a origem de cada uma no `LEIA.md` dela.

## Parte 3. O estilo (o preset)
O documento pede de 2 a 5 vídeos já editados do jeito que ele gosta. Analiso quadro a quadro e pelo som, devolvo a lista para ele confirmar, monto o preset, mostro ~10 s e ajusto até ele aprovar. Estilo novo = preset novo.

| Item | O que vale na Nora hoje | Quem decidiu |
|---|---|---|
| Legenda: letra, cor, contorno | Inter branca com contorno preto; **a do joao (Merriweather bem pesada, branca, com sombra) entra no próximo vídeo**, depois de ele aprovar a amostra | ele, 18/11, 02/12 e 21/12 |
| Legenda: posição | no meio da tela (52% da altura); com o rosto perto da câmera, desce até ~56% para não cobrir a boca | ele, 02/12; o ajuste é meu |
| Legenda: palavras por vez | até 6 na Inter; 4 na do joao | meu, muda se ele quiser |
| Palavra falada em destaque | não | ele, 18/11 |
| Caixa do topo | branca, letra preta Poppins, a palavra principal em vermelho, só nos ~4 s do gancho | ele, 18/11 |
| Números | 222 e 11:11 (ou os do viral), brancos | ele, 18/11 |
| Seta | vermelha, grande, embaixo à esquerda, do começo do CTA ao fim | ele, 24/11 e 06/12 |
| Música | a que ele mandar, a -18 dB da voz, sumindo no último segundo; sem subida antes do CTA | ele (o volume); a subida é opção |
| Ritmo | velocidade 1.0x; a pausa que sobra, até ~0,3 s; zoom nos cortes desligado | a FusionZ, abaixo |
| Sons | cópia 100% = os do viral, no mesmo segundo; fora dela, o `PADROES-DOS-SONS.md` (12.4b). Nunca: som inventado por mim, ou o `riser-nora.wav` | ele, 15/12 |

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
2. **Escrever o `pedido.json`** (o modelo está no começo do `editar_preset.py`): as entradas, a copy, a caixa, os números, a frase do CTA, os sons com o `sons_de` e a música.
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
- (nada ainda: a lista foi mandada ao aluno em 23/12/2026; ao ter o ok, escrever aqui o nome, a origem, o tamanho e o dia)
