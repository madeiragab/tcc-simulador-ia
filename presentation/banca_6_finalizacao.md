# Banca Final — Roteiro de Apresentação (15 minutos)

**Simulador Tático para Avaliação de Inteligência Artificial: equilíbrio entre
qualidade estratégica e custo computacional na tomada de decisão de agentes
autônomos**

Gabriel Madeira Lourenço Silva · Orientador: Prof. Me. Ricardo Martins ·
Coorientador: Diego Penha · Ciência da Computação — IFSULDEMINAS, Câmpus Muzambinho

---

## Como usar este roteiro

- **16 slides principais, uma ideia por slide.** Os tempos ao lado de cada slide
  são o orçamento máximo (12:55 no total, sobra margem para os 15 minutos).
  Ensaie com cronômetro.
- Cada slide tem: **Na tela** (o que aparece), **Por quê** (a linha de
  justificativa que está no próprio slide), **Fala** (o texto para falar — é o
  mesmo das anotações do apresentador no .pptx) e, quando cabe, **Se
  perguntarem** (números e detalhes que *não* estão na tela).
- **Slides de reserva** (R1 a R9), depois do "Obrigado": contas detalhadas,
  fórmulas, tabelas completas e testes estatísticos. Não são apresentados; ficam
  prontos para abrir quando a banca perguntar.
- **Se estourar o tempo no ensaio**, corte nesta ordem: a fala do slide 6 (deixe
  só a tela), depois o slide 13 inteiro (vira reserva).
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

## Slide 2 — Duas IAs vencem igual. Qual é a melhor? (0:45)

**Na tela**: dois cartões — IA A e IA B, ambas "vence 31%"; uma gasta **379**
operações para decidir, a outra **2.301**. Faixa: "Pergunta: como medir se uma IA
decide bem — e quanto ela gasta para decidir?"

**Por quê**: em jogos, cada personagem tem uma fração de milissegundo para
decidir. Processamento é orçamento.

**Fala**: "Uma IA de jogo costuma ser julgada só pela taxa de vitória. Só que
duas IAs podem vencer igual e uma gastar seis vezes mais processamento que a
outra — esse exemplo é real, é do meu trabalho. Então a minha pergunta foi: como
medir a qualidade de uma decisão levando em conta, ao mesmo tempo, o quanto ela
vale e o quanto custa produzi-la?"

**Se perguntarem**: IA A é o Art3miz 0.1 (379), IA B é o MCTS (2.301), ambas em
autoconfronto.

---

## Slide 3 — Construí um jogo para colocar as IAs para lutar (1:00)

**Na tela**: desenho do mapa (paredes, coberturas, 3 jogadores, o leque de visão
e um tiro) e três itens: **3 IAs, todos contra todos** · **Cada uma vê pouco**
(como uma lanterna) · **Sem sorte** (o tiro sempre acerta).

**Fala**: "Para isso, construí um jogo do zero, no motor Godot. É um combate por
turnos num mapa quadriculado, com três jogadores controlados por IA. Cada um só
enxerga um leque à frente, como uma lanterna — porque uma IA que vê tudo não se
parece com nenhum problema real. E não existe sorte: o tiro sempre acerta e o dano
é fixo. Então, se uma IA vence mais, não foi azar."

**Se perguntarem** (regras e o porquê de cada uma):

| Regra | Por quê |
|---|---|
| Jogo novo, feito no Godot | Controle total sobre regras e medição; um jogo pronto não deixaria medir o custo |
| Mapa 40 × 40, paredes e coberturas | Partidas longas o bastante para manobrar e curtas o bastante para rodar 1.000 seguidas |
| 3 agentes, todos contra todos | Mais de dois jogadores torna a decisão menos óbvia que um duelo |
| Visão de 120°, até 8 casas, parede bloqueia | Uma IA que vê tudo aprende comportamentos irreais |
| Sensor: direção e distância aproximadas do inimigo mais próximo | Sem ele, os agentes se perdiam e até 39% das partidas empatavam |
| Tiro só em linha reta; cobertura só protege do lado de quem atira | Sem isso, qualquer ângulo contornaria a cobertura |
| Dano fixo: 30, ou 20/10 atrás de cobertura; tiro sempre acerta | Sem sorte no combate, a diferença entre IAs não é azar |
| Empate no turno 100 | Impede perseguições infinitas |

