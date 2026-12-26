# O prompt da mineração pela extensão do Claude no Chrome (régua v3, 11/12/2026)

O pedido do aluno (11/12 ~17h55): conectar o 2º Instagram, o de mineração, no Chrome, e pedir à extensão do Claude para entrar em cada perfil seguido, olhar os vídeos dos últimos 2 dias e anotar a idade, as views, as curtidas, os comentários, os compartilhamentos, os salvos, os reposts e o link. A tabela volta para mim; eu passo pela régua v3 (`regua_v3.py`) e devolvo os links que valem baixar.

**Antes de rodar:**
- Num perfil do Chrome só para isso, com o Insta de mineração e a extensão. Nunca no navegador do Insta e do Face da Nora, do Meta Business Suite, do Muse ou do Google do Muse (a extensão no navegador da conta do Flow deu "atividade incomum" ao briza, 29/11; `LICOES-FLOW-E-PROMPTS.md`).
- Nunca na conta da Nora nem na pessoal do aluno.
- Em lotes de 15 a 20 perfis; cada lote devolve a sua tabela.

**Colar na extensão (o texto entre os marcadores):**

<!-- COLAR: início -->
Tarefa: juntar os números dos Reels recentes de uma lista de perfis do Instagram. Só leitura.

Regras de segurança:
- Só leia. Não curta, não siga, não deixe de seguir, não comente, não salve, não compartilhe, não mande mensagem e não abra link de fora do Instagram.
- Um perfil por vez, com uma pausa de alguns segundos entre um e outro.
- Se o Instagram mostrar "Tente novamente mais tarde", um aviso de atividade, um pedido de login ou de código, pare na hora, entregue a tabela do que já fez e diga em que perfil parou.

Os perfis (um por linha; se a lista estiver vazia, abra o meu perfil, clique em "Seguindo" e use os 20 primeiros):
[COLE AQUI OS PERFIS]

Para cada perfil:
1. Abra instagram.com/NOME-DO-PERFIL/reels/
2. Sem abrir nenhum Reel, leia na página: os seguidores (no topo do perfil) e as views em cima das miniaturas dos 12 primeiros Reels da grade, deixando de fora os fixados (os que têm o ícone de alfinete). Prefira ler o texto da página e tire print só se o número não aparecer no texto.
3. A mediana dessas views é o normal_12. Com menos de 12 Reels, use os que tiver.
4. Destaques são só os Reels da grade com pelo menos 3 vezes o normal_12 e pelo menos 15 mil views. Sem nenhum destaque, faça uma linha só, com o link vazio e a idade "sem destaque", e siga para o próximo perfil.
5. Abra só os destaques, do mais novo para o mais antigo. Se um destaque mostrar 2 dias ou mais, deixe ele de fora, não abra os mais antigos que ele e siga para o próximo perfil. De cada destaque que mostrar horas ou 1 dia, anote:
   - o link do Reel;
   - a idade como o Instagram mostra (como 5 h ou 1 d);
   - as views, da miniatura na grade;
   - as curtidas, os comentários, os compartilhamentos, os salvos e os reposts, só os que aparecerem; o que não aparecer fica vazio (não invente e não estime);
   - o áudio (o nome embaixo do perfil: "Áudio original" ou a música);
   - a legenda: as 15 primeiras palavras, numa linha só, sem ponto e vírgula.
6. Perfil que não abrir (página indisponível ou apagada): uma linha só, com o link vazio e a idade "não abre", e siga para o próximo.

No fim, entregue tudo num arquivo markdown chamado mineracao-lote-NN.md, com uma tabela de texto dentro de um bloco de código, separada por ponto e vírgula, uma linha por Reel, com este cabeçalho:

conta;seguidores;normal_12;link;idade;views;curtidas;comentarios;compartilhamentos;salvos;reposts;audio;legenda

Os números exatamente como o Instagram mostra (como 45,3 mil, 1,2 mi ou 830): não arredonde e não converta.
<!-- COLAR: fim -->

**A idade (26/12/2026 ~09h43, o aluno: "Até 48 h exatas"):** o prompt só traz o que mostra horas ou "1 dia"; a hora exata sai do código do link, no `regua_v3.py`, que deixa fora o que passou de 48 h. **Por isso o link de cada Reel tem de vir inteiro.**

**Os lotes (o aluno, 11/12 ~18h15: "depois eu vou te mandar todos os perfis que eu sigo, pra daí você separar em cada prompt… e aí no caso a extensão ela vai devolver em arquivo markdown"):** quando a lista chegar, o `montar_lotes.py` divide os perfis em lotes de 20 e grava um prompt por lote (o `NN` vira o número do lote, e a lista entra no lugar do `[COLE AQUI OS PERFIS]`). **Depois:** mandar aqui o `.md` de cada lote. Eu salvo em `referencias-virais/<data>-mineracao/tabela-extensao.csv`, rodo `python3 -I ferramentas-painel/mineracao/regua_v3.py <tabela> --top 15` e devolvo a lista (no máximo 15 para baixar, 2 por conta).

**A versão econômica (o aluno, 11/12 ~22h: "o consumo de 5h ja ta em quase 50%, vamos precisar melhorar isso pra consumir menos"):** a extensão não abre mais todos os Reels de até 2 dias: lê só a grade (os seguidores e as views das 12 miniaturas, de preferência pelo texto da página), calcula o normal e abre só os destaques (3x o normal e 15 mil views ou mais). O que a régua v3 pede para baixar (5x o normal, 30 mil views, a metade até 12 h) está sempre dentro desse corte.
