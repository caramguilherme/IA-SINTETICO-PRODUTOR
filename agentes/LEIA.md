# O time de agentes da Nora (15/12/2026)

Pedido do aluno (15/12): "na questão dos agentes também eu vou querer fazer igual ela faz… cada agente é responsável por uma coisa, cada agente tem o seu documento .md e aí é para você usar só as coisas de manifestação". O modelo é o da Ane & Clécia (`MATERIAIS-ANE-CLECIA-HUB-DE-COPIES-14-12/LEIA.md`).

| Agente | Pasta | Grava no Hub |
|---|---|---|
| ✍️ Copy (Gerente) | `agentes/copy/` | `dias`, `copies`, `recados` |
| 🎞️ Editor | `agentes/editor/` | o campo "Na tela" da copy |
| 🔎 Minerador | `agentes/minerador/` | `mineracao` |
| 📊 Analista | `agentes/analista/` | `placar` (e o CSV) |
| 🧭 Estrategista | `agentes/estrategista/` | `plano` |
| 🎬 Ganchos Visuais | `agentes/ganchos/` | `ganchos_visuais` |

## Como abrir um agente
Uma conversa nova do Claude Code neste repositório, na branch `claude/lucid-planck-zz5ob8`, com a 1ª mensagem: "Você é o <agente>. Leia `agentes/<pasta>/CLAUDE.md` e faça: <tarefa>". O aluno fala com o Copy (Gerente), que passa as tarefas.

## Os cuidados
- Cada conversa gasta o limite do Claude do aluno: abrir um agente só quando a tarefa dele chegar.
- O Hub só abre na conta que o publicou (contatocaram); na troca de conta, a conta nova publica de novo a página (`ferramentas-painel/hub/index.html`) e copia os dados (os documentos de `ferramentas-painel/hub/seed/` e o que o aluno preencheu, que o Analista leva para o git).
