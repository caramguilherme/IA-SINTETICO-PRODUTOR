---
name: leitura-discord-nora
description: Use quando o Guilherme mandar a leitura do Discord do MVM Legacy (os .md do chat-appyon e do vitórias-dólar, o zip de imagens e o resumo feitos pela skill leitura-discord-mvm) para registrar no projeto, decidir o que muda na Nora e sugerir quem responder.
---

# Registrar uma leitura do Discord

1. **Conferir se é novo:** comparar com `HISTORICO-DISCORD/` (md5) e com o marcador "Discord lido até" da seção 1 do `CLAUDE.md`. Arquivo igual a um já salvo: dizer que já está registrado e parar.
2. **Salvar:** os .md em `HISTORICO-DISCORD/` com o nome original sem o prefixo do upload; as imagens do zip em `HISTORICO-DISCORD/imagens/<período>/`. **Os vídeos do zip (.mp4, .mov, .webm) ficam fora do git desde 22/12/2026 ~00h35** (o `.gitignore`; o aluno: "aprovado"): eu assisto e escrevo o que cada um mostra no .md da leitura, com o nome do arquivo; o original fica no zip do aluno. Conferir buracos: o 1º horário de cada arquivo tem de vir logo depois do marcador anterior.
3. **Ler tudo:** os .md inteiros (desde a 20ª leitura, 14/11, são 6 canais, um .md por canal: chat-appyon, chat-geral, apresente-se, vitórias-dólar, anúncios e avisos-appyon; desde a 38ª, 01/12, também os posts do fórum, lidos só a partir do marcador; desde a 44ª, 17/12, o #gs-focus-hub entra e o #apresente-se sai; a lista de hoje é a do último `HISTORICO-DISCORD/PROMPT-LEITURA-*.md`) e o resumo; abrir as imagens com número (painéis de venda, Tracker, prints de configuração ou de copy).
4. **Antes de decidir, ler:** as últimas entradas do `COMUNIDADE-E-ESTRATEGIA.md`, o `CONTATOS-ALUNOS.md` inteiro e a seção do assunto no `PLANO-MVM-LEGACY-APPYON.md`.
5. **Registrar:**
   - `COMUNIDADE-E-ESTRATEGIA.md`: entrada "DD/MM - Discord, Nª leitura" com o que importa (vitórias com número e funil, dicas, avisos oficiais, problemas com solução) e **"Para a Nora (decisão minha)"**.
   - `PLANO-MVM-LEGACY-APPYON.md` (cópia principal do doc do MVM): cada item na seção certa (Funil Manifestation, Copy, Produção de vídeo, Estrutura de contas, Postagem, Números e resultados com funil, Regras e riscos, Aulas e links) e o parágrafo "Discord lido até". Nunca duas versões: o que for superado, corrigir.
   - Regra nova do Flow ou do Muse → `LICOES-FLOW-E-PROMPTS.md`; fato de contato → `FATOS-DO-ALUNO.md`.
   - Marcador "Discord lido até" na seção 1 do `CLAUDE.md`.
6. **Quem responder (P44, item 6; obrigatório; antes de cada texto, a `ficha_aluno.py` da pessoa e o `buscar_assunto.py "<nome>" <o .md do canal>`, que procura o assunto dela em tudo):** até 3 ou 4 mensagens: pergunta sem resposta que a Nora já sabe responder com certeza, vitória de quem ajudou ou de quem está na fase da Nora (#vitórias: só parabéns + 1 pergunta curta), pedido de conversa de colega. Texto pronto no jeito do aluno (minúsculas, vc, tb, pra, oq, kkk), com linhas de verdade, dizendo onde responder (canal e a mensagem). Anotar no quadro do `CONTATOS-ALUNOS.md` como enviado. Nada inventado: o que não sabemos fica de fora e é dito.
7. **Commit e push.** Resposta ao aluno: o que muda na Nora (curto), **o que chegou de prompt, documento, ferramenta e configuração (o print com os números de alguém), também o que eu achar que não serve, em 1 linha com o porquê (23/12/2026: "Eu pedi para você falar tudo para mim")**, as respostas prontas e os horários de partida da próxima leitura (a última mensagem de cada canal).
