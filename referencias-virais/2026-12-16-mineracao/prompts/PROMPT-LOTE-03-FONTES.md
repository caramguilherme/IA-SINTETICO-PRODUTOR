# As fontes do prompt da extensão do Chrome (11/12/2026 ~18h)

O arquivo de conferência da regra 1.9b para o texto entre os marcadores COLAR de `PROMPT-EXTENSAO-CHROME.md`. O texto não tem fato do histórico (nenhum número, data, conta ou resultado): só o pedido do aluno e o formato que o `regua_v3.py` lê.

    python3 -I ferramentas-painel/conferir_fatos.py ferramentas-painel/mineracao/PROMPT-EXTENSAO-CHROME.md --fontes ferramentas-painel/mineracao/PROMPT-EXTENSAO-CHROME-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## regioes
pedido: Lote || FIM

## a tarefa
doc: Lote 03 de 05. Tarefa: juntar os números dos Reels recentes de uma lista de perfis do Instagram. Só leitura.
pedido: Lote 03 de 05 (o número deste lote e o total de lotes)
pedido: o aluno, 11/12 ~17h55: "entrar em cada perfil, olhar os vídeos dos últimos 2 dias e anotar".

## a segurança
doc: Regras de segurança:
doc: Só leia. Não curta, não siga, não deixe de seguir, não comente, não salve, não compartilhe, não mande mensagem e não abra link de fora do Instagram.
doc: Um perfil por vez, com uma pausa de alguns segundos entre um e outro.
doc: Se o Instagram mostrar "Tente novamente mais tarde", um aviso de atividade, um pedido de login ou de código, pare na hora, entregue a tabela do que já fez e diga em que perfil parou.
pedido: minha regra de segurança para a conta de mineração (só leitura; parar no 1º aviso).

## os perfis
doc: Os perfis (um por linha; se a lista estiver vazia, abra o meu perfil, clique em "Seguindo" e use os 20 primeiros):
doc: patriciaastrodaily
doc: martha_mcnelly_
doc: antoiinehayes
doc: soma_chhaya
doc: jonhsonclark5
doc: elenamarlowe.ofc
doc: mundoespiritualbrasil
doc: amberfeithson
doc: avaokafor
doc: ameliasage64
doc: celesteblairmystic
doc: takedanaomi_
doc: iamlinda.bennett
doc: claire_mayaus
doc: mysticmillenniumtarot
doc: haileymorga_nn
doc: miriamlewistarot
doc: mhastro_
doc: eleanorsoracle
doc: scarlletmorgantarot
doc: blessedwithmabel
doc: giovanna.visnardi
doc: avamonroemanifest
doc: averyquinn282
doc: itsdannygrayy
doc: jordangardner.official
doc: drjulianrosscards
doc: ines.salvatierra7
doc: mymarthablack
fonte: referencias-virais/2026-12-16-mineracao/perfis-seguidos.txt
trecho: patriciaastrodaily
trecho: martha_mcnelly_
trecho: antoiinehayes
trecho: soma_chhaya
trecho: jonhsonclark5
trecho: elenamarlowe.ofc
trecho: mundoespiritualbrasil
trecho: amberfeithson
trecho: avaokafor
trecho: ameliasage64
trecho: celesteblairmystic
trecho: takedanaomi_
trecho: iamlinda.bennett
trecho: claire_mayaus
trecho: mysticmillenniumtarot
trecho: haileymorga_nn
trecho: miriamlewistarot
trecho: mhastro_
trecho: eleanorsoracle
trecho: scarlletmorgantarot
trecho: blessedwithmabel
trecho: giovanna.visnardi
trecho: avamonroemanifest
trecho: averyquinn282
trecho: itsdannygrayy
trecho: jordangardner.official
trecho: drjulianrosscards
trecho: ines.salvatierra7
trecho: mymarthablack
pedido: o aluno: "mandar todos os perfis que eu sigo"; o lote de 20 é meu.

