# Sons da edição da Nora (efeitos sonoros, desde 12/11/2026)

Pedido do aluno (12/11 ~13h): "quem vai pôr o riser é você"; ele só monta no CapCut o vídeo cortado, o pré-gancho e a música.
Regras: Clone R34 e R13 (`CLONE-DO-GUSTAVO-RESPOSTAS.md`); mapa de momentos em `COMUNIDADE-E-ESTRATEGIA.md` (12/11 ~12h55).

**Desde 10/12/2026 (regra 12.4a; o aluno: "vc nao ta usando o som do riser certo, ja falei isso mais de uma vez"):** o riser é sempre um dos 2 do aluno: o `riser sound effect (aluno).mp3` ("riser" e "riser-lento" na spec; sobe pelo hook e termina no corte para a fala) e o `Riser Metallic Sound Effect shorts (aluno).mp3` ("riser-metalico"; na revelação). O `riser-nora.wav` (Mixkit 632) saiu do uso; a tabela abaixo é a de 12/11.

| Arquivo (nome na spec) | O que é | Onde entra | db padrão |
|---|---|---|---|
| `riser-nora.wav` (`riser`) | **escolhido pelo aluno (o "2"):** "Cinematic drama riser" (Mixkit 632), trecho de 23,0 a 26,05 s: tensão de orquestra que explode no fim; 3,05 s, fade in 0,35 s, termina no pico | termina 0,1 s antes do corte do pré-gancho para a fala | 0 |
| `riser-lento-nora.wav` (`riser-lento`) | **a outra escolhida (o "4"):** o "riser sound effect" de outubro do aluno (`riser sound effect (aluno).mp3`), de 1,7 s ao fim: 3,6 s de subida contínua | idem; **alternar com o `riser` entre posts seguidos da mesma rede** (e o Face nunca ouve o mesmo áudio do Insta do mesmo dia no mesmo pré-gancho) | 0 |
| `impact-nora.wav` (`impact`) | **o "B" ajustado:** "Epic movie impact" (Mixkit 2901) + "Apocalyptic stomp impact" (Mixkit 3057, −3 dB), picos alinhados (`montar_impact.py`), sem a faixa da voz (−8 dB em 2,5 kHz, −4 dB em 800 Hz) e cauda curta (fade exponencial de 0,47 s a 0,87 s): a voz volta ao nível original ~0,3 s depois do corte | no 1º quadro da fala | +1 |
| `whoosh-nora.wav` (`whoosh`) | "Air woosh" (Mixkit 1489) | troca de paisagem no POV, troca de tela no slideshow | −8 |
| `sparkle-nora.wav` (`sparkle`) | "Magic sparkle whoosh" (Mixkit 2350) | imagens do desejo, prova do Trustpilot (teste depois) | −12 |

**Histórico da escolha (12/11):** o 1º impact (Mixkit 1143 + 774) o aluno achou "meio fraquinho"; dos 3 mais fortes (A, B, C) ele ficou entre o B e o C, mas "altinho, a fala dela fica meio apagada": ficou o B, mais curto, sem a faixa da voz e mais baixo. O 1º riser (Mixkit 790, "Cinematic trailer riser") saiu: o aluno pediu "um riser meio de suspense, que a pessoa ouve e acha que vai acontecer algo mirabolante". Dos 5 testados (1 coro Mixkit 662, 2 orquestra 632, 3 metálico 670, 4 e 5 os de outubro do aluno) ele escolheu "2 ou 4". Os 2 mp3 de outubro do aluno estão guardados aqui com "(aluno)" no nome.

