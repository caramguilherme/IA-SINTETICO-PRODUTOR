# As fontes do prompt da extensão do Chrome (11/12/2026 ~18h)

O arquivo de conferência da regra 1.9b para o texto entre os marcadores COLAR de `PROMPT-EXTENSAO-CHROME.md`. O texto não tem fato do histórico (nenhum número, data, conta ou resultado): só o pedido do aluno e o formato que o `regua_v3.py` lê.

    python3 -I ferramentas-painel/conferir_fatos.py ferramentas-painel/mineracao/PROMPT-EXTENSAO-CHROME.md --fontes ferramentas-painel/mineracao/PROMPT-EXTENSAO-CHROME-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## regioes
pedido: Tarefa: || FIM

## a tarefa
doc: Tarefa: juntar os números dos Reels recentes de uma lista de perfis do Instagram. Só leitura. São 60 perfis, todos nesta conversa.
fonte: referencias-virais/2026-12-31-mineracao/prompts/resto/perfis-101-a-160.txt
ocorrencias: referencias-virais/2026-12-31-mineracao/prompts/resto/perfis-101-a-160.txt || (?m)^[A-Za-z0-9._]+$ = 60
pedido: o aluno, 11/12 ~17h55: "entrar em cada perfil, olhar os vídeos dos últimos 2 dias e anotar".

## a segurança
doc: Regras de segurança:
doc: Só leia. Não curta, não siga, não deixe de seguir, não comente, não salve, não compartilhe, não mande mensagem e não abra link de fora do Instagram.
doc: Um perfil por vez, com uma pausa de alguns segundos entre um e outro.
doc: Se o Instagram mostrar "Tente novamente mais tarde", um aviso de atividade, um pedido de login ou de código, pare na hora, entregue o arquivo com o que já fez e diga em que perfil parou.
pedido: minha regra de segurança para a conta de mineração (só leitura; parar no 1º aviso).

## os perfis
doc: Os perfis (um por linha):
doc: yesalba_92
doc: gabrielreed.reader
doc: _arussell0
doc: sophiahartreadings
doc: danihaywoodmanifestation
doc: aislaredmond
doc: pagetkagy
doc: milana.mckhann
doc: clarkruffus
doc: miriamlewistarot
doc: soyblancasalas
doc: alejan.dromontenegro_
doc: patriciaastrodaily
doc: jjbrown.p92
doc: luci.enveil
doc: jhontarotcards
doc: celestesoulreader
doc: deannamason__
doc: elenasoltarot
doc: emma.sullyvan
doc: kaito.ren.oficial
doc: carolynmadison981
doc: thompson.eugene_
doc: carmenmontesreadings
doc: susanhalecards
doc: huntteer.dawson1
doc: jason_scott171
doc: hothighpriestess
doc: golden.alchemist
doc: goshcreator
doc: silserene
doc: moonlight.guidance
doc: itsreneehale
doc: jordangardner.official
doc: kamilyrebs
doc: ryu_hayashireadings
doc: sebsparker01
doc: auraaitarot
doc: tylermorganreadings
doc: sylviahartcards
doc: alessandra.perez.eua
doc: reeparker.usa
doc: jamesoadamss
doc: soyluciaortega
doc: damiencarterreadings
doc: zaradevine
doc: ameliasage64
doc: naomi_br_ooks
doc: aurora.valtarot
doc: mayaatarot._
doc: averkhaya
doc: sebastianarcanetarot
doc: dianewhitaker408
doc: renee.archuleta11
doc: mysticmillenniumtarot
doc: claire.bennettii
doc: susanbrooksmirn
doc: rachellawson.us
doc: soymateogarcia_
doc: celesteblairmystic
fonte: referencias-virais/2026-12-31-mineracao/prompts/resto/perfis-101-a-160.txt
trecho: yesalba_92
trecho: gabrielreed.reader
trecho: _arussell0
trecho: sophiahartreadings
trecho: danihaywoodmanifestation
trecho: aislaredmond
trecho: pagetkagy
trecho: milana.mckhann
trecho: clarkruffus
trecho: miriamlewistarot
trecho: soyblancasalas
trecho: alejan.dromontenegro_
trecho: patriciaastrodaily
trecho: jjbrown.p92
trecho: luci.enveil
trecho: jhontarotcards
trecho: celestesoulreader
trecho: deannamason__
trecho: elenasoltarot
trecho: emma.sullyvan
trecho: kaito.ren.oficial
trecho: carolynmadison981
trecho: thompson.eugene_
trecho: carmenmontesreadings
trecho: susanhalecards
trecho: huntteer.dawson1
trecho: jason_scott171
trecho: hothighpriestess
trecho: golden.alchemist
trecho: goshcreator
trecho: silserene
trecho: moonlight.guidance
trecho: itsreneehale
trecho: jordangardner.official
trecho: kamilyrebs
trecho: ryu_hayashireadings
trecho: sebsparker01
trecho: auraaitarot
trecho: tylermorganreadings
trecho: sylviahartcards
trecho: alessandra.perez.eua
trecho: reeparker.usa
trecho: jamesoadamss
trecho: soyluciaortega
trecho: damiencarterreadings
trecho: zaradevine
trecho: ameliasage64
trecho: naomi_br_ooks
trecho: aurora.valtarot
trecho: mayaatarot._
trecho: averkhaya
trecho: sebastianarcanetarot
trecho: dianewhitaker408
trecho: renee.archuleta11
trecho: mysticmillenniumtarot
trecho: claire.bennettii
trecho: susanbrooksmirn
trecho: rachellawson.us
trecho: soymateogarcia_
trecho: celesteblairmystic
pedido: o aluno: "mandar todos os perfis que eu sigo"; e, em 24/12/2026: "vai ser um prompt só, com todos os perfis"; o arquivo a cada 25 é meu, para não perder tudo se a conversa parar.