## o passo a passo
doc: Para cada perfil:
doc: 1. Abra instagram.com/NOME-DO-PERFIL/reels/
doc: 2. Sem abrir nenhum Reel, leia na página: os seguidores (no topo do perfil) e as views em cima das miniaturas dos 12 primeiros Reels da grade, deixando de fora os fixados (os que têm o ícone de alfinete). Prefira ler o texto da página e tire print só se o número não aparecer no texto.
doc: 3. A mediana dessas views é o normal_12. Com menos de 12 Reels, use os que tiver.
doc: 4. Destaques são só os Reels da grade com pelo menos 3 vezes o normal_12 e pelo menos 15 mil views. Sem nenhum destaque, faça uma linha só, com o link vazio e a idade "sem destaque", e siga para o próximo perfil.
doc: 5. Abra só os destaques, do mais novo para o mais antigo. Se um destaque tiver mais de 2 dias, deixe ele de fora e siga para o próximo perfil. De cada destaque de até 2 dias, anote:
doc: - o link do Reel;
doc: - a idade como o Instagram mostra (como 5 h, 1 d, 2 d);
doc: - as views, da miniatura na grade;
doc: - as curtidas, os comentários, os compartilhamentos, os salvos e os reposts, só os que aparecerem; o que não aparecer fica vazio (não invente e não estime);
doc: - o áudio (o nome embaixo do perfil: "Áudio original" ou a música);
doc: - a legenda: as 15 primeiras palavras, numa linha só, sem ponto e vírgula.
fonte: ferramentas-painel/mineracao/regua_v3.py
trecho: a extensão abre só os destaques da grade: pelo menos 3x o normal_12 e pelo menos 15 mil views
trecho: - normal_12: a mediana das views dos 12 Reels mais recentes da conta, sem os fixados.
trecho: return set(re.findall(r"[a-záéíóúãõâêôçñ']+", (leg or '').lower())[:15])
trecho: - idade como o Insta mostra: "5 h", "1 d", "2 d" (ou "5 horas", "1 dia", "2 dias");
pedido: o aluno, 11/12 ~22h: "vamos precisar melhorar isso pra consumir menos".
doc: 6. Perfil que não abrir (página indisponível ou apagada): uma linha só, com o link vazio e a idade "não abre", e siga para o próximo.
fonte: ferramentas-painel/mineracao/regua_v3.py
trecho: - idade como o Insta mostra: "5 h", "1 d", "2 d" (ou "5 horas", "1 dia", "2 dias");
trecho: - normal_12: a mediana das views dos 12 Reels mais recentes da conta, sem os fixados.
trecho: return set(re.findall(r"[a-záéíóúãõâêôçñ']+", (leg or '').lower())[:15])
pedido: o aluno, 11/12 ~17h55: a idade ("se fazia 2 dias, se fazia 1 dia, ou… tantas horas"), as views, "curtida, comentário, compartilhamento, salvo e repost, se tiver" e "o link do vídeo"; o normal_12 é o da régua v3 (a conta grande, "a conta do Felps… 2 milhões de seguidores"); a legenda e o áudio, para a receita da maioria e os sons; o perfil parado sai logo no 1º Reel (o aluno, ~18h55: "parei de seguir porque já não posta mais vídeo… 4, 5 dias, 1 semana, 2 semanas que não posta"); o perfil que não abre: o export de 11/12 tem 113 seguidos e o aluno vê 85 no perfil (contas apagadas ou desativadas).

## a tabela
doc: No fim, entregue tudo num arquivo markdown chamado mineracao-lote-03.md, com uma tabela de texto dentro de um bloco de código, separada por ponto e vírgula, uma linha por Reel, com este cabeçalho:
pedido: o aluno, 11/12 ~18h15: "a extensão ela vai devolver em arquivo markdown, que seria o .md".
doc: conta;seguidores;normal_12;link;idade;views;curtidas;comentarios;compartilhamentos;salvos;reposts;audio;legenda
doc: Os números exatamente como o Instagram mostra (como 45,3 mil, 1,2 mi ou 830): não arredonde e não converta.
fonte: ferramentas-painel/mineracao/regua_v3.py
trecho: conta;seguidores;normal_12;link;idade;views;curtidas;comentarios;compartilhamentos;salvos;reposts;audio;legenda
trecho: - os números como aparecem: "1,2 mi", "45,3 mil", "12.4K", "3M", "830"; vazio = o post não mostra;
nota: o formato que o `regua_v3.py` lê (o cabeçalho e o separador); os números de exemplo são só a forma de escrever, não fatos.
