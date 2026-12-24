# O grupo do WhatsApp dos alunos que rodam a Appyon

**Desde 22/12/2026.** O BH Scale convidou o aluno pela DM do Discord, às 12h12: "tem um grupo no wpp de uns players q rodam appyon / uma galera q entrou nessa ultima turma / felps e briza ta la tb". O aluno entrou às 12h20.

O aluno, por volta das 14h04: "Tem varios nomes ali / Felps, briza, yago, th, dps te mando o resto e a conversa desde quando entrei / Vai ser um bom grupo pra te mandar as conversas e termos mais coisas, alem das leituras do discord".

**O pedido (23/12/2026 ~10h58):** "quero que vc leia tudo, anote tudo, pq la tem muita piada, besteira, mas tem muita dica interessante, de ouro / vou te mandar primeiro quem ta no grupo e quem é com base nos alunos". A ordem: 1º a lista de quem é quem (como aparece no grupo → o nome no Discord), 2º a conversa exportada com a mídia.

## O que entra aqui
Cada conversa do grupo que o aluno mandar fica numa pasta própria, `<data>/`, com o texto inteiro e os áudios, se vierem.

**As leituras feitas:** a 1ª, `2026-12-23/LEIA.md` (22/12 12h21 a 23/12 11h37; 554 mensagens; "PASSOU"). A 2ª, `2026-12-23b/LEIA.md` (23/12 11h39 a 15h01; 261 mensagens; "PASSOU"). A 3ª, `2026-12-24/LEIA.md` (23/12 16h08 a 24/12 01h51; 96 mensagens; "PASSOU"). **A próxima começa depois de 24/12/2026 01h51.** Procurar nela a resposta do Matheus sobre o Low Priority no GS Focus Hub.

## Como o aluno manda, do jeito que rende mais
**Mandar as 2 exportações (visto em 23/12/2026 ~12h06):** a do celular, com a mídia, e a do computador, que não traz a mídia mas diz a que mensagem cada um respondeu.

**O jeito mais completo é exportar a conversa.**
1. No WhatsApp, abra o grupo.
2. iPhone: toque no nome do grupo e desça até "Exportar conversa". Android: os 3 pontinhos → Mais → "Exportar conversa". Só pelo celular. Sem a opção na tela, pode ser a privacidade avançada do grupo, que bloqueia a exportação: aí vai por print e áudio.
3. Escolha "Incluir mídia" se quiser que os áudios venham junto, para transcrever. "Sem mídia" manda só o texto.

O resultado é um arquivo .txt com a data e a hora de cada mensagem, mais um .zip quando há mídia.

Acima de 30 MB, pelo Drive, como na leitura do Discord.

**Por print também serve,** mas vem só o que cabe na tela.

## As travas da leitura (23/12/2026 ~11h25)
O aluno: "vc promete que vai ler tudo? analisar tudo? textos, prompts, imagens, audios, tudo tudo? nao quero erro, de forma alguma. cria regras, travas, tudo que vc puder". A leitura passa inteira pelo `ferramentas-painel/ler_grupo.py` (a skill `leitura-grupo-wpp` tem a ordem):
- **Nada pulado:** cada mensagem, áudio, imagem, vídeo, figurinha, documento e link tem um número, e a leitura só fecha com todos registrados.
- **Áudio:** 2 modelos; onde eles discordam, o áudio fica aberto até eu ouvir de novo. Não aceita resumo nem palavra que nenhum dos 2 ouviu.
- **Imagem, vídeo e PDF:** só registro com o código escrito na tela que eu abri.
- **Dica inventada ou na boca errada:** cada nota leva o trecho igual ao da mensagem, o número da mensagem e quem falou, conferidos um a um.
- **Dica perdida:** "piada" com sinal de conteúdo (número, ferramenta, conta, copy, venda…) precisa do motivo; e a nota tem de estar no documento para onde ela vai.
- **O que não deu para ler** aparece no relatório, com o motivo.
- **Automáticas:** sem o "PASSOU", o commit do relatório não sai; e, com a leitura aberta, a resposta ao aluno só termina com o placar do que já foi lido.
- **O teste:** `testar_ler_grupo.py`, com os erros plantados nos formatos do iPhone e do Android (69 de 69 em 23/12).

## O que eu faço com cada conversa
1. **Guardo a conversa inteira** (`conversa.md`), sem os números de telefone, e-mails e senhas. Os arquivos originais ficam na pasta `midia/`, fora do git: o .zip fica com o aluno, e as imagens entram uma a uma, só as sem dado de terceiros.
2. **Transcrevo os áudios e abro as imagens** antes de ler a conversa, para ler tudo no lugar certo.
3. **Leio tudo e registro** como numa leitura do Discord:
   - o que cada aluno contou do processo dele vai para o quadro vivo do `COMUNIDADE-E-ESTRATEGIA.md`, na linha do assunto;
   - o fato de um contato vai para o `FATOS-DO-ALUNO.md`;
   - a ideia de teste vai para a `FILA-DE-IDEIAS-E-TESTES.md`.
4. **No fim, monto a lista de quem chamar** e de quais perguntas fazer na DM, pelo 2h3 do `CONTATOS-ALUNOS.md`.

## O que ainda falta
- **Quem está no grupo:** a lista em 2 prints, em 23/12: 16 pessoas, 9 identificadas e 7 a confirmar, no `QUEM-E-QUEM.md`.
- A ficha de cada aluno (`ficha_aluno.py`) e a trava do aviso (`conferir_aviso.py`) já leem as conversas daqui (23/12/2026 ~11h25).

## Quem o aluno quer convidar (23/12/2026 ~14h56)
O aluno: "quero convidar alguns alunos que eu converso e tem resultados, pra entrar no grupo. alunos que vendem, que estao empenhados, que vao ser ativos… alunos que estao começando é uma boa estar la, se forem ser ativos e engajados. e tb alguns que ja vendem, pra agregar. dps vou te pedir algumas sugestoes de quem chamar, com base no que temos e nas conversas que temos".
- **O critério:** 2 tipos, quem já vende (para agregar) e quem está começando; nos 2, só quem é ativo e vai participar. O Yago (admin) pergunta 3 coisas de cada um: se é ativo, se vai engajar e em que mês entrou.
- **Desde 24/12/2026 13h53, só os admins (o Yago e o Pablo) chamam gente pelo link** (G2412b-M0082): depois do ok da pessoa, o nome vai para um dos 2.
- **Primeiro o aluno pergunta à pessoa, depois manda o link** (até 24/12).
- **Liberado pelo Yago:** o Lucas Dusi, que entrou em 23/12 às 16h13.
- **A lista de sugestões:** quando o aluno pedir.

