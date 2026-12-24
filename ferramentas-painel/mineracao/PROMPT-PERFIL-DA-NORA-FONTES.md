# As fontes do prompt que lê o perfil da Nora como visitante (24/12/2026)

O arquivo de conferência da regra 1.9b para o texto entre os marcadores COLAR de `PROMPT-PERFIL-DA-NORA.md`. O texto não afirma nada do histórico: só o pedido do aluno e o formato que eu leio depois.

    python3 -I ferramentas-painel/conferir_fatos.py ferramentas-painel/mineracao/PROMPT-PERFIL-DA-NORA.md --fontes ferramentas-painel/mineracao/PROMPT-PERFIL-DA-NORA-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## regioes
pedido: Tarefa: || FIM

## a tarefa
doc: Tarefa: ler os números de todos os Reels de um perfil só do Instagram, o norakensleytarot, como visitante. Só leitura.
fonte: CLAUDE.md
trecho: **Nora (Nora Kensley, @norakensleytarot)**
pedido: o aluno, 24/12/2026: "podia entrar no perfil da nora e fazer a analise do insta dela ne, anotar views, dia que foi postado, metricas, tudo que ele conseguir pegar como se fosse um convidado (ai eu uso o meu perfil secundario, o mesmo que eu minero)".

## a segurança
doc: Regras de segurança:
doc: - Só leia. Não curta, não siga, não comente, não salve, não compartilhe, não mande mensagem, não abra o story e não abra link de fora do Instagram.
doc: - Use a conta que já está aberta neste navegador. Não troque de conta e não faça login em nenhuma outra.
doc: - Se o Instagram mostrar "Tente novamente mais tarde", um aviso de atividade, um pedido de login ou de código, pare na hora, entregue o arquivo com o que já fez e diga onde parou.
sem-fato: as regras de segurança da conta de mineração, as mesmas do prompt da mineração; o login da Nora fica só no GeeLark.

## o passo a passo
doc: O passo a passo:
doc: 1. Abra instagram.com/norakensleytarot/reels/
doc: 2. No topo do perfil, anote: as publicações, os seguidores, quantos ele segue e a bio inteira.
doc: 3. Role a página até o último Reel. Sem abrir nenhum, anote de cada um: o link, as views em cima da miniatura e se está fixado (o ícone de alfinete). Prefira ler o texto da página e tire print só se o número não aparecer no texto.
doc: 4. Depois, abra só os 20 mais novos, um por vez, com uma pausa de alguns segundos entre um e outro. De cada um, anote:
doc: - a data e a hora do post: o valor "datetime" que a página guarda junto da idade, copiado como está; se não achar, a idade como aparece (como 5 h, 2 d ou 3 sem);
doc: - as curtidas, os comentários, os compartilhamentos, os salvos e os reposts, só os que aparecerem; o que não aparecer fica vazio (não invente e não estime);
doc: - o áudio (o nome embaixo do perfil: "Áudio original" ou a música);
doc: - a legenda: as 15 primeiras palavras, numa linha só, sem ponto e vírgula.
pedido: abrir 20 (os mais novos, para gastar pouco do limite; os 5 posts sem número na planilha estão entre eles); 5 h, 2 d e 3 sem são só a forma de escrever; as 15 palavras, as do prompt da mineração.

## o arquivo
doc: Entregue um arquivo markdown só, o perfil-da-nora.md, com 3 partes, cada uma dentro de um bloco de código, separada por ponto e vírgula.
doc: A parte 1, uma linha com o topo do perfil:
doc: publicacoes;seguidores;seguindo;bio
doc: A parte 2, uma linha por Reel, do mais novo ao mais antigo, com todos os da página:
doc: ordem;link;views;fixado
doc: A parte 3, uma linha por Reel, com os 20 que você abriu:
doc: link;data;curtidas;comentarios;compartilhamentos;salvos;reposts;audio;legenda
doc: Os números exatamente como o Instagram mostra: não arredonde e não converta. Se a conversa parar no meio, eu escrevo "continue": siga do primeiro Reel que ainda não está no arquivo, sem repetir os outros.
pedido: as 3 partes do arquivo e os 20 abertos.
