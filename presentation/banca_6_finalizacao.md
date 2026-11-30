# Banca Final — Roteiro de Apresentação (15 minutos)

**Simulador Tático para Avaliação de Inteligência Artificial: equilíbrio entre
qualidade estratégica e custo computacional na tomada de decisão de agentes
autônomos**

Gabriel Madeira Lourenço Silva · Orientador: Prof. Me. Ricardo Martins ·
Coorientador: Diego Penha · Ciência da Computação — IFSULDEMINAS, Câmpus Muzambinho

---

## Como usar este roteiro

- **15 slides principais.** As falas somam ~1.100 palavras: uns 9 minutos lidas
  direto, 12 a 13 com pausas e apontando para as tabelas. Os tempos ao lado de
  cada slide são o orçamento máximo (14:30 no total). Ensaie com cronômetro.
- Cada slide tem: **Na tela** (o que aparece), **Por quê** (a justificativa de
  cada escolha — tem que aparecer no slide, em letra menor) e **Fala** (o texto
  para falar, já no tamanho certo).
- **Slides de reserva** (R1 a R9), depois do "Obrigado": contas detalhadas,
  tabelas completas e testes estatísticos. Não são apresentados; ficam prontos
  para abrir quando a banca perguntar.
- **Se estourar o tempo no ensaio**, corte nesta ordem: a fala do slide 5 (deixe
  só a tabela), depois o slide 12 inteiro (vira reserva).
- Todos os números vêm da monografia final.

**A história em três frases** (se esquecer tudo, lembre disto):

1. Avaliar uma IA só por "quantas vezes ganhou" esconde *como* ela ganha e
   *quanto processamento* gasta; construí um jogo que mede as duas coisas.
2. A ideia óbvia para economizar não funciona neste tipo de jogo; o Art3miz 0.1
   economiza decidindo *se vale a pena pensar* e andando barato quando não há o
   que decidir.
3. Ele é o mais eficiente contra cópias de si mesmo, mas perde contra os outros;
   a economia vem mais do jeito barato de andar, e a nota medida num cenário não
   prevê o outro.

---

## Slide 1 — Capa (0:15)

**Na tela**: título, nome, orientador, coorientador, curso, 2026.

**Fala**: "Boa tarde. Meu trabalho é sobre como medir se uma inteligência
artificial decide bem — e quanto ela gasta para decidir."

---

## Slide 2 — O problema (0:45)

**Na tela**:
- Duas IAs, mesma taxa de vitória (~31%). Uma gasta **379** operações por
  partida; a outra, **2.301**. Qual é melhor?
- **Pergunta da pesquisa**: como avaliar a qualidade de uma IA considerando, ao
  mesmo tempo, o valor das decisões e o custo de produzi-las?

**Por quê**: em jogos, a IA de cada personagem tem uma fração de milissegundo por
quadro — processamento é orçamento. Medir só vitória esconde esse custo.

**Fala**: "Uma IA de jogo costuma ser julgada só pela taxa de vitória. Só que
duas IAs podem vencer igual e uma gastar seis vezes mais processamento que a
outra — esse exemplo é real, é do meu trabalho. Em jogos comerciais, cada
personagem tem uma fração de milissegundo para decidir. Então a minha pergunta
foi: como medir a qualidade de uma decisão levando em conta, ao mesmo tempo, o
quanto ela vale e o quanto custa produzi-la?"

---

## Slide 3 — O jogo (1:15)

**Na tela** — captura do simulador e, ao lado:

| Regra | Por quê |
|---|---|
| Jogo novo, feito no Godot | Controle total sobre regras e medição; um jogo pronto não deixaria medir o custo |
| Mapa 40 × 40, paredes e coberturas | Testado: partidas longas o bastante para manobrar e curtas o bastante para rodar 1.000 seguidas |
| 3 agentes, todos contra todos | Mais de dois jogadores torna a decisão menos óbvia que um duelo |
| Visão de 120°, até 8 casas, parede bloqueia | Uma IA que vê tudo aprende comportamentos irreais |
| Sensor: direção e distância aproximadas do inimigo mais próximo | Sem ele, os agentes se perdiam e até 39% das partidas empatavam |
| Tiro só em linha reta; cobertura só protege do lado de quem atira | Sem isso, qualquer ângulo contornaria a cobertura |
| Dano fixo: 30, ou 20/10 atrás de cobertura; tiro sempre acerta | Sem sorte no combate, a diferença entre IAs não é azar |
| Empate no turno 100 | Impede perseguições infinitas |

