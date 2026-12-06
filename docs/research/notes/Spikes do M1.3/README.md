# Spikes do M1.3 (E0)

Criado em: 2026-12-06 · Sessão: S12 · Versão: 1.0 · Status: **concluída**: os 6 spikes têm resultado
Base: [design do M1.3](../../../design/m1-3-free-form-and-blocks.md), seção 13 (versão 1.1, com a ventilação cruzada da DEC-0180), medido no código da `main` em `2eae499`. A tarefa R da S12 mudou em `data/` só descrições, comentários e fontes, nenhum valor que o gerador ou a nota leiam, então os números valem também depois dela.
Máquina e método: i5-1335U, 8 GB, Windows 11, OR-Tools 9.15.6755, mesmo método da DEC-0149: prioridade alta e sem EcoQoS, um processo por execução, carga e memória antes de cada uma ([raw-data/load.log](raw-data/load.log)). Pedidos: casa grande e 3 quartos, semente 0, nota da calibração 2.

## Resumo

| Spike | Resposta | Decisão que destrava | Recomendação |
|---|---|---|---|
| S1 | o comprido em 4 × 8 foi mais rápido na média: −7 % na casa grande, onde foi mais lento numa das 3 sementes (+0,5 s), e −21 % nos 3 quartos. Na casa grande, a nota fica igual dentro do ruído de semente (0,923 contra 0,909, média de 3 sementes). Nos 3 quartos, com o ótimo provado nas duas malhas, fica 0,004 abaixo (0,962 contra 0,965) | malha por família | 4 × 8 para o comprido, a confirmar na repetição do S1 antes da E1 (design 12) |
| S2 | o tempo não responde: com o orçamento em lotes, ele é o mesmo para toda família. A nota do L de canto fixo (com espelho) fica dentro do ruído da de 2 recortes livres: +0,028 na casa grande, −0,012 nos 3 quartos. Os recortes livres saem fora do L de canto do fundo (U, canto da frente). Nos 3 quartos (norte à esquerda), fixar o canto perde a melhor planta em 2 de 3 sementes, e o espelho não a recupera | se a silhueta reduz a busca | L como silhueta, com um recorte num dos dois cantos do fundo escolhido pelo solver; medir essa variante na repetição do S2 |
| S3 | o U em 8 × 8 é viável com todas as janelas nos dois pedidos, em uma resolução (54 a 69 s). Sem limite de proporção, a casa grande sai com uma **fenda** de 2,0 × 9,1 m; com fundo ≤ largura, sai um pátio de 4,5 × 4,3 m | plano B (alas) na E4 | não precisa de alas para caber; acrescentar "fundo ≤ largura" ao U (7.1) |
| S4 | implantação com casa, 2 blocos e 2 áreas, na configuração reprodutível em 100 mm: a melhor solução aparece em 0,8 a 3,5 s, e a **prova** do ótimo leva de 5 a 13 s por esquema. A grade de 500 mm prova em 1,1 a 5,4 s, mas empata os 4 esquemas do comprido e põe em 1º o 2º melhor dos de 100 mm | se cabe em ~1 s por esquema | com prova, não cabe. Na E2: 100 mm, orçamento em lotes, sem exigir prova; a grade de 500 mm não ordena os esquemas; esquemas espelhados se resolvem uma vez |
| S5 | calibração 2: **nenhum** cômodo que pede janela fica sem ela (20 de 20 plantas); 3 cômodos interiores que não a pedem; **todas** as plantas são retângulos. Ventilação cruzada: sala e quartos 29/56 (52 %) nos pedidos comparáveis; nos protótipos, o U fica acima do comprido nos dois pedidos (62 % e 75 % contra 50 %). A hipótese dos cantos não se confirma | ganho real do M1.3, meta de famílias, linha de base de `cross_ventilation` | a E1 segue pela **variedade** e pela ventilação, não pela janela; meta de 3 famílias (as 4 cabem com todas as janelas nos dois pedidos) |
| S6 | a sonda de 2 lotes custa ~20 % de uma alternativa. Pelo limiar de 0,10 (7.2), ela descartaria famílias que o orçamento completo mantém: 1 na casa grande e 2 nos 3 quartos. Também não achou planta do largo nos 3 quartos | seção 6.7 | não adotar a sonda |

