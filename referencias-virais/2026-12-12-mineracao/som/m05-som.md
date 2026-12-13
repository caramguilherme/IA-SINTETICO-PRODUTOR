# O som do m05 (analisar_audio.py, 13/12/2026 05:38)

Arquivo `m05-leve.mp4` · 1:03,1 · a fala começa em 0,14 s · 11 trecho(s) de fala · 0 corte(s) de cena.

**Resumo:** fala em 0,14 s; fogo 27,54 s; subida da música 57,76 s–58,76 s → fala em 58,76 s; estalo 1:02,6; 3 som(ns) por baixo da fala; música: coro angelical, 14 dB abaixo da voz.

## Os efeitos fora da fala (o gancho, as pausas, os cortes)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 27,54 s | **FOGO** | ataque forte fora da fala | CLAP: fogo 0,82, música 0,12, respiração 0,02, brilho 0,01 · AST: música 0,44, fala 0,13, instrumento 0,10, Gasp 0,07 | a fala junto | — |
| 57,76 s a 58,76 s | **SUBIDA DA MÚSICA** | sobe 8 dB em 1,00 s; brilho +0,6 oitava | CLAP: música 0,79, fogo 0,08, respiração 0,07, coração 0,02 · AST: música 0,47, instrumento 0,09, guitarra/violão 0,08, cordas dedilhadas 0,07 | a fala junto | `riser-nora.wav` (0,46) |
| 1:02,6 | **ESTALO** | ataque forte fora da fala | CLAP: clique 0,67, fogo 0,10, brilho 0,06, coração 0,04 · AST: música 0,58, Television 0,16 | — | — |

## Por baixo da fala (confirmar ouvindo: podem ser da própria música)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 6,67 s a 7,42 s | **RISER** | sobe 9 dB em 0,75 s; brilho -0,6 oitava; termina com sino | CLAP: riser 0,37, música 0,26, coração 0,14, whoosh 0,10 · AST: música 0,43, fala 0,17, guitarra/violão 0,11, cordas dedilhadas 0,09 | — | `pack-aula19/Rise/SCH - Cyber Rise - 9.mp3` (0,43) |
| 28,73 s | **SINO** | grave +23 dB; 26% da energia abaixo de 120 Hz | CLAP: sino 0,57, música 0,22, brilho 0,10, respiração 0,04 · AST: música 0,50, Gasp 0,21, instrumento 0,11, fala 0,09 | — | — |
| 55,68 s | **FOGO** | grave +14 dB; 39% da energia abaixo de 120 Hz | CLAP: fogo 0,53, música 0,20, brilho 0,13, respiração 0,07 · AST: música 0,46, fala 0,22 | — | — |


## A música
- **Tem música:** sim; o AST ouve música em 100% das janelas de 10 s (onde: 0,00 s a 1:03,1; a chance a cada 10 s: 0,6 · 0,6 · 0,6 · 0,5 · 0,6 · 0,5 · 0,5).
- **O volume:** 14 dB abaixo da voz.
- **Tipo (AST):** harpa 0,04
- **Tipo (CLAP, no fundo sem a voz):** coro angelical 0,27, caixinha de música 0,18, meditação com taças 0,12, suspense 0,09, piano emotivo 0,08
- **Por partes (CLAP):** instrumentos: caixinha de música 0,73, flauta 0,08; humor: triste 0,63, misteriosa 0,27; batida: sem batida 0,69; voz cantada: cantada 0,85.
- **Andamento e tom (estimados):** ~144 BPM (sem batida clara: o número pode estar errado); Si maior (confiança baixa).
- **O nome da música:** não sai daqui; está escrito no Reel, embaixo do perfil (o campo "Áudio do Reel" do site). O fundo sem a voz está em `sons/m05-fundo-sem-voz.m4a`: tocando ele perto do celular, o Shazam costuma achar.

## O começo, segundo a segundo (o que o AST ouve no fundo, sem a voz)
| Trecho | Fala? | Música (AST) | Outros sons |
|---|---|---|---|
| 0,00 s–1,00 s | sim | 0,49 | canto 0,11, Child singing 0,10 |
| 1,00 s–2,00 s | sim | 0,52 | instrumento 0,08 |
| 2,00 s–3,00 s | sim | 0,45 | — |
| 3,00 s–4,00 s | sim | 0,38 | instrumento 0,13, guitarra/violão 0,11, cordas dedilhadas 0,10 |
| 4,00 s–5,00 s | sim | 0,43 | Gasp 0,17 |
| 5,00 s–6,00 s | sim | 0,40 | — |
| 6,00 s–7,00 s | sim | 0,41 | instrumento 0,11 |
| 7,00 s–8,00 s | sim | 0,47 | guitarra/violão 0,16, instrumento 0,13, cordas dedilhadas 0,12 |
| 8,00 s–9,00 s | sim | 0,44 | instrumento 0,15 |
| 9,00 s–10,00 s | sim | 0,42 | guitarra/violão 0,10, instrumento 0,09, cordas dedilhadas 0,08 |
| 10,00 s–11,00 s | sim | 0,46 | guitarra/violão 0,17, instrumento 0,15, cordas dedilhadas 0,13, Gasp 0,12 |
| 11,00 s–12,00 s | sim | 0,54 | instrumento 0,15, guitarra/violão 0,13, cordas dedilhadas 0,12, canto 0,08 |

**Como ler:** a voz e o fundo são separados antes (o Kim_Vocal_2, o modelo do UVR); os efeitos e a música são medidos no fundo, então valem também por baixo da fala. O riser é achado pelo sinal (o volume e o brilho subindo em linha reta até um ponto) e confirmado pelos 2 modelos; "SOM QUE SOBE" é quando o sinal sobe e os modelos não dizem que é riser; "SUBIDA DA MÚSICA", quando dizem que é a música crescendo. Os números dos modelos vão de 0 a 1. O AST e o CLAP foram treinados com milhões de sons rotulados e erram; por isso vão junto o sinal, a imagem (`.jpg`) e o trecho de cada efeito em `sons/`, para ouvir.
