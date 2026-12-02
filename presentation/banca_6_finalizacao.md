# Banca Final — Roteiro de Apresentação (15 minutos)

**Simulador Tático para Avaliação de Inteligência Artificial: equilíbrio entre
qualidade estratégica e custo computacional na tomada de decisão de agentes
autônomos**

Gabriel Madeira Lourenço Silva · Orientador: Prof. Me. Ricardo Martins ·
Coorientador: Diego Penha · Ciência da Computação — IFSULDEMINAS, Câmpus Muzambinho

---

## Como usar este roteiro

- **20 slides**, uma ideia por slide, contando os agradecimentos. Tempo estimado:
  **14:50**, falando com calma. Ensaie com cronômetro.
- Cada slide tem **Na tela** (o que aparece) e **Fala** (o que falar). A fala é a
  mesma das anotações do apresentador no .pptx.
- Não há slides de reserva: cada slide traz no rodapé a fonte (seção/tabela da
  monografia) e as citações; a fala explica o porquê de cada escolha.
- Todos os números vêm da monografia final.

---

## Slide 1 — Capa (0:20)

**Na tela**: título, nome, orientador, coorientador, curso, logo do IFSULDEMINAS, 2026, e a foto da família (com a Maria Isabel bebê).

**Fala**: "Boa tarde. Meu trabalho é sobre como medir se uma inteligência artificial decide bem — e quanto ela gasta para decidir."

---

## Slide 2 — Vencer mais custa quanto? (0:55)

**Na tela**: MCTS vence 38% gastando 2.795 operações por partida; Art3miz vence 24% gastando 471; faixa com a pergunta da pesquisa; fonte: Tabela 7 e MILLINGTON; FUNGE, 2009.

**Fala**: "Uma IA de jogo costuma ser julgada só pela taxa de vitória. Mas vencer mais tem um preço. No meu trabalho, quando três IAs disputam a mesma partida, o MCTS vence 38% das vezes gastando quase 2.800 operações por partida; o Art3miz vence 24% gastando 471 — seis vezes menos. Qual é melhor? Depende de quanto processamento você tem. Em jogos, cada personagem tem uma fração de milissegundo para decidir, como mostram Millington e Funge. Então a minha pergunta foi: como avaliar a qualidade de uma IA considerando, ao mesmo tempo, o valor das decisões e o custo de produzi-las?"

---

## Slide 3 — Objetivos (0:40)

**Na tela**: objetivo geral em destaque e quatro objetivos específicos: construir o ambiente · implementar 5 modelos · coletar em larga escala · analisar com rigor.

**Fala**: "O objetivo geral foi desenvolver um simulador para avaliar IAs de forma sistemática e propor um modelo de decisão que equilibre qualidade e custo, medindo o custo de forma independente do computador. Para isso, quatro objetivos específicos: construir o ambiente; implementar cinco modelos sob as mesmas regras; coletar dados em larga escala de forma reprodutível; e analisar com testes estatísticos e ablação."

---

## Slide 4 — Construí um jogo para colocar as IAs para lutar (0:50)

**Na tela**: desenho do mapa e três itens: 3 IAs todos contra todos · cada uma vê pouco · sem sorte; nota com RUSSELL; NORVIG, 2021.

**Fala**: "Construí um jogo do zero, no motor Godot. É um combate por turnos num mapa de 40 por 40 casas, com três jogadores controlados por IA. Na classificação de Russell e Norvig, o ambiente é parcialmente observável: cada um só enxerga um leque de 120 graus à frente, porque uma IA que vê tudo não se parece com nenhum problema real. E não existe sorte: o tiro sempre acerta e o dano não tem sorteio: só a cobertura o reduz. Então, se uma IA vence mais, não foi azar."

---

## Slide 5 — Medi o custo de decidir contando operações (0:30)

**Na tela**: três ações que contam 1 operação cada; fórmula do custo; nota sobre a simplificação (ver Limitações).

**Fala**: "Para medir o custo de decidir, eu não uso segundos, porque segundos dependem do computador. Eu conto operações: cada verificação de visão, cada casa examinada para achar o caminho e cada posição avaliada. Cada uma vale 1 — é uma simplificação, e mostro o efeito dela nas limitações."

---

## Slide 6 — Como os dados foram coletados (0:40)

**Na tela**: semente → partida → planilha → estatística; 28.400 partidas (11.000 oficiais + 17.400 complementares); 200 mapas para ajustar, 1.000 para medir; n = 1.000 por condição.

**Fala**: "Cada mapa nasce de um número, a semente, então todas as IAs jogam exatamente os mesmos mapas. Usei 200 mapas só para ajustar e outros mil, diferentes, só para medir — para não decorar a prova. Cada condição tem mil partidas, e cada partida vira uma linha de dados. No total foram 28 mil e 400 partidas: 11 mil do experimento oficial e 17 mil e 400 complementares."

---

## Slide 7 — Cinco IAs comparadas (0:40)

**Na tela**: Aleatória · Reativa · Heurística (Utility AI) · MCTS simplificado · Art3miz 0.1 (modelo de teste).

