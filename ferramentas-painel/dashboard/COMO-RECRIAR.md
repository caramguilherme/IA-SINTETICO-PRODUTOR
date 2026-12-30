# Como recriar o dashboard "Métricas da Nora" numa conta nova do Claude (igual ao de hoje)

**Onde ele está hoje:** os links das 2 contas estão na seção 1 do `CLAUDE.md`.

O dashboard é um Artifact do **tipo "Dashboard"** (não é uma página HTML comum). A página e os dados ficam no banco do próprio Artifact, em 4 documentos. Cópia exata de 27/10/2026 (conta antiga, https://claude.ai/artifact/LXyXLjNohRDcTcnYwtAZKi):

| Documento no banco | Arquivo aqui | O que é |
|---|---|---|
| `dash/meta` | `store/dash-meta.json` | título: "Métricas da Nora" |
| `dash/params` | `store/dash-params.json` | filtros iniciais: período "v2", rede "Instagram" |
| `datasets/metricas` | `store/datasets-metricas.json` | a planilha: arquivo CSV anexado (`kind: "file"`, `format: "csv"`, `name: "metricas-nora.csv"`) |
| `files/index.html` | `index.html` | a página (gráficos, tabelas, filtros), campo `text` |

## Passo a passo (conta que ainda não tem o dashboard)
1. `list_types` para achar o tipo "Data" (o "Dashboard" de antes) e `create_from_type` com o título "Métricas da Nora".
2. `python3 -I ferramentas-painel/dashboard/preparar_csv.py <pasta>` (a cópia da planilha sem o BOM) e `upload_asset` do `<pasta>/metricas-nora.csv`. Guardar o `/_blob/...` que voltar.
3. Num `db_write`, os 4 documentos: `dash/meta` (com `lang: "pt-BR"`) e `dash/params`, iguais aos de `store/`; `datasets/metricas`, igual ao de `store/`, com `source.url` = o `/_blob/...` novo, `updated` = `{at: <hora ISO>, by: "Claude"}` e `fixed: true`; `files/index.html` = `{text: <o index.html daqui>}`.
4. A checagem que o tipo pede; ler de volta o `files/index.html` (igual ao daqui) e rodar o `conferir-dados.js`.
5. Pôr o link novo na seção 1 do `CLAUDE.md`.

**Para atualizar:** o passo da skill `metricas-nora`. Se a sessão der outros nomes às ferramentas, usar as equivalentes.

## As recriações de antes (histórico)
**Recriado em 05/12/2026 (~10h20) na caram.guilherme:** https://claude.ai/artifact/48NJ2wKNJUK9tgv4Gdp8ho (o mesmo caminho de 02/12: `create_from_type` do tipo "Data", o CSV pelo `upload_asset` em `/_blob/801b6176d75bd5491fbcf928baefd4c4`, os 4 documentos num `db_write`, o `datasets/metricas` com `fixed: true`; o `files/index.html` lido de volta e igual à `index.html` daqui, sha256 e70af6b209f2; a checagem `passed`). **Recriado em 02/12/2026 (~13h45) na conta nova:** https://claude.ai/artifact/QqLHtw2UyY2L4rntoRFkv5 (tipo "Data", slug do tipo 7dfcf06e-b15d-4b48-aeaf-1d6edfc6d7a0, pelo `create_from_type`; o CSV pelo `upload_asset` em `/_blob/afcfd7c79ab44acc63a07a2b87c8502d`; os 4 documentos pelo `db_write`, com `dash/meta` lang pt-BR e `datasets/metricas` com `fixed: true`). **Recriado em 11/11/2026 (~08h30) na 6ª conta:** https://claude.ai/artifact/HDHhSEAgHf82TWckygZFSx. O tipo agora se chama **"Data"** no quickstart (`intent: "other"`); os mesmos 4 documentos (`dash/meta` agora com `lang: "pt-BR"`, `dash/params`, `datasets/metricas` com a `source.url` nova, `updated` e `edit: {via: "claude", at}`, e `files/index.html` = `{text: <index.html daqui>, edit}`), gravados num `batch` do `ArtifactData`; o CSV sem o BOM subiu como asset (`/_blob/688da0db7859e0c2350e43691d24c774`, 114 linhas). A página continua a mesma `index.html` daqui (a API `dash.data`, `dash.calc`, `dash.onData` é a mesma).

**Recriado em 06/11/2026 (~00h) na 5ª conta:** https://claude.ai/artifact/GnvCkx6wnMNqcJE6BVGaUP (asset do CSV `/_blob/06441b1da354ba946b84efdd4042f713`, 100 linhas, leituras até 04/11 12h23; `files/index.html` gravado direto de `index.html` daqui, sha256 8e557cc13571; `dash/meta`, `dash/params` e `datasets/metricas` gravados de `store/`, só com a `source.url` e o `updated` novos; o doc `check` do tipo só aparece depois que a página é aberta). **Antes, em 03/11/2026 (~02h), na 4ª conta:** https://claude.ai/artifact/BzjxbGkWRRKcJdBSnUpzyd (asset do CSV `/_blob/d14f58d73756946d59704e35d2a85e30`, leituras até 03/11 01h28; `files/index.html` lido de volta e igual a `index.html` daqui, sha256 8e557cc13571; `dash/meta`, `dash/params` e `datasets/metricas` gravados de `store/`, só com a `source.url` e o `updated` novos). **Antes, em 30/10/2026 (~12h), na 3ª conta:** https://claude.ai/artifact/7ZArpHDLZZcuA8DPEMAZGR (asset do CSV `/_blob/407220399bffc0eada95e89c4dd895af`, versão de 30/10 01h27; `files/index.html` gravado igual a `index.html` daqui, conferido). **Antes, em 26/10/2026 (~22h), na conta contatocaram:** https://claude.ai/artifact/CTdhXsH5PoQFRCnzpbM4wy (asset do CSV `/_blob/243a4fbb54b8fa9ba591c04cf37a560b`, versão de 30/10 01h27; banco conferido em 30/10: `store/` igual ao do Artifact, só a `source.url` e o `updated` mudam).

**O passo a passo antigo, com os nomes antigos das ferramentas:**
1. `Artifact` com `action: "quickstart"` e `intent: "other"` para achar o tipo Dashboard da conta; criar o Artifact a partir do `type_url` dele, com o título "Métricas da Nora".
2. Fazer uma cópia de `METRICAS-NORA.csv` **sem o BOM** (os 3 primeiros bytes) com o nome `metricas-nora.csv` e subir como asset do Artifact novo (`asset: true`). Guardar o `url` que voltar (`/_blob/...`).
3. Gravar os 4 documentos num `batch` do `ArtifactData`: `dash/meta` e `dash/params` iguais aos arquivos daqui; `datasets/metricas` igual ao arquivo daqui, trocando `source.url` pelo `url` novo e `updated` por `{at: <hora ISO>, by: "Claude"}`; `files/index.html` com `{text: <conteúdo de index.html>}`.
4. Fazer a checagem que o tipo pede (ler `data/users/me`, doc `check`).
5. Trocar o link do dashboard no `CLAUDE.md` (seção 3) e no `METRICAS-NORA-LEIA.md`.

**30/10/2026:** a página (`files/index.html`, versão 2; cópia em `index.html` aqui) passou a mostrar o número em cima de toda barra em qualquer largura (10 px quando a barra é estreita; na vertical quando é muito estreita) e a se redesenhar quando a janela muda de tamanho (antes só mostrava com a tela larga no momento em que a página abria). Recriar a partir desta cópia.

**03/11/2026 (passagem para a 4ª conta):** a página publicada (`files/index.html`) foi lida de volta e é idêntica à `index.html` daqui (sha256 começa com `8e557cc13571`); `dash/meta` e `dash/params` iguais aos de `store/`. O último CSV estava no asset `/_blob/64869fe38eb4e2785b6ada83736434bd` (dataset na versão 26, leituras até 03/11 01h28). **Ferramentas novas aqui:** `preparar_csv.py` (cópia sem o BOM + `rows.json`) e `conferir-dados.js` (confere a planilha contra as contas da página). Depois de recriar na conta nova, ler de volta o `files/index.html` e conferir que é igual a este.