---

## Slide 4 — Medi o "custo de pensar" contando operações (0:45)

**Na tela**: "Cada vez que a IA…" → três cartões: **verifica se enxerga algo** ·
**examina uma casa para achar o caminho** · **dá nota a uma posição** → "…conta 1
operação. Custo = total de operações."

**Por quê**: segundos dependem do computador. Operações dão o mesmo número em
qualquer máquina.

**Fala**: "Para medir o custo de pensar, eu não uso segundos, porque segundos
dependem do computador. Eu conto operações: cada vez que a IA verifica se enxerga
algo, cada casa que ela examina para descobrir por onde andar, e cada posição que
ela avalia. Esse número é o mesmo em qualquer computador."

**Se perguntarem**: Custo = N_LOS + N_nós + N_ações. O medidor só fica ligado
enquanto a IA decide — mede o custo de *pensar*, não de executar a jogada. O custo
é gravado separado por tipo, e é isso que permitiu descobrir *onde* ele está
(slide 8).

---

## Slide 5 — Como os dados foram coletados (0:45)

**Na tela**: semente → partida → planilha → estatística; **28.400** partidas
jogadas.

**Por quê**: todas as IAs jogam exatamente os mesmos mapas, então a diferença
entre elas não é sorte de mapa.

**Fala**: "Cada mapa nasce de um número, a semente. Então todas as IAs jogam
exatamente os mesmos mapas. Cada partida vira uma linha numa planilha, e no fim
aplico testes estatísticos para saber se as diferenças são reais. Foram 28 mil e
400 partidas."

**Se perguntarem**: 200 sementes para calibrar e 1.000 diferentes para avaliar —
nunca se misturam, para não "decorar a prova". As partidas rodam sem gráficos;
cada lote grava uma pasta com todas as condições e uma linha por jogador por
partida (CSV). 11.000 partidas oficiais + 17.400 complementares.

---

## Slide 6 — Cinco IAs comparadas (0:45)

**Na tela**: cinco cartões, da mais simples e barata à mais elaborada e cara —
**Aleatória** (sorteia) · **Reativa** (regras fixas) · **Heurística** (dá nota a
cada posição e escolhe a melhor) · **MCTS** (simula vários futuros) · **Art3miz
0.1** (decide se vale a pena pensar — "meu modelo").

**Por quê**: todas jogam com as mesmas regras. A única diferença é o jeito de
decidir.

**Fala**: "Comparei cinco IAs, da mais simples à mais cara: uma que sorteia, uma
de regras fixas, uma que dá nota a cada posição — a heurística —, uma que simula
futuros, o MCTS, e a minha, o Art3miz. Todas jogam com as mesmas regras, então a
única diferença é o jeito de decidir."

**Se perguntarem** (por que cada uma está no estudo): Aleatória é o piso; Reativa
é o jeito mais simples e barato que funciona; Heurística é o jeito clássico de
"pensar" em jogos e é o que o Art3miz tenta baratear; MCTS é o extremo caro. Quem
aplica a jogada é sempre o jogo, nunca a IA.

---

## Slide 7 — O que eu queria provar (0:50)

**Na tela**: hipótese **1 — Eficiência** (o Art3miz gasta bem menos que a
heurística, sem jogar pior) e **2 — Superioridade** (vence mais quando enfrenta as
outras). Testei de dois jeitos: **Contra cópias** (3 cópias da mesma IA: mostra
quanto cada uma gasta) e **Confronto direto** (IAs diferentes na mesma partida:
mostra quem vence).

**Por quê**: contra cópias, qualquer IA vence 1 de cada 3 por simetria. Por isso o
confronto direto é necessário.

