# O site do Gustavo, gstalves.com, lido inteiro (22/12/2026)

O aluno, 22/12: "quero que vc leia um site completo, todas as seções, todas as categorias, literalmente o site todo, sem deixar passar nada em branco" ("Site aberto"; o link: https://gstalves.com/). Aberto nesta sessão pelo navegador (Playwright), página por página, seguindo todo link do próprio site, com as abas, os botões de copiar e os blocos escondidos abertos à força, e o código de cada página varrido atrás de texto e arquivos embutidos.

## O que tem no site (14 páginas, todas lidas)
- **A inicial:** "@gstalves" e 3 botões: as skills, as ferramentas e as copies.
- **Skills (`/skills/`), 2:** a **Nano Banana 3** (o prompt de imagem do Flow) e a **Hooks Visuais** (o hook mudo do Flow, o método do Adonias). Cada página tem o "como funciona", os exemplos, o "instale em 1 minuto" e o zip da skill **dentro da própria página** (em base64; extraído aqui).
- **Ferramentas (`/tools/`), 7, todas no navegador e grátis:**
  - **GS FusionVoice** (v0.1.0): corta os silêncios, junta os vídeos na ordem do nome e **troca a voz no final** (o "Voice Mirror"), pela ElevenLabs (mantém a entonação e a boca no lugar) ou pela MiniMax (escuta, escreve e fala de novo). Só o som vai para fora, e só com a troca ligada. Tem o tutorial em vídeo (abaixo).
  - **GS Razor** (v1.1.0): só o corte dos silêncios, com a prévia.
  - **GS FusionZ** (v1.1.0): corta os silêncios e junta (é a que o aluno já usa, a 12.1), com zoom nos cortes e transição entre os vídeos (em teste).
  - **GS Blueprint:** o prompt da folha de consistência do personagem (24 painéis da mesma pessoa), para colar com a foto. O texto inteiro está em `paginas/tools__blueprint.txt`.
  - **GS GIF Generator:** junta imagens num GIF, com o tempo de cada quadro.
  - **GS Looping Pro:** acha o ponto de loop do vídeo e gera o loop na duração escolhida; o tutorial: no Flow, a **mesma imagem no frame inicial e no final**.
  - **GS Cut:** até 50 cortes de um vídeo, de até 30 s cada, em ZIP, com o print do 1º quadro de cada um.
- **Copies (`/copies/`), 1 aula:** **"COMO VENDER MUITO MAIS COM O MESMO FORMATO", a aula ao vivo de 21/12/2026** (a das 20h, a da 47ª leitura), com **as 4 copies escritas na aula, inteiras, em português** ("É só copiar e gravar"): (1) **2027, ano de sorte**, com 1111 na tela (214 palavras); (2) **Dinheiro, a amiga rica**, com 888 na tela (195); (3) **Presente de Natal**, a versão principal de ~55 s (235); (4) **Modelada do Scoped**, a chave no sal (441). Onde tem "/", escolhe-se uma das frases. As 4 levam para "um número na sua data de nascimento" (o Life Path e o Abundance Numbers) e para o story pela foto do perfil; o prazo é a virada do ano. O texto inteiro: `paginas/copies__mesmo-formato.txt`.

## Os vídeos de tutorial (2, no Drive, baixados e transcritos)
- **GS FusionVoice (2:52):** o Gustavo: "agora você consegue usar vídeo do low priority, todo mundo sabe que o low priority tem uma voz horrorosa… a gente resolveu esse problema"; o Voice Mirror "vai manter a entonação, a velocidade, toda a fala original… e aí você vai trocar pra voz que você quiser"; a chave da ElevenLabs (criar a chave e desligar o "Restrict Key"); "cada conta é grátis, te dá 10 mil créditos… se você criar 10 contas, você vai ter 100 mil créditos… você também tem a opção de assinar"; "com essa ferramenta aqui, vocês conseguem usar o low priority, fazer vídeo de graça". **A tela (`tutoriais/fusionvoice-tela-voice-mirror.jpg`):** 4 chaves da ElevenLabs, 34.678 créditos; **10 arquivos → 1, de 1:22 para 1:12, a voz "Laura", ≈ 1.207 créditos** (os silêncios saem antes e não são cobrados).
- **GS Looping Pro (0:54):** no Flow, o modo de frames com a mesma imagem no inicial e no final; o prompt da animação; o vídeo vai para a ferramenta de loop. **A tela (`tutoriais/loop-tela-flow-veo-lite.jpg`):** o Flow em **"Veo 3.1 - Lite [Lower Priority]", 8 s, x4: "A geração vai usar 0 créditos".**
- As transcrições (faster-whisper small, sem edição) em `tutoriais/`.

## As skills do site contra as nossas
- **Hooks Visuais: igual.** O zip da página (`SKILL.md`, os 3 exemplos e o `analisar.sh`, de 16/12 21h16) é igual, arquivo por arquivo, ao que está instalado desde 17/12 (`.claude/skills/hooks-visuais/` e o original em `MATERIAIS-AULA-16-12-FUNIS-HOOKS-GUSTAVO/skill-hooks-visuais-ORIGINAL/`). Nada a fazer.
- **Nano Banana 3: o mesmo texto, com 2 arquivos a mais.** O `SKILL.md` do zip (de 09/12) é o nosso com uma seção nova, a **"7. Mais exemplos reais"**, que aponta para `referencias/20-exemplos.md`; e o zip traz também o `referencias/formato.md`. **Os 2 não estão na nossa skill** (`.claude/skills/prompt-nano-banana/` só tem o `SKILL.md`). Guardados em `skill-nano-banana-3-do-site/`.
  - **`20-exemplos.md`:** os 20 prompts aprovados das imagens da página (15 de cozinha com idosos e 5 de tarot com a mulher de 40+). **Para a Nora, os de tarot (16 a 20):** a câmera na altura dos olhos no tripé, a carta na altura do ombro com a face para a lente, os objetos contados (a vela, a ametista, o São Miguel, o baralho), a bandeira inteira no quadro, e a cena 2 editando a cena 1.
  - **`formato.md`** ("GS Grind Hub, 09/12", o nome que o app tinha antes de ser o GS Focus Hub): as 5 camadas da imagem (o planejador, a montagem da cena, as camadas do motor, as referências anexadas e a conferência por IA depois de gerar, que reprova e manda "FIX FROM THE PREVIOUS ATTEMPT", até 3 vezes). **O cuidado da licença do GS Focus Hub (5.1):** o arquivo foi publicado pelo próprio Gustavo dentro da skill, para usar com qualquer IA; fica como referência da skill de imagem, não para recriar o app nem desvendar como ele funciona.

## O que serve para a Nora
**As decisões do aluno (22/12/2026 ~01h09):** o S1 (o FusionVoice com o Lower Priority) sai: o modo é só do Ultra 20x e de quem paga o plano de família (a página oficial do Flow, "Manage your Google Flow credits"); o S2 (as 4 copies) aguarda, e a copy segue 100% a dos minerados; o S3 (a Nano Banana 3 completa) feito.

1. **O FusionVoice muda a conta do Flow contra o Muse** (o aluno, 21/12: "so mandei quanto gasta de credito pra termos ideia do quanto gasta e se compensa flow ou muse"). O Veo 3.1 Lite em Lower Priority não gasta crédito (a tela do tutorial do loop) e o GS Focus Hub já escolhe o Flow com ele (a v1.0.46, a 47ª leitura: "Veo 3.1 Low Priority (não gasta, mas nem toda conta tem)"); o que faltava era a voz, e o FusionVoice troca a voz no fim. **A conta pelo print do tutorial:** ~1.000 créditos da ElevenLabs por minuto de fala (1:12 ≈ 1.207); uma conta grátis (10 mil créditos) daria ~10 minutos, uns 4 vídeos de ~2:30 por conta. **O cuidado:** a Nora ficaria com a voz da ElevenLabs; a mesma voz em todo vídeo (a 10.3). A `FILA`, o S1.
2. **As 4 copies da aula de 21/12:** do próprio professor, para usar ("É só copiar e gravar"); em português (a Nora fala em inglês dos EUA: precisariam da tradução); a 2 e a 4 pedem comentário de palavra (EU ACEITO, CHAVE); a 3, o Natal, só faz sentido até o Natal. A `FILA`, o S2.
3. **A Nano Banana 3 completa** (os 2 arquivos de referência na nossa skill). A `FILA`, o S3.
4. **O FusionZ ganhou o zoom nos cortes e a transição** (a montagem do aluno, a 12.1, segue igual até ele decidir); o Razor, o GIF, o Loop, o Cut e o Blueprint ficam como referência.

## O que não serve, ou não deu para ler, e por quê
- **Os 2 vídeos de tutorial não foram para o git:** o do FusionVoice tem 132 MB (o GitHub recusa arquivo acima de 100 MB) e o do Loop, 97 MB; ficam no Drive (https://drive.google.com/file/d/1XcsTSMOvWMLgRBkaxY6DMAJtXuvn95UK/view e https://drive.google.com/file/d/1Ap4lyySkZA92ybsQJae1XT-OSPclHgem/view); aqui, as transcrições e as telas.
- **As capturas da página inteira (14 MB) e as 34 imagens embutidas nas páginas das skills (3,8 MB) não foram para o git:** são os exemplos das skills (as cozinhas e as cartomantes) e o logo do MVM; as 34 estão nas 2 folhas de `imagens/`, e as 11 imagens do site estão em `imagens/`.
- **O código das ferramentas não foi lido linha por linha:** são programas que rodam no navegador (~1,1 MB cada, quase tudo bibliotecas de vídeo, como o mp4-muxer); li o que aparece para quem usa (os textos, as dicas, os botões, os avisos). Nenhum arquivo foi subido nas ferramentas.
- **Os avisos "Este navegador não gera MP4 com som" e "não abre vídeos HEVC"** e as linhas do "REGISTRO" das páginas das ferramentas são do navegador desta sessão (Linux, sem AAC), não do site; no Chrome do Windows, a ferramenta diz que sai MP4.
- **O `robots.txt` e o `sitemap.xml` não existem** (o endereço devolve a página inicial). Os links de fora (o Instagram do @gstalves e do @mvmcreators, a página de chaves da ElevenLabs e a da MiniMax) não fazem parte do site e não foram abertos.

## Os arquivos desta pasta
- `paginas/`: o texto inteiro de cada uma das 14 páginas (com o escondido aberto e o nome de cada imagem no lugar dela).
- `skill-nano-banana-3-do-site/`: o `SKILL.md` do zip da página e os 2 arquivos de referência.
- `imagens/`: as 11 imagens do site e as 2 folhas com as 34 imagens embutidas.
- `tutoriais/`: as 2 transcrições, as folhas de quadros e as 2 telas ampliadas.