**Fala**: "Para isso, construí um jogo do zero, no motor Godot — assim eu
controlo as regras e consigo medir tudo. É um combate por turnos num mapa de 40
por 40 casas, com três jogadores controlados por IA, que chamo de agentes. Cada
um só enxerga um leque de 120 graus à frente, porque uma IA que vê tudo não se
parece com nenhum problema real. Para não se perderem, eles têm um sensor que dá
só a direção aproximada do inimigo mais próximo. O tiro sempre acerta e o dano é
fixo: não existe sorte no combate, então se uma IA vence mais, não foi azar.
Se ninguém vencer em 100 turnos, é empate."

---

## Slide 4 — Como o custo é medido e como os dados foram coletados (1:15)

**Na tela**:

**Custo = verificações de visão + casas examinadas na busca de caminho + posições
avaliadas**

**semente → partida sem gráficos → medidor de custo → CSV → testes estatísticos**

- 200 mapas para calibrar, 1.000 para avaliar — nunca se misturam
- Cada lote grava uma pasta com todas as condições e uma linha por jogador por
  partida, com o custo separado por tipo
- **28.400 partidas** no total

**Por quê**:
- **Operações, não segundos**: segundos dependem do computador; operações dão o
  mesmo número em qualquer máquina.
- **O medidor só liga enquanto a IA decide**: mede-se o custo de *pensar*, não de
  executar a jogada.
- **Sementes**: o mesmo número gera o mesmo mapa, então todas as IAs jogam
  exatamente os mesmos cenários e a diferença entre elas não é sorte de mapa.
- **Bancos separados**: ajustar e medir nos mesmos mapas seria "decorar a prova".
- **Custo separado por tipo**: é o que permite descobrir *onde* o custo está.

**Fala**: "Para medir o custo de pensar eu não uso segundos, porque segundos
dependem do computador. Eu conto operações: cada vez que a IA verifica se enxerga
algo, cada casa que ela examina para descobrir por onde andar — isso se chama
busca de caminho — e cada posição que ela avalia. O medidor só fica ligado
enquanto a IA decide. Cada mapa nasce de um número, a semente, então todas as IAs
jogam exatamente os mesmos mapas. Uso 200 mapas para ajustar e mil diferentes
para medir, para não decorar a prova. Cada partida vira uma linha de dados com o
custo separado por tipo. Foram 28 mil e 400 partidas."

---

## Slide 5 — Os cinco modelos comparados (0:45)

**Na tela**:

| Modelo | Como decide | Por que está no estudo |
|---|---|---|
| Aleatória | Sorteia uma jogada | Piso: o pior possível |
| Reativa | Regras fixas: atira se pode, senão se aproxima, senão procura | O jeito mais simples e barato que funciona |
| Heurística | Dá uma nota a cada posição (vida, cobertura, proximidade, risco) e escolhe a maior | O jeito clássico de "pensar" em jogos; é o que o modelo proposto tenta baratear |
| MCTS | Simula muitos futuros antes de jogar | O extremo caro |
| **Art3miz 0.1** | Decide primeiro *se vale a pena* dar as notas | **O modelo proposto** |

**Por quê**: todos recebem a mesma visão e as mesmas regras, e quem aplica a
jogada é o jogo, nunca a IA — então a única diferença é o jeito de decidir.

**Fala**: "Comparei cinco modelos, do mais burro ao mais caro: um que sorteia,
um de regras fixas, um que dá nota a cada posição possível — a heurística —, o
MCTS, que simula futuros, e o meu modelo, o Art3miz. Todos jogam com as mesmas
regras e a mesma visão, então a única diferença é o jeito de decidir."