## Método

**Código descartável, fora de `src/`.** [raw-data/spikes.py](raw-data/spikes.py) remenda em memória o texto de `cpsat._phase` em três pontos, sem copiar o gerador:

1. malha com P colunas e Q faixas, no lugar de `MAX_LINES` nos dois eixos;
2. restrições da família depois dos recortes (design 7.1): proporção 1,15 para largo e comprido; L com um recorte num canto; U com um recorte no meio do fundo; todo recorte com lados ≥ 1,50 m e área ≥ 10 % da caixa;
3. **a face voltada para um desses recortes conta como janela.** O solver de hoje não a conta (DEC-0166), mas a nota conta (`walls.window_sides`), porque o recorte tem pelo menos 1,50 m. Sem isso, o L e o U só perderiam fachada.

Se o gerador mudar e um remendo não se aplicar, o script para com erro.

**Uma planta por família** (design 7.2). A ordem das tentativas: todas as janelas, com teto de área 1,5 e depois 2,0; se nenhuma der planta, só as janelas obrigatórias.

**Nota "orientada":** a da planta ou do espelho dela, a maior das duas, como o gerador faz (DEC-0168, [raw-data/orient.py](raw-data/orient.py)). O espelho mudou a nota de 3 das 46 execuções avaliadas: 1 de orçamento completo (L-fixo dos 3 quartos, semente 1) e 2 sondas.

A linha de base é o `bench.py` da bancada, com o gerador de hoje e K = 4.

**Cuidados com os números.**
- **Ruído de semente.** Na casa grande, toda resolução da fase 1 para no 9º lote sem provar o ótimo (FEASIBLE), então a nota depende da semente: a mesma configuração variou até 0,05 entre as sementes 0, 1 e 2. Nos 3 quartos, só o comprido prova o ótimo, e as 3 sementes dele deram a mesma planta. As outras famílias também param no orçamento: o L-fixo, por exemplo, deu outra planta na semente 1.
- **Execuções que podem ter coincidido com outras:**
  - a 1ª execução do largo da casa grande pode ter corrido junto com a suíte de outra conversa (2 processos Python antes dela). Ela foi repetida, e vale a repetição ([raw-data/s1-repeat.jsonl](raw-data/s1-repeat.jsonl)): mesma planta, 64,6 s em vez de 68,1 s. Depois disso, o `run.sh` espera não haver outro Python antes de cada execução;
  - a 1ª execução das sementes (comprido 6 × 6, casa grande, semente 1) coincidiu, por menos de 1 s, com a validação do modelo do S4, que não usa solver.
- **Carga da CPU.** A carga registrada é um instantâneo. Antes do U 8 × 8 da casa grande, ela marcou 97 %, sem outro Python, e o tempo dele (68,6 s) pode estar inflado.
- **Tempo de máquina**, pela soma dos tempos das execuções, sem a partida do processo:

  | Execução | Tempo |
  |---|---|
  | base | 7,7 min |
  | S1 (com as sementes) | 14,1 min |
  | S2 (com as sementes) | 14,1 min |
  | S3 | 4,0 min |
  | S4 (3 versões do modelo) | 5,6 min |
  | S6 | 2,7 min |

  Nenhum spike passou de 30 min.

## Linha de base (gerador de hoje, K = 4)

| Pedido | 4 alternativas | 1ª alternativa | Notas |
|---|---|---|---|
| Casa grande | 257,2 s | 57,7 s | 0,929; 0,908; 0,938; 0,926 |
| 3 quartos | 205,3 s | 48,4 s | 0,965; 0,942; 0,937; 0,924 |

