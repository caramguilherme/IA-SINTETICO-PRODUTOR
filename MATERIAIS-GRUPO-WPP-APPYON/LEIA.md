# O grupo do WhatsApp dos alunos que rodam a Appyon

**Desde 22/12/2026.** O BH Scale convidou o aluno pela DM do Discord, às 12h12: "tem um grupo no wpp de uns players q rodam appyon / uma galera q entrou nessa ultima turma / felps e briza ta la tb". O aluno entrou às 12h20.

O aluno, por volta das 14h04: "Tem varios nomes ali / Felps, briza, yago, th, dps te mando o resto e a conversa desde quando entrei / Vai ser um bom grupo pra te mandar as conversas e termos mais coisas, alem das leituras do discord".

## O que entra aqui
Cada conversa do grupo que o aluno mandar fica numa pasta própria, `<data>/`, com o texto inteiro e os áudios, se vierem.

## Como o aluno manda, do jeito que rende mais
**O jeito mais completo é exportar a conversa.**
1. No WhatsApp, abra o grupo.
2. Toque no nome do grupo e escolha "Exportar conversa".
3. Escolha "Incluir mídia" se quiser que os áudios venham junto, para transcrever. "Sem mídia" manda só o texto.

O resultado é um arquivo .txt com a data e a hora de cada mensagem, mais um .zip quando há mídia.

**Por print também serve,** mas vem só o que cabe na tela.

## O que eu faço com cada conversa
1. **Guardo o original inteiro.** Os números de telefone que aparecem no lugar dos nomes viram "[número]", e as imagens com dado de terceiros (documento, código de login, número) ficam fora do git.
2. **Transcrevo os áudios** com o `ferramentas-painel/transcrever_audios_dm.py`.
3. **Leio tudo e registro** como numa leitura do Discord:
   - o que cada aluno contou do processo dele vai para o quadro vivo do `COMUNIDADE-E-ESTRATEGIA.md`, na linha do assunto;
   - o fato de um contato vai para o `FATOS-DO-ALUNO.md`;
   - a ideia de teste vai para a `FILA-DE-IDEIAS-E-TESTES.md`.
4. **No fim, monto a lista de quem chamar** e de quais perguntas fazer na DM, pelo 2h3 do `CONTATOS-ALUNOS.md`.

## O que ainda falta
- **A ficha de cada aluno (`ficha_aluno.py`) e a trava do aviso (`conferir_aviso.py`) ainda não leem esta pasta.** Eu faço as duas lerem quando chegar a 1ª conversa e eu souber o formato do texto, para que o que cada um disser no grupo entre na ficha dele e o que um professor disser entre na trava do aviso.
- **Quem está no grupo:** por ora, só os nomes que o aluno citou (Felps, briza, Yago, th e o BH Scale, que convidou). O resto vem com a conversa.