---

## Slide 6 — O que eu queria provar, e o jogo é justo? (0:45)

**Na tela**:

**Dois modos de jogo**:
- **Autoconfronto**: três cópias da mesma IA — mostra custo e estilo
- **Confronto direto**: IAs diferentes na mesma partida — mostra quem vence quem

**Hipótese**:
1. **Eficiência**: o Art3miz gasta bem menos que a heurística **sem jogar pior**,
   nos dois modos
2. **Superioridade**: o Art3miz vence mais no confronto direto

**Jogo justo**: com três cópias da mesma IA, cada cor venceu cerca de ⅓
(p entre 0,37 e 0,52 → nenhum viés)

**Por quê**: em autoconfronto, qualquer IA vence ~⅓ por simetria — por isso a
hipótese exige os dois modos. E antes de comparar IAs, era preciso provar que o
próprio jogo não favorece ninguém.

**Fala**: "Testei de dois jeitos: três cópias da mesma IA, o autoconfronto, e
IAs diferentes na mesma partida, o confronto direto. Minha hipótese era que o
Art3miz gastaria bem menos que a heurística sem jogar pior, nos dois modos, e que
venceria mais no confronto direto. Antes disso, provei que o jogo é justo: com
três cópias da mesma IA, cada cor venceu cerca de um terço, e o teste estatístico
não achou viés."

---

## Slide 7 — A primeira ideia, e por que ela falhou (1:15)

**Na tela**:

**Nota(posição) = Valor − λ × Custo de avaliá-la** (λ = "preço" de cada operação)

Resultado: **nenhuma economia** (1.287–1.308 operações contra 1.298 sem a
fórmula).

**Por quê falhou**:
1. Para calcular a nota, a posição **já foi avaliada** — o gasto já aconteceu.
2. Toda posição custa praticamente o mesmo. Subtrair o mesmo valor de todas não
   muda qual é a maior: 0,9 / 0,7 / 0,4 menos 0,1 → 0,8 / 0,6 / 0,3.
3. O custo nem está ali:

| Onde está o custo da heurística | |
|---|---|
| **Busca de caminho** | **76%** |
| Verificações de visão | 12% |
| Avaliação das posições | 12% |

**Fala**: "A primeira ideia foi a óbvia: descontar da nota de cada posição o
custo de avaliá-la. Implementei, testei e não economizou nada. Por três motivos.
Primeiro, quando eu calculo a nota, já paguei para avaliar. Segundo, toda posição
custa quase o mesmo; se eu tiro o mesmo valor de todas, a maior continua sendo a
maior. E terceiro, medindo, descobri que 76% do custo nem está na avaliação: está
em calcular por onde andar. Esse é o primeiro resultado do trabalho: essa fórmula
só funciona quando as opções custam diferente, o que não acontece aqui."

---

## Slide 8 — O modelo proposto: Art3miz 0.1 (1:30)

**Na tela** — fluxograma (Figura 1 da monografia) e:

**Pensa a fundo só se: ValorEmJogo − λ × CustoEstimado > 0**

- **ValorEmJogo** = nº de inimigos à vista × (proximidade + vida já perdida)
- **CustoEstimado** = ~25 posições a avaliar × custo de cada uma
- Se pensa → avalia todas as posições, como a heurística
- Se não → **passo guloso**: anda direto ao objetivo, olhando só o próprio
  caminho (**3 a 6 operações em vez de ~25**)

Exemplo (λ = 0,005, vida cheia, 1 inimigo): pensa se ele está a até 3 casas;
sem inimigo à vista, nunca pensa.

**Por quê de cada parte**:
- **Decidir se pensa**, e não penalizar cada posição: é onde o custo pode
  realmente ser evitado — antes de gastar (princípio do metarraciocínio, Russell e
  Wefald, 1991).
- **Inimigos, proximidade e vida perdida**: são o que torna um turno perigoso;
  sem inimigo à vista, não há decisão tática a tomar.
