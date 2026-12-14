# As fontes do prompt da busca dos top afiliados (14/12/2026 ~00h45)

O arquivo de conferência da regra 1.9b para o texto entre os marcadores COLAR de `PROMPT-BUSCA-TOP-14-12.md`.

    python3 -I ferramentas-painel/conferir_fatos.py HISTORICO-DISCORD/PROMPT-BUSCA-TOP-14-12.md --fontes HISTORICO-DISCORD/PROMPT-BUSCA-TOP-14-12-FONTES.md --entre "<!-- COLAR: início -->" "<!-- COLAR: fim -->" --mutar

## regioes
pedido: As pessoas: || De cada mensagem
pedido: Me entregar: || FIM

## a skill
doc: Use a skill leitura-discord-mvm, mas desta vez é uma busca por pessoa, não a leitura dos canais.
pedido: o aluno pediu a busca das mensagens de cada top afiliado.

## o período
doc: Na busca do servidor MVM Legacy, procurar todas as mensagens de cada pessoa abaixo dos últimos 30 dias, contados de hoje para trás, em qualquer canal, thread ou post do fórum. Usar "from:" escolhendo a pessoa na lista que aparece. Se tiver mais de uma pessoa com o mesmo nome, ler a que tem o ícone da Appyon ou o cargo de afiliado e dizer no resumo qual escolheu; se não achar a pessoa, dizer no resumo.
fonte: HISTORICO-DISCORD/PROMPT-BUSCA-TOP-14-12.md
trecho: msgs de ate 30 dias atras, pra ficar mais recente e atual
nota: sem data escrita: a outra IA conta os 30 dias a partir do dia em que rodar.

## a lista
doc: Bruno Avelino
fonte: MATERIAIS-RANKING-MVM/LEIA.md
trecho: O top 30 com nome: Bruno Avelino 6º, Chubs 9º, Joana 10º, Dudu Moletta 11º, gustavintrem 12º, Allan Mayer 13º, patryck_junior 14º, Leo nogueira 16º, Vinicius B 17º, Lucas Dusi 19º, Vitor Filgueiras 20º, Maraisa Pinheiro 21º, Canuto 22º, Paiva 24º, ana carolina alves 26º, Paula 27º, David Nunes 28º, Ane & Clécia 29º, Eric Veiga 30º
trecho: gustavintrem (4º, 250K), Leo nogueira (5º, 500K), Eric & Marcos (6º, 500K), Joana (7º, 250K), Chubs (8º, 250K)
trecho: Vitor Kretzer (17º), Vinicius Almeida (19º)
fonte: HISTORICO-DISCORD/avisos-appyon_colado_13-12.md
trecho: 1 MILHÃO DE REAIS COM APPYON :crown: 
trecho: Parabéns @Felps, brilha irmão!
fonte: COMUNIDADE-E-ESTRATEGIA.md
trecho: Jessica Bento R$ 81,8 mil em novembro (973 vendas, 807 renovações)
fonte: PLANO-MVM-LEGACY-APPYON.md
trecho: | Sergio Paiva (só Facebook) | setembro | 37.579 | 109 | R$ 50,33 | R$ 9.392 (R$ 3.906 de renovação) |
nota: no Discord não há "Paiva" sozinho, só o Sergio Paiva (o aluno, 14/12 ~01h05: "nao tem nenhum paiva, so sergio paiva"); as 3 Paulas, pelo print do aluno (`MATERIAIS-RANKING-MVM/paula-3-usuarios-discord.png`). A Jessica Bento entrou a pedido do aluno (14/12 ~01h: "faltou a jessica bento tb"). O Chubs no Discord é o "João", usuário euchub (o print do aluno de 14/12 ~00h55, `MATERIAIS-RANKING-MVM/chubs-discord-joao-euchub.png`: "o chub ta como joão"). A lista inteira (24 nomes) sai destes 4 trechos, na grafia do ranking.

## o que copiar
doc: De cada mensagem, copiar: o canal (ou o post do fórum), a data, a hora, o texto inteiro, a descrição de cada imagem e anexo, os links escritos por extenso, exatamente como aparecem, e, quando ela responde alguém, a mensagem respondida (autor e texto). Não resumir as mensagens.
pedido: o jeito de copiar, o mesmo das leituras.

## o que entregar
doc: um arquivo .md por pessoa, com todas as mensagens dela no período, da mais antiga para a mais nova (se não tiver nenhuma, o arquivo diz isso);
pedido: os arquivos.

## o doc
doc: Não mexer no doc do MVM.
pedido: o mesmo das leituras.

## as Paulas
doc: Paula: no Discord tem estas (Paula, usuário napamidia; Paula ✨, usuário paula050673; Paula Marques, usuário paula_18065). Buscar todas, um arquivo para cada, e dizer no resumo qual fala de Appyon e de vendas
fonte: MATERIAIS-RANKING-MVM/LEIA.md
trecho: Paula (napamidia), Paula ✨ (paula050673) e Paula Marques (paula_18065)
nota: copiados do print do aluno (`MATERIAIS-RANKING-MVM/paula-3-usuarios-discord.png`), a lista "Do usuário" da busca do Discord.
