# O vídeo inteiro numa mensagem ao Muse, pelo Vinicius B (11/12/2026)

**O que veio (~19h):** o print e o texto da DM do Vinicius B (17º do ranking da Appyon; escreveu o guia do Muse do fórum, `MATERIAIS-MUSE/LEIA.md`), colados pelo aluno sem palavras dele: `prompt-colado-parcial.md` e `print-dm-vinicius-b-11-12-1757.png`.

**O prompt inteiro chegou às ~19h** (o `message.txt` mandado pelo aluno, sem palavras): `original/message.txt`, 240 linhas, guardado igual. O `prompt-colado-parcial.md` fica como o 1º colado.

**O que serve para a Nora:**
1. **A estrutura da mensagem:** um cabeçalho (avatar, imagem do 1º quadro, ID da voz, idioma, "One complete vertical 9:16 Reel"), os "locks" (o visual e o cenário, as mãos e os objetos, os olhos, a voz canônica repetida em todo take) e os takes. É o mesmo caminho do PDF do Gustavo (1 mensagem por cena) e da página do nora93 sem a Central (10/12), mas o vídeo inteiro de uma vez.
2. **O "HAND & OBJECT LOCK":** um objeto só, apoiado o vídeo todo na mesma mão, "do not tilt, shake, rotate", a outra mão fora do quadro. É a nossa 10.15 (as mãos e os objetos) escrita como trava única no topo.
3. **A tolerância:** "Drift leve do avatar - mudança de voz - mudança leve de ambiente / isso ai sao coisas bem toleraveis / n precisa se apegar dms na perfeiçao". O nosso gargalo hoje é refazer take por take.
4. **O número do lote dele:** 8 takes, 124 palavras e ~54 s de fala no "Copy 1"; a régua dele é ~50 takes por conta do Muse por dia.

**O resto do prompt (do item 6 ao fim), o que mais serve:**
5. **O Muse faz tudo sozinho:** "Generate T01 first. If successful, continue autonomously through all 8 takes… without intermediate approvals"; até 3 tentativas iguais em erro recuperável; no "429 video_daily_budget_exhausted", para e guarda o que fez.
6. **Ele mesmo junta e confere:** corta só o começo e o fim de cada take ("No internal gap-cuts"), junta com o FFmpeg num passo só e um loudnorm no final; roda o Whisper no vídeo montado e compara palavra por palavra com as 124 do roteiro; **só refaz o bloco com a fala errada; "No visual frame-analysis QA, visual rejection or visual-defect regeneration"**; entrega 1 MP4 pronto.
7. **As regras dos blocos:** até 21 palavras por bloco, a duração = palavras × 60 / 138, nunca mais de 10 s por take; "Start speaking immediately… first three to five seconds"; "Avoid prolonged breathing, unnecessary silence, artificial pauses and padding" (isso bate com a nossa 10.14 d).
8. **A direção sem coreografia:** a expressão vem do rosto, das sobrancelhas e da cabeça; a mão ocupada fica parada; "Viewer instructions do not require literal physical demonstrations" (ela não curte, não salva na cena).
9. **A copy do exemplo é o corpo A em espanhol** (33 minutos, os 3 selos, o "dos, dos, dos", "Toca mi foto de perfil… Stories"): a mesma família do nosso nora98.

**O que não serve como está:** o "subtly breathy" e o "Natural breathing and pauses" da voz brigam com a nossa 10.14 d (a voz sem suspiro, 10/12); na Nora, a voz canônica é a do perfil sem suspiro. O espanhol e a avatar dele são outros.

**Na `FILA`:** P1 (o vídeo inteiro numa mensagem ao Muse, num aquecimento, contra o tempo de produção de hoje). Como seria na Nora: o gerador do painel monta essa mensagem a partir do painel (a imagem, as travas, a voz sem suspiro e os takes), e eu sigo editando (o topo, os sons, a versão do Face).

## O que ele mandou depois (DM de 11/12 20h35 e 20h50, colado pelo aluno em 12/12 ~09h; lidos inteiros)
- **`original/ativacao-muse-zerada-v3.txt`** ("PROMPT DE ATIVAÇÃO — MUSE DE GERAÇÃO DE VÍDEO (VERSÃO COMPLETA, ZERADA V3)", 133 linhas): colado uma vez num chat do Muse, vira as instruções permanentes daquele ambiente. Faz uma entrevista (nome, plataformas, avatares, voz, estilo, entrega, aprovação), confere o que o Muse tem (vídeo, FFmpeg, transcrição; instala o faster-whisper uma vez), e depois produz sozinho: lotes de 6 vídeos por mensagem, o T01 como teste, a escada de erros (3 tentativas iguais antes de mudar), a montagem com FFmpeg, a conferência só da fala pela transcrição (nenhum refazer por defeito visual) e a entrega de 1 MP4 por Reel, com o nome do 1º quadro. Regras que valem para nós: o "222" escrito "two, two, two" (o gerador fala 4 ou 5 "two" com o número); 0,2 s neutros antes da 1ª palavra nos blocos que continuam uma frase (a 1ª palavra nasce cortada); o nativo vem em 24 qps e ~720×1280, e só o pós converte; "sem respirações audíveis" no export (a seção 15).
- **`original/gpt-master-zerado.txt`** ("AI VIDEO PRODUCTION MASTER", 1.007 linhas): o diretor que prepara os prompts (um por imagem, a copy segmentada em blocos, as travas de voz, mãos, olhos e cenário, a direção por bloco, o "anti-loop" dos números repetidos). **Na Nora, esse papel é o meu**: o `arquivo/paineis/scripts/dia-1112/muse_video_inteiro.py` já faz o mesmo a partir do painel.
- **O que bate e o que não bate com as nossas regras:** a seção 9 da ativação pede "respiração natural" (contra a 10.14 d, a voz sem suspiro; na entrevista, dizer "sem respiração nem suspiro audível", como a seção 15 já pede); a seção 6 pede nada fora do lugar, como bandeiras (as bandeiras da C3 vão pelo briefing, então valem); a entrega com o nome do 1º quadro (o nome da imagem do painel).
- **Na `FILA` (P1):** a ativação num chat novo do Muse da Nora (a mesma conta isolada), respondendo a entrevista com os dados da Nora, e o aq06 como 1º briefing.
