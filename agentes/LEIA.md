# O time de agentes da Nora (15/12/2026)

Pedido do aluno (15/12): "na questão dos agentes também eu vou querer fazer igual ela faz… cada agente é responsável por uma coisa, cada agente tem o seu documento .md e aí é para você usar só as coisas de manifestação". O modelo é o da Ane & Clécia (`MATERIAIS-ANE-CLECIA-HUB-DE-COPIES-14-12/LEIA.md`).

| Agente | Pasta | Grava no Hub |
|---|---|---|
| ✍️ Copy (Gerente) | `agentes/copy/` | `dias`, `copies`, `recados` |
| 🎞️ Editor | `agentes/editor/` | o campo "Na tela" da copy |
| 🔎 Minerador | `agentes/minerador/` | `mineracao` e `refs` (as abas Copies e Ganchos Appyon) |
| 📊 Analista | `agentes/analista/` | `placar` (e o CSV) |
| 🧭 Estrategista | `agentes/estrategista/` | `plano` |
| 🎬 Ganchos Visuais | `agentes/ganchos/` | `ganchos_visuais` |

## Como abrir um agente
Uma conversa nova do Claude Code neste repositório, na branch `claude/lucid-planck-zz5ob8`, com a 1ª mensagem: "Você é o <agente>. Leia `agentes/<pasta>/CLAUDE.md` e faça: <tarefa>". O aluno fala com o Copy (Gerente), que passa as tarefas.

## Os cuidados
- Cada conversa gasta o limite do Claude do aluno: abrir um agente só quando a tarefa dele chegar.
- Cada conta do Claude tem o seu Hub (os 2 links, na seção 1 do `CLAUDE.md` da raiz), e ele só abre nela. Os dados vão e voltam pelo git, com o `ferramentas-painel/hub/hub_troca.py` (o passo no `PASSAGEM-DE-CONTA.md`, "O Hub de Copies").

## As conversas (16/12/2026 ~01h10, criadas pelo Copy (Gerente) a pedido do aluno: "quero que os agentes estejam aqui do lado, igual ao dela, com o titulo agentes, como se fosse um grupo, e embaixo a conversa com cada agente")
Os ids abaixo são da contatocaram; em outra conta, elas são criadas de novo, só quando o aluno pedir. Cada agente é uma conversa do Claude Code na nuvem, com o nome dele, a etiqueta `agentes`, este repositório e esta branch; o papel vai no início de cada uma (lê o `CLAUDE.md` da pasta dele antes da 1ª resposta). Elas nascem paradas: só gastam o limite quando o aluno escreve nelas.
- `copy`: session_015pPHpCXAdfUE4BHAhAEe88 (esta conversa, renomeada)
- `editor`: session_015pPHpErq81PfCZQenmvLAH
- `minerador`: session_015pPHpCBzDt1JuNwpL8FPCi
- `analista`: session_015pPHpBXo3se8CAhbEPcith
- `estrategista`: session_015pPHpB3Fq4vc4Zs9R7MuDS
- `ganchos`: session_015pPHpDLjM9WnMVFjuip6et
- **Só uma conversa por vez grava na branch:** antes do commit, cada agente faz o `git fetch` e o `merge --ff-only`; se não der, para e avisa.
