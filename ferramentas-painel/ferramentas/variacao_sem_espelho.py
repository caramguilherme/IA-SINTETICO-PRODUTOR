# Roda o editar_simples_2311.py com a variação do Face SEM o espelho (a bandeira dos EUA no quadro não pode ficar invertida).
import sys, runpy, os
# 22/12/2026 (o pente fino): o caminho fixo de outra máquina virou o caminho a partir deste arquivo.
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import variacao_face as VF
VF.BRILHO = VF.BRILHO.replace('hflip,', '')
assert 'hflip' not in VF.BRILHO
sys.argv = ['editar_simples_2311.py'] + sys.argv[1:]
runpy.run_path(os.path.join(AQUI, '..', '..', 'arquivo', 'paineis', 'scripts', 'dia-2311', 'editar_simples_2311.py'), run_name='__main__')
