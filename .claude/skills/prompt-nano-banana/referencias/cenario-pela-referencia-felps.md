# O cenário pela referência: o prompt do Felps (aprovado pelo aluno em 23/12/2026 ~16h58)

**De onde vem:** o grupo do WhatsApp, 23/12/2026 11h10 (G2312-M0481, colado pelo Yago Huann). O Felps, no áudio de 11h04 (G2312-M0462): "O segredinho, mano, tá na referência que você pega… se você pegar uma referência que tá com muita cara de IA, uma iluminação muito forçada, esse prompt vai trazer essa característica pra tua foto".

## O prompt, igual ao do grupo (não mudar nem traduzir)
```
Coloque a pessoa da primeira foto no mesmo ambiente da segunda foto de referência, mantendo exatamente a mesma pose, posição, iluminação e enquadramento da referência

Mantenha o corpo original da minha modelo, suas proporções físicas, o rosto, o cabelo e exatamente a mesma roupa da primeira foto. Não altere a expressão facial dela, mantenha a expressão neutra da foto original. (ignore os textos da tela da imagem da referencia) 

*Todas as partes do corpo visíveis, incluindo mãos, dedos, braços e pescoço, devem pertencer exclusivamente à modelo da primeira foto. Preserve exatamente o tom de pele original da minha modelo em todas as partes do corpo. Não copie as mãos, os braços, o tom de pele ou qualquer característica física da mulher da segunda foto. Reproduza apenas a posição e os gestos das mãos da referência, adaptando-os à anatomia e às características físicas da minha modelo.*

Apenas adapte minha modelo ao cenário da referência, sem modificar sua aparência física. A imagem deve parecer uma foto real tirada por um celular, sem aparência de inteligência artificial, sem iluminação profissional e sem melhorar artificialmente a qualidade.
```

## O prompt da Nora na cópia 100% (o modelo em uso desde 25/12/2026 ~14h51: o da cozinha do limão, que saiu certo de 1ª)
**O aluno, vendo a imagem:** "achei muito pareida tb, gostei do resultado / é isso que eu quero / vai aprendendo e salvando ai, nas regras/travas / ta bem realista". O resultado: `copy-ia/2026-12-25-chave-no-limao/imagem-nora.webp`, o padrão de comparação do `conferir_imagem.py`. É o do Felps, com as mudanças de 24/12 (a folha no lugar da foto, o "flash / sharpen" do Lucas Dusi, a pele, o cabelo e a roupa usada) e 2 de 25/12: a linha dos objetos e o "não copie o rosto, o cabelo, as unhas". Trocar só o que está entre < >. **Anexar, nesta ordem: 1º a folha da avatar, a `nora-v5b-blueprint.png`; 2º o quadro inteiro do viral.** **[trava: o `conferir_prompt_imagem.py`; a resposta com um prompt sem uma das 14 partes não sai]**
```
Gere uma foto só, vertical 9:16. A primeira imagem é a folha da minha modelo: várias vistas da mesma mulher. Não reproduza a folha nem os quadros dela. Coloque essa mulher no mesmo ambiente da segunda imagem, que é a referência, no lugar da mulher que está lá, mantendo exatamente a mesma pose, posição, iluminação e enquadramento da referência

Os objetos ficam iguais aos da referência, no mesmo lugar e no mesmo tamanho: <cada objeto, com a cor, em que mão está e de que lado da foto; o que a outra mão faz; o que fica na mesa e onde>.

Mantenha o corpo original da minha modelo, suas proporções físicas, o rosto e o cabelo, e vista ela com esta roupa: <a roupa do viral, peça por peça, com a cor, a gola e a manga>. Use a expressão neutra do retrato de frente da folha.

*Todas as partes do corpo visíveis, incluindo mãos, dedos, braços e pescoço, devem pertencer exclusivamente à modelo da primeira imagem. Preserve exatamente o tom de pele original da minha modelo em todas as partes do corpo. Não copie o rosto, o cabelo, as mãos, as unhas, o tom de pele ou qualquer característica física da pessoa da segunda imagem. Reproduza apenas a posição e os gestos das mãos da referência, adaptando-os à anatomia e às características físicas da minha modelo.*

Pele: a mesma dos detalhes de perto da folha, com poros finos e nítidos no nariz, nas bochechas e na testa, e as mesmas sardas, pequenas e separadas. Não acrescente mancha, sarda, ruga, olheira nem vermelho, e não deixe ela mais velha. Nada de pele lisa nem de filtro de beleza. Cabelo: não está arrumado, com um pouco de frizz, ondas desiguais e fios soltos no rosto. Roupa: já usada, com vincos de verdade na manga, no ombro e na frente. Foto: qualidade de celular com flash, bem nítida (sharpen), com granulado leve, mas com a luz da segunda imagem. O fundo aparece nítido, sem desfoque.

Apenas adapte minha modelo ao cenário da referência, sem modificar sua aparência física. Nenhum texto na imagem. A imagem deve parecer uma foto real tirada por um celular, sem aparência de inteligência artificial e sem iluminação profissional.
```
- **Fora da cópia (o story, outra cena):** sai a linha da roupa do viral e entra no fim do parágrafo da pele: "O celular está na mão dela, um pouco torto, a luz é a do próprio cômodo e o lugar é comum, com marca de uso." Na cópia não, porque a pose, a luz e o enquadramento são os do viral.
- **As dicas do Felps que valem aqui:** tudo vem da referência (print com luz forçada ou cara de IA passa o defeito para a Nora; escolher o quadro do viral com a luz mais comum) e a foto da avatar tem de parecer de celular, não de estúdio (a `nora-v5b-foto`, a base da folha nova, é feita assim).
- **O modelo (24/12/2026 ~16h18):** gerar a mesma imagem no Nano Banana 2.1 e no 3 e escolher pelos 10 pontos. No grupo, o Felps elogia o 2.1, o Yago usa o 2.1 e o Alessandro acha o 3 "horrivel" para trocar cenário; o 3 tende a alisar o rosto. Se os 2 saírem ruins, o plano B é gerar a imagem no Muse (o Alessandro e o Vinicius B, 24/12).
- **No vídeo:** a imagem boa faz o trabalho, e o pedido ao Muse é curto. Na "Ideia visual" do app, uma linha basta: ela pisca, às vezes tira o olho da câmera e volta, sem pose de propaganda. A câmera mexe só se a do viral mexer.