As notas são idênticas às da bancada da calibração 2 (reprodutível); os tempos variam até ~6 % com a máquina.

## S1: comprido em 4 × 8 contra 6 × 6

**Pergunta:** tempo, nota e cômodos sem fachada do comprido nas duas malhas.

**Método:** família comprida (profundidade ≥ 1,15 × largura, sem recorte) nas duas malhas, sementes 0 a 2. O largo em 6 × 6 entra como comparação.

| Pedido | Malha | Notas (s0, s1, s2) | Média | Tempo médio | Sem janela | Fase 1 |
|---|---|---|---|---|---|---|
| Casa grande | 6 × 6 | 0,925; 0,878; 0,923 | 0,909 | 66,1 s | 0 | orçamento esgotado |
| Casa grande | 4 × 8 | 0,890; 0,935; 0,942 | 0,923 | 61,2 s | 0 | orçamento esgotado |
| 3 quartos | 6 × 6 | 0,965 nas 3 | 0,965 | 51,9 s | 0 | ótimo provado |
| 3 quartos | 4 × 8 | 0,962 nas 3 | 0,962 | 41,2 s | 0 | ótimo provado |
| Casa grande | largo 6 × 6 | 0,901 | | 64,6 s | 0 | orçamento esgotado |
| 3 quartos | largo 6 × 6 | 0,934 | | 53,7 s | 0 | orçamento esgotado |

- **Tempo:**
  - na casa grande, o 4 × 8 foi mais rápido em 2 das 3 sementes e mais lento na semente 2 (64,0 s contra 63,5 s). A diferença média, −7 %, é pouco maior que a variação entre execuções;
  - nos 3 quartos, o 4 × 8 foi mais rápido nas 3 sementes.
- **Nota:**
  - na casa grande, as duas malhas ficam dentro do ruído de semente;
  - nos 3 quartos, a perda de 0,004 do 4 × 8 é determinística (ótimo provado), pequena e abaixo do limiar de 0,10.
- **Janelas:** todas as plantas saem no nível com todas as janelas. O único cômodo interior é o jantar, que não pede janela: comprido 4 × 8 e largo da casa grande, semente 0.
- **O largo cabe nos 3 quartos** (frente de 12 m) com todas as janelas: 8,95 × 7,75 m, contra 6,65 × 12,85 m do comprido. Isso confirma a seção 7.1: "caberia com menos área". O largo fica a 0,031 do comprido, abaixo do limiar de 0,10.
- **Uma família custa uma alternativa de hoje:** 59 a 73 s na casa grande, contra 64,3 s da alternativa média de hoje (257,2 s / 4). As 4 famílias (comprido 4 × 8, L-fixo, largo e U-raso, semente 0) somam:
  - casa grande: 259,5 s, contra 257,2 s hoje;
  - 3 quartos: 207,6 s, contra 205,3 s hoje.

**Decisão que destrava:** malha por família.

**Recomendação:** 4 × 8 para o comprido, porque foi mais rápido na média nos dois pedidos, sem perda de nota que conte. Confirmar na repetição do S1 antes da E1 (design 12), já com o M1.2.

## S2: L de canto fixo contra 2 recortes livres

**Pergunta:** a silhueta reduz a busca?

**Método:** malha 6 × 6, em três variantes, todas com o recorte obrigatório, lados ≥ 1,50 m e área ≥ 10 % da caixa:
- `L-fixo`: um recorte no canto do fundo à direita, com o espelho cobrindo o do fundo à esquerda;
- `L-canto`: um recorte, em qualquer canto;
- `livre2`: até 2 recortes de borda, como a reserva de hoje.