- **Fonte e licença:** mixkit.co, "Sound Effects Free License" (uso grátis em projetos pessoais e comerciais, sem crédito; não revender o som sozinho). Baixados em 12/11/2026 das prévias (`https://assets.mixkit.co/active_storage/sfx/<id>/<id>-preview.mp3`).
- **Volume:** o `db` é o pico do som (janelas de 50 ms) em relação à referência, o mais alto entre a voz (depois do corte) e o som do pré-gancho (antes). O pré-gancho costuma vir ~10 dB acima da voz; com a voz de referência, o riser sumia no tsunami (teste no nora55, 12/11). Conferido também com passa-alta de 300 Hz (alto-falante de celular): o riser sobe 3 a 8 dB no fim do pré-gancho e o impact ~15 dB no corte.
- **Uso:** no spec do `editar_video.py`, `"respiro": 0.1, "sons": [{"som":"riser","pico_em":"corte-0.1"}, {"som":"impact","pico_em":"corte"}]` (ou `"riser-lento"`; "corte" acha sozinho a 1ª troca de cena forte entre 1 e 9 s, "corte-0.1" é 0,1 s antes; ou o segundo exato). O áudio sai em AAC 192k (sem "sons", copiado sem mexer).
- **Fora:** boom, bass drop, sub drop, heartbeat, reverse, glitch e o "moan" (R13, P42).
- **Ajuste de 12/11 ~13h25 (aluno: "o impact achei meio fraquinho"):** o volume passou a ser medido com passa-alta de 250 Hz (o que o alto-falante do celular toca; o grave do impact quase não sai no celular), com teto de −3 dBFS no pico cheio; impact a +4 dB da referência; `"respiro": 0.1` na spec baixa o som do montado nos 0,1 s antes do corte e o riser termina 0,1 s antes (`"pico_em": "corte-0.1"`), para a batida vir depois de um vazio. 3 impacts mais fortes de trailer em teste (A = Mixkit 2919 + 3057 + 2655; B = 2901 + 3057; C = 2903 + 3057 + 2655), montados com `montar_impact.py` (camadas com os picos alinhados, cauda de ~1 s para não cobrir a fala); o escolhido vira o `impact-nora.wav`.

## O som do estralo (`estralo/`, 24/12/2026 ~15h48; o aluno: "preciso do som com o estralo no fim, que foi falado. vc consegue baixar ele ai?")
**Em uso (24/12/2026 ~15h58): o `../som_do_hook.py`, que monta o som do tamanho exato do hook** (no pedido do `editar_preset.py`, `"som_do_hook": true`): o riser lento do aluno sobe o hook inteiro, o metálico entra no último 1,6 s, e, quando os 2 acabam, vem o estalo, com o eco sumindo no fim do hook. O volume sobe em linha reta, de -20 a -4 dB da voz, medido como o celular toca.
- **Por que assim:** o aluno ouviu a 1ª versão e disse que o som tem de ir aumentando, como nos hooks da mineração. Medido em 9 hooks mudos de 14 e 16/12: o som se ouve desde o 1º meio segundo, de -10 a -28 dB da voz, e chega perto dela. A 1ª versão começava a -42 dB (não se ouvia no celular) e só aparecia nos 2 s finais.
- **O estalo:** o que ele mandou em 24/12 ("O som do estalo eh esse", o link do TikTok): o "Finger snap finger patchon reverberation", da TOKU SPACE MUSIC (`https://www.tiktok.com/music/Finger-snap-finger-patchon-reverberation-6817171502677362690`; o original, 3,0 s, em `estralo/`). O eco inteiro dura ~1 s; aqui, 0,55 s.
- **O arquivo fixo** `riser e estalo de dedos (aluno).mp3` (4,15 s; `riser-estalo`) fica para uso avulso; refazer pelo `estralo/montar.py`.
- **A história:** o Yago pediu o "efeito sonoro do estralo" no grupo do WhatsApp (23/12, 22h46) e o briza respondeu "fingertips" (G2412-M0056 e M0057). Das 3 versões que montei, o aluno escolheu a 3 (o riser + o estalo de dedos) e depois mandou o estalo certo; o do Freesound saiu.
- **Outro som que tem de acabar no fim do hook:** `"pico_em": "fim-do-hook"` (o editor mede quanto ele dura depois do golpe).
- **Como peguei o áudio do TikTok:** o `yt-dlp` nos vídeos que usam o som (a página `https://www.tiktok.com/embed/music/<id>` lista alguns): o áudio vem puro, sem a voz do vídeo.

## O pack de efeitos sonoros do Gustavo (`pack-aula19/`, mandado pelo aluno em 16/11/2026 com a aula 19)
- **O que é:** o pack que o Gustavo promete na aula 19 (0:49:46: "eu tenho um pack… vou achar e lanço pra vocês"), da pasta do Drive `1wX4AZAUy6evj_M2yfcarxBz2rSSMs-H0`. Ela tem 255 arquivos; aqui estão os 110 úteis, com os `.wav` em `.flac` (sem perda):
  - Rise (15; 10 "Cyber Rise", eletrônicos; o "Cinematic Riser…mp3" tem 84,7 s com vários risers seguidos, para cortar um novo);
  - Impact (45: AMZA de 2,3 a 3,3 s, Artillery de 3,4 a 4,4 s, USFX de 4,5 a 8 s com cauda longa, e Water Impact de 0,2 a 0,7 s, o respingo);
  - Swoosh (42), Slow Motion (2), Dinheiro (3, só no Insta) e Flares (3).
