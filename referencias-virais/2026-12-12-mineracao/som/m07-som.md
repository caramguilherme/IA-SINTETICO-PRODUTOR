# O som do m07 (analisar_audio.py, 13/12/2026 05:41)

Arquivo `m07-leve.mp4` · 1:18,4 · a fala começa em 0,33 s · 9 trecho(s) de fala · 0 corte(s) de cena.

**Resumo:** fala em 0,33 s; 1 som(ns) por baixo da fala; música: ambiente/drone meditativo, 4 dB acima da voz.

## Os efeitos fora da fala (o gancho, as pausas, os cortes)
Nenhum.

## Por baixo da fala (confirmar ouvindo: podem ser da própria música)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 8,92 s a 9,42 s | **WHOOSH** | sobe 29 dB em 0,50 s; brilho -2,2 oitava; termina com sino | CLAP: whoosh 0,62, fogo 0,12, impacto 0,06, música 0,05 · AST: música 0,45, instrumento 0,19, cordas dedilhadas 0,15, fala 0,13 | a fala 0,10 s depois | `pack-aula19/Swoosh/Swoosh Transition 23.flac` (0,29) |


## A música
- **Tem música:** sim; o AST ouve música em 62% das janelas de 10 s (onde: 0,00 s a 30,00 s, 40,00 s a 1:00,0; a chance a cada 10 s: 0,5 · 0,3 · 0,5 · 0,2 · 0,4 · 0,5 · 0,3 · 0,2).
- **O volume:** 4 dB acima da voz.
- **Tipo (AST):** taça tibetana 0,32, Organ 0,31, Hammond organ 0,27, gongo 0,25, Keyboard (musical) 0,10, ambiente 0,08
- **Tipo (CLAP, no fundo sem a voz):** ambiente/drone meditativo 0,44, meditação com taças 0,38, coro angelical 0,05, caixinha de música 0,04, lo-fi 0,04
- **Por partes (CLAP):** instrumentos: pad de sintetizador 0,45, caixinha de música 0,37; humor: triste 0,72, tensa 0,12; batida: sem batida 0,65; voz cantada: instrumental 0,84.
- **Andamento e tom (estimados):** ~136 BPM (sem batida clara: o número pode estar errado); Si♭ maior (confiança boa).
- **O nome da música:** não sai daqui; está escrito no Reel, embaixo do perfil (o campo "Áudio do Reel" do site). O fundo sem a voz está em `sons/m07-fundo-sem-voz.m4a`: tocando ele perto do celular, o Shazam costuma achar.

## O começo, segundo a segundo (o que o AST ouve no fundo, sem a voz)
| Trecho | Fala? | Música (AST) | Outros sons |
|---|---|---|---|
| 0,00 s–1,00 s | sim | 0,47 | instrumento 0,30, cordas dedilhadas 0,14, guitarra/violão 0,13, Bass guitar 0,13 |
| 1,00 s–2,00 s | sim | 0,40 | instrumento 0,15 |
| 2,00 s–3,00 s | sim | 0,46 | Bass guitar 0,38, instrumento 0,28, cordas dedilhadas 0,27, guitarra/violão 0,25 |
| 3,00 s–4,00 s | sim | 0,30 | — |
| 4,00 s–5,00 s | sim | 0,25 | — |
| 5,00 s–6,00 s | sim | 0,34 | instrumento 0,18, Bass guitar 0,14 |
| 6,00 s–7,00 s | sim | 0,21 | Tuning fork 0,11 |
| 7,00 s–8,00 s | sim | 0,25 | — |
| 8,00 s–9,00 s | sim | 0,30 | instrumento 0,16, cordas dedilhadas 0,10, Door 0,09 |
| 9,00 s–10,00 s | não | 0,44 | — |
| 10,00 s–11,00 s | sim | 0,32 | gongo 0,10 |
| 11,00 s–12,00 s | sim | 0,28 | — |

**Como ler:** a voz e o fundo são separados antes (o Kim_Vocal_2, o modelo do UVR); os efeitos e a música são medidos no fundo, então valem também por baixo da fala. O riser é achado pelo sinal (o volume e o brilho subindo em linha reta até um ponto) e confirmado pelos 2 modelos; "SOM QUE SOBE" é quando o sinal sobe e os modelos não dizem que é riser; "SUBIDA DA MÚSICA", quando dizem que é a música crescendo. Os números dos modelos vão de 0 a 1. O AST e o CLAP foram treinados com milhões de sons rotulados e erram; por isso vão junto o sinal, a imagem (`.jpg`) e o trecho de cada efeito em `sons/`, para ouvir.
