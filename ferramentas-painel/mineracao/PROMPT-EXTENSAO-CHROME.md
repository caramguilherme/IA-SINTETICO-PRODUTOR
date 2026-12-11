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
2. Anote os seguidores, como aparecem no topo do perfil.
3. Abra primeiro o Reel mais recente (sem os fixados). Se ele tiver mais de 2 dias, faça uma linha só, com o link vazio e a idade "sem recente", e siga para o próximo perfil, sem fazer os passos 4 e 5.
4. Na grade de Reels, deixe de fora os fixados (os que têm o ícone de alfinete). Anote as views (o número em cima de cada miniatura) dos 12 Reels mais recentes e calcule a mediana. Esse é o normal_12. Com menos de 12 Reels, use os que tiver.
5. Abra os Reels um a um, do mais novo para o mais antigo, e pare no primeiro com mais de 2 dias. De cada Reel de até 2 dias, anote:
   - o link do Reel;
   - a idade como o Instagram mostra (como 5 h, 1 d, 2 d);
   - as views, da miniatura na grade;
   - as curtidas, os comentários, os compartilhamentos, os salvos e os reposts, só os que aparecerem; o que não aparecer fica vazio (não invente e não estime);
   - o áudio (o nome embaixo do perfil: "Áudio original" ou a música);
   - a legenda: as 15 primeiras palavras, numa linha só, sem ponto e vírgula.
6. Perfil que não abrir (página indisponível ou apagada): uma linha só, com o link vazio e a idade "não abre", e siga para o próximo.

No fim, entregue tudo num arquivo markdown chamado mineracao-lote-NN.md, com uma tabela de texto dentro de um bloco de código, separada por ponto e vírgula, uma linha por Reel, com este cabeçalho:

conta;seguidores;normal_12;link;idade;views;curtidas;comentarios;compartilhamentos;salvos;reposts;audio;legenda

Os números exatamente como o Instagram mostra (como 45,3 mil, 1,2 mi ou 830): não arredonde e não converta.
<!-- COLAR: fim -->

**Os lotes (o aluno, 11/12 ~18h15: "depois eu vou te mandar todos os perfis que eu sigo, pra daí você separar em cada prompt… e aí no caso a extensão ela vai devolver em arquivo markdown"):** quando a lista chegar, o `montar_lotes.py` divide os perfis em lotes de 20 e grava um prompt por lote (o `NN` vira o número do lote, e a lista entra no lugar do `[COLE AQUI OS PERFIS]`). **Depois:** mandar aqui o `.md` de cada lote. Eu salvo em `referencias-virais/<data>-mineracao/tabela-extensao.csv`, rodo `python3 -I ferramentas-painel/mineracao/regua_v3.py <tabela> --top 15` e devolvo a lista (no máximo 15 para baixar, 2 por conta).