| Pedido | Variante | Notas orientadas (s0, s1, s2) | Média | Tempo médio | Formas |
|---|---|---|---|---|---|
| Casa grande | L-fixo | 0,918; 0,921; 0,875 | 0,904 | 66,4 s | L |
| Casa grande | livre2 | 0,856; 0,897; 0,876 | 0,876 | 67,2 s | L, U |
| Casa grande | L-canto | 0,869 | | 63,5 s | L |
| 3 quartos | L-fixo | 0,930; 0,948; 0,930 | 0,936 | 52,2 s | L |
| 3 quartos | livre2 | 0,948 nas 3 | 0,948 | 56,8 s | L |
| 3 quartos | L-canto | 0,948 | | 54,5 s | L |

- **Tempo:** não responde à pergunta. Com o orçamento em lotes, a fase 1 esgota os 9 lotes em todas as variantes, e o tempo é o mesmo por construção. Os scripts não gravam em que lote a melhor solução apareceu. Fica a qualidade com o mesmo orçamento.
- **Nota:** as diferenças entre as variantes ficam dentro do ruído de semente. O L-canto tem uma semente só.
- **Formas fora da família:** os 2 recortes livres saíram fora do L de canto do fundo: um U numa semente e recortes na frente da casa. O L-canto da casa grande também pôs o recorte na frente, à direita (5,20 × 2,50 m).
- **Canto fixo num lote assimétrico.** Nos 3 quartos, o norte fica à esquerda.
  - O L-canto e as 3 sementes do livre2 dão a mesma planta, com nota 0,948. Ela é o espelho da planta que o L-fixo achou na semente 1 (0,926 sem espelho).
  - Nas sementes 0 e 2, o L-fixo, que otimiza na orientação fixa, ficou com outra planta (0,930), e o espelho, aplicado depois, não recupera a de 0,948.
  - Na casa grande, com o norte no fundo, o lote é simétrico e isso não aparece.
  - Conclusão: fixar um canto e espelhar depois só equivale a escolher o canto num lote simétrico. A 6.3 já proíbe o espelho quando os lados têm contexto diferente.
- **Tamanho dos recortes:** ficam no mínimo (10 a 15 % da caixa), porque a compacidade de hoje cobra cada célula. Com o `form` da E1, eles podem crescer.

**Decisão que destrava:** se a silhueta reduz a busca. O tempo não mede isso com o orçamento em lotes. A silhueta vale pelo produto: garante a família, que os recortes livres não garantem.

**Recomendação:**
- o L como silhueta, com um recorte num dos dois cantos do fundo, escolhido pelo solver;
- o espelho cobre o outro canto só num lote simétrico;
- essa variante não foi medida: entra na repetição do S2 antes da E1;
- os 2 recortes livres ficam só na reserva (7.2).

## S3: U em malha de até 8 × 8

**Pergunta:** o U é viável, e em quanto tempo?

**Método:** um recorte no meio do fundo, sem tocar os cantos, em malha 8 × 8. Duas variantes: sem limite de proporção (`U-8x8`) e com fundo ≤ largura (`U-raso-8x8`), acrescentada depois da conferência visual.

| Pedido | Variante | Nota | Tempo | Recorte | Prolongada 2 fach. | Sala e quartos 2 fach. |
|---|---|---|---|---|---|---|
| Casa grande | U-8x8 | 0,892 | 68,6 s | 2,0 × 9,1 m (fenda) | 5/8 | 2/4 |
| Casa grande | U-raso | 0,862 | 64,3 s | 4,5 × 4,3 m | 4/8 | 3/4 |
| 3 quartos | U-8x8 | 0,927 | 54,2 s | 3,7 × 2,5 m | 5/6 | 3/4 |
| 3 quartos | U-raso | 0,939 | 55,4 s | 3,0 × 3,0 m | 5/6 | 3/4 |

- Viável nos dois pedidos, no nível com todas as janelas, sem planta inválida, em uma resolução (orçamento esgotado, sem prova).
- Sem limite de proporção, o recorte da casa grande é um corredor de 2 m entre as alas, que levaria o aviso `deep_recess`. Com fundo ≤ largura, vira um pátio.
- Com a régua de hoje, o U fica entre as notas mais baixas da casa grande, dentro do ruído. O `form` e a `cross_ventilation` da E1 mudam a régua, e a E4 recalibra.

