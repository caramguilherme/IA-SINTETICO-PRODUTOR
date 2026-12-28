"""O 2x (28/12/2026): a volta não deixa assunto para a call. Uso: python3 -I ferramentas-painel/testes/testar_pra_call.py"""
import importlib.util, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location('cv', os.path.join(AQUI, '..', 'conferir_volta.py'))
cv = importlib.util.module_from_spec(s); s.loader.exec_module(cv)
BARRA = [('ai a gente ve junto esse avatar 3 que nao tava gerando', 'nossa call é hj ne, 17h30 fica bom pra vc?'),
         ('na call vc me explica como faz o avatar 3', ''), ('te pergunto isso na call', ''),
         ('essa do avatar 3 deixa pra call', ''), ('e la vc me mostra o heygen', 'bora marcar a call'),
         ('o resto a gente conversa na nossa call', '')]
PASSA = [('nossa call é hj ne, 17h30 fica bom pra vc?', ''), ('acabou que nao deu pra gente fazer a call, bora marcar essa semana?', ''),
         ('vou ver de chamar ele pra nossa call de segunda, ai vc pergunta direto', ''),
         ('voltou a gerar ai o 3?', 'nossa call é hj ne, 17h30 fica bom pra vc?'),
         ('fechou, amanha depois das 17h entao, pode ser umas 19h?', ''), ('e o que vc poe na legenda do post?', 'nossa call é hj ne')]
ruim = [f'devia barrar: {l}' for l, a in BARRA if not cv.adia_pra_call(l, a)] + [f'devia passar: {l}' for l, a in PASSA if cv.adia_pra_call(l, a)]
print('\n'.join(ruim) or f'PASSOU: {len(BARRA) + len(PASSA)} checagens')
sys.exit(1 if ruim else 0)