- **Passo guloso**: ataca a busca de caminho, onde estão os 76% do custo.
- **λ = 0,005**: calibrado nos 200 mapas de ajuste; λ maiores economizam mais sem
  diferença mensurável de vitórias, então λ é uma escolha de orçamento.

**Fala**: "Se o custo não diferencia as posições, ele diferencia as maneiras de
decidir. O Art3miz pergunta, a cada turno: vale a pena pensar agora? Ele compara
o que está em jogo — quantos inimigos vê, quão perto estão, quanta vida ele já
perdeu — com o custo de pensar. Se compensa, avalia todas as posições, como a
heurística. Se não, anda direto para o objetivo olhando só o próprio caminho, o
que chamo de passo guloso: de 3 a 6 operações, em vez de 25. Então ele tem dois
jeitos de economizar: decidir quando pensar, e andar barato. Essa ideia de pensar
sobre o próprio pensar se chama metarraciocínio."

---

## Slide 9 — A nota composta (0:45)

**Na tela**:

| Componente | Peso | Por que esse peso |
|---|---|---|
| Vitória | 30% | O objetivo do jogo; o maior peso, mas não o único |
| Dano causado ÷ recebido | 20% | Mostra se a IA domina a troca de tiros |
| Uso de cobertura | 20% | Mostra se a IA usa o terreno |
| Rapidez (empate conta como o pior caso) | 20% | Sobreviver sem decidir a partida não é jogar bem |
| Custo | 10% | É a dimensão da pesquisa, mas não deve dominar a nota |

Cada termo vai de 0 a 1 antes de somar.

**Por quê**: a taxa de vitória sozinha não separa os modelos em autoconfronto
(todos ficam em ~⅓). Os pesos são escolha minha — por isso testei 10.000
combinações aleatórias: o Art3miz ficou em 1º em todas.

**Fala**: "Para medir jogar bem além de vencer, criei uma nota de zero a um:
vitória pesa 30%, dano, cobertura e rapidez 20% cada, e custo 10%. Os pesos são
escolha minha, então testei 10 mil combinações aleatórias de pesos, e o
resultado não mudou em nenhuma."

---

## Slide 10 — Resultado 1: autoconfronto (1:00)

**Na tela**:

| Modelo | Vitórias | Empates | Custo por partida | Nota |
|---|---|---|---|---|
| Aleatória | 0,000 | 100% | 2.323 | 0,147 |
| MCTS | 0,313 | 6,0% | 2.301 | 0,435 |
| Heurística | 0,295 | 11,6% | 777 | 0,438 |
| Reativa | 0,312 | 6,5% | 437 | 0,473 |
| **Art3miz 0.1** | **0,314** | **5,7%** | **379** | **0,497** |

**Maior nota e menor custo: 51% menos que a heurística.** A diferença de nota é
estatisticamente real contra todos.

**Por quê essa leitura**: as vitórias são iguais por simetria, então o que separa
os modelos é o custo e o estilo. Ressalva: por *decisão*, o Art3miz gasta um
pouco mais que a reativa (22,3 contra 19,9); ele sai mais barato por partida
porque termina as partidas antes.

**Fala**: "Primeiro resultado, com três cópias de cada IA, mil partidas cada:
todas que funcionam vencem cerca de um terço — é a simetria. O que as separa é o
custo. O Art3miz tem a maior nota e o menor custo, metade do da heurística, e
empata menos. Uma ressalva honesta: ele é mais barato por partida porque termina
as partidas antes, não porque cada decisão seja mais barata que a da reativa."

---

## Slide 11 — Resultado 2: confronto direto (1:00)

**Na tela**:

| Na mesma partida | Art3miz 0.1 | Heurística | Reativa |
|---|---|---|---|
| Vitórias | **0,225** | 0,339 | 0,330 |
| Custo por partida | 510 | 719 | 484 |

