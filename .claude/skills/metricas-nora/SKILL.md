---
name: metricas-nora
description: Use quando o Guilherme mandar métricas da Nora (prints ou texto do Insights do Instagram, da Biblioteca do Facebook, do story ou do Tracker da Appyon) para anotar, atualizar o dashboard e dizer o que os números mostram.
---

# Métricas da Nora

## Onde vai cada número
- **`METRICAS-NORA.csv`** (UTF-8 com BOM, linhas CRLF; ler e gravar com `csv` do Python, `encoding='utf-8-sig'`, `lineterminator='\r\n'`): uma linha por vídeo e rede (`id` = `noraNN-ig` / `noraNN-fb`, `faceNN-…`). Colunas: `views, viewers, likes, comentarios, salvos, compart, reposts, follows, skip, ret3s, tempo, pais1..pais5, print, legenda, obs, nota_face`. `ret3s` = views de 3 s ÷ views × 100; `skip` = 100 − `ret3s` (no Face). **No Insta, os dois vêm prontos do app e não somam 100:** o `skip` é a "taxa de pulos" (skip rate) e o `ret3s` é a % da curva de retenção aos 3 s (pente fino de 01/12: o nora80 ao nora87 têm, por exemplo, 44 e 58,3). `print` = a hora da leitura e o tempo de vida ("06/11 13h10 (~12 h de vida)"). No Face, `nota_face` acumula "Leitura dd/mm hh (~X h): …". No Insta, anotar quantos comentários são de outras pessoas (sem o fixado nem as respostas do aluno). Vídeo novo sem linha: criar copiando o formato da linha do vídeo anterior.
- **`METRICAS-NORA-LEIA.md`:** uma entrada datada por leitura (antes do "## Modelo para o aluno mandar as métricas"), com os números e a decisão.
- **Tracker da Appyon:** só no `METRICAS-NORA-LEIA.md` (cliques, visualizações de página, checkout e vendas; por dia e por rede).
- **Dashboard:** `python3 -I ferramentas-painel/dashboard/preparar_csv.py <pasta>` → `node ferramentas-painel/dashboard/conferir-dados.js ferramentas-painel/dashboard/index.html <pasta>/rows.json` → subir `<pasta>/metricas-nora.csv` como asset do dashboard da conta em uso (o link de cada uma está na seção 1 do `CLAUDE.md`) com o `upload_asset` → `db_get` em `datasets/metricas` para pegar a versão → `db_write` `update` com `source.url` (o `/_blob/...` novo), `source.name` e `updated` `{at, by: "Claude"}`, com `ifVersion`. Se a sessão der outros nomes a essas ferramentas, usar as equivalentes. **O `update` só depois que o upload voltar com o `/_blob/...` dele:** antes disso, o dashboard aponta para um endereço que não existe. **Atualizar a cada leitura, na hora, junto com a planilha:** o aluno olha o dashboard.

## Como ler (regras em vigor)
- **Comparar sempre com o histórico inteiro do CSV, não só com o print** (aluno, 18/11 01h14: "considera o historico ao me responder, nao apenas o que esta na tela"). Antes de chamar um vídeo de "o maior", "o melhor" ou "o 1º", rodar `python3 -I ferramentas-painel/recordes.py` (os recordes da planilha inteira, por rede) e citar o recorde e o vídeo do mesmo teste na mesma idade (as leituras antigas ficam no `nota_face` e no `METRICAS-NORA-LEIA.md`).
- **A curva de todo vídeo lido passa pelo `ler_curva.py` (regra 13.5, em vigor desde 05/12; obrigatório):** `python3 -I ferramentas-painel/ler_curva.py --nome noraNN-ig --ret "3:47,8:13,15:7,30:4,60:2" --dur <s> --views <n> [--cta <s do pedido>] [--cliques n] [--checkouts n] [--vendas n]`, com os pontos que o print mostrar (3, 8 e 15 s no mínimo; a metade e o CTA, se tiver). A resposta ao aluno e a entrada do `METRICAS-NORA-LEIA.md` citam a forma (HOOK, BODY no começo, BODY, CTA ou BOA), o sintoma e o conserto que ele deu; se ele pedir um ponto que falta ("SEM LEITURA DO MEIO"), eu peço o % ao aluno.
- Não julgar com 3 h; a régua é com ~24 h. Comparar com o vídeo do mesmo teste no mesmo tempo de vida e, se der, no mesmo horário.
- **Teste em andamento:** a 13.3b do `REGRAS-DA-NORA.md` diz se há teste no ar. Julgar corpo ou CTA só com 800 a 1.000 views somadas do mesmo corpo no Insta, pelas visitas ao perfil, follows, comentários de outras pessoas, viewers do story e cliques no Tracker.
- Comentários de outras pessoas ÷ views: 2,5%+ bom, 1% a 2,5% meio, abaixo de 1% fraco (só com 300+ views).
- Insta: olhar a curva aos 8 s, a % de EUA e de Índia (Índia não compra) e o 45+ (copy de medo puxa público velho). Face: tem restrição de país, nunca atribuir view à Índia; trava entre ~240 e ~320 = gancho.
- **A medida final é o clique no Tracker** (régua oficial da Central MVM: ~330 cliques por venda, 0,30%; ~178 era a média da comunidade em outubro).
- Vídeo com 10 curtidas ou mais: pedir o gráfico "When people liked your reel".

## Resposta ao aluno
Curta, começando pela conclusão (o que o número diz sobre o teste), depois a decisão e o que ele faz agora. Commit e push depois de anotar.
