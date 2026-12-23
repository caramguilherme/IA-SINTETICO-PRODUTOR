# Plano dos agentes (proposta de 08/12/2026 ~23h35; espera as decisões do aluno)

O pedido do aluno (08/12, depois da call do Alan Nicolas e com o Antigravity instalado): "precisamos pensar em algo pra criar os agentes, quero um agente pra cada tarefa do projeto, que hj é da nora, mas vai ter mais contas em breve".

## 1. A ideia: 1 base de regras, 1 pasta por conta, 1 agente por tarefa
- **A base, igual para todas as contas:** o `REGRAS-DA-NORA.md` (que vira o "regras gerais" + o que é só da Nora), a pesquisa oficial do produto, as aulas, as lições e as ferramentas de `ferramentas-painel/`.
- **1 pasta por conta** (`contas/nora/`, `contas/<avatar 2>/`...): a ficha da avatar (a folha, a voz, o @, a Página), o produto e o funil (Manifestation, Risely...), os links do Tracker, a planilha de métricas, os painéis, a biblioteca de takes e a fila de testes daquela conta.
- **1 agente por tarefa**, que recebe o nome da conta e lê a base e a pasta dela. O agente não muda de uma conta para outra; muda a pasta que ele lê. Com 5 contas, são os mesmos agentes, 5 pastas.
- **Cada agente tem:** a instrução (o que faz, o que lê antes, o que entrega, onde salva), a trava (o script que confere antes de entregar, como o `conferir-painel.js` e o `conferir_fatos.py`) e o "não faz" (o que é decisão do aluno).

## 2. As tarefas de hoje, cada uma um agente

| # | Agente | Recebe | Entrega | Já existe aqui |
|---|---|---|---|---|
| 1 | Mineração | os vídeos minerados (Drive) | transcrições, quadros, sons, a receita da maioria | `minerar.py`, `analisar_audio.py`, `galeria_sons.py`, o site "Baixar ou não" |
| 2 | Copy | a receita da maioria ou a copy base | a copy final nas regras do Muse (os 4 prompts da 4b só quando voltar a modelar, 23/12/2026) | as skills `estrutura-invisivel-copy`, `modelar-copy-vencedora`, `variacoes-copy`; `checar_muse` |
| 3 | Painel | a copy aprovada | o painel HTML publicado | os geradores `build_*.py`, `conferir-painel.js`, `abrir-painel.js` |
| 4 | Produção (imagens e vídeos) | o painel | as imagens e os takes | é o aluno no Muse; a GS Focus Hub do Gustavo pode virar este agente |
| 5 | Edição | o montado (Drive) | o `-final` do Insta e o `-FACE` | a skill `editar-video-nora`, `cortar_sincronizado.py`, `editar_0412.py` |
| 6 | Story | a foto | a imagem com o texto | a skill `story-nora` |
| 7 | Métricas | os prints | a planilha, a leitura da curva, o dashboard | a skill `metricas-nora`, `ler_curva.py` |
| 8 | Discord | a leitura (os .md e o zip) | as decisões e "quem responder" | as skills `leitura-discord-mvm` e `leitura-discord-nora` |
| 9 | Conferência | qualquer texto para outra IA | o texto com as fontes, aprovado pela trava | `conferir_fatos.py` (regra 1.9b) |

**Fica com o aluno, sem agente:** postar (o GeeLark com a proxy; nada de agente logado no Insta ou no Face da Nora: o risco da conta e as 2 verificações faciais), as decisões de teste e de regra, e as respostas aos alunos (o agente só escreve o rascunho).

## 3. Onde rodar
- **Aqui (o Claude Code na nuvem)**, as tarefas pesadas já rodam: a edição (ffmpeg, Whisper), a mineração (os modelos de som) e os painéis. Hoje cada uma delas já é uma skill ou um script; virar "agente" é só dar a cada uma a instrução completa e o nome da conta.
- **No Antigravity (o grátis, só o Gemini 4 Hydrogen, cota semanal)**, rodar no computador do aluno, que precisa do Python, do ffmpeg e do repositório baixado. Serve para aprender e para tarefas leves (as métricas, o story, os rascunhos de resposta).
- **A GS Focus Hub do Gustavo** cobre a produção (o roteiro em takes, as imagens, os clipes, a revisão, a legenda e a música). Quando chegar, ela é o agente 4, e os outros se encaixam nela.

## 4. A ordem que eu proponho
1. Separar a base e a pasta da Nora (`contas/nora/`), sem mudar nada do que funciona.
2. Escrever a instrução completa de 1 agente, o mais simples e mais repetido: o de métricas (prints → planilha → leitura).
3. Testar esse agente numa conta (a Nora) por uns dias.
4. Só depois os outros, um por vez, na ordem: story, edição, copy e painel, mineração, Discord.
5. Quando a 2ª avatar for decidida, criar a pasta dela e rodar os mesmos agentes.

## 5. Decisões do aluno (abertas)
- Onde os agentes rodam: aqui, no Antigravity ou nos 2.
- Qual é o 1º agente.
- Qual é a 2ª conta e o produto dela (os 3 do Manifestation e os 2 do Risely de 25 e 26/11, ainda sem decisão).

## 6. A ideia do aluno: uma conversa do Claude por assunto (08/12 ~23h40)
O aluno: "ate aqui no claude, eu vou criar varias conversas, pra cada conversa falar de um determinado assunto, mas preciso de um pente fino nos documentos e skills que temos, mas depois fazemos isso".
- **Uma conversa por assunto, aqui no Claude** (edição, métricas, copy e painel, mineração, Discord...), cada uma lendo a base e só os arquivos do seu assunto.
- **Antes disso, quando ele pedir:** o pente fino dos documentos e das skills, para cada conversa saber o que ler, o que entregar e onde salvar sem depender do histórico das outras. Pendente, sem data.
- **O cuidado:** a branch é uma só. 2 conversas mexendo ao mesmo tempo podem se atropelar; cada conversa traz a branch antes de mexer (`git fetch` e `git merge --ff-only`) e dá commit e push no fim de cada tarefa.

## 6. 09/12/2026 ~18h05: a decisão do aluno sobre onde
O aluno: "o negocio é criar agentes mesmo, no openboot, e la eu defino as regras de cada um, vc fica impossibilitando mt coisa kk". Os agentes vão para a plataforma de agentes que ele escolheu ("openboot"; a confirmar se é o OpenClaw, citado no PDF do Alan Nicolas e pelo gabrielbfrota em 23/11), e as regras de cada agente são dele. O meu papel: entregar, por agente, a instrução pronta para colar (o que faz, o que lê, o que entrega), tirada do `REGRAS-DA-NORA.md`, das skills e dos scripts daqui, com as decisões dele já aplicadas.