**Decisão que destrava:** plano B (alas, abordagem 3) na E4.

**Recomendação:** o U não precisa ser montado por alas para caber. Na E4: U em 8 × 8, com "fundo ≤ largura" no recorte da família U (acréscimo à seção 7.1).

## S4: implantação com casa, 2 blocos e 2 áreas

**Pergunta:** quanto tempo até o ótimo, e cabe em ~1 s por esquema?

**Método:** [raw-data/siting.py](raw-data/siting.py), um modelo CP-SAT de 115 variáveis e 218 restrições, só com envelopes retangulares (largo e comprido; o L e o U não estão aqui).
- **Cenário:** lote da casa grande; casa com 98 m² de alvos, frente no recuo frontal; edícula de hóspedes; oficina de 14 m²; piscina de 3 × 6 m; horta de 2,4 × 5 m; quintal ≥ 40 m²; "oficina perto da piscina".
- **Restrições e objetivo:** os da seção 6.2, com caminhos retos ou em L de 0,90 m até cada anexo e anexos encostados numa divisa (4.3).
- **Esquemas:** 4 por família; cada um muda o encosto de um anexo ou o lado da piscina.
- **Desvios do design 1.1:**
  - anexo encostado ou a ≥ 0,90 m da divisa (a DEC-0178 pede 0 m ou ≥ 1,50 m, com aviso no meio);
  - sem a preferência de 1,50 m entre blocos;
  - sem o acesso de carro.

| Variante | 1ª solução | Melhor solução achada | Prova do ótimo |
|---|---|---|---|
| Reprodutível (como o gerador), 100 mm | 0,16 a 0,28 s | 0,8 a 3,5 s | 5,3 a 13,4 s |
| Reprodutível, 500 mm | 0,15 a 0,19 s | 0,3 a 0,7 s | 1,1 a 5,4 s |
| Padrão do CP-SAT (com LNS, não reprodutível), 100 mm | 0,13 a 0,22 s | 0,4 a 2,0 s | 0,4 a 3,5 s |

- **Mesmos ótimos:** as duas variantes de 100 mm chegaram aos mesmos ótimos. A reprodutível repetiu exatamente os retângulos e as assinaturas da 1ª execução, que era sem âncora ([raw-data/s4-first.jsonl](raw-data/s4-first.jsonl) e [raw-data/s4-unanchored.jsonl](raw-data/s4-unanchored.jsonl)).
- **A grade de 500 mm não ordena os esquemas:**
  - no comprido, os 4 esquemas empatam em 7,2601. O 1º que ela acha (piscina à direita e no fundo) é o 2º melhor em 100 mm: 7,3098 contra 7,3265;
  - no largo, a ordem coincide.
- **Esquemas espelhados:** saem em pares com o mesmo objetivo (1 e 2, 3 e 4). Num lote simétrico, metade é redundante. A 6.8 já diz que esquemas iguais não se resolvem duas vezes.
- **Âncora da casa:** a 1ª versão do modelo não ancorava a casa na frente e pôs os anexos entre a rua e a casa. A conferência visual pegou isso, e a âncora da seção 6.2 entrou.

**Decisão que destrava:** se cabe em ~1 s por esquema.

**Recomendação:** com prova do ótimo, não cabe. A configuração reprodutível, que é contrato (mvp.md 22.5), leva de 5 a 13 s. Na E2:
- implantação em 100 mm, como a 6.2, com orçamento em lotes e sem exigir prova. Neste cenário, a melhor solução aparece em até 3,5 s;
- a grade de 500 mm não serve para escolher esquemas;
- esquemas espelhados num lote simétrico se resolvem uma vez;
- o número de lotes se calibra na E2, com L, U, o acesso de carro e mais áreas, que vão pesar mais.

## S5: o que a calibração 2 entregou