**Fala**: "Minha hipótese tinha duas partes. Primeiro, que o Art3miz gastaria bem
menos que a heurística sem jogar pior. Segundo, que ele venceria mais quando
enfrentasse as outras. Testei de dois jeitos: três cópias da mesma IA jogando
entre si, e IAs diferentes na mesma partida. Antes disso, provei que o jogo é
justo: com três cópias iguais, cada cor venceu cerca de um terço."

**Se perguntarem**: "contra cópias" = autoconfronto. Jogo justo: p entre 0,37 e
0,52 no teste de viés por cor — nenhum viés.

---

## Slide 8 — A primeira ideia não economizou nada (1:00)

**Na tela**: **A ideia**: descontar da nota de cada jogada o custo de avaliá-la.
**O resultado**: gastou o mesmo que antes (~1.300 operações por partida). Rosca
"Onde está o custo de decidir": achar o caminho **76%**, visão 12%, dar notas 12%.

**Por quê** (na faixa): 76% do custo está em calcular por onde andar. A ideia só
mexia nos 12% de dar notas.

**Fala**: "A primeira ideia foi a óbvia: descontar da nota de cada jogada o custo
de avaliá-la. Não economizou nada. O motivo principal: medindo, descobri que 76%
do custo nem está em avaliar jogadas — está em calcular por onde andar. A fórmula
mexia só numa parte pequena. Esse é o primeiro resultado do trabalho."

**Se perguntarem** (a fórmula e os três motivos): Nota(posição) = Valor − λ ×
Custo de avaliá-la; deu 1.287–1.308 operações contra 1.298 sem a fórmula.
(1) Para calcular a nota, a posição já foi avaliada — o gasto já aconteceu.
(2) Toda posição custa quase o mesmo; subtrair o mesmo valor de todas não muda qual
é a maior (0,9 / 0,7 / 0,4 menos 0,1 → 0,8 / 0,6 / 0,3). (3) O custo está na busca
de caminho (76%).

---

## Slide 9 — Art3miz: antes de pensar, decide se vale a pena (1:15)

**Na tela**: losango "Tem inimigo perto ou estou ferido?" → **SIM: Pensa a
fundo** (dá nota a todas as posições, ~25 operações) · **NÃO: Passo guloso** (anda
direto para o objetivo, só 3 a 6 operações).

**Por quê**: o custo só pode ser evitado antes de gastar. Pensar sobre o próprio
pensar se chama metarraciocínio.

**Fala**: "Então mudei a pergunta. O Art3miz pergunta, a cada turno: vale a pena
pensar agora? Se tem inimigo perto, ou se ele está ferido, vale: ele avalia todas
as posições, como a heurística. Se não, ele só anda direto para o objetivo,
olhando o próprio caminho — o que chamo de passo guloso. São de 3 a 6 operações em
vez de 25. Essa ideia de pensar sobre o próprio pensar se chama metarraciocínio."

**Se perguntarem** (a regra exata, slide R2): pensa a fundo só se
**ValorEmJogo − λ × CustoEstimado > 0**, com ValorEmJogo = n × (1/max(d_min, 1) +
vida perdida), CustoEstimado = 25 × (n + 1), λ = 0,005 (n = inimigos à vista).
Exemplo: vida cheia, 1 inimigo → pensa se ele está a até 3 casas; sem inimigo à
vista, nunca pensa. λ foi calibrado nos 200 mapas de ajuste; λ maiores economizam
mais sem diferença mensurável de vitórias, então λ é uma escolha de orçamento.
Origem: Russell e Wefald (1991). O passo guloso ataca justamente a busca de
caminho, onde estão os 76%.

---

## Slide 10 — Como medi "jogar bem": uma nota de 0 a 1 (0:45)

**Na tela**: rosca dos pesos e cinco linhas — **30% Vitória** (ganhou a
partida?) · **20% Dano** (acertou mais do que levou?) · **20% Cobertura** (usou o
terreno?) · **20% Rapidez** (decidiu a partida cedo?) · **10% Custo** (gastou pouco
para decidir?).

**Por quê**: os pesos são escolha minha — então testei 10.000 combinações
diferentes. O resultado não mudou em nenhuma.

