# Banca Final — Roteiro de Apresentação (15 minutos)

**Simulador Tático para Avaliação de Inteligência Artificial: equilíbrio entre
qualidade estratégica e custo computacional na tomada de decisão de agentes
autônomos**

Gabriel Madeira Lourenço Silva · Orientador: Prof. Me. Ricardo Martins ·
Coorientador: Diego Penha · Ciência da Computação — IFSULDEMINAS, Câmpus Muzambinho

---

## Como usar este roteiro

- **18 slides**, uma ideia por slide, contando os agradecimentos. Tempo estimado:
  **11:15**, falando com calma. Ensaie com cronômetro.
- Cada slide tem **Na tela** (o que aparece) e **Fala** (o que falar). A fala é a
  mesma das anotações do apresentador no .pptx.
- Não há slides de reserva: a fala de cada slide já explica o porquê de cada
  escolha, de onde vem cada número e o que deu errado.
- Todos os números vêm da monografia final.

---

## Slide 1 — Capa (0:20)

**Na tela**: título, nome, orientador, coorientador, curso, 2026.

**Fala**: "Boa tarde. Meu trabalho é sobre como medir se uma inteligência artificial decide bem — e quanto ela gasta para decidir."

---

## Slide 2 — Duas IAs vencem igual. Qual é a melhor? (0:40)

**Na tela**: IA A e IA B, ambas vencem 31%; uma gasta 379 operações para decidir, a outra 2.301 (são o Art3miz e o MCTS). Faixa com a pergunta da pesquisa.

**Fala**: "Uma IA de jogo costuma ser julgada só pela taxa de vitória. Só que duas IAs podem vencer igual e uma gastar seis vezes mais processamento que a outra — esse exemplo é real, é do meu trabalho. Então a minha pergunta foi: como medir a qualidade de uma decisão levando em conta, ao mesmo tempo, o quanto ela vale e o quanto custa produzi-la?"

---

## Slide 3 — Construí um jogo para colocar as IAs para lutar (0:45)

**Na tela**: desenho do mapa (paredes, coberturas, 3 jogadores, o leque de visão, um tiro) e três itens: 3 IAs todos contra todos · cada uma vê pouco · sem sorte.

**Fala**: "Para isso, construí um jogo do zero, no motor Godot. É um combate por turnos num mapa quadriculado, com três jogadores controlados por IA. Cada um só enxerga um leque à frente, como uma lanterna — porque uma IA que vê tudo não se parece com nenhum problema real. E não existe sorte: o tiro sempre acerta e o dano é fixo. Então, se uma IA vence mais, não foi azar."

---

## Slide 4 — Medi o “custo de pensar” contando operações (0:35)

**Na tela**: três ações que contam 1 operação cada: verificar se enxerga algo · examinar uma casa para achar o caminho · dar nota a uma posição.

**Fala**: "Para medir o custo de pensar, eu não uso segundos, porque segundos dependem do computador. Eu conto operações: cada vez que a IA verifica se enxerga algo, cada casa que ela examina para descobrir por onde andar, e cada posição que ela avalia. Esse número é o mesmo em qualquer computador."

---

## Slide 5 — Como os dados foram coletados (0:45)

**Na tela**: semente → partida → planilha → estatística; 28.400 partidas; 200 mapas para ajustar e 1.000 diferentes para medir.

**Fala**: "Cada mapa nasce de um número, a semente: o mesmo número gera sempre o mesmo mapa. Então todas as IAs jogam exatamente os mesmos mapas. Usei 200 mapas só para ajustar o modelo e outros mil, diferentes, só para medir — para não decorar a prova. Cada partida vira uma linha numa planilha, e no fim aplico testes estatísticos para saber se as diferenças são reais ou sorte. Foram 28 mil e 400 partidas."

---

## Slide 6 — Cinco IAs comparadas (0:35)

**Na tela**: Aleatória · Reativa · Heurística · MCTS · Art3miz 0.1 (meu modelo), da mais simples e barata à mais elaborada e cara.

**Fala**: "Comparei cinco IAs, da mais simples à mais cara: uma que sorteia, uma de regras fixas, uma que dá nota a cada posição — a heurística —, uma que simula futuros, o MCTS, e a minha, o Art3miz. Todas jogam com as mesmas regras, então a única diferença é o jeito de decidir."

---

## Slide 7 — O que eu queria provar (0:40)

**Na tela**: hipótese 1 (eficiência) e 2 (superioridade); os dois testes: contra cópias e confronto direto.

**Fala**: "Minha hipótese tinha duas partes. Primeiro, que o Art3miz gastaria bem menos que a heurística sem jogar pior. Segundo, que ele venceria mais quando enfrentasse as outras. Testei de dois jeitos: três cópias da mesma IA jogando entre si, e IAs diferentes na mesma partida. Antes disso, provei que o jogo é justo: com três cópias iguais, cada cor venceu cerca de um terço."

---

## Slide 8 — A primeira ideia não economizou nada (0:35)

**Na tela**: a ideia, o resultado (~1.300 operações, igual a antes) e a rosca: achar o caminho 76% · visão 12% · dar notas 12%.

**Fala**: "A primeira ideia foi a óbvia: descontar da nota de cada jogada o custo de avaliá-la. Não economizou nada. O motivo principal: medindo, descobri que 76% do custo nem está em avaliar jogadas — está em calcular por onde andar. A fórmula mexia só numa parte pequena. Esse é o primeiro resultado do trabalho."

---

## Slide 9 — Art3miz: antes de pensar, decide se vale a pena (1:05)

**Na tela**: losango “Tem inimigo perto ou estou ferido?” → SIM: pensa a fundo (~25 operações) · NÃO: passo guloso (3 a 6 operações).

