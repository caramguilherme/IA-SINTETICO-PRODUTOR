#!/usr/bin/env python3
"""A regra do CTA com nome (a 3.1b g, 02/01/2027; o aluno: "Deixa como regra"): o conferir_copy.py para a copy cujo CTA não diz o que tem no story."""
import os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R)
import conferir_copy as C
le = lambda p: ' '.join(l.strip() for l in open(os.path.join(os.path.dirname(R), 'copy-ia', p, 'TAKES-GS-FOCUS-HUB.txt'), encoding='utf-8') if l.strip())
P, G, L = le('2026-12-31-perfume-no-pe'), le('2027-01-01-familia-gemeos'), le('2026-12-25-chave-no-limao'); ok = n = 0
FREQ = 'raise your energetic vibration'
def c(nome, v):
    global ok, n; n += 1; ok += bool(v); print('ok  ' if v else 'FALHOU', nome)
c('sem o --cta, para', C.cta_no_funil('', P))
c('o perfume como foi ao ar, para (something you have to do right after)', any('não diz o que é' in e for e in C.cta_no_funil(f"There's something you have to do right after => {FREQ}", P)))
c('o Gêmeos de antes, para (the second part)', any('não diz o que é' in e for e in C.cta_no_funil(f'because the second part of this sign is waiting for you there => {FREQ}', G + ' because the second part of this sign is waiting for you there')))
c('o Gêmeos de agora, passa', C.cta_no_funil("your reading is there, and it shows what's been blocking you => discover exactly where that block is", G) == [])
c('o trecho que não está na copy, para', C.cta_no_funil(f'a golden key for you => {FREQ}', G))
c('o trecho do funil inventado, para', any('VSL' in e for e in C.cta_no_funil("your reading is there, and it shows what's been blocking you => a golden key for everyone", G)))
c('o trecho do começo da copy, para', any('fim da copy' in e for e in C.cta_no_funil(f'Why do you think I hammered a key => {FREQ}', L)))
print(f'{ok} de {n}'); sys.exit(ok != n)
