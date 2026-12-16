"""Copia o banco do Hub de Copies para o git, para levar a outra conta do Claude (16/12/2026).

Na conta velha, antes de sair: para cada coleção (dias, copies, refs, fatias, mineracao, ganchos_visuais, agentes,
placar, recados, plano, futuras, rotina_dias e rotina), o Claude chama `db_list` com `as_file: true`; cada chamada
salva um arquivo de texto com um documento JSON por linha. Este programa lê esses arquivos e grava um JSON por
documento em ferramentas-painel/hub/backup-<data>/ (o mesmo formato do seed/: coleção__id.json), e uma lista
`ARQUIVOS.json` pronta para o `db_write_files` da conta nova (op "set", sem ifVersion).

Uso:  python3 -I ferramentas-painel/hub/backup_para_seed.py <data AAAA-MM-DD> <coleção>=<arquivo> [<coleção>=<arquivo> ...]
Os prints guardados pela página (o campo imgs das copies) são arquivos da página antiga: na conta nova, cada um vai
com read_asset na velha e upload_asset na nova, trocando o id (PASSAGEM-DE-CONTA.md, a seção do Hub).
"""
import json
import os
import re
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def main():
    if len(sys.argv) < 3 or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', sys.argv[1]):
        sys.exit(__doc__)
    out = os.path.join(RAIZ, 'ferramentas-painel', 'hub', 'backup-' + sys.argv[1])
    os.makedirs(out, exist_ok=True)
    lista, imgs = [], 0
    for par in sys.argv[2:]:
        col, arq = par.split('=', 1)
        if not re.fullmatch(r'[a-z_]+', col):
            sys.exit('coleção com nome estranho: ' + col)
        n = 0
        for linha in open(arq, encoding='utf-8'):
            linha = linha.strip()
            if not linha:
                continue
            d = json.loads(linha)
            doc_id, data = d.get('id'), d.get('data')
            if not doc_id or not isinstance(data, dict) or not re.fullmatch(r'[A-Za-z0-9_.:@+~-]+', doc_id):
                continue
            fn = os.path.join(out, f'{col}__{doc_id}.json')
            json.dump(data, open(fn, 'w', encoding='utf-8'), ensure_ascii=False)
            lista.append({'op': 'set', 'path': f'{col}/{doc_id}', 'file_path': fn})
            imgs += sum(1 for m in (data.get('imgs') or []) if isinstance(m, dict) and m.get('id'))
            n += 1
        print(f'{col}: {n} documentos')
    json.dump(lista, open(os.path.join(out, 'ARQUIVOS.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{len(lista)} documentos em {out}; {imgs} prints a levar à mão (read_asset e upload_asset)')
    if len(lista) > 50:
        print('o db_write_files aceita até 50 por chamada: mandar em partes')


if __name__ == '__main__':
    main()