- O Art3miz **vence menos** que as duas (p < 0,001)
- Gasta menos que a heurística, mas **não** menos que a reativa (p = 0,082)
- **Perde porque recebe mais dano** (87,4 contra ~76 por partida), não porque ataca
  menos (causa o mesmo dano)
- Testei pensar sempre, corrigir um defeito de mira e trocar os pesos: **nenhum
  mudou o resultado**

**Por quê isso importa**: em autoconfronto a vitória é garantida pela simetria;
**este é o teste de verdade da hipótese** — e ela não passa.

**Fala**: "Segundo resultado: as três IAs na mesma partida. Aqui o Art3miz vence
menos que as duas, e não gasta menos que a reativa. Ele causa o mesmo dano, mas
recebe mais. Testei as explicações possíveis — fazer ele pensar sempre, corrigir
um defeito de mira que encontrei, trocar os pesos — e nenhuma mudou o resultado.
Como no autoconfronto a vitória é garantida pela simetria, este é o teste de
verdade da hipótese. E ela não passa."

---

## Slide 12 — Resultado 3: de onde vem a economia (1:00)

**Na tela** — desligando uma parte de cada vez (autoconfronto):

| Modelo | Custo | Nota |
|---|---|---|
| Heurística | 777 | 0,438 |
| Art3miz pensando sempre (só o passo guloso) | 456 | 0,483 |
| Art3miz 0.1 completo | 379 | 0,497 |
| **Reativa + passo guloso** | **150** | **0,505** |

- **81% da economia vem do passo guloso**; 19% vem de decidir quando pensar
- A reativa com passo guloso fica **sem diferença detectável** na nota, com **60%
  menos** operações

**Por quê fazer isso**: o Art3miz tem dois mecanismos; sem desligar um de cada
vez, não dá para saber qual economiza.

**Fala**: "Terceiro resultado. Como o Art3miz tem dois mecanismos, desliguei um
de cada vez. 81% da economia vem do passo guloso, o jeito barato de andar; só 19%
vem de decidir quando pensar. E quando dei o mesmo passo guloso para a IA de
regras fixas, ela ficou tão boa quanto o Art3miz, gastando 60% menos. O andar
barato é o que importa, e ele funciona em outro modelo também."

---

## Slide 13 — O que deu errado, e o que eu fiz (1:00)

**Na tela**:

| O que deu errado | O que eu fiz |
|---|---|
| A primeira fórmula não economizava | Expliquei por quê e reformulei |
| A nota composta somava sem normalizar: o custo pesava ~0,0002 em vez de 10% | Normalizei com os mesmos pesos e recalculei dos dados guardados |
| A Banca 5 mostrou números de uma versão sem o sensor | Refiz tudo na versão oficial |
| A calibração de λ foi feita antes do sensor | Recalibrei |
| Defeito de mira no passo guloso (~1% dos tiros) | Corrigi numa variante: nada mudou |
| Os pesos do Art3miz vieram dos mapas de avaliação | Rodei com pesos-padrão: nada mudou |
| O Art3miz perde no confronto direto | Localizei a origem provável (passo guloso); o mecanismo exato ficou em aberto |

**Por quê mostrar**: cada erro foi encontrado nos próprios dados e corrigido com
dados — é isso que permite confiar no resto.

**Fala**: "Quero ser direto sobre o que deu errado. A primeira fórmula não
funcionou. A nota composta, na primeira versão, praticamente ignorava o custo,
porque eu somava grandezas em escalas diferentes; corrigi mantendo os mesmos
pesos. Os números da Banca 5 eram de uma versão antiga do jogo; refiz tudo.
Achei um defeito de mira e um risco nos pesos; testei os dois e nada mudou. E o
Art3miz perde no confronto direto: sei que vem do passo guloso, mas não descobri
o mecanismo exato."

---

## Slide 14 — Conclusões (1:00)

**Na tela**:

**A hipótese**:
- **Eficiência**: confirmada só no autoconfronto
- **Superioridade**: não confirmada

**O que a pesquisa encontrou**:
1. **O custo de decidir está em calcular por onde andar** (76%), não em avaliar
   as jogadas — por isso penalizar cada jogada não economiza.
