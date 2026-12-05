# O som do m11 (analisar_audio.py, 05/12/2026 14:42)

Arquivo `m11-leve.mp4` · 2:21,4 · a fala começa em 5,23 s · 3 trecho(s) de fala · 6 corte(s) de cena (o 1º em 1,40 s).

**Resumo:** fala em 5,23 s; água 0,17 s–5,17 s → fala em 5,23 s; subida da música 2:19,2–2:20,0; impacto 2:19,6; música: meditação com taças, 9 dB abaixo da voz.

**Antes da fala (0 a 5,23 s):** água em 0,17 s; ver a tabela do começo, abaixo, para o que mais toca.

## Os efeitos fora da fala (o gancho, as pausas, os cortes)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 0,17 s a 5,17 s | **ÁGUA** | sobe -17 dB em 5,00 s; brilho +5,7 oitava | CLAP: água 0,53, música 0,18, coração 0,17, clique 0,03 · AST: música 0,41, água 0,16, explosão 0,07 | a fala 0,06 s depois; corte de cena em 1,40 s | — |
| 2:19,2 a 2:20,0 | **SUBIDA DA MÚSICA** | sobe 90 dB em 0,75 s; brilho -9,2 oitava | CLAP: coração 0,73, respiração 0,19, relógio 0,05, música 0,01 · AST: música 0,57, efeito sonoro 0,27, estouro 0,18, Heart murmur 0,06 | corte de cena em 2:19,2 | `pack-aula19/Rise/ES_Riser Flange - SFX Producer.mp3` (0,26) |
| 2:19,6 | **IMPACTO** | grave +45 dB; 95% da energia abaixo de 120 Hz | CLAP: whoosh 0,86, respiração 0,07, coração 0,03, impacto 0,02 · AST: música 0,67, efeito sonoro 0,32, eletrônica 0,10 | — | `pack-aula19/Impact/USFX - Impact - 18.flac` (0,40) |

## Por baixo da fala (confirmar ouvindo: podem ser da própria música)
Nenhum.


## A música
- **Tem música:** sim; o AST ouve música em 93% das janelas de 10 s (onde: 0,00 s a 2:20,0; a chance a cada 10 s: 0,5 · 0,7 · 0,7 · 0,7 · 0,5 · 0,6 · 0,7 · 0,7 · 0,6 · 0,5 · 0,7 · 0,7 · 0,7 · 0,7 · 0,1).
- **O volume:** 9 dB abaixo da voz.
- **Tipo (AST):** Organ 0,10, taça tibetana 0,08, Hammond organ 0,06, new age 0,05, vibrafone 0,04, ambiente 0,04
- **Tipo (CLAP, no fundo sem a voz):** meditação com taças 0,57, caixinha de música 0,12, coro angelical 0,09, ambiente/drone meditativo 0,06, lo-fi 0,05
- **Por partes (CLAP):** instrumentos: caixinha de música 0,61, bateria 0,26; humor: triste 0,67, calma 0,11; batida: sem batida 0,63; voz cantada: cantada 0,84.
- **Andamento e tom (estimados):** ~161 BPM (sem batida clara: o número pode estar errado); Si♭ menor (confiança boa).
- **O nome da música:** não sai daqui; está escrito no Reel, embaixo do perfil (o campo "Áudio do Reel" do site). O fundo sem a voz está em `sons/m11-fundo-sem-voz.m4a`: tocando ele perto do celular, o Shazam costuma achar.

## O começo, segundo a segundo (o que o AST ouve no fundo, sem a voz)
| Trecho | Fala? | Música (AST) | Outros sons |
|---|---|---|---|
| 0,00 s–1,00 s | não | 0,33 | explosão 0,23 |
| 1,00 s–2,00 s | não | 0,39 | — |
| 2,00 s–3,00 s | não | 0,39 | Door 0,22, Sliding door 0,17 |
| 3,00 s–4,00 s | não | 0,23 | água 0,20, Toilet flush 0,11 |
| 4,00 s–5,00 s | não | 0,37 | Rain on surface 0,19, Raindrop 0,18, Rain 0,15 |
| 5,00 s–6,00 s | sim | 0,44 | — |
| 6,00 s–7,00 s | sim | 0,43 | Organ 0,08 |
| 7,00 s–8,00 s | sim | 0,43 | — |
| 8,00 s–9,00 s | sim | 0,54 | — |
| 9,00 s–10,00 s | sim | 0,36 | — |
| 10,00 s–11,00 s | sim | 0,46 | — |
| 11,00 s–12,00 s | sim | 0,45 | — |

**Como ler:** a voz e o fundo são separados antes (o Kim_Vocal_2, o modelo do UVR); os efeitos e a música são medidos no fundo, então valem também por baixo da fala. O riser é achado pelo sinal (o volume e o brilho subindo em linha reta até um ponto) e confirmado pelos 2 modelos; "SOM QUE SOBE" é quando o sinal sobe e os modelos não dizem que é riser; "SUBIDA DA MÚSICA", quando dizem que é a música crescendo. Os números dos modelos vão de 0 a 1. O AST e o CLAP foram treinados com milhões de sons rotulados e erram; por isso vão junto o sinal, a imagem (`.jpg`) e o trecho de cada efeito em `sons/`, para ouvir.