**Pergunta:** quantos cômodos ficam sem fachada, quantas formas aparecem e quantos de sala e quartos têm janela possível em 2 fachadas. Quem ocupa os cantos, na S08 e na calibração 2?

**Método:** [raw-data/s5.py](raw-data/s5.py) sobre as 20 plantas de `out/calibration-2/` e as 16 congeladas da S08. A contagem de 2 fachadas segue a lógica de `docs/research/notes/Ventilação cruzada/raw-data/cross_ventilation.py` (`window_sides`, 2 fachadas, opostas). Ela foi reimplementada em [raw-data/metrics.py](raw-data/metrics.py) para contar também a permanência prolongada e as plantas dos protótipos, e reproduz os números da nota de ventilação (29/56 e 34/56).

**Permanência prolongada:** `stay: prolonged` do catálogo, isto é, sala, jantar, home theater, escritório, quartos, sala íntima, brinquedoteca, cozinha, copa e lavanderia. Inclui cômodos que não pedem janela, como o jantar.

| Pedido | Formas (calibração 2) | Com cômodo interior | Sem janela possível (S08 → cal. 2) | Prolongada 2 fach. | Sala e quartos 2 fach. |
|---|---|---|---|---|---|
| 1 quarto | comprido 4 | 0/4 | — → 0 | 9/12 | 8/8 |
| Programa básico | comprido 4 | 1/4 (closet) | 2 → 0 | 14/20 | 10/12 |
| 3 quartos | comprido 2, quase quadrada 2 | 0/4 | 2 → 0 | 13/24 | 9/16 |
| Casa grande | largo 1, comprido 1, quase quadrada 2 | 2/4 (closet, jantar) | 7 → 0 | 13/32 | 7/16 |
| Lote pequeno | comprido 4 | 0/4 | 2 → 0 | 7/16 | 3/12 |

**Achados:**
- **A janela está resolvida.** Nas 20 plantas, nenhum cômodo que pede janela fica sem parede onde a lei a permite (eram 13 nas 16 da S08). Os 3 cômodos interiores (2 closets e 1 jantar) não pedem janela.
- **As formas não variam.** As 20 plantas são retângulos, e em 3 dos 5 pedidos as 4 alternativas têm a mesma proporção.
- **Hipótese dos cantos (DEC-0180): não se confirma.** Nos 4 pedidos comparáveis, os 64 cantos de cada conjunto:

  | Conjunto | Sala e quartos | Banheiro e lavabo | Outros |
  |---|---|---|---|
  | S08 | 38 | 5 | cozinha 9, lavanderia 7, escritório 3, closet 1, jantar 1 |
  | Calibração 2 | 35 | 6 | cozinha 11, lavanderia 5, closet 5, escritório 2 |

  - Ganharam cantos: closets (+4), cozinha (+2) e banheiro e lavabo (+1).
  - Perderam cantos: sala e quartos (−3), lavanderia (−2), escritório (−1) e jantar (−1).
  - Estar no canto não garante as 2 fachadas: o lado precisa estar a 1,50 m da divisa.

**Ventilação cruzada por forma** (cômodos com janela possível em 2 fachadas). Os protótipos são da semente 0 e contam plantas distintas: o L-canto dos 3 quartos deu a mesma planta que o livre2 e conta uma vez.

| Pedido | Cômodos | Calibração 2 (4 plantas) | Largo (1) | Comprido (2) | L (3 na casa grande, 2 nos 3 quartos) | U (2) |
|---|---|---|---|---|---|---|
| Casa grande | sala e quartos | 7/16 (44 %) | 1/4 | 4/8 (50 %) | 6/12 (50 %) | 5/8 (62 %) |
| Casa grande | prolongada | 13/32 (41 %) | 3/8 | 7/16 (44 %) | 11/24 (46 %) | 9/16 (56 %) |
| 3 quartos | sala e quartos | 9/16 (56 %) | 2/4 | 4/8 (50 %) | 5/8 (62 %) | 6/8 (75 %) |
| 3 quartos | prolongada | 13/24 (54 %) | 3/6 | 6/12 (50 %) | 8/12 (67 %) | 10/12 (83 %) |