## Como usar na Nora
1. **A imagem 1 é a folha da avatar**, a `MATERIAIS-NORA-V5/nora-v5b-blueprint.png` (desde 25/12/2026 ~14h38). **Corrigido em 24/12/2026 ~21h38:** aqui dizia para anexar a `nora-v5-foto.png`, contra a 9.0 do `REGRAS-DA-NORA.md`; na foto as sardas são um borrão com ruga e vermelho, e a imagem das letras do nome herdou isso. É também o jeito do th (a call de 16/12): o print + o blueprint.
2. **A imagem 2** é o print de um quadro nítido do viral copiado, tirado por mim do vídeo da mineração. Fora da cópia, um take com cara de celular (o Felps indica a @soma_chhaya). O print com luz forçada ou cara de IA não serve: o defeito passa para a Nora.
3. **Na cópia 100%, o prompt da Nora, acima.** (A troca da roupa e o parágrafo da pele são nossos, não do Felps.)
4. **Se a pessoa do viral for real, e não IA** (a 2.5 do `REGRAS-DA-NORA.md`): eu mando o print com ela coberta, só o cenário, e a pose vai descrita em texto.
4b. **A receita que deu certo (o limão, 25/12/2026):** (a) o quadro do viral inteiro, com a pessoa, tirado de um momento parado, com a luz mais comum e o rosto e as mãos nítidos; eu apago antes o que está escrito em cima; (b) no **Muse**, numa conversa nova, 1 imagem; (c) sem retoque depois; (d) se não sair, "Generate it again, exactly the same prompt, one new version."
5. **A conferência (trava, a 9.8):** `conferir_imagem.py preparar <imagem> --viral <print>`, abrir a folha e fechar os 10 pontos. O rosto, as sardas, as tatuagens e as mãos contra a folha v5b; nada do corpo da outra mulher; sem o texto da tela do viral; a luz e o enquadramento iguais aos do print.

6. **O 1º uso (o vídeo das letras do nome, 24/12/2026 ~19h00):** a imagem do prompt da Nora, sem retoque, é a que vai para o vídeo. **Feita no Muse, e não no Nano Banana** (o aluno, 24/12/2026 ~19h34: "Eu fiz no muse a imagem e nao no nano banana"): na próxima, o Muse primeiro. É o que o Alessandro contou no grupo em 24/12 16h07 (o Muse troca cenário e posição melhor que o Nano Banana 3). No grupo, 3 a favor (o briza: "melhor q mt avatar meu que vende") e o Pablo Kelson contra ("cara de IA").
7. **Nada de retoque pedindo mais textura na pele em cima da imagem pronta** (o aluno, 24/12/2026 ~19h00: "parece que ta com casca no rosto inteiro / ta com mt mancha, mt sarda / acho que prefiro a anterior mesmo, a que mandei no grupo"). O pedido de poros abertos, manchas e vermelho numa pele que já tinha sardas exagera tudo. Se for mexer, só no cabelo, na camisa ou na luz, com a pele "exatamente como está".

**Antes de 24/12, sem uso na Nora:** o 1º é no próximo viral copiado, quando o aluno voltar a postar. Quem já usou, pelo grupo: o Felps ("é exatamente o que eu faço aqui") e, com o cenário de viral de milhões, "Já deu bom sim" (G2312-M0484).