**Fala**: "Então mudei a pergunta. O Art3miz pergunta, a cada turno: vale a pena pensar agora? Ele soma o que está em jogo — quantos inimigos vê, quão perto estão e quanta vida já perdeu — e compara com o preço de pensar, que é ajustável. Na prática: com vida cheia, ele só pensa se o inimigo estiver a até três casas; sem inimigo à vista, nunca pensa. Quando pensa, avalia todas as posições, como a heurística. Quando não, anda direto para o objetivo olhando só o próprio caminho — o que chamo de passo guloso: de 3 a 6 operações em vez de 25. Essa ideia de pensar sobre o próprio pensar se chama metarraciocínio."

---

## Slide 10 — Como medi “jogar bem”: uma nota de 0 a 1 (0:40)

**Na tela**: rosca dos pesos: vitória 30% · dano 20% · cobertura 20% · rapidez 20% · custo 10%.

**Fala**: "Para medir jogar bem além de vencer, criei uma nota de zero a um. Só a vitória não serve, porque contra cópias todas vencem um terço. Vitória pesa 30%; dano, cobertura e rapidez, 20% cada; e custo, 10%, para contar sem dominar a nota. Os pesos são escolha minha, então testei 10 mil combinações diferentes de pesos, e o Art3miz ficou em primeiro em todas."

---

## Slide 11 — Resultado 1: contra cópias, o Art3miz gasta menos (0:40)

**Na tela**: gráfico de operações por partida (Aleatória 2.323 · MCTS 2.301 · Heurística 777 · Reativa 437 · Art3miz 379); −51%; nota 0,497.

**Fala**: "Primeiro resultado, com três cópias de cada IA, mil partidas cada. Todas vencem cerca de um terço — é a simetria. O que as separa é o custo. O Art3miz tem a maior nota e gasta metade da heurística, e o teste estatístico confirma a diferença. Um detalhe honesto: cada decisão dele não é mais barata que a da reativa; ele sai mais barato porque termina as partidas antes."

---

## Slide 12 — Resultado 2: na mesma partida, o Art3miz perde (0:50)

**Na tela**: vitórias: Art3miz 23% · Heurística 34% · Reativa 33%; recebe mais dano; não é o mais barato aqui; tentei consertar 4 vezes.

**Fala**: "Segundo resultado: as três IAs na mesma partida. Aqui o Art3miz vence menos: 23% contra 34 e 33, e o teste estatístico confirma. Ele ataca tanto quanto as outras, mas recebe mais dano. Gasta menos que a heurística, mas não menos que a reativa. Tentei consertar de quatro jeitos — pensar sempre, corrigir um defeito de mira, trocar os pesos — e nenhum mudou o resultado. Como contra cópias a vitória é garantida pela simetria, este é o teste de verdade. E a hipótese não passa."

---

## Slide 13 — Resultado 3: a economia vem do jeito barato de andar (0:35)

**Na tela**: barra 81% passo guloso / 19% decidir quando pensar; reativa com passo guloso: mesma nota, 60% menos.

**Fala**: "Terceiro resultado. O Art3miz tem dois jeitos de economizar, então desliguei um de cada vez. 81% da economia vem do passo guloso, o jeito barato de andar. E quando dei o passo guloso para a IA de regras fixas, ela ficou tão boa quanto o Art3miz, gastando 60% menos: 150 operações contra 379."

---

## Slide 14 — O que deu errado — e o que eu fiz (0:40)

**Na tela**: quatro linhas “erro → o que fiz”.

**Fala**: "Quero ser direto sobre o que deu errado. A primeira fórmula não funcionou. A nota, na primeira versão, praticamente ignorava o custo; corrigi mantendo os mesmos pesos. Os números da Banca 5 eram de uma versão antiga do jogo; refiz tudo. E o Art3miz perde no confronto direto: sei que vem do passo guloso, mas não descobri o mecanismo exato."

---

## Slide 15 — Conclusões (0:40)

**Na tela**: eficiência só contra cópias · superioridade não confirmada · três descobertas.

**Fala**: "Concluindo. A hipótese de eficiência se confirma só contra cópias de si mesmo, e a de superioridade não se confirma. Mas a pesquisa encontrou três coisas: que o custo de decidir está em calcular por onde andar; que uma nota medida num cenário não prevê o outro; e que uma regra igual para todos pode favorecer um estilo de IA. Foi desmontando o Art3miz que eu achei o que importa."

---

## Slide 16 — Agradecimentos: minha família (0:25)

**Na tela**: três fotos com a família; Mãe Rosa · Pai Joaquim · Irmã Maria Isabel.

**Fala**: "Antes de encerrar, quero agradecer à minha família: à minha mãe, Rosa, ao meu pai, Joaquim, e à minha irmã, Maria Isabel. Obrigado por acreditarem em mim e por estarem comigo em cada etapa até aqui."

---

## Slide 17 — Agradecimentos: meus amigos (0:15)

**Na tela**: sete fotos com os amigos e a frase de agradecimento.

**Fala**: "Aos meus amigos, por tornarem essa caminhada mais leve, nos dias bons e nos difíceis."

---

## Slide 18 — IFSULDEMINAS, professores e encerramento (0:30)

**Na tela**: logo do IFSULDEMINAS; agradecimento ao Câmpus Muzambinho e aos professores; “Obrigado! Perguntas?” e o link do repositório.

**Fala**: "Ao IFSULDEMINAS, Câmpus Muzambinho, pelas oportunidades e por toda a estrutura. Aos professores, em especial ao meu orientador, professor Ricardo Martins, e ao meu coorientador, Diego Penha. Tudo do trabalho está público: o código, os dados e uma demonstração que roda no navegador. Obrigado."

---
