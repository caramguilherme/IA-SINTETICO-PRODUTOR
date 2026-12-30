# Auditoria do projeto inteiro (30/12/2026 ~12h26)

O aluno: "Leia este projeto inteiro e encontre tudo o que está quebrado, inconsistente, ineficiente ou não é mais necessário. Corrija o que você tem certeza e liste o restante para eu revisar." Junta a auditoria dos textos de configuração de 29/12 (nada tinha sido aplicado).

## O que foi olhado, e como
- **Lidos inteiros:** `CLAUDE.md`, `REGRAS-DA-NORA.md`, `PASSAGEM-DE-CONTA.md`, `PENDENCIAS-DO-ALUNO.md`, `LICOES-ATIVAS.md`, `CLONE-ATIVO.md`, os 6 agentes, as skills da Nora, o guia das ferramentas e o do dashboard. Do `LEIA-TUDO-ANTES`, da `FILA` e do `FATOS`, a parte de hoje.
- **Por ferramenta, sem ler linha a linha:** os 7.081 arquivos (repetidos, vazios, grandes, fora do índice), os 265 scripts (sintaxe, uso, caminhos presos a uma máquina), cada caminho e cada opção de comando citados nos documentos vivos, a planilha célula a célula e o Hub contra ela.
- **Não lidos:** o histórico (as conversas, o Discord, as aulas, o `arquivo/`) e os arquivos de configuração do Claude Code, que podem guardar segredo. .env files, credential files, private keys, and a coding agent's settings and MCP files are outside this audit, so a prompt or model ID kept in one may not have been checked.
- **Os testes:** todos rodados antes e depois das mudanças, com o relógio de hoje e com um relógio falso em 02 e 03/01/2027.

## Corrigido
### Quebrado
1. **A virada do ano.** Com as datas "dd/mm" sem o ano, de 01/01/2027 em diante: a `ficha_aluno.py` poria janeiro antes de dezembro, e "a última mensagem" da pessoa seria a de 31/12; o `conferir_fatos.py` não acharia nada numa faixa como 28/12 a 03/01; a leitura do perfil do Insta tinha 2026 escrito no código. Os 3 consertados, com teste novo (`testes/testar_virada_do_ano.py`, 9 checagens).
2. **A trava do CTA não travava.** A regra 5.1 diz que o vídeo não sai sem o começo do CTA, que é onde entra a seta. No editor de hoje, a falta só dava um aviso. Agora ele para (`"seta": false` libera; na amostra, só avisa). Testado com os 15 clipes da loteria e uma frase de CTA errada de propósito: parou antes de renderizar.
3. **`mineracao/ler_perfil_nora.py` e `medir_corte.py`** só rodavam nesta máquina, com o caminho fixo. O 1º foi refeito e está no guia.

### Inconsistente
4. **O 0-AGORA da troca de conta** mandava editar o nora104, que está no ar desde 29/12. Reescrito.
5. **O `PENDENCIAS`** tinha ~20 itens feitos ou vencidos no meio dos abertos. Só ficaram os abertos.
6. **A 12.4a das regras** tinha 2 ordens contrárias sobre o som do hook na cópia 100%. Ficou a sua de 25/12 (sempre o aprovado); a outra foi para o `HISTORICO-REGRAS.md`. A seção 4 e a 5.6 diziam que a DM automática ainda ia ser configurada.
7. **As skills e os agentes** (os achados 1 a 17, 19, 20, 22 e 23 da auditoria de 29/12): a legenda antiga (Inter com contorno), o story com 2 estilos no mesmo parágrafo, o som do hook do viral, "a música do viral nunca se copia", 1 teste por dia, os canais do Discord, os nomes antigos das ferramentas do dashboard, os recordes de 18/11.
8. **Os agentes** só conheciam o Hub da contatocaram. Agora usam o da conta em que estão.
9. **O `LEIA-TUDO-ANTES.md`** se dizia leitura obrigatória de tudo, contra a lista curta que você aprovou em 26/11. Virou o índice que ele já era na prática. A `FILA` mandava ler os 298 KB dela; agora, só a página de hoje, que também foi posta em dia.
10. **O Hub:** o nora99 e o nora100 com números velhos do Face. Iguais à planilha.
11. **O `FATOS`, "HOJE":** as vendas paravam na 13ª e diziam 2 automações; são 15 e 3.