2. **A nota medida num cenário não prevê o outro**: o passo guloso sobe a nota no
   autoconfronto (0,438 → 0,483) e derruba as vitórias no confronto direto
   (0,315 → 0,233).
3. **Regras iguais para todos não são neutras**: o sensor ajudou mais quem menos
   pensa — o custo da reativa caiu 50%, o da heurística 37%.

**Fala**: "Concluindo. A hipótese de eficiência se confirma só no autoconfronto,
e a de superioridade não se confirma. Mas a pesquisa encontrou três coisas: que o
custo de decidir está em calcular por onde andar, e por isso a ideia óbvia não
funciona; que uma nota medida num cenário não prevê o desempenho no outro; e que
uma regra igual para todos, como o sensor, pode favorecer um estilo de IA. O
Art3miz foi o modelo de teste: foi desmontando a economia dele que eu achei o que
importa."

---

## Slide 15 — Encerramento (0:20)

**Na tela**:

> O trabalho não mostra que o Art3miz 0.1 é o melhor jogador. Mostra que o
> equilíbrio entre qualidade e custo de decidir é **mensurável**, e que a economia
> depende de **onde** o custo está.

`github.com/madeiragab/tcc-simulador-ia` — código, dados e demonstração no
navegador.

**Fala**: "Tudo está público: o código, os dados e uma demonstração que roda no
navegador. Obrigado."

---

# Slides de reserva — só se a banca perguntar

## R1 — Como a heurística dá a nota e como aprende

**Nota = 0,1 × Vida + 0,3 × Cobertura + 0,5 × Proximidade − 0,2 × Risco + Movimentação**

| Termo | Cálculo | Peso | Por quê |
|---|---|---|---|
| Vida | fração da vida restante | 0,1 | Ajusta o comportamento ao próprio estado |
| Cobertura | 0 / 0,5 leve / 1 pesada | 0,3 | Reduz dano recebido |
| Proximidade | 1 ÷ distância ao inimigo mais próximo | 0,5 | Sem se aproximar não há como vencer |
| Risco | fração dos inimigos visíveis que veem a posição | −0,2 | Evita posições expostas |
| Movimentação | +0,2 por casa andada; −0,2 se já esteve lá | fixo | Impede ficar parado entrincheirado |

Exemplo: andou 3 casas, cobertura pesada, inimigo a 4 casas, 1 de 2 inimigos
vendo, vida cheia → 0,1 + 0,3 + 0,125 − 0,1 + 0,6 = **1,025**.

**Aprendizado (subida de encosta)**: +3 por vitória, −1 por empate, −3 por
derrota. Joga 25 partidas com um conjunto de pesos; se a média superar a melhor,
adota. Depois testa uma variação de ±0,05. O empate é penalizado porque
sobreviver sem decidir não é eficácia.

Pesos iniciais do Art3miz (0,092 / 0,307 / 0,495 / −0,228): herdados desse
aprendizado. Trocados pelos padrão → 0,223 contra 0,225 de vitórias, sem
diferença.

## R2 — As fórmulas do Art3miz, com contas

- **ValorEmJogo = n × (1 ÷ distância mínima + fração da vida perdida)**
- **CustoEstimado = 25 × (n + 1)** (≈25 posições; cada uma custa uma verificação
  de visão por inimigo + a avaliação)
- **Pensa se ValorEmJogo − 0,005 × CustoEstimado > 0**

| Situação (vida cheia) | Conta | Pensa? |
|---|---|---|
| 1 inimigo a 3 casas | 1/3 = 0,333 > 0,005 × 50 = 0,25 | Sim |
| 1 inimigo a 4 casas | 1/4 = 0,25, não é > 0,25 | Não |
| 2 inimigos | 2/d > 0,005 × 75 = 0,375 → d ≤ 5 | Até 5 casas |
| Nenhum inimigo à vista | n = 0 | Nunca |

