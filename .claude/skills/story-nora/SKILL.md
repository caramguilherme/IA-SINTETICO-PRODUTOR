---
name: story-nora
description: Use quando o Guilherme mandar a foto do story da Nora (as 4 opções para escolher ou a escolhida em 2K) ou pedir o texto do story na imagem: escolher a foto, pôr o texto no estilo do texto nativo do Instagram (desde 18/11: caixas branca e coral no meio da tela, `texto_story_nativo.py`) e devolver pronta para ele só colocar o adesivo de link.
---

# Story da Nora: foto + texto

O story leva quem vem do vídeo ao link (STORYIG no Insta, FACE no Face). A foto é a Nora no dia a dia (Clone R2), sem cartas; o texto é curto; o aluno põe só o adesivo de link, no próprio app.

## O estilo: o texto nativo do Instagram
O aluno pediu um story "mais simples, mais básico, igual é falado nas aulas", e deixou comigo o texto, a fonte, a cor e o tamanho. O `ferramentas-painel/ferramentas/texto_story_nativo.py` imita o texto que qualquer pessoa põe no app: letra sem serifa, centralizada, cantos pouco arredondados, sem sombra. O texto vai no meio da tela, sobre o peito, logo acima do adesivo, em 1 a 3 caixas (uma branca com preto e outra coral com branco), com um emoji no fim; o script diz onde fica o adesivo. O adesivo de link leva texto próprio em maiúsculas ("SEE YOUR 2027 ✨") e pode ter o GIF da mãozinha. A referência são os 5 stories de contas do nicho (`MATERIAIS-STORIES-REFERENCIA/LEIA.md`).

## Passo a passo
1. **Texto e adesivo do dia:** em cima, a promessa do vídeo do dia (a copy em `copy-ia/`); embaixo, "Tap below to see what 2027 is holding for you 👇" (a 6.1, com trava no `conferir_post.py`).
2. **Escolher entre as 4 opções** (quando ele mandar a grade): é a Nora (a folha `MATERIAIS-NORA-V5/nora-v5b-blueprint.png`, com ~40 anos: loira, sardas, olhos castanho-esverdeados); olha para a lente; nada de cartas; **sobra espaço sobre o peito** para as caixas, sem encostar no rosto, e embaixo para o adesivo. Dizer uma escolha só e o motivo em 1 linha.
3. **Pôr o texto na foto em 2K que ele mandar** (salvar a foto em `ferramentas-painel/<pasta do dia>/story-DDMM.jpg`), com o `texto_story_nativo.py` (o estilo está acima):
   `python3 -I ferramentas-painel/ferramentas/texto_story_nativo.py foto.jpg saida.jpg --caixa "branco|You found this for a reason." --caixa "coral|Tap below to see what 2027 is holding for you 👇" --topo 0.46`
4. **Conferir ANTES de mandar** (cobrança do aluno de 11/11: "é pra você ser certeiro, e não ficar refazendo"): abrir o `-recorte.jpg` (tamanho real) e o `-celular.jpg` (tela de celular). A caixa fica entre 8% e 92% da largura (o script recusa se passar), não toca o rosto (pode encostar no alto do cabelo) e o texto se lê inteiro em cima de qualquer fundo (janela, planta, luz). Só mandar quando estiver certo; uma versão só.
5. **Entregar:** `SendUserFile` com a imagem (display attach) e, em 2 a 3 linhas: o texto do adesivo de link, onde ele vai (embaixo, no centro, sobre a roupa ou o chão), STORYIG no Insta e FACE no Face, e quando postar (junto com o vídeo do dia, antes de o story anterior vencer, 24 h).
6. **Registrar:** a escolha e o arquivo em `BIBLIOTECA-DE-TAKES.md`; quando ele disser que postou, a hora em `FATOS-DO-ALUNO.md` e a seção 1 do `CLAUDE.md` (vence 24 h depois); commit e push.

## Não fazer
- Não trocar o estilo por conta própria (caixa branca com vermelho é o estilo dos vídeos; preto sem caixa ficou ruim de ler sobre a janela em 11/11).
- Não pôr link, preço, nome do app, "free" ou cartas no texto.
- Se o aluno perguntar "por quê", só responder: não refazer sem ele pedir.