## o passo a passo
doc: Para cada perfil:
doc: 1. Abra instagram.com/NOME-DO-PERFIL/reels/
doc: 2. Sem abrir nenhum Reel, leia na página: os seguidores (no topo do perfil) e as views em cima das miniaturas dos 12 primeiros Reels da grade, deixando de fora os fixados (os que têm o ícone de alfinete). Prefira ler o texto da página e tire print só se o número não aparecer no texto.
doc: 3. A mediana dessas views é o normal_12. Com menos de 12 Reels, use os que tiver.
doc: 4. Destaques são só os Reels da grade com pelo menos 3 vezes o normal_12 e pelo menos 15 mil views. Sem nenhum destaque, faça uma linha só, com o link vazio e a idade "sem destaque", e siga para o próximo perfil.
doc: 5. Abra só os destaques, do mais novo para o mais antigo. Se um destaque mostrar 2 dias ou mais, deixe ele de fora, não abra os mais antigos que ele e siga para o próximo perfil. De cada destaque que mostrar horas ou 1 dia, anote:
pedido: o aluno, 26/12/2026 ~09h43: "Até 48 h exatas" (o que mostra 2 dias já passou de 48 h; a hora exata, pelo link, no regua_v3.py)
doc: - o link do Reel;
doc: - a idade como o Instagram mostra (como 5 h ou 1 d);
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
doc: A cada 25 perfis, entregue um arquivo markdown e siga para os próximos sem esperar resposta: mineracao-lote-05.md com os 25 primeiros perfis, mineracao-lote-06.md com os 25 seguintes, e assim até o último perfil da lista. Cada arquivo traz só os perfis dele. Se a conversa parar no meio, eu escrevo "continue": siga do primeiro perfil que ainda não está em nenhum arquivo entregue, sem repetir os outros. Cada arquivo tem uma tabela de texto dentro de um bloco de código, separada por ponto e vírgula, uma linha por Reel, com este cabeçalho:
pedido: o aluno, 11/12 ~18h15: "a extensão ela vai devolver em arquivo markdown, que seria o .md".
fonte: ferramentas-painel/mineracao/montar_lotes.py
trecho: PARTE = 25  # quantos perfis por arquivo no prompt único
doc: conta;seguidores;normal_12;link;idade;views;curtidas;comentarios;compartilhamentos;salvos;reposts;audio;legenda
doc: Os números exatamente como o Instagram mostra (como 45,3 mil, 1,2 mi ou 830): não arredonde e não converta.
fonte: ferramentas-painel/mineracao/regua_v3.py
trecho: conta;seguidores;normal_12;link;idade;views;curtidas;comentarios;compartilhamentos;salvos;reposts;audio;legenda
trecho: - os números como aparecem: "1,2 mi", "45,3 mil", "12.4K", "3M", "830"; vazio = o post não mostra;
nota: o formato que o `regua_v3.py` lê (o cabeçalho e o separador); os números de exemplo são só a forma de escrever, não fatos.
