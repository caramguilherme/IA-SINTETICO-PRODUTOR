# O som do m06 (analisar_audio.py, 14/12/2026 20:27)

Arquivo `m06-leve.mp4` · 2:22,6 · a fala começa em 0,36 s · 33 trecho(s) de fala · 0 corte(s) de cena.

**Resumo:** fala em 0,36 s; whoosh 2:22,5; 3 som(ns) por baixo da fala; música: ambiente/drone meditativo, 5 dB acima da voz.

## Os efeitos fora da fala (o gancho, as pausas, os cortes)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 2:22,5 | **WHOOSH** | ataque forte fora da fala | CLAP: whoosh 0,76, impacto 0,11, coração 0,05, clique 0,03 · AST: — | — | `pack-aula19/Swoosh/Swoosh Transição 4 - [Efeitos sonoros Nerzinho].mp3` (0,32) |

## Por baixo da fala (confirmar ouvindo: podem ser da própria música)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 7,00 s a 8,00 s | **SINO** | ouvido pelo AST na janela de 1 s (sem marca no sinal) | AST: gongo 0,22 | a fala 1,20 s depois | — |
| 11,00 s a 12,00 s | **SINO** | ouvido pelo AST na janela de 1 s (sem marca no sinal) | AST: gongo 0,35 | — | — |
| 1:27,1 a 1:27,6 | **SINO** | sobe 6 dB em 0,50 s; brilho -0,8 oitava; termina com sino | CLAP: sino 0,58, impacto 0,12, coração 0,12, música 0,05 · AST: música 0,30, gongo 0,25, fala 0,10 | a fala 1,34 s depois | — |


## A música
- **Tem música:** sim; o AST ouve música em 100% das janelas de 10 s (onde: 0,00 s a 2:22,6; a chance a cada 10 s: 0,3 · 0,3 · 0,5 · 0,3 · 0,3 · 0,5 · 0,4 · 0,5 · 0,6 · 0,4 · 0,6 · 0,6 · 0,7 · 0,7 · 0,6).
- **O volume:** 5 dB acima da voz.
- **Tipo (AST):** Organ 0,31, taça tibetana 0,29, Hammond organ 0,26, ambiente 0,23, gongo 0,20, Keyboard (musical) 0,09
- **Tipo (CLAP, no fundo sem a voz):** ambiente/drone meditativo 0,71, meditação com taças 0,15, lo-fi 0,04, coro angelical 0,04, caixinha de música 0,02
- **Por partes (CLAP):** instrumentos: pad de sintetizador 0,63, caixinha de música 0,20; humor: triste 0,68, tensa 0,13; batida: sem batida 0,74; voz cantada: instrumental 0,93.
- **Andamento e tom (estimados):** ~136 BPM (sem batida clara: o número pode estar errado); Si♭ maior (confiança boa).
- **O nome da música:** não sai daqui; está escrito no Reel, embaixo do perfil (o campo "Áudio do Reel" do site). O fundo sem a voz está em `sons/m06-fundo-sem-voz.m4a`: tocando ele perto do celular, o Shazam costuma achar.

## O começo, segundo a segundo (o que o AST ouve no fundo, sem a voz)
| Trecho | Fala? | Música (AST) | Outros sons |
|---|---|---|---|
| 0,00 s–1,00 s | sim | 0,44 | instrumento 0,29, Bass guitar 0,11, cordas dedilhadas 0,10, guitarra/violão 0,10 |
| 1,00 s–2,00 s | sim | 0,50 | instrumento 0,25, Bass guitar 0,21, guitarra/violão 0,15, cordas dedilhadas 0,15 |
| 2,00 s–3,00 s | sim | 0,45 | Bass guitar 0,37, instrumento 0,27, cordas dedilhadas 0,24, guitarra/violão 0,24 |
| 3,00 s–4,00 s | sim | 0,35 | instrumento 0,18, Bass guitar 0,14, guitarra/violão 0,10, cordas dedilhadas 0,10 |
| 4,00 s–5,00 s | sim | 0,22 | — |
| 5,00 s–6,00 s | sim | 0,35 | instrumento 0,14, taça tibetana 0,12 |
| 6,00 s–7,00 s | sim | 0,28 | — |
| 7,00 s–8,00 s | sim | 0,20 | gongo 0,22, tom que sobe 0,14, taça tibetana 0,10, tom puro 0,09 |
| 8,00 s–9,00 s | sim | 0,44 | cordas dedilhadas 0,29, instrumento 0,27, Bass guitar 0,22, guitarra/violão 0,20 |
| 9,00 s–10,00 s | sim | 0,30 | Organ 0,20, Hammond organ 0,17, Electronic organ 0,08 |
| 10,00 s–11,00 s | não | 0,30 | gongo 0,12, instrumento 0,09 |
| 11,00 s–12,00 s | sim | 0,13 | gongo 0,35 |

**Como ler:** a voz e o fundo são separados antes (o Kim_Vocal_2, o modelo do UVR); os efeitos e a música são medidos no fundo, então valem também por baixo da fala. O riser é achado pelo sinal (o volume e o brilho subindo em linha reta até um ponto) e confirmado pelos 2 modelos; "SOM QUE SOBE" é quando o sinal sobe e os modelos não dizem que é riser; "SUBIDA DA MÚSICA", quando dizem que é a música crescendo. Os números dos modelos vão de 0 a 1. O AST e o CLAP foram treinados com milhões de sons rotulados e erram; por isso vão junto o sinal, a imagem (`.jpg`) e o trecho de cada efeito em `sons/`, para ouvir.