**Fala**: "Para medir jogar bem além de vencer, criei uma nota de zero a um:
vitória pesa 30%, dano, cobertura e rapidez 20% cada, e custo 10%. Os pesos são
escolha minha, então testei 10 mil combinações diferentes de pesos, e o resultado
não mudou em nenhuma."

**Se perguntarem** (fórmula, slide R4): StrategicScore = 0,30·WR +
0,20·DR/(1+DR) + 0,20·CU + 0,20·(100−TTV)/100 + 0,10·1000/(1000+C). Cada termo vai
de 0 a 1 antes de somar; empate conta como o pior caso de rapidez. Vitória tem o
maior peso, mas não o único, porque em autoconfronto todas ficam em ~⅓; custo pesa
10% para ser considerado sem dominar a nota. Nas 10.000 combinações aleatórias o
Art3miz ficou em 1º em todas.

---

## Slide 11 — Resultado 1: contra cópias, o Art3miz gasta menos (0:50)

**Na tela**: gráfico "Operações gastas por partida" (Aleatória 2.323 · MCTS
2.301 · Heurística 777 · Reativa 437 · **Art3miz 379**); **−51%** de custo em
relação à heurística; **0,497**, a maior nota das cinco. Faixa: "Todas vencem
cerca de 1 em cada 3. O que separa as IAs é quanto gastam."

**Fala**: "Primeiro resultado, com três cópias de cada IA. Todas vencem cerca de
um terço — é a simetria. O que as separa é o custo. O Art3miz tem a maior nota e
gasta metade da heurística."

**Se perguntarem** (tabela completa):

| Modelo | Vitórias | Empates | Custo por partida | Nota |
|---|---|---|---|---|
| Aleatória | 0,000 | 100% | 2.323 | 0,147 |
| MCTS | 0,313 | 6,0% | 2.301 | 0,435 |
| Heurística | 0,295 | 11,6% | 777 | 0,438 |
| Reativa | 0,312 | 6,5% | 437 | 0,473 |
| **Art3miz 0.1** | **0,314** | **5,7%** | **379** | **0,497** |

A diferença de nota é estatisticamente real contra todos. Ressalva honesta: por
*decisão*, o Art3miz gasta um pouco mais que a reativa (22,3 contra 19,9); ele sai
mais barato por partida porque termina as partidas antes.

---

## Slide 12 — Resultado 2: na mesma partida, o Art3miz perde (1:00)

**Na tela**: gráfico "Partidas vencidas (%)": **Art3miz 23** · Heurística 34 ·
Reativa 33. **Recebe mais dano** (ataca igual às outras, mas apanha mais: 87
contra 76 por partida). **Tentei consertar 4 vezes** (pensar sempre, corrigir a
mira, trocar os pesos… nada mudou). Faixa: "Este era o teste de verdade da
hipótese — e ela não passou."

**Fala**: "Segundo resultado: as três IAs na mesma partida. Aqui o Art3miz vence
menos. Ele ataca tanto quanto as outras, mas recebe mais dano. Tentei consertar de
quatro jeitos e nenhum mudou o resultado. Como contra cópias de si mesmo a vitória
é garantida pela simetria, este é o teste de verdade. E a hipótese não passa."

**Se perguntarem**: vitórias 0,225 contra 0,339 e 0,330 (p < 0,001). Custo 510
contra 719 (heurística) e 484 (reativa): gasta menos que a heurística, mas **não**
menos que a reativa (p = 0,082). Dano recebido 87,4 contra ~76; dano causado igual.

---

## Slide 13 — Resultado 3: a economia vem do jeito barato de andar (0:50)

**Na tela**: barra "De tudo que o Art3miz economiza": **81% passo guloso** · 19%
decidir quando pensar. Cartão: "Dei o passo guloso para a IA de regras fixas:
mesma nota do Art3miz, gastando **60% menos**."

**Por quê**: o Art3miz tem dois jeitos de economizar. Desligando um de cada vez,
dá para saber qual funciona.