**Fala**: "Comparei cinco IAs, da mais simples à mais cara: uma que sorteia; uma de regras fixas; a heurística, que é a técnica de Utility AI usada em jogos comerciais; um MCTS simplificado, com 60 iterações, que serve de referência de custo alto; e o Art3miz, o modelo de teste deste trabalho. Todas jogam com as mesmas regras, então a diferença está no jeito de decidir e de se deslocar."

---

## Slide 8 — Hipótese (0:50)

**Na tela**: três partes (eficiência, superioridade, métrica composta); autoconfronto e confronto direto; jogo justo: χ² por cor, p ≥ 0,37.

**Fala**: "A hipótese tinha três partes. Eficiência: o Art3miz gastaria bem menos que a heurística sem jogar pior. Superioridade: venceria mais quando enfrentasse as outras. E que uma nota composta mostraria diferenças que a vitória sozinha não mostra. Testei de dois jeitos: três cópias da mesma IA, o autoconfronto, e IAs diferentes na mesma partida, o confronto direto. Antes, conferi o jogo: com cópias iguais, não encontrei evidência de que alguma cor seja favorecida — o qui-quadrado deu p acima de 0,37 nos quatro modelos que vencem."

---

## Slide 9 — A primeira ideia não economizou nada (0:50)

**Na tela**: S(a) = V(a) − λ·C(a); gastou o mesmo (~1.300 operações); rosca: achar o caminho 76% · visão 12% · dar notas 12%.

**Fala**: "A primeira ideia foi a óbvia: descontar da nota de cada jogada o custo de avaliá-la — S igual a V menos lambda vezes C. Não economizou nada. Primeiro, porque, para dar a nota, a IA já pagou o custo; e, como toda jogada custa quase o mesmo, o desconto nem muda a escolha. Segundo, porque, medindo, descobri que 76% do custo da heurística nem está em avaliar jogadas: está em calcular por onde andar. Esse resultado negativo é uma das contribuições do trabalho."

---

## Slide 10 — Art3miz: antes de pensar, decide se vale a pena (1:05)

**Na tela**: losango (inimigo à vista, e perto ou ferido?) → pensa a fundo ou passo guloso (3 a 6 operações); regra com λ = 0,005; HORVITZ, 1987; RUSSELL; WEFALD, 1991.

**Fala**: "Então levei a decisão para o metanível, uma ideia de Horvitz e de Russell e Wefald: decidir se vale a pena pensar antes de pensar. O Art3miz soma o que está em jogo — inimigos à vista, distância e vida perdida — e compara com um preço de pensar, o lambda. Com vida cheia, ele só pensa se o inimigo estiver a até três casas. Quando pensa, avalia todas as posições; quando não, dá o passo guloso: anda direto para o objetivo, com 3 a 6 operações para andar, em vez de cerca de 25 da busca completa. Sem inimigo à vista, ele nunca pensa. É uma aproximação barata: não calcula quanto pensar mudaria a decisão."

---

## Slide 11 — Como medi “jogar bem”: uma nota de 0 a 1 (0:30)

**Na tela**: rosca dos pesos (30/20/20/20/10) e a fórmula do StrategicScore.

**Fala**: "Para medir jogar bem além de vencer, usei uma nota de zero a um: vitória pesa 30%; dano, cobertura e rapidez, 20% cada; custo, 10%. Os pesos são escolha minha, então testei 10 mil combinações aleatórias; em autoconfronto, o Art3miz ficou em primeiro em todas."

---

## Slide 12 — Resultado 1: em autoconfronto, gasta menos (0:45)

**Na tela**: gráfico de custo; −51%; nota 0,497 com IC 95%; ressalva do custo por decisão; diferenças pareadas por bootstrap.

**Fala**: "Primeiro resultado, com três cópias de cada IA, mil partidas cada. As IAs que jogam de verdade vencem cerca de um terço, pela simetria, e a Aleatória só empata; o que as separa é o custo. O Art3miz teve a maior nota, 0,497, com intervalo de confiança que não se sobrepõe ao da heurística, e gastou 51% menos que ela. Ressalva: por decisão, ele gasta um pouco mais que a reativa; sai mais barato por partida porque termina as partidas antes."

---

## Slide 13 — Resultado 2: no confronto direto, o Art3miz perde (0:50)

**Na tela**: vitórias 23% × 34% × 33%; recebe mais dano; custo; quatro correções; repetido em 25×25 e 60×60; χ² e Holm.

**Fala**: "Segundo resultado: as três IAs na mesma partida. Aqui o Art3miz vence menos: 23% contra 34 e 33, diferença significativa no qui-quadrado e nos testes com correção de Holm. Ele causa tanto dano quanto as outras, mas recebe mais. Gasta menos que a heurística, mas não menos que a reativa. Tentei consertar de quatro jeitos e repeti em mapas menores e maiores: o resultado não mudou. Como contra cópias cada uma vence cerca de um terço pela simetria, este é o teste de verdade, e a hipótese não passa."

---

