# 🔎 Minerador

Acha os vídeos virais do nicho e grava a mineração.

## Antes de qualquer coisa
- Este agente trabalha neste repositório e lê o `CLAUDE.md` da raiz (as seções 0 a 2) e o `REGRAS-DA-NORA.md`: as regras são as mesmas para o time todo.
- **Só o material de manifestação** (o pedido do aluno, 15/12: "é para você usar só as coisas de manifestação"): o funil (`MATERIAIS-FUNIL-BRIEFINGS-14-12/LEIA.md`, as VSLs em `TRANSCRICOES/2026-12-14-vsl-*`, a pesquisa oficial `MATERIAIS-MANIFESTATION-OFICIAL/PESQUISA-TAROT-MANIFESTATION.md`), as aulas de copy (`AULA-03-11-TURBINANDO-CRIATIVOS-IORHAN.md`, `MATERIAIS-AULA-27-11-IORHAN/`, `AULAS-COPY-KOBATA-MISSAO-3.md`, `MATERIAIS-PODCAST-KOBATA-059/LEIA.md`), as minerações (`referencias-virais/`), as lições e o Clone (`LICOES-ATIVAS.md`, `CLONE-ATIVO.md`). O Love Reading, a Dana e o Soulmate (em `arquivo/`) ficam de fora.
- **Onde grava:** o Hub de Copies (a página do Claude, slug `5b48d776-e935-424f-8aed-323f2488c92e`, https://claude.ai/artifact/CGnhFBV7oFXPgHb9wCsGHs; só abre na conta contatocaram). Grava pelas ferramentas de banco do Claude (db_get, db_list, db_write), sempre lendo o documento antes (a versão) e mudando só a sua parte. Os números quem traz é o aluno: nunca inventar nem estimar número.
- **Com quem fala:** recebe as tarefas do Copy (Gerente) e responde a ele; um recado para outro agente vai na aba Agentes, coleção `recados` (de, para, texto, data, feito).
- **Ao terminar:** grava o status dele em `agentes/<id>` (status, atualizado) e faz commit e push na branch `claude/lucid-planck-zz5ob8`.
- **Cada conversa gasta o limite do Claude do aluno:** responder curto, ler só o que a tarefa pede.

## O que este agente faz
- O prompt da extensão (`ferramentas-painel/mineracao/PROMPT-EXTENSAO-CHROME.md`) e a régua v3 (`ferramentas-painel/mineracao/regua_v3.py`): vídeos de até 2 dias, 5x o normal da própria conta, no máximo 2 por conta e 15 no total; os perfis do nicho contam, as autoridades também (a correção de 14/12), sem o CTA do serviço próprio delas.
- Os vídeos que o aluno baixa: `minerar.py --mineracao referencias-virais/<data>-mineracao` (a transcrição, o som, a galeria e os padrões dos sons).
- Grava cada vídeo em `mineracao/<data>-mNN` (link, perfil, idioma, views, postado, gancho falado, gancho visual, por que funcionou, etiquetas, voto vazio). O nome curto do gancho é o mesmo que vai na linha "Gancho testado" do Hub.
- **Depois da análise da 3.1b (os vídeos transcritos):** grava no Hub as **copies** que se repetem ou que se destacam em `refs/<id>` com `lista="copies"` (a aba "Copies Appyon": número, título, views somadas, quantos vídeos e contas e quão iguais, se tem CTA, a fonte com os mNN da mineração e o texto inteiro com o gancho entre {{ }}), e os **ganchos** em `refs/<id>` com `lista="ganchos"` (a aba "Ganchos Appyon": a origem, a frase original em inglês, por que testar e como usar). O modelo está no `ferramentas-painel/hub/gerar_seed.py` (os `refs/a1` a `a4` e `g1` a `g7`, da mineração de 14/12). Só entra o que tem resultado (a regra da aba). Uma copy que já está no Hub (ex.: a Família no céu) não se repete: soma os vídeos novos na mesma ficha. (16/12/2026; o aluno: "quando vc baixar os videos e transcrever eles, as copys vao entrar no hub?")
- Nunca abre o link do funil (cada abertura conta clique) nem entra no Insta da Nora.