**Fala**: "Terceiro resultado. O Art3miz tem dois jeitos de economizar, então
desliguei um de cada vez. 81% da economia vem do passo guloso, o jeito barato de
andar. E quando dei o passo guloso para a IA de regras fixas, ela ficou tão boa
quanto o Art3miz, gastando 60% menos."

**Se perguntarem** (ablação em autoconfronto):

| Modelo | Custo | Nota |
|---|---|---|
| Heurística | 777 | 0,438 |
| Art3miz pensando sempre (só o passo guloso) | 456 | 0,483 |
| Art3miz 0.1 completo | 379 | 0,497 |
| **Reativa + passo guloso** | **150** | **0,505** |

"Mesma nota" = sem diferença estatisticamente detectável.

---

## Slide 14 — O que deu errado — e o que eu fiz (0:50)

**Na tela**: quatro linhas, cada uma "erro → o que fiz":
- A primeira fórmula não economizava → descobri por quê e mudei a ideia ✓
- A nota quase ignorava o custo → corrigi a conta, com os mesmos pesos ✓
- Os números da Banca 5 eram de uma versão antiga → refiz todos os resultados ✓
- O Art3miz perde no confronto direto → achei a causa provável; o mecanismo ficou
  em aberto 🔍

**Por quê**: cada erro foi achado nos próprios dados e corrigido com dados. É isso
que permite confiar no resto.

**Fala**: "Quero ser direto sobre o que deu errado. A primeira fórmula não
funcionou. A nota, na primeira versão, praticamente ignorava o custo; corrigi
mantendo os mesmos pesos. Os números da Banca 5 eram de uma versão antiga do jogo;
refiz tudo. E o Art3miz perde no confronto direto: sei que vem do passo guloso,
mas não descobri o mecanismo exato."

**Se perguntarem** (lista completa):

| O que deu errado | O que eu fiz |
|---|---|
| A primeira fórmula não economizava | Expliquei por quê e reformulei |
| A nota composta somava sem normalizar: o custo pesava ~0,0002 em vez de 10% | Normalizei com os mesmos pesos e recalculei dos dados guardados |
| A Banca 5 mostrou números de uma versão sem o sensor | Refiz tudo na versão oficial |
| A calibração de λ foi feita antes do sensor | Recalibrei |
| Defeito de mira no passo guloso (~1% dos tiros) | Corrigi numa variante: nada mudou |
| Os pesos do Art3miz vieram dos mapas de avaliação | Rodei com pesos-padrão: nada mudou |
| O Art3miz perde no confronto direto | Localizei a origem provável (passo guloso); o mecanismo exato ficou em aberto |

---

## Slide 15 — Conclusões (1:00)

**Na tela**: **Eficiência**: só contra cópias de si mesmo · **Superioridade**:
não confirmada. "O que a pesquisa descobriu": pensar custa caro é calcular o
caminho, não escolher a jogada · ir bem num teste não garante ir bem no outro ·
regras iguais para todos podem favorecer um estilo de IA. Faixa: "Foi desmontando
o Art3miz que eu achei o que importa."

**Fala**: "Concluindo. A hipótese de eficiência se confirma só contra cópias de si
mesmo, e a de superioridade não se confirma. Mas a pesquisa encontrou três coisas:
que o custo de decidir está em calcular por onde andar; que uma nota medida num
cenário não prevê o outro; e que uma regra igual para todos pode favorecer um
estilo de IA. Foi desmontando o Art3miz que eu achei o que importa."

**Se perguntarem** (números de cada achado):
1. Busca de caminho = 76% do custo da heurística — por isso penalizar cada jogada
   não economiza.
2. O passo guloso sobe a nota no autoconfronto (0,438 → 0,483) e derruba as
   vitórias no confronto direto (0,315 → 0,233).
3. O sensor ajudou mais quem menos pensa: o custo da reativa caiu 50%, o da
   heurística 37%.

---

## Slide 16 — Encerramento (0:20)

**Na tela**: "O equilíbrio entre decidir bem e gastar pouco pode ser medido — e a
economia depende de onde o custo está." · **Obrigado! Perguntas?** ·
`github.com/madeiragab/tcc-simulador-ia`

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
e mostrei por quê. → slide 8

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