- **Comparação justa:** os protótipos são uma planta por configuração, sem a restrição de diversidade que pesa sobre a 2ª à 4ª alternativa da calibração 2. A comparação justa é entre as formas dos protótipos, com o comprido como referência (50 %).
- **O U** fica acima do comprido nos dois pedidos e cria fachadas opostas: 5 cômodos de permanência prolongada com fachadas opostas em cada pedido, contra 0 e 2 no comprido. O critério ainda não existe, então é efeito colateral da forma.

**Mínimo proposto para um aviso** (a sala e ao menos um quarto com 2 fachadas, proposta da S12):

| Conjunto | Plantas que cumprem |
|---|---|
| calibração 2 | 13 de 20 (1 quarto 4, básico 4, 3 quartos 3, casa grande 2, lote pequeno **0**) |
| S08 | 12 de 16 (lote pequeno 1 de 4) |
| protótipos, plantas distintas | U 4/4, L 3/5, comprido 3/4, largo 0/2 |

No lote pequeno, a casa encosta na divisa, e só 1 das 8 plantas dos dois conjuntos cumpre: ali, um aviso com esse mínimo dispararia quase sempre.

**Decisão que destrava:** o ganho real do M1.3, a meta de famílias da E1 e a linha de base de `cross_ventilation`.

**Recomendação:**
- a E1 segue pela variedade e pela ventilação cruzada. O objetivo "4 de 4 com janela" já é cumprido pelo gerador de hoje e deve ser revisto com o responsável (design 13);
- meta de 3 famílias na casa grande e nos 3 quartos, porque largo, comprido, L e U cabem com todas as janelas nos dois pedidos;
- linha de base de `cross_ventilation`: as tabelas acima;
- o aviso de mínimo, se entrar, só como informação nos lotes com casa encostada.

## S6: a sonda curta prevê a nota final?

**Pergunta:** uma busca de 2 lotes (o 1º só carrega o modelo) prevê a nota do orçamento completo?

**Método:** as 7 configurações dos spikes, nos 2 pedidos, com 2 lotes contra 9; notas orientadas.

| Pedido | Pares | Spearman | Diferença média | Descartadas pela sonda (limiar de 0,10) e mantidas pelo completo | Custo da sonda |
|---|---|---|---|---|---|
| Casa grande | 7 | 0,61 | 0,055 | livre2 (0,102 abaixo da melhor na sonda; 0,069 no completo) | 10 a 13 s (~20 %) |
| 3 quartos | 6 (+1 sem planta) | 0,84 | 0,063 | livre2 (0,104; 0,017) e U 8 × 8 (0,214; 0,039) | 10 a 15 s (~20 %) |

- **Coeficientes imprecisos:** com 6 ou 7 pares, os dois Spearman são imprecisos, e o ranking do orçamento completo também tem ruído na casa grande.
- **Melhor configuração:** a melhor pela sonda e a melhor pelo completo diferem nos dois pedidos, mas por pouco:
  - casa grande: 0,024 no completo, dentro do ruído;
  - 3 quartos: as duas são do comprido (4 × 8 e 6 × 6), a 0,004 uma da outra.

**Decisão que destrava:** seção 6.7.

**Recomendação:** não adotar. A sonda custa um quinto de uma alternativa por família e, pelo limiar de 0,10 da 7.2, descartaria famílias que o orçamento completo mantém. Nos 3 quartos, ela não achou planta do largo, que existe.

## Achados para a E1 que nenhum spike perguntava

