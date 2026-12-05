# O som do m02 (analisar_audio.py, 05/12/2026 14:24)

Arquivo `m02-leve.mp4` · 2:04,5 · a fala começa em 0,33 s · 11 trecho(s) de fala · 2 corte(s) de cena (o 1º em 9,50 s).

**Resumo:** fala em 0,33 s; subida da música 4,75 s–6,25 s → fala em 6,60 s; whoosh 2:02,3; impacto 2:02,8; 1 som(ns) por baixo da fala; música: lo-fi, 7 dB abaixo da voz.

## Os efeitos fora da fala (o gancho, as pausas, os cortes)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 4,75 s a 6,25 s | **SUBIDA DA MÚSICA** | sobe 7 dB em 1,50 s; brilho +0,2 oitava | CLAP: música 0,93, coração 0,04, respiração 0,02, sino 0,00 · AST: música 0,41, fala 0,24, Gasp 0,08 | a fala 0,35 s depois | `riser-nora.wav` (0,32) |
| 2:02,3 | **WHOOSH** | ataque forte fora da fala | CLAP: whoosh 0,91, respiração 0,03, riser 0,03, coração 0,02 · AST: música 0,48, efeito sonoro 0,34, eletrônica 0,06, Heart murmur 0,05 | — | `pack-aula19/Swoosh/SFX - Swoosh 06.mp3` (0,42) |
| 2:02,8 | **IMPACTO** | grave +33 dB; 95% da energia abaixo de 120 Hz | CLAP: whoosh 0,89, coração 0,04, respiração 0,03, impacto 0,02 · AST: música 0,56, efeito sonoro 0,38, eletrônica 0,06 | — | `pack-aula19/Impact/USFX - Impact - 18.flac` (0,41) |

## Por baixo da fala (confirmar ouvindo: podem ser da própria música)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 1:04,7 a 1:05,7 | **SUBIDA DA MÚSICA** | sobe 6 dB em 1,00 s; brilho -0,6 oitava; termina com sino | CLAP: música 0,61, fogo 0,23, clique 0,06, impacto 0,03 · AST: música 0,49, fala 0,09, instrumento 0,05 | — | `riser-nora.wav` (0,47) |


## A música
- **Tem música:** sim; o AST ouve música em 100% das janelas de 10 s (onde: 0,00 s a 2:04,5; a chance a cada 10 s: 0,5 · 0,6 · 0,5 · 0,6 · 0,6 · 0,5 · 0,6 · 0,6 · 0,5 · 0,6 · 0,6 · 0,5 · 0,5).
- **O volume:** 7 dB abaixo da voz.
- **Tipo (AST):** Organ 0,05, Keyboard (musical) 0,05, piano 0,04, Hammond organ 0,03
- **Tipo (CLAP, no fundo sem a voz):** lo-fi 0,54, suspense 0,09, ambiente/drone meditativo 0,08, piano emotivo 0,08, meditação com taças 0,06
- **Por partes (CLAP):** instrumentos: bateria 0,51, caixinha de música 0,22; humor: triste 0,73, épica 0,10; batida: sem batida 0,60; voz cantada: instrumental 0,71.
- **Andamento e tom (estimados):** ~123 BPM (sem batida clara: o número pode estar errado); Dó menor (confiança boa).
- **O nome da música:** não sai daqui; está escrito no Reel, embaixo do perfil (o campo "Áudio do Reel" do site). O fundo sem a voz está em `sons/m02-fundo-sem-voz.m4a`: tocando ele perto do celular, o Shazam costuma achar.

## O começo, segundo a segundo (o que o AST ouve no fundo, sem a voz)
| Trecho | Fala? | Música (AST) | Outros sons |
|---|---|---|---|
| 0,00 s–1,00 s | sim | 0,49 | — |
| 1,00 s–2,00 s | sim | 0,42 | instrumento 0,14 |
| 2,00 s–3,00 s | sim | 0,39 | — |
| 3,00 s–4,00 s | não | 0,43 | — |
| 4,00 s–5,00 s | não | 0,45 | — |
| 5,00 s–6,00 s | não | 0,42 | — |
| 6,00 s–7,00 s | não | 0,41 | — |
| 7,00 s–8,00 s | não | 0,49 | — |
| 8,00 s–9,00 s | não | 0,43 | — |
| 9,00 s–10,00 s | sim | 0,43 | — |
| 10,00 s–11,00 s | sim | 0,45 | — |
| 11,00 s–12,00 s | sim | 0,36 | — |

**Como ler:** a voz e o fundo são separados antes (o Kim_Vocal_2, o modelo do UVR); os efeitos e a música são medidos no fundo, então valem também por baixo da fala. O riser é achado pelo sinal (o volume e o brilho subindo em linha reta até um ponto) e confirmado pelos 2 modelos; "SOM QUE SOBE" é quando o sinal sobe e os modelos não dizem que é riser; "SUBIDA DA MÚSICA", quando dizem que é a música crescendo. Os números dos modelos vão de 0 a 1. O AST e o CLAP foram treinados com milhões de sons rotulados e erram; por isso vão junto o sinal, a imagem (`.jpg`) e o trecho de cada efeito em `sons/`, para ouvir.