Passo guloso: 3 a 6 operações contra ~25. Duas exceções: caçar um lugar onde um
inimigo já foi visto usa a busca completa; se o caminho barato trava, paga-se a
busca completa.

Ressalva: o ValorEmJogo mede o quanto a situação é perigosa, não o quanto pensar
mudaria a decisão (que é o que a teoria pede). É uma aproximação barata.

## R3 — Calibração de λ (200 mapas de ajuste, Art3miz contra duas reativas)

| λ | Vitórias | IC 95% | Custo |
|---|---|---|---|
| 0 | 0,265 | [0,209; 0,330] | 505 |
| 0,005 (adotado) | 0,275 | [0,218; 0,341] | 458 |
| 0,01 | 0,270 | [0,213; 0,335] | 408 |
| 0,02 | 0,260 | [0,204; 0,325] | 367 |
| 0,05 | 0,250 | [0,195; 0,314] | 269 |

O custo cai sempre; as faixas de vitória se sobrepõem em todos → nenhuma diferença
distinguível. λ = 0,005 foi mantido para comparar com a campanha original.

## R4 — A nota composta, com a conta

| Métrica | Como é calculada | Normalização |
|---|---|---|
| Vitória (WR) | vitórias ÷ partidas | já está de 0 a 1 |
| Dano (DR) | dano causado ÷ max(dano recebido, 1) | DR ÷ (1 + DR) |
| Cobertura (CU) | fração dos turnos terminados com cobertura ao lado | já está de 0 a 1 |
| Rapidez (TTV) | média de turnos das vitórias; empate = 100 | (100 − TTV) ÷ 100 |
| Custo | média de operações por partida | 1.000 ÷ (1.000 + custo) |

Art3miz em autoconfronto: 0,30 × 0,314 + 0,20 × (5,18 ÷ 6,18) + 0,20 × 0,104 +
0,20 × 0,707 + 0,10 × (1.000 ÷ 1.379) = 0,094 + 0,168 + 0,021 + 0,141 + 0,073 ≈
**0,497**.

Sem normalizar, o termo de custo contribuía ~0,0002 — uns quatro mil vezes menos
que os 10% pretendidos.

## R5 — Testes estatísticos

| Pergunta | Teste | Resultado-chave |
|---|---|---|
| O jogo é justo? | Qui-quadrado | Reativa: 306/328/301 → χ² = 1,32, p = 0,52 |
| A vence mais que B? | Binomial (só partidas que A ou B venceu) + correção de Holm | Heurística × Art3miz: 339 de 564 → p < 0,001 |
| Heurística vence mais que reativa? | Binomial + Holm | p = 0,757 → não |
| A gasta menos que B? | t pareado (mapa a mapa) | Art3miz × heurística: −208,5; p < 0,001 |
| Nota maior? | Bootstrap pareado (2.000 sorteios de sementes) | Art3miz − heurística: 0,059 [0,047; 0,071] |
| Uma variante mudou algo? | McNemar (mesmas sementes) | Pensar sempre: +21/−13 partidas, p = 0,229 |

Holm: com várias comparações juntas, o menor p-valor é multiplicado por 3, o
seguinte por 2 e o último por 1 — para não achar diferença por acaso.

## R6 — Por que o Art3miz perde (detalhe)

| No confronto direto | Art3miz | Heurística | Reativa |
|---|---|---|---|
| Dano causado | 82,9 | 75,5 | 82,0 |
| Dano recebido | 87,4 | 76,3 | 76,8 |
| Eliminado em | 68,7% | 57,0% | 58,2% |

| Variante (mesmos 1.000 mapas) | Vitórias | p (McNemar) |
|---|---|---|
| Original | 0,225 | — |
| Pensa sempre que vê inimigo (λ = 0) | 0,233 | 0,229 |
| Mira corrigida | 0,225 | 1,000 |
| Mira corrigida + pensar quando exposto | 0,230 | 0,383 |
| Pesos-padrão | 0,223 | 0,500 |

