# O som do m10 (analisar_audio.py, 13/12/2026 05:44)

Arquivo `m10-leve.mp4` · 1:13,8 · a fala começa em 0,24 s · 5 trecho(s) de fala · 0 corte(s) de cena.

**Resumo:** fala em 0,24 s; relógio 28,44 s–29,19 s → fala em 29,29 s; 6 som(ns) por baixo da fala; sem música.

## Os efeitos fora da fala (o gancho, as pausas, os cortes)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 28,44 s a 29,19 s | **RELÓGIO** | sobe 4 dB em 0,75 s; brilho +2,9 oitava | CLAP: relógio 0,68, coração 0,21, clique 0,06, whoosh 0,03 · AST: Gasp 0,33, Snort 0,21, fala 0,15, suspiro 0,07 | a fala 0,10 s depois | — |

## Por baixo da fala (confirmar ouvindo: podem ser da própria música)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 2,73 s a 4,73 s | **RISER** | sobe 12 dB em 2,00 s; brilho -1,3 oitava | CLAP: coração 0,28, clique 0,18, papel 0,11, fala 0,10 · AST: fala 0,34, música 0,14 | — | `Riser Metallic Sound Effect shorts (aluno).mp3` (0,35) |
| 8,03 s a 9,03 s | **RISER** | sobe 15 dB em 1,00 s; brilho -0,7 oitava | CLAP: papel 0,60, respiração 0,16, fala 0,12, coração 0,07 · AST: fala 0,48, Male speech, man speaking 0,09, Gasp 0,06, Snort 0,05 | — | `riser-lento-nora.wav` (0,31) |
| 10,56 s a 11,06 s | **SOM QUE SOBE** | sobe 7 dB em 0,50 s; brilho +0,3 oitava | CLAP: coração 0,36, relógio 0,24, respiração 0,21, clique 0,08 · AST: fala 0,34, música 0,05 | — | `Riser Metallic Sound Effect shorts (aluno).mp3` (0,27) |
| 32,61 s a 33,11 s | **WHOOSH** | sobe 5 dB em 0,50 s; brilho +2,7 oitava | CLAP: whoosh 0,48, respiração 0,22, coração 0,20, riser 0,03 · AST: Gasp 0,18, fala 0,15 | a fala 0,25 s depois | `pack-aula19/Flares/Camera_Flight_Short_01.mp3` (0,49) |
| 55,67 s a 56,17 s | **RELÓGIO** | sobe 8 dB em 0,50 s; brilho -1,8 oitava | CLAP: relógio 0,51, coração 0,36, clique 0,04, respiração 0,03 · AST: Crunch 0,08, fala 0,07, Scrape 0,06, Biting 0,05 | — | — |
| 56,13 s | **FOGO** | grave +14 dB; 97% da energia abaixo de 120 Hz | CLAP: fogo 0,46, coração 0,15, respiração 0,09, relógio 0,09 · AST: fala 0,36, música 0,19, Gasp 0,06, Throat clearing 0,05 | — | — |


## A música
- **Tem música:** não; o AST ouve música em 0% das janelas de 10 s (a chance a cada 10 s: 0,0 · 0,0 · 0,0 · 0,0 · 0,0 · 0,0 · 0,0 · 0,0).
- **O nome da música:** não sai daqui; está escrito no Reel, embaixo do perfil (o campo "Áudio do Reel" do site). O fundo sem a voz está em `sons/m10-fundo-sem-voz.m4a`: tocando ele perto do celular, o Shazam costuma achar.

## O começo, segundo a segundo (o que o AST ouve no fundo, sem a voz)
| Trecho | Fala? | Música (AST) | Outros sons |
|---|---|---|---|
| 0,00 s–1,00 s | sim | 0,02 | Gasp 0,15 |
| 1,00 s–2,00 s | sim | 0,08 | — |
| 2,00 s–3,00 s | sim | 0,08 | — |
| 3,00 s–4,00 s | sim | 0,08 | — |
| 4,00 s–5,00 s | sim | 0,05 | Gasp 0,16 |
| 5,00 s–6,00 s | sim | 0,07 | — |
| 6,00 s–7,00 s | sim | 0,04 | — |
| 7,00 s–8,00 s | sim | 0,05 | Gasp 0,31, Snort 0,21 |
| 8,00 s–9,00 s | sim | 0,07 | — |
| 9,00 s–10,00 s | sim | 0,06 | — |
| 10,00 s–11,00 s | sim | 0,08 | — |
| 11,00 s–12,00 s | sim | 0,06 | — |

**Como ler:** a voz e o fundo são separados antes (o Kim_Vocal_2, o modelo do UVR); os efeitos e a música são medidos no fundo, então valem também por baixo da fala. O riser é achado pelo sinal (o volume e o brilho subindo em linha reta até um ponto) e confirmado pelos 2 modelos; "SOM QUE SOBE" é quando o sinal sobe e os modelos não dizem que é riser; "SUBIDA DA MÚSICA", quando dizem que é a música crescendo. Os números dos modelos vão de 0 a 1. O AST e o CLAP foram treinados com milhões de sons rotulados e erram; por isso vão junto o sinal, a imagem (`.jpg`) e o trecho de cada efeito em `sons/`, para ouvir.
