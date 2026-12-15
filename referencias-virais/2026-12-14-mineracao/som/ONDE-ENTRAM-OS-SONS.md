# Onde entram os sons nos vídeos da mineração de 2026-12-14 (o mapa para a edição)

Feito pelo `ferramentas-painel/ferramentas/galeria_sons.py` (regra 12.4b). Cada efeito que o `analisar_audio.py` achou **fora da fala** (nas pausas, nos cortes e antes da 1ª palavra), com a frase dita logo antes e logo depois e o arquivo na galeria (`ferramentas-painel/ferramentas/sons/galeria-mineracao/2026-12-14/`, recortado do fundo sem a voz). O "db" é o pico do efeito contra a voz do vídeo copiado: na spec do `editar_video.py`, ele deixa o som no mesmo volume do original. Os "por baixo da fala" ficam fora: na maioria são a própria música.

## m01 · 1:02,4
Nenhum efeito fora da fala.

## m02 · 2:28,6
| Quando | O quê | Depois de (a frase dita antes) | Antes de (a frase dita depois) | Na galeria (db; limpo?) | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 39,22 s a 39,72 s | **RISER** | “ so rich and so fast that people will start to think you're involved in something illegal.” (38,16 s) | “You'll make a big mistake if you skip this video.” (39,60 s) | `2026-12-14-m02-riser-39,2s.m4a` (-14 dB; limpo) | `riser-nora.wav` (0,40) |

## m03 · 2:11,4
Nenhum efeito fora da fala.

## m04 · 2:28,6
Nenhum efeito fora da fala. **Por baixo da fala (15/12 ~11h20, pela 12.4a nova):** o riser com a batida, de 0,00 s a 1,55 s (o pico a 1,30 s), recortado do fundo sem a voz: `galeria-mineracao/2026-12-14/2026-12-14-m04-riser-0,0s.m4a`. Na edição: `{"arquivo": "galeria-mineracao/2026-12-14/2026-12-14-m04-riser-0,0s.m4a", "pico_em": 1.30, "db": -12}`. Fora dele, só a música (o coro, 18 dB abaixo da voz; as 5 "subidas" são ela crescendo): o espectro do fundo inteiro não tem outro efeito.

## m05 · 2:47,2
| Quando | O quê | Depois de (a frase dita antes) | Antes de (a frase dita depois) | Na galeria (db; limpo?) | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 4,00 s | **ESTALO** | — (o começo do vídeo) | “Me está rogando que te diga lo único que necesitas decir mañana por la mañana antes de aga” (4,44 s) | `2026-12-14-m05-estalo-4,0s.m4a` (-23 dB; do vídeo original, na pausa da fala (o separador levou o som com a voz; 0.20 s)) | — |
| 45,83 s a 46,58 s | **SUBIDA DA MÚSICA** | “Me cambio el nombre. El universo vio todo lo que has vivido.” (43,14 s) | “Y ahora te va a recompensar por todo eso.” (46,26 s) | `2026-12-14-m05-subida-da-musica-45,8s.m4a` (-23 dB; do vídeo original, na pausa da fala (o separador levou o som com a voz; 0.23 s)) | `riser-nora.wav` (0,38) |

## m06 · 2:22,6
| Quando | O quê | Depois de (a frase dita antes) | Antes de (a frase dita depois) | Na galeria (db; limpo?) | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 2:22,5 | **WHOOSH** | “Because I left a secret there just for you” (2:22,2) | — (o fim do vídeo) | — (quase inaudível no original (-73 dB da voz): não vale copiar) | `pack-aula19/Swoosh/Swoosh Transição 4 - [Efeitos sonoros Nerzinho].mp3` (0,32) |

## m07 · 1:24,2
Nenhum efeito fora da fala.

## m08 · 55,26 s
Nenhum efeito fora da fala.

## m09 · 1:18,4
Nenhum efeito fora da fala.

## m10 · 2:28,6
Nenhum efeito fora da fala.

## m11 · 1:33,2
| Quando | O quê | Depois de (a frase dita antes) | Antes de (a frase dita depois) | Na galeria (db; limpo?) | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 48,89 s | **CORAÇÃO** | “three cards of abundance came up in a row.” (47,00 s) | “which I only see when you're about to go” (49,60 s) | `2026-12-14-m11-coracao-49,0s.m4a` (-17 dB; limpo) | — |