## Slide 14 — Resultado 3: a economia vem do andar barato (0:40)

**Na tela**: barra 81% / 19%; reativa com passo guloso: sem diferença detectável, 150 × 379 operações.

**Fala**: "Terceiro resultado, a ablação: desliguei uma parte de cada vez. 81% da economia vem do passo guloso, o jeito barato de andar. E quando dei o passo guloso para a IA de regras fixas, a nota dela ficou sem diferença detectável da do Art3miz, gastando 150 operações contra 379. Ou seja, o andar barato é uma técnica que se transfere."

---

## Slide 15 — O que deu errado, limitações e o que se mantém (1:40)

**Na tela**: três colunas: erros achados e corrigidos · limitações · o que se mantém; embaixo, o próximo passo: jogos maiores e de outros gêneros, medindo o tempo real.

**Fala**: "Quero ser direto sobre o que deu errado e sobre o que se mantém. Três erros foram achados nos próprios dados e corrigidos: a primeira fórmula não economizava; a nota quase ignorava o custo; e resultados de uma versão anterior do simulador foram todos refeitos. As limitações: cada operação vale 1 — se a verificação de visão pesar 8, os 81% viram 50% e a economia sobre a heurística cai de 51 para cerca de 32%; medi o custo médio, não o pior caso; e o MCTS é simplificado. E o que se mantém: a derrota contra as outras IAs aparece em três tamanhos de mapa e depois de quatro correções, então não é acaso. O sensor de proximidade, que indica a direção do inimigo mesmo através das paredes, parece favorecer quem menos delibera; não isolei esse efeito nas vitórias, mas, mesmo sem ele, achar o caminho já era 84% do gasto. E o Art3miz teve a maior nota em todas as 10.000 combinações de pesos. O próximo passo é levar essa ideia a jogos maiores e de outros gêneros, onde a economia do andar direto tende a crescer, e medir o tempo real de processamento."

---

## Slide 16 — Conclusões: o que a hipótese mostrou (0:40)

**Na tela**: três vereditos: eficiência confirmada só em autoconfronto · superioridade não confirmada · métrica composta confirmada em parte; faixa “Então, qual foi a contribuição?”.

**Fala**: "Concluindo, a hipótese. A eficiência se confirma só em autoconfronto: ali o Art3miz gasta 51% menos que a heurística sem jogar pior; no confronto direto ele só gasta menos que a heurística, e perde. A superioridade não se confirma: no confronto direto ele vence 23%, contra 34 e 33. E a nota composta revela custo e ritmo, mas não prevê o confronto direto. Então, qual foi a contribuição?"

---

## Slide 17 — Se o Art3miz não venceu, qual foi a contribuição? (1:20)

**Na tela**: a pergunta da pesquisa (não “o Art3miz é o melhor?”) e quatro linhas contribuição → para que serve: um jeito de medir · onde está o custo · o que não funciona · uma técnica que se transfere.

**Fala**: "A pergunta da pesquisa nunca foi se o Art3miz é o melhor; foi como avaliar uma IA pesando qualidade e custo ao mesmo tempo. O Art3miz foi o caso de teste, e desmontá-lo respondeu essa pergunta. O trabalho entrega um jeito de medir: um ambiente neutro quanto a terreno, cor e ordem de jogada, e reprodutível, em que qualquer IA pode ser comparada sem depender do computador. Mostra onde está o custo: 76% do custo da heurística está em achar o caminho. Mostra o que não funciona: descontar o custo de cada jogada, porque, para dar a nota, o custo já foi pago. E encontra uma técnica que se transfere: com o passo guloso, a IA reativa ficou com nota sem diferença detectável gastando 150 operações. Por fim, a IA de maior nota perdeu no confronto direto, então avaliar IA exige as duas condições. Um resultado negativo bem medido também é conhecimento."

---

## Slide 18 — Principais referências (0:15)

**Na tela**: nove referências em ABNT.

**Fala**: "Estas são as principais referências que fundamentam o trabalho; a lista completa está na monografia."

---

## Slide 19 — Agradecimentos (0:25)

**Na tela**: mosaico de 21 fotos (14 com a família, 7 com os amigos); Mãe Rosa · Pai Joaquim · Irmã Maria Isabel; meus amigos.

**Fala**: "Antes de encerrar, quero agradecer à minha família — à minha mãe, Rosa, ao meu pai, Joaquim, e à minha irmã, Maria Isabel — e aos meus amigos, por tornarem essa caminhada mais leve."

---

## Slide 20 — IFSULDEMINAS, professores e encerramento (0:25)

**Na tela**: logo do IFSULDEMINAS; agradecimento ao Câmpus Muzambinho e aos professores; “Obrigado! Perguntas?” e o link do repositório.

**Fala**: "Ao IFSULDEMINAS, Câmpus Muzambinho, pelas oportunidades e por toda a estrutura. Aos professores, em especial ao meu orientador, professor Ricardo Martins, e ao meu coorientador, Diego Penha. O código, os dados e uma demonstração estão públicos. Obrigado."

---