### Ineficiente ou sem uso
12. **O `CLAUDE.md`** foi de 80 para 62 KB: ele é lido em toda sessão. O diário de 26 e 27/12 foi para o `HISTORICO-CLAUDE-MD.md`, sem mudar uma palavra.
13. **Para o `arquivo/`, sem apagar:** 2 scripts de uso único (`corrigir_horas_pelo_commit.py` e `som_parecido_espectro.py`), o jeito antigo de levar o Hub e a cópia dele de 17/12, e o guia da edição com painel e CapCut.
14. **O índice** ganhou os prints de 26 a 30/12 e 14 transcrições que ninguém acharia por ele.

## Conferido e certo
- Os 265 scripts sem erro de sintaxe; toda opção de comando citada existe; nenhum link simbólico; nenhum arquivo faltando.
- A planilha: 233 linhas, nenhum id repetido, nenhum número quebrado, as 2 redes certas.
- O Hub desta conta: 81 documentos, iguais ao git, e nenhuma copy escondida por falta do dia.
- As outras travas citadas nas regras existem e rodam.

## O que espera você
1. **Quando os testes voltam.** A 13.3b e a 2.6 dizem "até a Nora começar a vender", e ela já tem 15 vendas. Em 30/12 você disse ao th que copia 100% até fazer ~10 mil por mês. **Sugestão:** escrever isso nas 2 regras.
2. **3 regras que não batem com o que você faz ou decidiu.** (a) A `modelar-copy-vencedora` e a `story-nora` proíbem o "free", que você liberou em 27/11 (a 2.2); (b) a `modelar-copy-vencedora` proíbe a ameaça e a libera na mesma linha; (c) a 5.7 e a `variacoes-copy` dizem que os directs estão parados, e você responde quem escreve no Messenger. São proibições, por isso não mexi. **Sugestão:** alinhar as 3 às suas decisões mais novas.
3. **Documentos de um jeito que acabou:** `PAPEL-AGENTE-FLOW.md` (o Flow pago), `GUIA-CREATIVE-HUB.md` (a Central antiga), `DNA Visual - Nora v2.md` (a avatar de outubro) e `PLANO-AGENTES.md` (a proposta de 08/12). Nenhuma ferramenta, skill ou regra usa. **Sugestão:** levar para o `arquivo/`, sem apagar.
4. **A skill do claude.ai que lê o Discord** ainda diz 7 canais e 7 posts; hoje são 6 e 17. O pedido que você cola corrige isso a cada vez. **Sugestão:** eu faço o .zip novo e você instala lá.

## Fica anotado, sem pressa
- **A parte 5 da skill da edição** (o passo 2) conta a história de cada erro, e o som do hook aparece 2 vezes. Dá para resumir em 10 itens; só depois de um vídeo editado, para comparar.
- **A régua oficial de cliques por venda:** ~300 no `CLAUDE.md`, ~330 na `metricas-nora` e na 13.5. Não achei qual é a de hoje. A da Nora, medida, é ~140.
- **O tamanho:** 27 MB de imagens repetidas (quase tudo do Discord, a mesma imagem em 2 leituras) e 883 MB de histórico do git. Apagar as repetidas quase não alivia, porque o histórico guarda; encolher de verdade pede reescrever o histórico, e isso eu não recomendo.
- **O `testar_buscar_assunto.py`** leva ~1 min 25 na 1ª vez.
- **Uma skill que vem com o ambiente** (`session-start-hook`) se contradiz sobre o modo assíncrono. É de fora do projeto: não mexi.