## m12 · 2:29,8
| Quando | O quê | Depois de (a frase dita antes) | Antes de (a frase dita depois) | Na galeria (db; limpo?) | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 1:51,7 | **FOGO** | “Now, pay very close attention.” (1:51,9) | “With all three seals activated, you've shown the universe that you're ready.” (1:51,9) | `2026-12-14-m12-fogo-111,7s.m4a` (-19 dB; misturado na música dela) | — |

## m13 · 2:47,3
| Quando | O quê | Depois de (a frase dita antes) | Antes de (a frase dita depois) | Na galeria (db; limpo?) | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 1,42 s | **ESTALO** | — (o começo do vídeo) | “Someone in your family who's gone on to heaven is standing right beside you now” (8,24 s) | `2026-12-14-m13-estalo-1,4s.m4a` (-20 dB; a música dela por baixo) | — |
| 4,97 s a 6,22 s | **SUBIDA DA MÚSICA** | — (o começo do vídeo) | “Someone in your family who's gone on to heaven is standing right beside you now” (8,24 s) | `2026-12-14-m13-subida-da-musica-5,0s.m4a` (-12 dB; limpo) | `pack-aula19/Rise/ES_Riser Flange - SFX Producer.mp3` (0,26) |
| 7,09 s a 8,59 s | **RISER** | — (o começo do vídeo) | “Someone in your family who's gone on to heaven is standing right beside you now” (8,24 s) | `2026-12-14-m13-riser-7,1s.m4a` (-5 dB; limpo) | `pack-aula19/Rise/ES_Riser Reverse - SFX Producer.mp3` (0,44) |
| 46,56 s | **FOGO** | “If your bank account doesn't receive a shocking sum of money before Sunday December 13th” (44,88 s) | “Every night you cried where nobody could hear you and it's going to repay you the universe” (49,54 s) | `2026-12-14-m13-fogo-46,6s.m4a` (-25 dB; misturado na música dela) | — |
| 52,48 s | **FOGO** | “I'll change my name the universe saw everything you lived through” (49,18 s) | “Nothing will stay the way it is now. Listen closely” (56,74 s) | — (quase inaudível no original (-27 dB da voz): não vale copiar) | — |

## m14 · 2:12,8
| Quando | O quê | Depois de (a frase dita antes) | Antes de (a frase dita depois) | Na galeria (db; limpo?) | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 0,81 s a 1,31 s | **RISER** | — (o começo do vídeo) | “A relative of yours who has passed on is standing right next to you now, insisting that I ” (10,69 s) | `2026-12-14-m14-riser-0,8s.m4a` (-13 dB; limpo) | `Riser Metallic Sound Effect shorts (aluno).mp3` (0,35) |
| 1,63 s a 3,63 s | **SUBIDA DA MÚSICA** | — (o começo do vídeo) | “A relative of yours who has passed on is standing right next to you now, insisting that I ” (10,69 s) | `2026-12-14-m14-subida-da-musica-1,6s.m4a` (-3 dB; do vídeo original, na pausa da fala (o separador levou o som com a voz; 2.39 s)) | `riser-lento-nora.wav` (0,34) |
| 4,11 s a 6,61 s | **SUBIDA DA MÚSICA** | — (o começo do vídeo) | “A relative of yours who has passed on is standing right next to you now, insisting that I ” (10,69 s) | `2026-12-14-m14-subida-da-musica-4,1s.m4a` (-9 dB; limpo) | `riser-nora.wav` (0,33) |
| 4,36 s | **CORAÇÃO** | — (o começo do vídeo) | “A relative of yours who has passed on is standing right next to you now, insisting that I ” (10,69 s) | `2026-12-14-m14-coracao-4,4s.m4a` (-9 dB; limpo) | — |

## m15 · 1:31,2
Nenhum efeito fora da fala.

---

## Na Nora (preencher ao montar os painéis; regra 12.4b, com trava no conferir-painel.js)
Uma linha por painel feito desta mineração, começando pelo nome dele em negrito (por exemplo **nora98:**), com cada som da galeria no take em que entra (o arquivo, entre qual frase e qual frase, e o db). Vídeo copiado sem som no meio: "nenhum som". Aquecimento que usa o cenário de um vídeo daqui: a linha dele também.