O Art3miz pensando sempre difere da heurística quase só no passo guloso, e vence
0,233 contra 0,315 dela (p = 0,001) → o passo guloso é a origem provável. Mas ele
termina exposto 27,4% dos turnos, quase como a reativa (26,2%), que não perde — o
mecanismo ficou em aberto.

## R7 — MCTS e tamanho do mapa

| Confronto direto | MCTS | Heurística | Art3miz |
|---|---|---|---|
| Vitórias | 0,379 | 0,292 | 0,236 |
| Custo | 2.794,5 | 680,8 | 471,0 |

Cada vitória a mais: Art3miz → heurística ≈ 3.750 operações; heurística → MCTS ≈
24.300. O retorno de pensar mais cai rápido.

| Mapa | Economia do Art3miz sobre a heurística |
|---|---|
| 25 × 25 | 16% |
| 40 × 40 | 29% |
| 60 × 60 | 49% |

Mapa maior → mais turnos sem contato → mais passo guloso. Em 25 × 25, a reativa é
mais barata e vence mais.

## R8 — Os resultados dependem das minhas escolhas?

- **Pesos da nota**: 1º lugar do Art3miz com pesos iguais, ênfase em vitória, em
  economia, sem o termo de custo, ±50% em cada peso e 10.000 combinações
  aleatórias. Só empata com o MCTS se 100% do peso for vitória.
- **Peso das operações**: se uma verificação de visão valer 8 casas examinadas, a
  parte do passo guloso cai de 81% para 50%, e a economia sobre a heurística de
  51% para ~32%. Diminui, mas não some.
- **Reprodutibilidade**: o confronto direto, rodado de novo, bateu linha a linha.

## R9 — Coleta de dados e limitações

Arquivos de cada lote: `manifest.txt` (todas as condições), `partidas.csv` (uma
linha por jogador por partida), `resumo.csv` (médias e nota), `aprendizado.csv`
(cada ajuste de pesos), `turnos.csv` (opcional, turno a turno). 28.400 partidas:
11.000 oficiais + 17.400 complementares (6.000 delas são reexecuções idênticas
para gravar turno a turno). Estatística feita no simulador e conferida em Python.

Limitações: cada operação vale 1; custo médio, não o pior caso; sempre três
agentes e um gênero de jogo; MCTS simplificado (inimigos parados nas simulações);
uma trajetória de aprendizado por lote.

---

## Perguntas prováveis da banca

**"Então o Art3miz falhou?"** Como jogador competitivo, sim, e eu mostro isso.
Como instrumento de pesquisa, não: foi desmontando a economia dele que descobri
que ela vem do passo guloso e que a nota em autoconfronto não prevê o confronto
direto. → R6

**"Se a reativa com passo guloso é tão boa, para que o Art3miz?"** Ela só existe
porque o Art3miz foi desmontado. A conclusão honesta é que o mecanismo que
importa é o andar barato, e ele é transferível.

**"Por que mudou a fórmula no meio?"** Porque medi que a original não fazia nada
e mostrei por quê. → slide 7

**"De onde vieram os pesos?"** Heurística: R1. Nota composta: escolha minha,
testada contra 10.000 alternativas → R8.

**"A correção da nota não favoreceu seu modelo?"** Mudou só a escala; os pesos são
os do projeto, e o Art3miz lidera até sem o termo de custo. → R4, R8

**"E o sobreajuste?"** 200 mapas para ajustar, 1.000 para medir; os pesos herdados
foram testados e descartados. → R1, R3

**"O custo em operações não é artificial?"** É uma simplificação assumida e
quantificada. → R8

**"Por que os números mudaram desde a Banca 5?"** A Banca 5 usou, por engano, uma
campanha anterior ao sensor (inclusive o p = 0,034). Na versão oficial, a
heurística não vence mais que a reativa (p = 0,757). Onde está o custo não mudou:
84% de busca de caminho sem sensor, 76% com.

**"Qual a aplicação prática?"** Qualquer sistema com orçamento de processamento:
IA de jogos, robótica embarcada, simulações grandes. O passo guloso é um "nível
de detalhe" aplicado ao deslocamento.
