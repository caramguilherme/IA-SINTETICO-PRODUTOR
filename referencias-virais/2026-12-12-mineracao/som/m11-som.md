# O som do m11 (analisar_audio.py, 13/12/2026 05:47)

Arquivo `m11-leve.mp4` · 1:28,9 · a fala começa em 0,20 s · 2 trecho(s) de fala · 0 corte(s) de cena.

**Resumo:** fala em 0,20 s; 2 som(ns) por baixo da fala; música: coro angelical, 8 dB abaixo da voz.

## Os efeitos fora da fala (o gancho, as pausas, os cortes)
Nenhum.

## Por baixo da fala (confirmar ouvindo: podem ser da própria música)
| Quando | O quê | Como é (o sinal) | Os modelos (0 a 1) | Logo depois | O mais parecido do nosso pack |
|---|---|---|---|---|---|
| 0,00 s a 1,00 s | **SINO** | ouvido pelo AST na janela de 1 s (sem marca no sinal) | AST: gongo 0,19 | — | — |
| 8,00 s a 9,00 s | **SINO** | ouvido pelo AST na janela de 1 s (sem marca no sinal) | AST: taça tibetana 0,17 | — | — |


## A música
- **Tem música:** sim; o AST ouve música em 89% das janelas de 10 s (onde: 10,00 s a 1:28,9; a chance a cada 10 s: 0,2 · 0,5 · 0,5 · 0,5 · 0,6 · 0,5 · 0,6 · 0,6 · 0,6).
- **O volume:** 8 dB abaixo da voz.
- **Tipo (AST):** taça tibetana 0,28, ambiente 0,12, gongo 0,05, Organ 0,04, Didgeridoo 0,04, new age 0,04
- **Tipo (CLAP, no fundo sem a voz):** coro angelical 0,52, meditação com taças 0,32, ambiente/drone meditativo 0,09, caixinha de música 0,02, lo-fi 0,01
- **Por partes (CLAP):** instrumentos: caixinha de música 0,46, bateria 0,28; humor: triste 0,70, misteriosa 0,12; batida: sem batida 0,69; voz cantada: cantada 0,84.
- **Andamento e tom (estimados):** ~129 BPM (sem batida clara: o número pode estar errado); Mi maior (confiança boa).
- **O nome da música:** não sai daqui; está escrito no Reel, embaixo do perfil (o campo "Áudio do Reel" do site). O fundo sem a voz está em `sons/m11-fundo-sem-voz.m4a`: tocando ele perto do celular, o Shazam costuma achar.

## O começo, segundo a segundo (o que o AST ouve no fundo, sem a voz)
| Trecho | Fala? | Música (AST) | Outros sons |
|---|---|---|---|
| 0,00 s–1,00 s | sim | 0,31 | gongo 0,19 |
| 1,00 s–2,00 s | sim | 0,29 | gongo 0,13 |
| 2,00 s–3,00 s | sim | 0,28 | gongo 0,11 |
| 3,00 s–4,00 s | sim | 0,36 | instrumento 0,11 |
| 4,00 s–5,00 s | sim | 0,28 | taça tibetana 0,09 |
| 5,00 s–6,00 s | sim | 0,31 | — |
| 6,00 s–7,00 s | sim | 0,16 | — |
| 7,00 s–8,00 s | sim | 0,25 | taça tibetana 0,10 |
| 8,00 s–9,00 s | sim | 0,18 | taça tibetana 0,17 |
| 9,00 s–10,00 s | sim | 0,14 | — |
| 10,00 s–11,00 s | sim | 0,27 | Organ 0,09 |
| 11,00 s–12,00 s | sim | 0,40 | — |

**Como ler:** a voz e o fundo são separados antes (o Kim_Vocal_2, o modelo do UVR); os efeitos e a música são medidos no fundo, então valem também por baixo da fala. O riser é achado pelo sinal (o volume e o brilho subindo em linha reta até um ponto) e confirmado pelos 2 modelos; "SOM QUE SOBE" é quando o sinal sobe e os modelos não dizem que é riser; "SUBIDA DA MÚSICA", quando dizem que é a música crescendo. Os números dos modelos vão de 0 a 1. O AST e o CLAP foram treinados com milhões de sons rotulados e erram; por isso vão junto o sinal, a imagem (`.jpg`) e o trecho de cada efeito em `sons/`, para ouvir.