- **Ficaram de fora:** Horror (93, é medo), Glitch (20) e High-Tech (27) (o som de computador não é da Nora) e Relógio (5 faixas de tique-taque de 60 a 124 s; baixar da pasta se um dia servir para o 11:11).
- **Uso:** os sons em uso (o riser "2", o riser "4" e o impact "B") **não mudam sem o aluno escolher pelo ouvido**. O pack é para o rodízio entre posts (uma variação horizontal; fila, item 6). Para entrar no `editar_video.py`, o som escolhido é cortado e ajustado como os de 12/11 (pico, cauda e sem a faixa da voz) e ganha um nome aqui na tabela.

- **Desde 03/12/2026:** o `../analisar_audio.py` diz, para cada efeito achado na mineração, o som mais parecido deste pack (pelo vetor do CLAP), para repetir na edição. Os sons em uso continuam só com a escolha do aluno pelo ouvido.

## A galeria da mineração (`galeria-mineracao/`, desde 04/12/2026; regra 12.4b)
- Os efeitos que as contas da mineração usam, recortados do fundo sem a voz pelo `../galeria_sons.py` (que o `minerar.py` roda sozinho), com o vídeo de onde vieram, onde entram na fala e o volume contra a voz: o índice é o `galeria-mineracao/GALERIA.md`.
- Na spec: `{"arquivo": "galeria-mineracao/<data>/<arquivo>", "pico_em": <s>, "db": <o db da galeria>}`. Onde cada um entra em cada painel: a seção "Na Nora" do `referencias-virais/<mineração>/som/ONDE-ENTRAM-OS-SONS.md`.
- **A batida de coração e o sino**, que estavam fora desde 12/11 (R13), entram quando o vídeo copiado tiver (decisão do aluno de 04/12: copiar os sons do vídeo copiado).

## Os 2 risers do aluno contra a galeria (16/12/2026 ~17h50; o aluno: "quantos sons da galeria são iguais aos dois que eu vou te mandar")
- Os 2 arquivos mandados são os mesmos já salvos aqui (o md5 igual): o `Riser Metallic Sound Effect shorts (aluno).mp3` e o `riser sound effect (aluno).mp3`.
- **A galeria: 251 sons. Iguais ao metálico: 0. Iguais ao lento: 0.** Pelo `som_parecido_espectro.py` (hoje em `arquivo/ferramentas-antigas/`): o mais parecido com o metálico deu 0,50 (o riser do m15 de 05/12 e o do m15 de 14/12); com o lento, 0,74 a 0,77, mas só com recortes curtos de outro tipo (whoosh, impacto, coração, fogo): o ruído parecido, não o mesmo som.
- **Erro meu no caminho, achado no controle:** a 1ª conta (a onda amostra por amostra, a do `som_igual.py`) deu "1 igual" ao metálico, mas um trecho do próprio riser recomprimido dava só 0,25 a 0,65: a medida não serve contra arquivo de fora; trocada pelo espectro, com os controles no docstring.
- **16/12 ~23h15, a conferência que vale (o "0 iguais" acima foi refeito):** o espectro também falhou num 2º controle (o metálico plantado num vídeo, misturado, deu só 0,30). Troquei pela impressão digital por picos (o jeito do Shazam): no controle, os 2 risers plantados a -12 dB num vídeo foram achados no segundo exato, com 3 a 210 pontos casados, contra 0 a 1 no ruído (o limite: 8). **O resultado, com ela: a galeria, 251 sons, 0 iguais ao metálico e 0 ao lento; e os 15 vídeos de 16/12, inteiros (o áudio e a faixa de efeitos), 0 com algum dos 2**, nas velocidades de 0,95 a 1,1. Ou seja: os 15 vídeos mais vistos de 16/12 não usam estes 2 arquivos (nem acelerados); usam outros risers, que estão na galeria. O código: `ferramentas-painel/ferramentas/som_impressao_digital.py` (e o `_rodar.py`, a busca nos 15 e na galeria).