1. **Janela pela face do recorte, no solver.** O gerador só aceita janela na borda da caixa. O L e o U precisam que a face voltada a um recorte de ≥ 1,50 m conte, como a nota já conta. O remendo mínimo está em `void_windows` ([raw-data/spikes.py](raw-data/spikes.py)): parede comum com um recorte presente.
2. **Teto de resoluções.** Uma família custa uma alternativa de hoje, e as 4 famílias somam o tempo de hoje (S1). O teto de 8 do design (6.8) permitiria até 2 × esse tempo, contra o critério de pronto da E1 ("tempo de cada pedido ≤ o da linha de base"). Pergunta ao responsável.
3. **U precisa de proporção** (S3).
4. **A compacidade de hoje empurra o recorte para o mínimo** (10 % da caixa). O `form` da E1 deve deixá-lo crescer quando ele for útil.

## Limites

- **Uma semente só:** nos spikes S3, S4 e S6, no L-canto e no largo. O S4 tem um cenário só.
- **Ruído:** na casa grande, nenhuma resolução da fase 1 prova o ótimo; nos 3 quartos, só o comprido prova. Fora do comprido dos 3 quartos, diferenças de nota abaixo de ~0,05 são ruído.
- **Régua da calibração 2:** os protótipos não implementam `form`, `cross_ventilation` nem a seleção por família. Os números do U e do L tendem a mudar com a régua da E1.
- **Malha do L:** a 8 × 6 da seção 7.1 não foi medida; a 6 × 6 bastou para o L caber nos dois pedidos.
- **Pedidos de referência:** com o M1.2, os mínimos mudam, e o S1 e o S2 se repetem antes da E1 (design 12).

## Arquivos ([raw-data/](raw-data/))

| Arquivo | Conteúdo |
|---|---|
| `run.sh` | as fases: `base`, `s1`, `s2`, `s3`, `seeds`, `s6`, `s4` (com solver) e `post` (sem solver) |
| `spikes.py` | famílias no gerador da `main`, por remendo em memória (S1, S2, S3, S6) |
| `siting.py` | modelo de implantação (S4) |
| `metrics.py`, `s5.py` | forma, cômodos interiores, janela possível, ventilação cruzada, cantos e mínimo do aviso (S5) |
| `orient.py` | nota depois do espelho |
| `summary.py` → `summary.md` | todas as tabelas, geradas dos `.jsonl` |
| `sheet.py` → `plantas.html` | folha com as plantas dos protótipos e os esquemas do S4, para conferência visual |
| `base.jsonl` | linha de base (`bench.py` da bancada) |
| `s1.jsonl`, `s1-repeat.jsonl`, `s2.jsonl`, `s3.jsonl`, `seeds.jsonl`, `s6.jsonl` | uma linha por execução: resoluções, nota, critérios, forma, janela, ventilação |
| `s4.jsonl`, `s4-unanchored.jsonl`, `s4-first.jsonl` | S4 final (casa ancorada), sem âncora (3 variantes) e a 1ª execução sem âncora |
| `s5.jsonl`, `orient.jsonl` | medidas por planta e notas orientadas |
| `plans/` | as 45 plantas dos protótipos (JSON do modelo) |
| `load.log`, `err.log` | carga antes e Python depois de cada execução; erros das duas primeiras versões do `siting.py` |

**Reproduzir:** em Git Bash, `bash "docs/research/notes/Spikes do M1.3/raw-data/run.sh" <fase>`.
- O script acha o worktree pela própria pasta e usa o Python do `.venv` do checkout principal, ou o de `PY=`. Ele define o `PYTHONPATH` e a saída em UTF-8.
- As fases com solver acrescentam em `out/e0/`. Apague a pasta antes de repetir uma fase.
- A fase `post` refaz o `s5.jsonl`, o `orient.jsonl`, o `summary.md` e o `plantas.html` em `out/e0/post/`, e eles conferem byte a byte com os daqui.
- O `s5.py` lê as plantas da calibração 2 em `out/calibration-2/` do checkout principal, que fica fora do git e é gerado pela bancada da calibração 2.
- O `run.sh` diz quais arquivos daqui foram renomeados à mão.
