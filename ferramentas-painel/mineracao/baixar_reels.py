#!/usr/bin/env python3
"""Baixa os Reels escolhidos pela régua direto do Instagram, sem login e sem o aluno (31/12/2026).

Uso: python3 -I ferramentas-painel/mineracao/baixar_reels.py referencias-virais/<data>-mineracao/PARA-BAIXAR.tsv <pasta no scratchpad>
Depois: minerar.py <essa pasta> <trabalho> <processados.tsv> --mineracao referencias-virais/<data>-mineracao

Lê a página pública de incorporar (instagram.com/reel/<código>/embed/captioned/), pega o endereço do vídeo e baixa.
Os endereços liberados no ambiente em 31/12/2026: scontent-iad6-1, scontent-iad3-1 e scontent-iad3-2 .cdninstagram.com.
Se sair "BLOQUEADO <endereço>", é outro endereço do Instagram: pedir a liberação dele (update_environment).
"SEM VIDEO" = a página não entrega o vídeo sem login: esse, só o aluno pelo SnapInsta. Os vídeos ficam fora do git.
"""
import csv, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor


def endereco(pagina):
    """O endereço do .mp4 dentro da página de incorporar (vem com barras escapadas 1 ou mais vezes)."""
    m = re.search(r'video_url\\*":\\*"(https:.*?\.mp4.*?)\\+"', pagina) or re.search(r'"video_url":"(https:.*?\.mp4.*?)"', pagina)
    return re.sub(r'\\+u0026', '&', m.group(1)).replace('\\', '') if m else ''


def um(l, pasta):
    n, conta, link = l
    cod = re.search(r'/reel/([\w-]+)', link).group(1)
    p = os.path.join(pasta, f'{n}-{conta}-{cod}.mp4')
    if os.path.exists(p) and os.path.getsize(p) > 100000:
        return n, conta, 'já estava', ''
    t = subprocess.run(['curl', '-sS', '-L', '-m', '20', '-A', 'Mozilla/5.0', f'https://www.instagram.com/reel/{cod}/embed/captioned/'], capture_output=True).stdout.decode('utf-8', 'replace')
    u = endereco(t)
    if not u:
        return n, conta, 'SEM VIDEO', link
    r = subprocess.run(['curl', '-sS', '-m', '50', '-o', p, '-w', '%{http_code}', u], capture_output=True, text=True)
    if r.stdout != '200':
        if os.path.exists(p): os.remove(p)
        return n, conta, 'BLOQUEADO' if '403' in r.stderr else 'FALHOU', u.split('/')[2] + ' ' + r.stderr.strip()[:80]
    d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type:format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.split()
    return n, conta, 'ok' if 'audio' in d and 'video' in d else 'SEM SOM', f'{float(d[-1]):.0f} s'


def main():
    tsv, pasta = sys.argv[1:3]
    os.makedirs(pasta, exist_ok=True)
    L = [(r['nº'], r['conta'], r['link']) for r in csv.DictReader(open(tsv, encoding='utf-8'), delimiter='\t')]
    t0 = time.time()
    with ThreadPoolExecutor(3) as ex:
        R = list(ex.map(lambda l: um(l, pasta), L))
    for r in R: print(*r)
    ruins = [r for r in R if r[2] not in ('ok', 'já estava')]
    print(f'{len(R) - len(ruins)} de {len(R)} baixados em {time.time() - t0:.0f} s')
    sys.exit(1 if ruins else 0)


if __name__ == '__main__':
    main()
