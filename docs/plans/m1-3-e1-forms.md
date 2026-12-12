# M1.3, etapa E1 — Formas (largo, comprido e L): plano de implementação

Versão: 0.1 · Criado em: 2026-12-12 · Atualizado em: 2026-12-12 · Status: **Proposta** (aguarda a aprovação do responsável)

> **Para agentes:** sub-skill obrigatória: superpowers:subagent-driven-development, tarefa por tarefa, com superpowers:test-driven-development em cada uma e a skill `karpathy-guidelines`. Os passos usam checkbox (`- [ ]`).

**Objetivo:** as alternativas mostram ideias diferentes de casa, uma por família de forma (comprido, L e largo), sem perder a janela de quem a pede. A nota passa a medir a forma pelo que ela entrega (`form`) e a ventilação cruzada.

**Arquitetura:**
- Cada família é uma restrição de silhueta no modelo atual: malha, proporção e um recorte num canto do fundo.
- Uma rodada resolve cada família uma vez, na ordem encosto → nível de janela → família → reserva (design 7.2). Depois descarta as famílias fracas e completa as vagas.
- O solver passa a aceitar janela pela face de um recorte largo e através de um cômodo externo aberto, como a nota já aceita.
- A reserva é o gerador de hoje.

**Tecnologia:** Python 3.13, OR-Tools CP-SAT, pydantic, PyYAML e ezdxf, todas já no projeto.

**Design:** [m1-3-free-form-and-blocks.md](../design/m1-3-free-form-and-blocks.md), versão 1.2. As seções centrais são 6.8, 7, 9, 11 e 12; cada tarefa cita a que implementa.

**Decisões:** DEC-0179, DEC-0180, DEC-0182 a DEC-0187 (aprovadas na DEC-0187) e DEC-0149 (método da bancada). Dados da E0: [Spikes do M1.3](../research/notes/Spikes%20do%20M1.3/README.md).

**Branch de execução:** `feat/m1-3-e1-forms`, em `.worktrees/feat-m1-3-e1-forms/`, criado a partir da `main` **depois do merge da tarefa G** (`fix/m1-2-follow-ups`). A G muda o piso dos cômodos (`room_floor`), e a linha de base precisa dela.

## Escopo (design 12, linha da E1)

| Entrega | Tarefa |
|---|---|
| Linha de base da bancada e repetição do S1 e do S2 | 0 |
| Informação de ventilação cruzada no relatório e aviso de mínimo | 1 |
| Varanda que não tapa a fachada, cômodo externo cercado que não dá janela e aviso `porch_depth` | 2 |
| Varanda que herda o `access_hub` na entrada | 3 |
| Janela pela face do recorte e através do cômodo externo, no solver | 4 |
| Famílias largo, comprido e L no modelo | 5 |
| Contas rápidas 1 e 2 | 6 |
| `form` no lugar de `compactness`, custo só do recorte inútil e parede externa | 7 |
| Critério `cross_ventilation` na nota e no solver | 8 |
| Rodada de famílias: janela antes de variedade, teto 1,5 × e 2,0 ×, reserva e encosto | 9 |
| Seleção por família: limiar, vagas, teto de resoluções e motivos | 10 |
| Relatório e CLI: família, parede externa e avisos da rodada | 11 |
| Calibração dos pesos e bancada | 12 |
| Documentos, revisão final e conferência visual | 13 |

**Fora da E1:** implantação, áreas, blocos, U, casa + bloco, campos novos no pedido (`forms`, `site_rules`) e campos novos na planta. Pedidos e plantas de hoje continuam valendo sem mudança.

## Decisões aprovadas e onde entram

| Decisão | Fonte | Tarefa |
|---|---|---|
| Teto de 4 resoluções da casa por rodada (= K) | DEC-0186, DEC-0187 | 10 |
| Meta de 3 famílias na casa grande e nos 3 quartos; "4 de 4 com janela" como regressão | DEC-0185, DEC-0187 | 10, 12 |
| Janela pela face do recorte, no solver | DEC-0185 | 4 |
| Informação de ventilação no relatório no começo da E1 | DEC-0180, DEC-0187 | 1 |
| Critério `cross_ventilation`: sala e quartos, fachadas opostas valem mais | DEC-0180 | 1 (medida), 8 (nota e solver), 12 (peso) |
| Aviso de mínimo de ventilação só como informação nos lotes com casa encostada | DEC-0185, DEC-0187 | 1 |
| Varanda que não tapa a fachada e herda o `access_hub` | DEC-0179, design 9 | 2, 3 |
| Comprido 4 × 8; L num dos dois cantos do fundo, escolhido pelo solver, 6 × 6; largo 6 × 6 | DEC-0183, DEC-0187 | 0 (confirma), 5 |
| `form` deixa o recorte útil crescer | DEC-0185 | 7 |
| Sonda curta não adotada | DEC-0184 | design 6.7 |

O critério `cross_ventilation` entra na nota só na tarefa 8, depois das formas. A informação entra no começo (tarefa 1). O design explica o motivo (7.3): antes do L e do comprido, o critério só redistribuiria os 4 cantos, contra a regra da janela.

## Definições deste plano [A]

São propostas do agente que o design deixava ao construtor ou não definia. Entram no design 1.2 e valem com a aprovação do plano.

1. **Resolução** é uma chamada de `_solve` (fase 1 e polimento) que devolve planta ou esgota o orçamento. A prova de inviabilidade não conta; a planta rejeitada conta.
   - O teto conta a rodada inteira, desde a 1.ª resolução, mas só para a rodada depois da 1.ª planta. Antes dela, valem as regras de hoje: o orçamento esgotado tira a família do nível, e a reserva não roda nesse nível (definição 4). Isso limita a busca a 6 resoluções sem planta por encosto (as 3 famílias nos 2 níveis, porque a reserva só roda num nível sem orçamento esgotado). Hoje, o limite é 2 (um por nível). Assim, nenhum pedido que hoje dá planta passa a dar erro por causa do teto.
   - Com K = 4, é 4 (DEC-0187). Com K diferente, a proposta é `max(K, número de famílias da E1)`: com K = 1, as 3 famílias rodam para escolher a melhor. Pergunta Q9, com o choque entre o teto e o "4 de 4".
2. **A reserva é o gerador de hoje** (`SHAPE_ATTEMPTS`). Com `FAMILIES = ()`, a sequência de tentativas é a de hoje, salvo o teto, que substitui as 20 tentativas. O objetivo e a nota mudam com as tarefas 2 a 8.
3. **Ordem e sementes:** as famílias rodam na ordem comprido, L, largo, cada uma com os padrões proibidos das plantas já achadas na rodada. A semente é `seed + plantas já achadas`, igual à de hoje quando não há famílias.
4. **Orçamento esgotado:** a família sai do nível de janela atual, com o motivo, e a reserva não roda naquele nível. Se o nível acabar sem nenhuma planta, o nível seguinte tenta todas as famílias de novo, como o `_solve` de hoje.
5. **Vagas:** em rodízio entre as famílias mantidas, começando pela de maior nota. O rodízio serve ao anti-objetivo "quatro vezes a mesma forma". O texto aprovado diz só "começando pela de maior nota". Pergunta Q9.
6. **Janela pela face do recorte:** vale para todo recorte com os dois lados ≥ `window_min_distance_mm`, inclusive os da reserva. O que o solver aceita como janela é subconjunto do que a nota aceita (`window_sides`).
7. **Cômodo externo aberto:** é o que tem um lado onde a lei permite janela, pela regra do próprio `window_sides`. Na nota e na validação, ele não tapa ninguém. No solver, só conta quando está aberto no mesmo sentido da face do vizinho. O cômodo externo cercado (varanda ou pátio) não dá janela a ninguém na E1; a opção do usuário para o pátio fechado (design 9) fica para depois.
8. **Herança da entrada** para todo cômodo externo atravessável (varanda, pátio, área gourmet), com a formulação da DEC-0179: parede comum ≥ `MIN_PASSAGE_MM` com um atravessável fora da zona íntima. Pergunta Q3.
9. **Aviso de mínimo de ventilação** (a sala e ao menos um quarto com duas fachadas): aviso comum nos lotes soltos e só informação no cartão nos lotes encostados. Pergunta Q2.
10. **`porch_depth` na E1**, com os limites de 2,50 e 3,00 m em `data/site_defaults.yaml` (fonte `agente`) até `site_rules` existir. Pergunta Q5.
11. **Avisos da rodada** (`fewer_alternatives` e o novo `family_out`) continuam em todas as plantas, como hoje. O relatório os mostra uma vez, num quadro no topo. Pergunta Q6.
12. **`cross_ventilation`:** fachadas opostas valem 1,0 e adjacentes 0,5 [X]. O peso provisório é 0,4 até a resposta à Q1.
13. **Parede externa** é o contorno dos cômodos fechados (`exterior: false`), medido nos eixos.
14. **Plantas ordenadas pela nota** (design 7.2, item 7), com o nome da família em `Alternative.family`.

## Restrições globais

- Nenhuma dependência nova. Medidas em mm inteiros; malha de 100 mm (`GRID`).
- Mensagens e documentos em português; código, nomes de arquivos e commits em inglês, com Conventional Commits.
- Teste antes do código (TDD). Testes que rodam o solver levam `@pytest.mark.slow`, salvo os de fase 2 com topologia fixa e até 4 cômodos, que são rápidos.
- Números novos com marca [X] ficam em constante no topo do módulo, com comentário, ou em `data/` com fonte. Os limites que já existem em `data/` (como `window_min_distance_mm`) não se repetem em constante.
- **Reprodutibilidade:** orçamento em lotes, sementes derivadas, nenhum relógio (mvp.md 22.5, DEC-0123).
- **Comandos no worktree** (o venv é o do checkout principal):
  - `PYTHONPATH=src ../../.venv/Scripts/python -m pytest -m "not slow" -q`
  - `pyright --pythonpath ../../.venv/Scripts/python.exe`
  - Cada tarefa fecha com os dois sem falhas. A linha de base da suíte rápida (depois da G) é anotada na tarefa 0.
- **Testes existentes** só mudam quando uma decisão aprovada muda o comportamento que eles fixam, e a tarefa diz qual.
- **Saídas para a conferência** em `C:\Users\paulo\AREA_DE_TRABALHO\PyGridPlan\out\plans\m1-3-e1\<pedido>\`, com caminho absoluto, nunca só no `out/` do worktree (DEC-0206).
- **Bancada** só pelo método da DEC-0149: `high_priority.py`, um processo por execução, carga registrada, nenhum outro Python rodando.
  - O ruído medido chega a cerca de 10 % (DEC-0200). Por isso, todo portão de tempo compara medianas de 3 execuções, nunca uma execução só.
- **Plantas sintéticas e topologias fixas nos testes:** "encostada" não fecha um lado para janela. A janela depende só da folga até a divisa, e o modelo só prende a casa à divisa com **um** lado lateral encostado.
  - Com os dois lados encostados, a casa fica centralizada. O fundo nunca fica preso.
  - Nos testes, um lado fechado se garante pela geometria explícita (planta sintética), por um lado lateral encostado sozinho, ou por outro cômodo encostado naquele lado.
  - Cada teste confere a sua premissa na planta (`side_clearance_mm` < `window_min_distance_mm` nos lados que deveriam estar fechados).
- Commits autorizados pelo responsável, um por tarefa, depois do plano de commits mostrado a ele.

## Pontos para a revisão

Os cinco casos que o design implica e que nenhum teste do design 12 cobre. Cada um tem teste na tarefa dona.

1. **Lote estreito onde só o comprido cabe** (lote pequeno, 7 m de frente): o largo e o L saem com o motivo, e as 4 vagas vêm do comprido. Nunca dá menos plantas que hoje por causa das famílias. Tarefas 6 e 10.
2. **Programa de 2 ou 3 cômodos** (sala e cozinha): cada família dá uma planta diferente ou sai com motivo; a rodada nunca falha onde hoje dá planta. Tarefa 10.
3. **Cômodo externo num lado sem janela possível** (varanda na divisa encostada): ele tapa o vizinho. O solver e a nota concordam, e nenhuma planta é rejeitada por isso. Tarefas 2 e 4.
4. **`window_rule = "relaxed"`:** só há o nível relaxado, as famílias continuam, e a face do recorte continua contando como fachada (o `relaxed` nunca muda o que é fachada). Tarefa 9.
5. **`--k 1` e `--k 6`:** com k = 1, as 3 famílias rodam (teto 3) e sai a melhor; com k = 6, saem as 3 famílias e 3 vagas em rodízio. Tarefa 10.

## Arquivos

| Arquivo | Muda em | Responsabilidade |
|---|---|---|
| `src/pygridplan/generators/families.py` (novo) | 5, 6, 10 | `Family`, `FAMILIES`, constantes [X], `family_box`, `keep_families`, rótulos |
| `src/pygridplan/scoring/ventilation.py` (novo) | 1, 8 | ventilação cruzada: medida, mínimo, aviso e valor da nota |
| `src/pygridplan/scoring/shape.py` (novo) | 5, 7 | regiões vazias, forma da planta, `form` e parede externa |
| `src/pygridplan/generators/cpsat.py` | 1 a 10 | literais de janela por lado, família no modelo, contas rápidas, custo do recorte, rodada e seleção |
| `src/pygridplan/model/walls.py` | 2 | `window_sides(..., see_through)`, `open_exteriors`, `legal_sides` |
| `src/pygridplan/validation/access.py` | 3 | `entrance_hubs` |
| `src/pygridplan/validation/checks.py` | 2 | `check_porch_depth`; `check_ventilation` com `legal_sides` |
| `src/pygridplan/scoring/score.py` | 2, 7, 8 | `form`, `cross_ventilation`, `legal_sides` |
| `src/pygridplan/model/site_defaults.py`, `data/site_defaults.yaml` | 2 | `porch_depth_mm` |
| `src/pygridplan/export/report.py`, `src/pygridplan/__main__.py` | 1, 7, 11 | família, parede externa, ventilação e quadro da rodada |
| `tests/fixtures/plans/m1-3-mockup/{wide,long,l-shape}.json` (novos) | 5 | esquemas 1 a 3 do mockup |
| `tests/fixtures/plans/m1-3-e1-baseline/` (novo) | 6 | plantas de família da tarefa 0, para a conta rápida |
| `docs/research/notes/…/raw-data/` | 0, 12 | scripts e dados brutos da bancada |

---

### Tarefa 0: Linha de base e repetição do S1 e do S2 (design 12, "Linha de base"; DEC-0149, DEC-0183)

Corre antes de qualquer código, com a máquina livre. Não muda `src/` nem `tests/`. Estimativa: cerca de 45 min de máquina.

**Arquivos:**
- Modificar: `docs/research/notes/Spikes do M1.3/raw-data/spikes.py` (duas mudanças, abaixo).
- Criar: `docs/research/notes/Spikes do M1.3/raw-data/run-e1.sh`, `docs/research/notes/Spikes do M1.3/raw-data/repeat-e1/*.jsonl` e as plantas que o `spikes.py` já salva, em `repeat-e1/plans/<pedido>/` (a tarefa 6 usa as de semente 0).
- Criar: `docs/research/notes/Bancada do gerador/raw-data/m1-3-e1/` (`run.sh`, `baseline.jsonl`, `README.md`), reaproveitando `raw-data/m1-2/bench.py` e `raw-data/high_priority.py` sem cópia.
- Modificar: `docs/research/notes/Spikes do M1.3/README.md` (seção nova "Repetição antes da E1") e a seção "Medições" deste plano.

**Interfaces:**
- Consome: `cpsat._solve`, `cpsat._furnishing`, `raw-data/metrics.py` (forma e ventilação cruzada da E0), `scoring.diversity.plan_distance`.
- Produz: tempos e notas de referência para os portões das tarefas 8 e 12; a malha do comprido e o canto do L para a tarefa 5.

- [ ] **Conferir as condições:** a `main` contém a G (`git log`); nenhum outro Python rodando; anotar a suíte rápida (passam, `xfail`).
- [ ] **Linha de base:** os 5 pedidos de referência, k = 4, semente 0, `DEFAULT_BATCHES`, com o `bench.py` do M1.2. Anotar por pedido:
  - tempo total e notas;
  - o nível de janela;
  - plantas rejeitadas, por motivo (geometria, acesso, janela, mobiliário);
  - sala e quartos com duas fachadas e com fachadas opostas, pelo `metrics.py`.
- [ ] **Adaptar o `spikes.py`:**
  - (a) passar `furnishing=cpsat._furnishing(request, None)` ao `_solve`, só quando `inspect.signature(cpsat._solve)` tiver esse parâmetro (a E0 continua reproduzível no commit dela);
  - (b) acrescentar `"L-fundo-6x6": dict(grid=(6, 6), voids=1, place="back-corner")`, com `c.r2 == q` e (`c.c1 == 0` ou `c.c2 == p`);
  - (c) uma opção de linha de comando para os lados encostados do site (o `small-lot` roda encostado à esquerda, como o gerador o deixa).
  - Se um dos três remendos de texto do `_phase` não se aplicar mais, ajustar o texto procurado e registrar.
- [ ] **S1:** `comprido-4x8` e `comprido-6x6`, sementes 0 a 2, casa grande e 3 quartos (12 execuções). Mais 2 repetições do `comprido-4x8`, semente 0, na casa grande, para a mediana de 3 que o portão da tarefa 8 usa.
- [ ] **S2:** `L-fundo-6x6` e `L-fixo-6x6`, sementes 0 a 2, os mesmos 2 pedidos (12 execuções).
- [ ] **Famílias nos outros 3 pedidos:** `comprido-4x8`, o L vencedor e `largo-6x6`, semente 0, em `one-bedroom`, `basic-program` e `small-lot` (este encostado à esquerda, como o gerador faz). Anotar planta ou situação (inviável, orçamento) e o tempo.
- [ ] **Distância entre famílias:** para cada par de plantas de família (semente 0) de cada pedido, a menor `plan_distance` entre uma planta e a outra, o espelho dela (`mirror_plan`) e as equivalentes por troca de cômodos iguais (como os proibidos do gerador), contra o `min_diff` do pedido (15 % dos pares). Sem solver.
- [ ] **Aplicar as regras R1 a R9** e escrever os resultados (tabelas e decisões) no README da E0 e em "Medições".
- [ ] **Commit:** `docs: record the E1 baseline and the S1 and S2 repeat`.

**Regras: como os resultados mudam as tarefas seguintes**

| Regra | Condição | Efeito |
|---|---|---|
| R1 | 4 × 8 com tempo médio ≤ 1,05 × o do 6 × 6 e nota média ≥ a do 6 × 6 − 0,03, nos dois pedidos | o comprido fica em 4 × 8; senão, 6 × 6 (muda só `FAMILIES` na tarefa 5 e a 7.1 do design) |
| R2 | `L-fundo` com nota média ≥ a do `L-fixo` − 0,03 e tempo médio ≤ 1,10 × o dele | o solver escolhe o canto do fundo, como aprovado; senão, **parar antes da tarefa 5 e perguntar**. O canto fixo com espelho perde a melhor planta no lote assimétrico (E0, S2), e a 6.3 proíbe o espelho com contexto |
| R3 | alguma família, sozinha, leva mais que 1,25 × (tempo da linha de base ÷ 4) na casa grande | **parar antes da tarefa 5**: pergunta ao responsável, menos famílias ou mais tempo (DEC-0186) |
| R4 | num dos 5 pedidos, alguma família esgota o orçamento ou dá planta que a validação de hoje rejeitaria (geometria, acesso, janela, mobiliário) | registrar: cada uma consome uma resolução sem planta, e o pedido pode entregar 3 de 4. Entra na resposta à Q9 antes da tarefa 10 |
| R8 | na casa grande ou nos 3 quartos, alguma família é inviável ou esgota o orçamento com todas as janelas | registrar e avisar: a premissa da meta de 3 famílias (DEC-0185) cai naquele pedido. O plano segue, porque funciona com 2; a meta é revista com o responsável no relatório da tarefa 0 |
| R9 | na casa grande ou nos 3 quartos, uma família fica mais de 0,10 abaixo da melhor | registrar: o limiar a descartaria. O limiar é [X] e se recalibra na tarefa 12, sem mudança antes |
| R5 | sempre | os portões de tempo das tarefas 8 e 12 usam esta linha de base. Se ela se afastar mais de 10 % da do M1.2 (608,4 s no total, DEC-0200), registrar a causa |
| R6 | a linha de base tem planta rejeitada em algum pedido | registrar; a rejeição consome resolução no teto. Entra nos riscos da tarefa 12 e nos testes da tarefa 10 |
| R7 | um par de plantas de família fica abaixo do `min_diff`, contando espelho e equivalentes | registrar: os padrões proibidos vão empurrar uma das famílias para outra planta ou para fora. Sem mudança no plano |

### Tarefa 1: Ventilação cruzada medida: informação no relatório e aviso de mínimo (design 7.3, 11; DEC-0180, DEC-0185, DEC-0187)

**Arquivos:**
- Criar: `src/pygridplan/scoring/ventilation.py`.
- Modificar: `src/pygridplan/export/report.py`, `src/pygridplan/generators/cpsat.py` (notas da alternativa).
- Testar: `tests/test_cross_ventilation.py`, `tests/test_report.py`.

**Interfaces:**
- Consome: `window_sides` (a tarefa 2 troca por `legal_sides`), `frozen_plan`.
- Produz:
  - `CROSS_VALUES = {"opposite": 1.0, "adjacent": 0.5}` [X];
  - `facade_pair(sides: set[str]) -> Literal["opposite", "adjacent"] | None`;
  - `cross_rooms(plan: Plan, catalog: Catalog) -> list[Room]`: os cômodos com `window_need == "required"`;
  - `CrossSummary(rooms: int, adjacent: int, opposite: int)` (NamedTuple): `adjacent` conta quem tem duas fachadas só adjacentes, e `opposite` quem tem um par oposto;
  - `cross_summary(plan, catalog, defaults) -> CrossSummary`;
  - `minimum_met(plan, catalog, defaults) -> bool`: todo cômodo de `cross_rooms` da zona social tem duas fachadas, e pelo menos um dos demais também (ou não há demais);
  - `check_cross_ventilation(plan, catalog, defaults) -> list[Issue]`: vazio se o mínimo é atendido ou se `plan.site.attached_sides` não é vazio; senão, um `Issue` de código `cross_ventilation_minimum`. Os `room_ids` são as salas sem duas fachadas, mais todos os quartos quando nenhum deles tem duas;
  - `cross_value(plan, catalog, defaults) -> float | None`: média de `CROSS_VALUES` sobre `cross_rooms` (0 com uma fachada só); `None` sem nenhum (usado na tarefa 8).

- [ ] **Testes que falham** (valores conferidos nas plantas congeladas da S08, sem solver):
  - `test_facade_pair`: `{"front", "back"}` e `{"left", "right", "front"}` → `"opposite"`; `{"front", "left"}` → `"adjacent"`; `{"back"}` e `set()` → `None`;
  - `test_cross_summary_on_frozen_plans`: `small-lot` alt-1 → `CrossSummary(3, 2, 0)`; `small-lot` alt-2 → `(3, 1, 0)`; `three-bedroom` alt-1 → `(4, 1, 1)`; `three-bedroom` alt-2 → `(4, 3, 0)`;
  - `test_only_living_room_and_bedrooms_count`: `cross_rooms(three-bedroom alt-1)` tem os ids `{"sala", "suite", "quarto2", "quarto3"}`; banheiro, cozinha e lavanderia ficam fora;
  - `test_minimum`: `small-lot` alt-1 → `True`; `small-lot` alt-2 → `False` (a sala tem uma fachada só); `three-bedroom` alt-1 → `True`;
  - `test_minimum_warning_only_in_detached_lots`: `small-lot` alt-2 (encostado à esquerda) → `[]`; a mesma planta com `attached_sides = frozenset()` → um `Issue` com `code == "cross_ventilation_minimum"` e `room_ids == ("sala",)`;
  - `test_cross_value`: `small-lot` alt-1 → `pytest.approx(1 / 3)`; `three-bedroom` alt-1 → `0.375`; uma planta só com banheiro e cozinha → `None`;
  - `test_generated_plans_carry_the_minimum_check`: com `_phase` falso (no esquema do `_fake_phase` de `test_window_levels.py`, devolvendo a alt-4 dos 3 quartos) e `check_cross_ventilation` trocado por um que devolve um `Issue` sentinela, toda alternativa tem o sentinela nos avisos;
  - `test_report_shows_cross_ventilation`: o relatório de `three-bedroom` alt-1 tem "Ventilação cruzada: 2 de 4" e "1 por fachadas opostas"; o de `small-lot` alt-2 (encostado) tem a linha do mínimo como informação, com "não atendido" e "casa encostada".
- [ ] **Rodar** `tests/test_cross_ventilation.py tests/test_report.py`. Esperado: FALHA.
- [ ] **Implementar.**
  - As fachadas de um cômodo são os lados de `window_sides`.
  - Texto do cartão: "Ventilação cruzada: 2 de 4 (sala e quartos com janela possível em duas fachadas; 1 por fachadas opostas)".
  - Nos lotes encostados sem o mínimo, uma linha a mais: "Mínimo de ventilação (a sala e um quarto com duas fachadas): não atendido; só informação, porque a casa é encostada".
  - O `write_report` ganha `defaults: SiteDefaults | None = None` e carrega os padrões quando vier `None`.
  - O gerador acrescenta `check_cross_ventilation` às notas, depois de `check_ventilation`.
- [ ] **Rodar de novo.** Esperado: PASSA; suíte rápida e pyright sem falhas.
- [ ] **Commit:** `feat: report cross ventilation and warn when the minimum is missing`.

### Tarefa 2: Fachada: cômodo externo aberto não tapa, cercado não dá janela, aviso `porch_depth` (design 9; DEC-0179)

**Arquivos:**
- Modificar: `src/pygridplan/model/walls.py`, `src/pygridplan/scoring/score.py`, `src/pygridplan/validation/checks.py`, `src/pygridplan/scoring/ventilation.py`, `src/pygridplan/generators/cpsat.py` (notas), `src/pygridplan/model/site_defaults.py`, `data/site_defaults.yaml`.
- Testar: `tests/test_windows.py`, `tests/test_porch.py` (novo), `tests/test_site_defaults.py`, `tests/test_window_levels.py` (a regressão lenta passa a usar `legal_sides`).

**Interfaces:**
- Produz:
  - `window_sides(room, plan, min_distance_mm, see_through: frozenset[str] = frozenset()) -> set[str]`: os cômodos de `see_through` são ignorados, como se não existissem (nem como vizinho, nem como parede em frente);
  - `open_exteriors(plan, catalog, min_distance_mm) -> frozenset[str]`: ids dos cômodos `exterior` com `window_sides` não vazio, calculado na planta inteira;
  - `legal_sides(room, plan, catalog, min_distance_mm) -> set[str]`: `window_sides` com `see_through = open_exteriors(...)`. Passa a ser a regra da fachada na nota, na validação, na ventilação cruzada e no `form`;
  - `SiteDefaults.porch_depth_mm: tuple[int, int]` = `(2500, 3000)` em `data/site_defaults.yaml`, fonte `agente` [X, R: p6];
  - `check_porch_depth(plan, catalog, defaults) -> list[Issue]`, código `porch_depth`.

- [ ] **Testes que falham.** Plantas sintéticas, num lote de 10 × 25 m com recuo frontal de 3 m e a geometria explícita (restrições globais): nos lados ditos encostados, a casa vai até a divisa (`x = e`, `x2 = largura − e`, `y2 = fundo − e`, com `e` a meia parede externa).
  - `test_open_porch_does_not_block_the_room_behind` (design 12): casa encostada à esquerda e à direita, varanda na frente com a largura da casa e sala atrás. `legal_sides(sala) == {"front"}`, e `window_sides(sala, plan, 1500) == set()` (a função crua não muda);
  - `test_enclosed_porch_and_patio_give_no_window` (design 12): sala na frente, varanda no meio e quarto no fundo, casa encostada à esquerda, à direita e no fundo. `legal_sides(quarto) == set()`; o mesmo com o tipo `patio`;
  - `test_porch_on_an_attached_side_blocks` (ponto 3 da revisão): varanda ao lado do quarto, na divisa encostada, sem outro lado aberto. O quarto não ganha janela por ela;
  - `test_open_exteriors`: o id da varanda na 1.ª planta; vazio na 2.ª;
  - `test_old_plans_have_the_same_facades`: em todas as 16 plantas congeladas da S08, `legal_sides == window_sides` para todo cômodo (nenhuma tem cômodo externo);
  - `test_porch_depth`, com fundo útil (`useful_dims_mm`) perpendicular à parede comum:
    - varanda de 2,60 m de fundo e 4,00 m de largura na frente da sala → um aviso leve, com `room_ids == ("varanda", "sala")`, `recommended == 2500` e `actual == 2600`;
    - 3,10 m de fundo e 4,00 m de largura → aviso forte, com `recommended == 3000`;
    - 2,40 m de fundo e 2,00 m de largura (mais funda que larga) → aviso forte;
    - 2,40 m de fundo e 4,00 m de largura → nenhum;
    - pátio de 4,00 m de fundo → nenhum (céu aberto);
  - `test_site_defaults_porch_depth`: `porch_depth_mm == (2500, 3000)`, com a fonte `agente` registrada.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
  - Todos os chamadores de `window_sides` que julgam se um cômodo tem janela passam a `legal_sides`: `score.py` (`ventilation`), `checks.check_ventilation` (os dois ramos) e `ventilation.py`.
  - `check_porch_depth` vale para os cômodos `exterior` que dividem parede com um cômodo que tem `window_need`. Fica fora o `patio`, que é a céu aberto, numa constante `OPEN_AIR_TYPES = frozenset({"patio"})`.
  - Mensagens:
    - leve: "varanda de 2,60 m de fundo na frente da janela de sala: acima de 2,50 m, confira a luz";
    - forte: "… muito funda (acima de 3,00 m, ou mais funda que larga): sala pode ficar escura".
  - O gerador acrescenta `check_porch_depth` às notas.
- [ ] **Rodar de novo.** Esperado: PASSA, com o gabarito e a suíte rápida intactos (nenhuma planta de referência tem cômodo externo).
- [ ] **Commit:** `feat: let open exterior rooms pass the facade and warn on deep porches`.

### Tarefa 3: Entrada pela varanda (design 9, 12 "Testes"; DEC-0179)

**Arquivos:**
- Modificar: `src/pygridplan/validation/access.py` e `src/pygridplan/generators/cpsat.py` (valor das portas de entrada).
- Testar: `tests/test_entry.py` e `tests/test_entry_solver.py` (novo, fase 2 com topologia fixa).

**Interfaces:**
- Consome: `passages(plan)` e `MIN_PASSAGE_MM` (`access.py`).
- Produz: `entrance_hubs(plan: Plan, catalog: Catalog) -> dict[str, float]`.
  - Cada cômodo vale o seu `entrance_hub`.
  - Um cômodo `exterior` e atravessável vale o maior `entrance_hub` entre os atravessáveis fora da zona íntima com que divide parede ≥ `MIN_PASSAGE_MM`. Ele nunca herda de outro externo.
  - `entry_value` e `check_entry` passam a usar `entrance_hubs`.

- [ ] **Testes que falham:**
  - `test_porch_inherits_the_living_room_hub` (design 12): casa encostada dos dois lados, varanda na frente e sala atrás, com 3,00 m de parede comum. `entrance_hubs(...)["varanda"] == 1.0`, `entry_value(...) == (1.0, "varanda")` e `check_entry(...) == []`, sem `no_main_entrance`;
  - `test_porch_next_to_a_bedroom_inherits_nothing`: varanda na frente, só junto de um quarto, e a sala no fundo, sem entrada → `0.0`, e `check_entry` dá `no_main_entrance` (sem nenhum cômodo com `hub`, `entry_value` seria `None`);
  - `test_porch_next_to_the_kitchen_inherits_half`: `0.5`, e `check_entry` dá `kitchen_entrance` com `room_ids == ("varanda",)`;
  - `test_short_shared_wall_does_not_count`: 800 mm de parede comum → `0.0`;
  - `test_patio_and_gourmet_inherit_too` (Q3): o mesmo valor com `patio` e com `area_gourmet` no lugar da varanda;
  - `test_solver_enters_through_the_porch`:
    - pedido varanda e sala, nessa ordem, com `window_rule = "relaxed"` (nenhuma janela obrigatória: o teste é só da entrada);
    - casa encostada à esquerda e à direita, então só a frente tem porta de entrada;
    - fase 2 com topologia fixa `[1, 2, 0, 1, 0, 1, 0, 1, 1, 2]` (varanda na frente e sala atrás), `Attempt(False, 0, 2.0)`, `Furnishing()`;
    - situação `"ok"`, e `check_entry` da planta é `[]`.
    - O teste falha hoje pela validação: a varanda vale 0, e a sala não tem entrada.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
  - No `_phase`, para cada cômodo externo atravessável `i` e cada vizinho elegível `j`, uma booleana `via[i, j]` que implica `adj(i, j)`.
    - A soma das `via[i, j]` de `i` é ≤ a soma das portas de entrada de `i`: no máximo uma, e só quando `i` é a entrada.
    - O termo da porta de `i` passa a `WEIGHTS["entry"] · Σ_j hub_j · via[i, j]`, linear, no lugar de `entrance_hub(types[i]) · gate`.
  - O `social` do banheiro social continua pelos tipos.
  - O efeito do termo no solver (pôr a varanda junto da sala) só aparece na fase 1. Quem o confere é o pedido com varanda da tarefa 12, na conferência visual.
- [ ] **Rodar de novo.** Esperado: PASSA.
- [ ] **Commit:** `feat: let an exterior room inherit the entrance hub of its neighbour`.

### Tarefa 4: Janela pela face do recorte e através do cômodo externo, no solver (design 7.4, 9; DEC-0185)

**Arquivos:**
- Modificar: `src/pygridplan/generators/cpsat.py` (`_phase`).
- Testar: `tests/test_void_windows.py` (novo, fase 2 com topologia fixa).

**Interfaces:**
- Consome: `legal_sides` (tarefa 2).
- Produz, dentro do `_phase`, para as tarefas 7 e 8:
  - todo recorte ganha coordenadas (`x`, `x2`, `y`, `y2` por `add_element` nas linhas, como `family()` da E0) e `wide[v]`, que implica os dois lados ≥ `ceil(window_min_distance_mm / GRID)`;
  - `touch_sides(ci, cj) -> dict[str, BoolVar]`: os 4 casos de hoje, por lado de `ci`; `touch` passa a ser o OU deles;
  - `facing(i, side) -> BoolVar`: o cômodo `i` tem janela possível no lado `side`. Vale o OU de:
    - o lado da caixa (`on_side` na frente; `window_on` nos outros);
    - um recorte presente e largo encostado naquele lado (`touch_sides(cells[i], c)[side]`, `present`, `wide[v]`);
    - um cômodo externo `j` encostado naquele lado e aberto **no mesmo sentido**: o lado `side` de `j` é lado da caixa com janela possível (`on_side` na frente; `window_on`, com `legal`, nos outros) ou dá para um recorte largo.
  - A restrição de janela passa a `sides = [facing(i, s) for s in ("front", "back", "left", "right")]`. Sai o comentário "a face voltada para um recorte não conta".

- [ ] **Testes que falham**, todos com `g._phase(..., topology=..., furnishing=g.Furnishing())`.
  - **Montagem comum:**
    - lote de 12 × 30 m, recuos frontal 3000, fundo 1500, laterais 1500;
    - casa encostada **só à esquerda**: o modelo prende `bx1` na divisa, e a folga da esquerda fica abaixo de 1500. A da direita fica ≥ 1500 pelo recuo;
    - `Attempt(False, voids, 2.0)`: só sala e quarto têm janela obrigatória;
    - malha 2 × 3: sala (`0, 1, 0, 1`), cozinha (`1, 2, 0, 1`), quarto (`0, 1, 1, 2`) e banheiro (`0, 1, 2, 3`).
    - O quarto fica preso: à esquerda, a divisa; na frente, a sala; atrás, o banheiro. A única janela possível dele é a face direita.
  - `test_room_gets_a_window_through_a_wide_void`:
    - pedido sala, cozinha, quarto e banheiro, nessa ordem;
    - recorte no canto do fundo à direita (`1, 2, 1, 3`), topologia `[2, 3, 0, 1, 0, 1, 1, 2, 0, 1, 0, 1, 1, 2, 0, 1, 2, 3, 1, 2, 1, 3]` e `Attempt(False, 1, 2.0)`;
    - resultado: situação `"ok"` e `legal_sides(quarto) == {"right"}`;
  - `test_void_must_touch_the_room`: a cozinha passa a ocupar `1, 2, 0, 2` e o recorte, `1, 2, 2, 3`. O quarto encosta na cozinha → `"infeasible"`;
  - `test_narrow_void_gives_no_window`: a topologia do 1.º teste, com `window_min_distance_mm = 10000` nos padrões → `"infeasible"`. A faixa edificável tem cerca de 10,3 m, e o recorte não chega a 10 m de lado;
  - `test_room_gets_a_window_through_an_open_porch`:
    - pedido sala, cozinha, quarto, banheiro e varanda, nessa ordem;
    - a varanda no lugar do recorte (`1, 2, 1, 3`), aberta à direita, e `Attempt(False, 0, 2.0)`;
    - resultado: `"ok"` e `legal_sides(quarto) == {"right"}`;
  - `test_closed_porch_gives_no_window`: o mesmo, com `window_min_distance_mm = 10000`. A varanda deixa de ter lado aberto → `"infeasible"`;
  - `test_solver_windows_are_legal_in_the_plan` (ponto 3 da revisão): em cada planta `"ok"` acima, a premissa vale (`side_clearance_mm` do quarto < 1500 à esquerda), e todo cômodo com janela obrigatória tem `legal_sides` não vazio.
- [ ] **Rodar.** Esperado: FALHA nos dois testes `"ok"` (o modelo de hoje não aceita a face do recorte nem a varanda); os `"infeasible"` já passam e servem de controle.
- [ ] **Implementar.**
- [ ] **Rodar de novo.** Esperado: PASSA, com a suíte rápida intacta. Rodar também a lenta `test_every_room_that_asks_for_a_window_gets_one` (5 pedidos) e anotar o tempo dela contra o da tarefa 0.
- [ ] **Commit:** `feat: accept windows across wide voids and open exterior rooms in the solver`.

### Tarefa 5: Famílias no modelo (design 7.1; DEC-0183, DEC-0187)

**Arquivos:**
- Criar: `src/pygridplan/generators/families.py`, `src/pygridplan/scoring/shape.py`, `tests/fixtures/plans/m1-3-mockup/{wide,long,l-shape}.json`.
- Modificar: `src/pygridplan/generators/cpsat.py`.
- Testar: `tests/test_families.py` (novo), `tests/test_shape.py` (novo), `tests/test_window_levels.py`.

**Interfaces:**
- Produz:
  - `Family(NamedTuple)`, com `name: str`, `grid: tuple[int, int]` (colunas, faixas), `ratio: Literal["long", "wide"] | None` e `void: bool` (um recorte num dos dois cantos do fundo);
  - `FAMILIES = (Family("comprido", (4, 8), "long", False), Family("L", (6, 6), None, True), Family("largo", (6, 6), "wide", False))`, com malha e canto conforme R1 e R2 da tarefa 0;
  - `RESERVE = "reserva"`; `FAMILY_LABELS = {"comprido": "comprido", "L": "em L", "largo": "largo", "reserva": "forma livre"}`, com outro nome para não se confundir com o `LABELS` do relatório;
  - `RATIO = 1.15` e `VOID_MIN_SHARE = 0.10`, os dois [X];
  - `Attempt` ganha `family: Family | None = None` como último campo. A tentativa de uma família leva `voids = 1` no L e `0` nas outras, e o `cap` do degrau (1,5 ou 2,0);
  - `solve_layout(..., family: str | None = None)`, que resolve só aquela família, nos dois níveis de janela e nos dois tetos;
  - `scoring/shape.py`: `VoidRegion(cells: tuple[Rect, ...], touches: frozenset[str])`, `void_regions(plan) -> list[VoidRegion]` e `plan_form(plan) -> str`. Os valores de `plan_form` são `"largo"`, `"comprido"`, `"quase quadrada"`, `"L"`, `"U"` e `"recortes"`, portados de `raw-data/metrics.py` da E0.

- [ ] **Testes que falham:**
  - testes existentes que comparam tentativas com tuplas de 3, que já não são iguais a um `Attempt` de 4 campos. Passam a montar `g.Attempt(...)`:
    - `ALL` e `RELAXED` em `tests/test_window_levels.py`;
    - `test_shapes_proven_infeasible_are_not_tried_again` e `test_shapes_proven_infeasible_attached_are_not_tried_again` em `tests/test_generate.py`, que comparam com `(True, *shape)`;
  - `test_families`: a ordem dos nomes é `("comprido", "L", "largo")`, mais as malhas e os rótulos;
  - `test_plan_form`: `wide` → `"largo"`, `long` → `"comprido"`, `l-shape` → `"L"`; as 16 plantas congeladas da S08 → `"largo"`, `"comprido"` ou `"quase quadrada"`, nenhuma com recorte;
  - `test_family_silhouette_proportion_and_void` (lento; design 12), com os 4 cômodos do `one-bedroom` num lote de 15 × 30 m com os recuos da casa grande:
    - comprido: medidas externas com fundo ≥ 1,15 × largura e `plan_form` `"comprido"`;
    - largo: largura ≥ 1,15 × fundo e `"largo"`;
    - L: `"L"`; a região vazia toca o fundo da caixa e uma lateral; os dois lados ≥ 1500 mm; área ≥ 10 % da caixa;
  - `test_attempts_have_no_family_by_default`: toda tentativa de `_attempts` tem `family is None`; o modelo sem família continua o de hoje (os testes atuais do gerador passam sem mudança).
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
  - **Malha:** `P, Q = min(family.grid[0], n, W // gap), min(family.grid[1], n, H // gap)`, com o piso de 1 de hoje.
  - **Proporção:** nas medidas externas (`GRID · faixas + ext`), em inteiros, como `family()` da E0.
  - **L:** o único recorte é obrigatório; os dois lados ≥ `ceil(window_min_distance_mm / GRID)`, o mesmo limite de `wide`; área ≥ `VOID_MIN_SHARE` × caixa; `c.r2 == q` e (`c.c1 == 0` ou `c.c2 == p`).
  - **Fixtures:** transcrição do mockup a 13 unidades por metro, com `y_mm = (390 − y − h) / 13 · 1000`. O retângulo "jardim" fica fora, e o esquema do L anda 100 mm para a direita, porque o mockup é anterior à DEC-0166. O site é o da casa grande. O docstring de `tests/test_shape.py` registra isso.
  - **Limite das fixtures:** são plantas de teste do `form`. O L passa 175 mm do recuo direito e não passa por `validate_geometry` nem por `check_site`.
- [ ] **Rodar de novo.** Esperado: PASSA.
- [ ] **Commit:** `feat: add the long, L and wide form families to the layout model`.

### Tarefa 6: Contas rápidas 1 e 2 (design 6.1, 12 "Testes")

**Arquivos:**
- Modificar: `src/pygridplan/generators/cpsat.py`, `src/pygridplan/generators/families.py`.
- Testar: `tests/test_quick_checks.py` (novo).
- Criar: `tests/fixtures/plans/m1-3-e1-baseline/` (cópia das plantas de família da tarefa 0, semente 0).

**Interfaces:**
- Consome: `room_floor`, `_bounds`, `Furnishing`, `Staircase.min_depth` (M1.2 e G).
- Produz:
  - `family_box(family: Family, width_mm: int, depth_mm: int) -> tuple[int, int]`, em `families.py`: a maior caixa externa da família dentro da faixa edificável, em mm inteiros e sem arredondar para a malha (é condição necessária). Comprido: `(min(W, 100 · H // 115), H)`; largo: `(W, min(H, 100 · W // 115))`; L: `(W, H)`, com o 115 vindo de `RATIO`;
  - `_area_needed(request, catalog, furnishing) -> float` (m²): a soma que o `_no_fit_message` já faz, extraída para servir aos dois;
  - `quick_check(request, catalog, family, furnishing, defaults) -> str | None`, em `cpsat.py` (ele usa `_area_needed`, `_bounds` e `Furnishing`; em `families.py`, formaria um ciclo de importação, porque o `cpsat` importa `Family`): `None` quando passa, ou o motivo em português, que começa por "área" ou por "lados".
    - **Área:** `_area_needed` ≤ área da caixa × (1 − `VOID_MIN_SHARE` se `family.void`), e, no L, os dois lados da caixa maiores que `window_min_distance_mm`.
    - **Lados:** todo cômodo cabe em algum sentido na caixa útil (caixa − `ext`). Sem conjunto, com o lado mínimo e a área mínima que o modelo exige; com conjunto, com algum par da escada (`min_depth`).

- [ ] **Testes que falham:**
  - `test_family_box`: com `W = 12000` e `H = 22000`, comprido `(12000, 22000)`, largo `(12000, 10434)` e L `(12000, 22000)`;
  - `test_quick_check_rejects_the_wide_family_on_the_small_lot` (ponto 1 da revisão): `small-lot` encostado à esquerda → largo com motivo que começa por `"área"`; comprido → `None`;
  - `test_quick_check_sides`: um pedido em que um cômodo com conjunto não cabe na caixa do largo em nenhum sentido, mas cabe na do comprido → motivo do largo começa por `"lados"`; comprido → `None`;
  - `test_quick_checks_never_reject_a_solved_plan` (design 12), sem solver:
    - as plantas de família da tarefa 0 (semente 0, já com a G), copiadas para `tests/fixtures/plans/m1-3-e1-baseline/`, passam no `quick_check` da família delas, com o pedido e o site delas;
    - cada planta congelada da S08 com família pela proporção passa no da sua família; as "quase quadradas", sem família, ficam fora;
    - os 3 esquemas do mockup passam nas suas famílias com o pedido da casa grande;
    - **margens finas:** antes da G, o largo do `one-bedroom` passava por 0,14 m², e o do `basic-program` por 1,2 m². As plantas da S08 e da E0 foram feitas com os mínimos de antes da G. Se uma delas falhar só pelos mínimos novos, sai do teste com um comentário, e a planta da tarefa 0 cobre o caso. Uma planta da tarefa 0 que falhe é erro da conta rápida;
  - os testes atuais do `_no_fit_message` continuam passando sem mudança de texto.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
- [ ] **Rodar de novo.** Esperado: PASSA.
- [ ] **Commit:** `feat: discard form families that cannot fit before solving`.

### Tarefa 7: `form` no lugar de `compactness`; custo só do recorte inútil; parede externa (design 7.1, 7.3, 7.4)

**Arquivos:**
- Modificar: `src/pygridplan/scoring/shape.py`, `src/pygridplan/scoring/score.py`, `src/pygridplan/generators/cpsat.py`, `src/pygridplan/export/report.py` (`LABELS`).
- Testar: `tests/test_shape.py`, `tests/test_score.py`, `tests/test_cpsat.py`.

**Interfaces:**
- Consome: `void_regions` (tarefa 5), `legal_sides` (tarefa 2), `facing` e `wide` (tarefa 4).
- Produz:
  - `useful_regions(plan, catalog, defaults) -> list[VoidRegion]`. Uma região é útil quando:
    - os dois lados da caixa da região são ≥ `window_min_distance_mm`;
    - e algum cômodo com `window_need` tem `legal_sides` não vazio e todos os seus lados legais dão para células dela.
  - `form_value(plan, catalog, defaults) -> float`: 1 − área das regiões inúteis ÷ caixa envolvente;
  - `exterior_wall_mm(plan, catalog) -> int`: contorno dos cômodos com `exterior: false`, nos eixos;
  - `WEIGHTS["form"] = 3.0`, no lugar de `compactness` (o peso se recalibra na tarefa 12); `LABELS["form"] = "Forma"`;
  - `_exact_and(model: cp_model.CpModel, pos: Sequence[IntVar], neg: Sequence[IntVar]) -> IntVar`, em `cpsat.py`: uma booleana que vale **se e só se** todos os `pos` valem e nenhum `neg` vale (`OnlyEnforceIf` com o literal e com a negação).

- [ ] **Testes que falham:**
  - `test_rectangle_form_is_one`: a casa básica → `1.0`. Substitui `test_basic_house_compactness_is_one`;
  - `test_mockup_forms_are_one`: `wide`, `long` e `l-shape` → `1.0`. O recorte do L é a única janela do banho e da suíte;
  - `test_useless_void_costs`: `l-shape` com o banho e a suíte trocados por `closet` → `pytest.approx(1 - 38.64 / 153.6)`;
  - `test_narrow_void_is_not_useful`: um L sintético com recorte de 1,20 m que dá a única janela de um quarto → `form_value < 1`. O motivo é a regra da caixa da região (os dois lados ≥ `window_min_distance_mm`, 1,5 m), a mesma do `wide` no solver;
  - `test_form_coherence` (gabarito do design 7.3), uma guarda contra uma mudança futura do `form` ou do `ventilation`, que já passa com a implementação: no pedido da casa grande, os critérios `form` de `long` e `l-shape` são ≥ o de `wide`, e a `ventilation` de `wide` é < 1 (dois banheiros no escuro);
  - `test_exterior_wall`: `wide` → `42000`, `long` → `44800`, `l-shape` → `49600`;
  - `test_exact_and_is_exact`: num modelo de 4 booleanas fixas (2 em `pos`, 2 em `neg`), para cada uma das 16 combinações, o literal vale o esperado, e fixá-lo no valor oposto torna o modelo `INFEASIBLE`;
  - `test_useful_void_in_the_solver_plan`: a planta do `test_room_gets_a_window_through_a_wide_void` (tarefa 4) tem `form_value == 1.0`;
  - `tests/test_cpsat.py`: os dois `criteria["compactness"] >= 0.95` passam a `criteria["form"] >= 0.95`;
  - `tests/test_report.py:36`: `"Compacidade"` passa a `"Forma"`.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
  - **Literais nos dois sentidos.** `useful[v]` usa literais negados ("sem outra fachada"). Se eles valessem num sentido só, o solver negaria uma fachada real do cômodo para chamar o recorte de útil e fugir do custo. Por isso:
    - `wide[v]` passa a valer **se e só se** os dois lados ≥ `ceil(window_min_distance_mm / GRID)`: duas booleanas `vw_ok` e `vh_ok`, cada uma com `OnlyEnforceIf` nos dois sentidos, e `wide[v] = _exact_and([vw_ok, vh_ok], [])`;
    - `facing(i, side)` é a igualdade com o OU das partes (`AddMaxEquality`), não uma implicação;
    - `on_side`, `window_on` e `touch_sides`, que já existem ou vêm da tarefa 4, são conferidos nos dois sentidos; o que valer num só ganha o outro.
  - **Fase 1:**
    - `only[i, v] = _exact_and([touch_v(i)], [outra(i, v)])`, para cada cômodo `i` com `window_need`. `touch_v(i)` é o OU de `touch_sides(cells[i], c_v)`; `outra(i, v)` é o OU das partes de `facing(i, ·)` que não passam por `v`;
    - `useful[v] = _exact_and([present[v], wide[v], any_only_v], [])`, com `any_only_v` igual ao OU dos `only[i, v]` (`AddMaxEquality`);
    - o custo de hoje, `VOID_FIXED · present + VOID_CELL · cells`, só vale com `present` e sem `useful[v]` (uma booleana auxiliar e uma `IntVar` igual a `cells` quando ela vale).
  - **Fase 2:** o vazio descontado é `box_area − Σ rect_area − Σ_v área_v · useful[v]`, com `área_v = vw · vh` (`add_multiplication_equality`).
  - Some o [construtor: formulação] da 7.4 do design.
- [ ] **Rodar de novo.** Esperado: PASSA. Os 6 testes do gabarito (`test_owner_rankings.py`) não mudam: passam `test_three_bedroom_first_place`, `test_three_bedroom_order_of_the_plans_that_follow_the_rules` e `test_small_lot_best_two`; continuam `xfail` estrito `test_small_lot_first_place`, `test_small_lot_last_place` e `test_three_bedroom_last_place`. Toda planta congelada é retângulo, e `form = compactness = 1`.
- [ ] **Commit:** `feat: replace compactness with form and charge only useless voids`.

### Tarefa 8: `cross_ventilation` na nota e no solver (design 7.3; DEC-0180, DEC-0185)

**Arquivos:**
- Modificar: `src/pygridplan/scoring/score.py`, `src/pygridplan/generators/cpsat.py`, `src/pygridplan/export/report.py` (`LABELS["cross_ventilation"] = "Ventilação cruzada"`).
- Testar: `tests/test_cross_ventilation.py`, `tests/test_score.py`, `tests/test_cpsat.py`.

**Interfaces:**
- Consome: `cross_value`, `cross_rooms`, `CROSS_VALUES` (tarefa 1); `facing` (tarefa 4).
- Produz: `WEIGHTS["cross_ventilation"] = 0.4` [X, provisório até a Q1]. Com 0,4, o gabarito da S08 se mantém, por uma margem pequena, pela conta só de geometria feita para este plano (seção "Riscos").

- [ ] **Testes que falham:**
  - `test_cross_ventilation_order` (design 12), em plantas sintéticas de um cômodo, num lote solto:
    - quarto de ponta a ponta, com frente e fundo legais → `1.0`;
    - quarto de canto → `0.5`;
    - quarto com uma fachada → `0.0`;
    - banheiro com duas fachadas → o critério não se aplica (`cross_value` é `None`);
  - `test_score_includes_cross_ventilation`: em `three-bedroom` alt-1, o critério vale `0.375`, com peso `WEIGHTS["cross_ventilation"]`;
  - `test_more_weight_more_cross_ventilation` (lento): `one-bedroom`, k = 4, com o peso em 0 e em 3 (monkeypatch de `WEIGHTS`). A média de `cross_value` das alternativas com 3 é ≥ a com 0;
  - os 6 testes do gabarito continuam como estão (3 passam e 3 `xfail` estrito, tarefa 7).
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
  - Para cada cômodo de `cross_rooms`:
    - `two_i` = pelo menos 2 dos 4 `facing`;
    - `opp_i` = (frente e fundo) ou (esquerda e direita);
    - valor = `adjacent · two_i + (opposite − adjacent) · opp_i`.
  - O termo entra no objetivo com o peso, dividido pelo número de cômodos, nas duas fases e na escala dos outros termos.
- [ ] **Rodar de novo.** Esperado: PASSA.
- [ ] **Portão de tempo intermediário** (método da DEC-0149): resolver só o comprido na casa grande, semente 0 (`solve_layout(family="comprido")`), 3 vezes, e comparar a mediana com a mediana das 3 execuções do `comprido-4x8` semente 0 da tarefa 0.
  - Mediana mais de 15 % acima: **parar** e simplificar antes da tarefa 9. Opções, nesta ordem:
    1. o termo de ventilação só na fase 2;
    2. `facing` de recorte e de cômodo externo só para os cômodos com `window_need`;
    3. perguntar ao responsável.
  - Anotar em "Medições".
- [ ] **Commit:** `feat: score cross ventilation and steer the solver towards it`.

### Tarefa 9: Rodada de famílias (design 7.2: encosto, nível de janela, família, reserva)

**Arquivos:**
- Modificar: `src/pygridplan/generators/cpsat.py` (`_first_round` substitui `_attach_if_needed`; o `generate_alternatives` passa a chamá-lo com `families=()` e `ceiling=max_attempts`, e o comportamento fica o de hoje até a tarefa 10).
- Testar: `tests/test_family_round.py` (novo, com `_phase` falso); `tests/test_window_levels.py`: `test_windows_come_after_the_boundary_and_before_the_shape` passa a chamar `g._first_round(THREE, CATALOG, DEFAULTS, 0, 1, 1, g.Furnishing(), families=(), ceiling=20)`, com a mesma sequência esperada.

**Interfaces:**
- Consome: `quick_check` (tarefa 6), `Family`, `FAMILIES`, `RESERVE`, `Attempt.family` (tarefa 5).
- Produz:
  - `_Round(NamedTuple)`:
    - `request: Request`, com o encosto que deu certo;
    - `found: dict[str, _Found]`, por família, na ordem em que foram resolvidas, com `"reserva"` quando for o caso;
    - `caps: dict[str, float]`, família → teto que deu planta (a tarefa 10 continua dele em diante);
    - `out: dict[str, str]`, família → motivo (`"lados"` ou `"área"` da conta rápida, `"inviável"`, `"orçamento"`, `"teto"`);
    - `attach_note: Issue | None`;
    - `resolutions: int`;
    - `level: bool`, o nível de janela da rodada;
    - `unproven: bool`, como o `_Found.unproven` de hoje: a planta veio de um nível depois de outro que esgotou o orçamento;
  - `_first_round(request, catalog, defaults, seed, batches, min_diff, furnishing, *, families: Sequence[Family], ceiling: int) -> _Round`.

**Algoritmo** (as definições 1, 3 e 4):

```
resoluções = 0                                         # definição 1: vale para a rodada inteira, em todos os encostos
para cada encosto (o do pedido; se ele não tem lado encostado e não deu planta: ATTACH_SEQUENCE)
  esgotou_antes = False
  para cada nível de janela de _attempts (todas; só as obrigatórias)
    fora = famílias reprovadas no quick_check          # saem da rodada inteira, sem contar resolução
    esgotou = False
    para cap em (1,5; 2,0)
      para cada família fora de `fora`
        se resoluções ≥ teto e a rodada já tem planta: as famílias não tentadas saem com "teto"; devolve a rodada
                                                       # definição 1: antes da 1.ª planta, o teto não para
        _solve([Attempt(nível, voids da família, cap, família)], proibidos = plantas da rodada, semente = seed + plantas achadas)
        planta: guarda, com o cap; resoluções += 1
        orçamento: fora[família] = "orçamento"; esgotou = True; resoluções += 1
        inviável: não conta; no cap 2,0, fora[família] = "inviável"
      alguma família deu planta: as outras saem ("inviável" neste teto, ou "orçamento"); devolve a rodada (nível, unproven = esgotou_antes)
    se não esgotou:                                    # definição 4: a reserva só roda num nível sem orçamento esgotado
      reserva: _solve(SHAPE_ATTEMPTS do nível)
      planta: guarda em "reserva"; resoluções += 1; devolve a rodada
      orçamento: esgotou = True; resoluções += 1
    esgotou_antes = esgotou_antes or esgotou
  sem_prova = `esgotou` do último nível tentado
  encosto do próprio pedido e sem_prova: GenerationError de orçamento
  ATTACH_SEQUENCE e sem_prova: anota e segue para o próximo encosto
fim: algum encosto da ATTACH_SEQUENCE ficou sem prova → GenerationError de orçamento
     senão → rodada vazia (o gerador dá o _no_fit_message, como hoje)
```

- **Prova pelo nível relaxado, família por família.** O nível relaxado contém o outro: uma família provada inviável nele também é inviável com todas as janelas (`test_relaxed_proof_settles_an_exhausted_window_search`). Mas a prova de uma família não resolve o orçamento esgotado de outra. Por isso, o nível seguinte tenta todas as famílias de novo, e `sem_prova` olha só o último nível.
- **Com `families=()`**, o laço das famílias não roda: só a reserva, em cada nível, com o encosto de hoje. É o `_attach_if_needed` de hoje, com o teto no lugar das 20 tentativas.

- [ ] **Testes que falham:**
  - `test_window_before_variety` (design 12): o comprido é inviável com todas as janelas, e o L e o largo dão planta → a rodada tem L e largo no nível com todas as janelas. O comprido sai com "inviável", sem tentativa em 2,0 (o L e o largo já deram planta em 1,5), e nenhuma tentativa relaxada é feita;
  - `test_relaxed_only_when_no_family_nor_reserve` (design 12): tudo inviável com todas as janelas → o nível relaxado tenta as 3 famílias de novo;
  - `test_cap_two_only_when_no_family_at_one_and_a_half`: tudo inviável em 1,5 e o comprido dá planta em 2,0 → os tetos tentados são `[1.5, 1.5, 1.5, 2.0, …]`;
  - `test_timed_out_family_leaves_the_level`: o L esgota o orçamento → `out["L"]` tem "orçamento", o L não é tentado em 2,0 no mesmo nível, e `resolutions` conta a tentativa;
  - `test_reserve_when_no_family_fits`: as famílias são inviáveis nos dois tetos → as tentativas seguintes são as `SHAPE_ATTEMPTS` do nível, e `found` tem `"reserva"`;
  - `test_attach_after_every_family_is_proven_infeasible`: solta, tudo inviável; encostada à esquerda, o comprido dá planta → `request` encostado à esquerda e `attach_note` com "casa encostada";
  - `test_round_seeds_follow_the_plans_found`: com as 3 dando planta, sementes `seed`, `seed + 1` e `seed + 2`; com o comprido inviável, o L recebe `seed`;
  - `test_relaxed_rule_keeps_families` (ponto 4 da revisão): com `window_rule = "relaxed"`, toda tentativa tem `all_windows` falso, e as 3 famílias são tentadas;
  - `test_reserve_skipped_in_a_level_with_a_timeout` (definição 4): com todas as janelas, o comprido esgota o orçamento e o L e o largo são inviáveis nos dois tetos → nenhuma tentativa da reserva nesse nível; o nível relaxado tenta as 3 famílias de novo; quando o L dá planta nele, `unproven` é verdadeiro;
  - `test_ceiling_stops_the_round_only_after_a_plan`: com `ceiling=2`, o comprido dá planta e o L esgota → o largo não é tentado, e a rodada volta com o comprido e `resolutions == 2`. Com o comprido e o L esgotando, o largo é tentado mesmo assim e dá planta → `resolutions == 3`;
  - `test_budget_error_needs_a_timeout_in_the_last_level`: no encosto do pedido, o comprido esgota com todas as janelas e tudo é inviável no nível relaxado → sem erro, e a sequência de encosto é tentada; se o comprido esgota também no relaxado → `GenerationError` com "orçamento", sem tentar encostar;
  - `test_attach_sequence_raises_budget_at_the_end`: pedido solto, tudo inviável solto; encostado à esquerda, o largo esgota no último nível; nos outros dois encostos, tudo inviável → os 3 encostos são tentados, e só então sai o `GenerationError` de orçamento;
  - `test_no_families_is_todays_sequence`: com `families=()`, as tentativas dos 3 quartos são as de hoje (`ALL` e depois `RELAXED`, conforme a prova), e os testes de `tests/test_window_levels.py` e de `tests/test_generate.py` passam sem mudança, salvo o citado em "Testar".
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
- [ ] **Rodar de novo.** Esperado: PASSA, com a suíte rápida intacta. O gerador ainda não usa as famílias.
- [ ] **Commit:** `feat: solve one plan per form family before the free-form reserve`.

### Tarefa 10: Seleção por família, vagas, teto e motivos (design 7.2, itens 3 a 7; 6.8; DEC-0138, DEC-0186)

**Arquivos:**
- Modificar: `src/pygridplan/generators/cpsat.py` (o `generate_alternatives` passa a chamar `_first_round(..., families=FAMILIES, ceiling=...)`), `src/pygridplan/generators/families.py`.
- Testar: `tests/test_family_selection.py` (novo), `tests/test_generate.py`, `tests/test_window_levels.py`, `tests/test_report.py`.
- Testes que fixam a sequência de tentativas de hoje passam a fazer `monkeypatch.setattr(g, "FAMILIES", ())`:
  - o `_fake_phase` de `tests/test_window_levels.py` (cobre os testes que o usam);
  - `test_shapes_proven_infeasible_are_not_tried_again` e `test_shapes_proven_infeasible_attached_are_not_tried_again`, em `tests/test_generate.py`.
  - Os outros testes do gerador conferem propriedades e continuam sem mudança, salvo os citados abaixo.

**Interfaces:**
- Consome: `_first_round`, `_Round.caps` (tarefa 9).
- Produz:
  - `FAMILY_THRESHOLD = 0.10` [X];
  - `keep_families(scores: Mapping[str, float], k: int) -> tuple[list[str], dict[str, str]]`: as mantidas pela nota, e as que saem, com o motivo (`"threshold"` ou `"surplus"`). No empate, vale a ordem de `FAMILIES`;
  - `generate_alternatives(..., max_resolutions: int | None = None)`: substitui `max_attempts`; `None` dá `max(k, len(FAMILIES))`;
  - `STOP_REASONS["ceiling"]` = "o teto de {n} resoluções da rodada acabou antes de achar outra planta válida". Substitui `"attempts"`;
  - `FAMILY_OUT_CODE = "family_out"`, um `Issue` por família que saiu, igual em todas as plantas (como `FEWER_CODE`);
  - `Alternative.family: str = ""`.

**Fluxo:**
1. Cada planta da rodada passa pelas validações de hoje (geometria, acesso, janela obrigatória, mobiliário) e pelo `_best_orientation`. A planta rejeitada tira a família, com o motivo.
2. `keep_families` separa as mantidas.
3. As vagas vão em rodízio entre as mantidas, começando pela de maior nota.
   - Cada vaga é um `_solve` da família, no nível da rodada, com os tetos de `caps[família]` em diante (1,5 e 2,0, ou só 2,0).
   - Os proibidos são todas as plantas vistas, com os espelhos e as equivalentes, e a semente é `seed + plantas vistas`.
   - A família cuja vaga é inviável ou esgota o orçamento sai do rodízio.
   - A reserva completa as vagas como hoje.
4. A rodada para com K plantas, com o teto ou quando nenhuma família tem mais planta. O motivo vem do último `_solve` da rodada:
   - `timeout`, se ele esgotou o orçamento, mesmo que o teto tenha acabado junto (pode haver mais plantas com mais lotes);
   - `ceiling`, se o teto acabou depois de uma planta ou de uma rejeição;
   - `infeasible` ou `windows`, como hoje, se ele provou que não há mais.
5. As plantas saem pela nota (design 7.2, item 7).

- [ ] **Testes que falham** (`_phase` falso e notas forjadas, salvo onde dito):
  - `test_keep_families`:
    - `{"comprido": .90, "L": .85, "largo": .79}` com k = 4 → `(["comprido", "L"], {"largo": "threshold"})`;
    - `{"comprido": .9, "L": .9, "largo": .9}` com k = 2 → `(["comprido", "L"], {"largo": "surplus"})`;
  - `test_dropped_family_does_not_fill` (design 12): as vagas só usam famílias mantidas;
  - `test_fill_in_turns_by_score`: mantidas L (0,92) e comprido (0,90), e o largo descartado. Com k = 4, sobra 1 vaga, que vai para o L. Com k = 6, as vagas vão para L, comprido e L;
  - `test_ceiling_counts_timeouts_and_rejections_not_proofs`: o L esgota o orçamento (conta), o largo sai nas contas rápidas (não conta) e o comprido dá planta → 2 vagas do comprido. Uma vaga rejeitada também conta;
  - `test_ceiling_is_the_reason_for_fewer`: `max_resolutions=2`, k = 4 → "2 de 4" e "teto de 2 resoluções". Substitui `test_attempt_limit_is_the_reason_for_fewer` e `test_rejected_plans_that_use_up_the_attempts_are_the_reason_for_fewer`; `test_all_attempts_rejected_raises` passa a esperar "teto";
  - `test_timeout_wins_over_the_ceiling`: o último `_solve` esgota o orçamento no momento em que o teto acaba → o motivo é o de `timeout`. O `test_exhausted_budget_is_the_reason_for_fewer` de hoje continua sem mudança ("1 de 3", "esgotou o orçamento", "--batches"): com as famílias, o L e o largo da 1.ª rodada já recebem padrões proibidos e, pelo remendo do teste, 1 lote só;
  - `test_same_topology_stretched_is_not_repeated` (design 12): quando o comprido já deu planta, o `_solve` do L recebe nos proibidos o padrão dela, o espelho e as equivalentes;
  - `test_plans_sorted_by_score_with_family`: a saída vem por nota decrescente, com `alt.family` preenchido;
  - `test_family_out_issues_repeat_in_every_plan`: os `family_out` são iguais em todas as plantas;
  - `test_k1_and_k6` (ponto 5 da revisão): com k = 1, 3 resoluções e 1 planta, a melhor; com k = 6, teto 6;
  - `test_narrow_lot_fills_from_the_long_family` (ponto 1 da revisão): `small-lot` com o largo reprovado nas contas rápidas e o L inviável → 4 plantas do comprido, com `family_out` de largo ("área") e L;
  - `test_tiny_program` (ponto 2 da revisão; solver real, como os testes de hoje): `sala` e `cozinha` com k = 6 dão de 1 a 5 plantas, com os motivos. `test_no_more_different_plans_is_the_reason_for_fewer` e `test_cli_generate_says_why_there_are_fewer_plans` mantêm "não há mais"; o número em "N de 6" passa ao valor medido, explicado no commit;
  - os lentos `test_same_request_same_plans_when_the_search_stops_at_its_budget` (reprodutibilidade nas duas execuções simultâneas, agora com famílias) e `test_every_room_that_asks_for_a_window_gets_one` (4 plantas, todas com janela) continuam sem mudança, salvo a resposta à Q9.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
- [ ] **Rodar de novo**, a suíte rápida e os lentos citados. Esperado: PASSA.
- [ ] **Commit:** `feat: select alternatives by form family under the resolution ceiling`.

### Tarefa 11: Relatório e CLI (design 11; DEC-0138)

**Arquivos:**
- Modificar: `src/pygridplan/export/report.py`, `src/pygridplan/__main__.py`.
- Testar: `tests/test_report.py`.

**Interfaces:**
- Consome: `Alternative.family`, `FAMILY_LABELS` (tarefa 5), `exterior_wall_mm` (tarefa 7), `FAMILY_OUT_CODE` e `FEWER_CODE`.
- Produz:
  - o título do cartão com o rótulo da família, no formato de hoje: "Alternativa 1 · comprido — nota 0,93". Sem família (`family == ""`), o título fica o de hoje, "Alternativa 1 — nota 0,93";
  - a linha "Parede externa: 45,0 m (+7 % sobre a mais compacta da rodada)"; na mais compacta, "(a mais compacta da rodada)";
  - o quadro da rodada no topo, com os avisos `fewer_alternatives` e `family_out` uma vez só e fora dos cartões;
  - na CLI, o rótulo da família entre o nome e a nota ("alt-1  comprido  nota 0,93  avisos 2"; sem família, a linha de hoje) e os `family_out` no stderr, como o `FEWER_CODE`.

- [ ] **Testes que falham:**
  - `test_report_card_shows_family_and_exterior_wall`, com alternativas dos 3 esquemas do mockup: o HTML tem "Alternativa 1 · largo — nota", "comprido", "em L", "42,0 m (a mais compacta da rodada)", "44,8 m (+7 %" e "49,6 m (+18 %";
  - `test_round_issues_shown_once`: com o mesmo `fewer_alternatives` e o mesmo `family_out` em 3 plantas, cada mensagem aparece uma vez no HTML;
  - `test_report_without_family_is_unchanged`: `Alternative` com `family == ""` tem o título "Alternativa 1 — nota", e o resto do cartão é o de hoje;
  - `test_cli_prints_the_family`: a CLI, com um pedido pequeno, imprime o nome da família em cada linha.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
- [ ] **Rodar de novo.** Esperado: PASSA.
- [ ] **Commit:** `feat: show the form family, exterior wall and round notices in the report`.

### Tarefa 12: Calibração e bancada (design 7.3 "Gabarito", 12 "Pronta quando"; DEC-0149, DEC-0185, DEC-0186)

**Arquivos:**
- Criar, na pasta `docs/research/notes/Bancada do gerador/raw-data/m1-3-e1/` da tarefa 0: `gabarito.py`, `run-e1.sh` e `bench-e1.jsonl`.
- Modificar: o `README.md` dessa pasta (criado na tarefa 0), `src/pygridplan/scoring/score.py` (pesos), `tests/test_owner_rankings.py` (só se a Q1 pedir) e "Medições".

- [ ] **Gabarito sem solver:** rankings das plantas congeladas da S08 com `cross_ventilation` em 0,4, 0,5, 0,75, 1,0 e 1,5. Aplicar a resposta à Q1:
  - (a) o maior peso que mantém os 6 testes do gabarito como estão (3 passam e 3 `xfail` estrito);
  - (b) peso 1,0, e `test_small_lot_best_two` vira `xfail(strict=True)` com o motivo ("a alt-1 ventila 2 cômodos por fachadas adjacentes; a alt-2, 1").
  - Sem resposta até aqui, fica a (a), registrada como provisória.
- [ ] **Peso de `form`:** continua 3,0, salvo se a bancada mostrar o L perdendo só pela forma. Nesse caso, a correção passa pelo teste de coerência.
- [ ] **Bancada** (DEC-0149): `main` (com a G) e o branch alternados, 3 rodadas, os 5 pedidos, k = 4, semente 0. Os tempos dos portões são medianas das 3 rodadas. Anotar por pedido:
  - tempo e notas;
  - famílias entregues e os `family_out`;
  - ventilação cruzada (`cross_summary`) e parede externa;
  - plantas rejeitadas e resoluções gastas.
- [ ] **Portões** (critério de pronto da E1):
  1. **Famílias:** casa grande e 3 quartos com 3 famílias. Com 2, a etapa só fecha com o motivo medido e o ok do responsável.
  2. **Janela:** o teste lento de regressão `test_every_room_that_asks_for_a_window_gets_one` continua passando como está: 4 plantas em cada um dos 5 pedidos, todas com janela em todo cômodo que a pede. Se o teto der 3 de 4 num pedido porque uma família foi descartada, vale a resposta à Q9.
  3. **Perdas:** toda perda de alternativa em relação à linha de base vem explicada.
  4. **Tempo**, nas medianas (proposta da Q7): o total ≤ o total da linha de base; cada pedido até +10 % sobre o dele, que é o ruído medido (DEC-0200). Acima disso num pedido, simplificar antes de perguntar ao responsável, com o ganho medido.
- [ ] **Saídas para a conferência:**
  - os 5 pedidos em `C:\Users\paulo\AREA_DE_TRABALHO\PyGridPlan\out\plans\m1-3-e1\<pedido>\` (JSON, DXF, `report.html`);
  - um pedido só para a conferência, sem portão: o `small-lot` com uma varanda de 6 m², encostado dos dois lados, para ver a fachada pela varanda e a entrada.
- [ ] **Commit:** `docs: calibrate the E1 weights and record the bench`; e, se os pesos mudarem, `feat: calibrate form and cross ventilation weights`.

### Tarefa 13: Fechamento (definição de pronto, CLAUDE.md)

- [ ] Suíte rápida, suíte lenta e pyright sem falhas.
- [ ] Revisão final independente (superpowers:requesting-code-review), com os críticos e importantes corrigidos.
- [ ] Documentos:
  - mvp.md 5.4, 5.6, 8, 9, 20.1 (itens 1 e 2), 21.1, 22.2, 22.3 e 24.3 (design 14);
  - teoria do gerador (`docs/theory/cpsat-generator.md`), seções 1.2, 3.4, 4.1, 5 e 7;
  - nota na 7.3 do design do M1.2: a escada entra nas contas rápidas;
  - o estado da E1 no design do M1.3, o README e o DECISOES.md.
- [ ] Conferência visual do responsável sobre as saídas da tarefa 12. Depois dela, a declaração de estado da etapa.

---

## Riscos

1. **Gabarito contra `cross_ventilation` (medido sem solver, conferido pela revisão).** No lote pequeno, a alt-1 está só 0,004 abaixo da alt-2 na nota (0,762 contra 0,766; 0,0805 na soma ponderada, com soma de pesos efetiva de 19,5). A alt-1 tem 2 cômodos com duas fachadas adjacentes (critério 1/3); a alt-2, 1 (1/6).
   - Com adjacentes em 0,5, um peso acima de cerca de 0,48 põe a alt-1 na frente, e `test_small_lot_best_two` falha. Com o peso provisório de 0,4, a margem é de 0,0138 na soma (cerca de 0,0007 na nota): o gabarito se mantém, mas por pouco.
   - Com adjacentes em 0,25, a virada vem em peso ≈ 0,97.
   - Nos 3 quartos, a ordem [1, 3, 4, 2] não muda com peso nenhum: as 4 plantas têm o mesmo critério (0,375).
   - A alt-1 do lote pequeno é a pior do gabarito do responsável (`test_small_lot_last_place`, `xfail`): o critério que ele pediu vai contra o ranking dele naquele lote. É a pergunta Q1.
2. **Tempo.** A E0 mediu as 4 famílias em 259,5 s contra 257,2 s, sem os termos novos (`facing`, ventilação, recorte útil). O teto de 4 limita as resoluções, não o custo de cada uma. Os portões são os das tarefas 8 e 12; a tarefa 4 só mede o tempo do teste lento, para saber cedo.
3. **Diversidade entre famílias, não medida na E0.** Os padrões proibidos podem empurrar uma família para uma planta pior ou para fora. A tarefa 0 (R7) mede depois, sem solver.
4. **Meta de 3 famílias e "4 de 4".** A meta pode falhar por limiar, por padrão proibido ou pelo teto. E a família descartada consome a resolução dela (6.8, "contando famílias descartadas"): com K = 4 e uma família abaixo do limiar, a rodada entrega 3 de 4, e o teste de regressão de janela, que exige 4 plantas, falha. É a pergunta Q9. Na E0, a casa grande teve as famílias a menos de 0,03 umas das outras; a R9 da tarefa 0 mede os 5 pedidos.
5. **A G muda os mínimos.** Por isso a linha de base vem depois do merge dela. A conta rápida 1 usa o mesmo `_area_needed` do gerador e acompanha a mudança.
6. **Comportamento antigo em casos raros.** O teto substitui as 20 tentativas: uma planta rejeitada passa a custar uma vaga. Mudam `test_attempt_limit_is_the_reason_for_fewer`, `test_rejected_plans_that_use_up_the_attempts_are_the_reason_for_fewer`, `test_all_attempts_rejected_raises` e o "N de 6" de `test_no_more_different_plans_is_the_reason_for_fewer` e de `test_cli_generate_says_why_there_are_fewer_plans`. A R6 mede quantas rejeições a linha de base tem.
7. **Nenhum pedido de referência tem varanda.** A fachada e a entrada pela varanda só se testam em plantas sintéticas e em fase 2 com topologia fixa. Mitigação: o pedido de conferência com varanda na tarefa 12.
8. **`--k 1` fica até 3 vezes mais lento** que hoje, porque as 3 famílias rodam para escolher a melhor. Fica documentado na CLI.

## Estimativa

- 14 tarefas. A 0 e a 12 são quase só máquina: cerca de 45 min e cerca de 1 h30.
- Trabalho do agente, no modo subagent-driven, com revisão por tarefa: cerca de 18 a 24 h, em 2 ou 3 sessões.
  - As mais pesadas são a 4, a 7, a 9 e a 10 (cerca de 2 h cada).
  - A 1, a 2, a 3, a 6 e a 11 levam cerca de 1 h cada.
- Caminho crítico: 0 → 4 → 5 → 7 → 8 → 9 → 10 → 12. A 1, a 2 e a 3 vêm antes da 4 (a 4 consome o `legal_sides` da 2); a 6 vem depois da 5, porque usa `Family`. Todas mexem no `cpsat.py` e por isso vão em sequência, na ordem dos números.

## Perguntas ao responsável

1. **Q1, peso da ventilação cruzada contra o gabarito:**
   - (a) o maior peso que mantém o gabarito (até ≈ 0,48, com adjacentes em 0,5; a soma de pesos efetiva é 19,5, então é um desempate fraco);
   - (b) peso 1,0, com `test_small_lot_best_two` virando `xfail` explicado.
   - Recomendo (a) na E1 e rever na conferência visual, com as plantas novas na mão.
2. **Q2:** o aviso de mínimo de ventilação é aviso comum nos lotes soltos e só informação nos encostados? Recomendo sim.
3. **Q3:** a herança da entrada vale para todo cômodo externo atravessável (pátio e área gourmet, além da varanda)? Recomendo sim; a regra é a mesma.
4. **Q4 (opcional):** um recorte que dá a **segunda** fachada a uma sala ou a um quarto também conta como útil? A regra aprovada exige que seja a única janela. Recomendo manter a regra estrita na E1, medir na tarefa 12 quantos recortes do L mudariam de classe e decidir depois.
5. **Q5:** o aviso `porch_depth` entra na E1, com 2,50 e 3,00 m em `data/site_defaults.yaml` até existir `site_rules`? Recomendo sim; ele vem junto com "a varanda não tapa".
6. **Q6:** os avisos da rodada (`fewer_alternatives` e `family_out`) aparecem uma vez, num quadro no topo do relatório? Recomendo sim.
7. **Q7, tolerância do portão de tempo:** o design pede o tempo de cada pedido ≤ o da linha de base (12). Como o ruído chega a 10 % (DEC-0200), a proposta é comparar medianas de 3 rodadas alternadas: o total ≤ o da linha de base, e cada pedido até +10 % sobre o dele. Acima disso num pedido, simplificar antes de perguntar. Concorda?
8. **Q8: aprovação do plano** (Proposta → Aprovada) e modo de execução. Recomendo **subagent-driven**: as 14 tarefas dependem das interfaces umas das outras (`facing`, `Attempt.family`, `_Round`), e um erro no gerador custaria uma bancada inteira.
9. **Q9: teto, vagas e "4 de 4"** (definições 1 e 5; risco 4):
   - (a) **"4 de 4" contra o teto.** A família descartada pelo limiar consome a resolução dela, e com K = 4 a rodada entrega 3 de 4. As duas regras aprovadas se chocam (DEC-0187). Opções:
     - (i) o teto vence: o pedido entrega 3 de 4, com o motivo `ceiling` e o `family_out` da família descartada, e o teste de regressão aceita 3 só nesse caso;
     - (ii) o "4 de 4" vence: a família descartada não conta no teto, e o tempo desse pedido sobe até 25 %, contra o portão de tempo.
     - Recomendo (i), decidido depois da R9 da tarefa 0: se nenhum dos 5 pedidos descarta família, o choque não aparece nas referências.
   - (b) **K menor que 3:** o teto é `max(K, número de famílias)`, e com K = 1 as 3 famílias rodam para escolher a melhor (`--k 1` até 3 vezes mais lento, risco 8). Recomendo sim.
   - (c) **Vagas em rodízio** entre as famílias mantidas, começando pela de maior nota, em vez de todas para a de maior nota. O texto aprovado só diz "começando pela de maior nota"; o rodízio serve ao anti-objetivo "quatro vezes a mesma forma". Recomendo o rodízio.
   - (d) **Antes da 1.ª planta, o teto não para a rodada.** Assim, nenhum pedido que hoje dá planta passa a dar erro; no pior caso, 6 resoluções sem planta por encosto, contra 2 de hoje, só quando tudo esgota o orçamento. Recomendo sim.

## [X] e [construtor] do design: o que este plano resolve

**Resolvidos:**
- formulação da família no modelo (7.1, 16) → tarefa 5;
- formulação do recorte útil na fase 1 e na fase 2 (7.4, 16) → tarefa 7;
- algoritmo das contas rápidas 1 e 2 (16) → tarefa 6;
- teto de resoluções (6.8, 17.5) → 4 [R], com a definição de resolução, o `max(K, famílias)` e o teto que só para depois da 1.ª planta [A] (Q9);
- formulação da herança da entrada (9) → tarefa 3, com a regra da DEC-0179;
- lado aberto do cômodo externo (9) → definição 7;
- nomes de funções, códigos e mensagens da E1 → interfaces das tarefas.

**Continuam [X], calibráveis:**
- proporção de 1,15;
- recorte do L com pelo menos 10 % da caixa;
- limiar de 0,10;
- 1,0 e 0,5 da ventilação cruzada e o peso dela;
- peso de `form`;
- limites do `porch_depth` (R: p6, com fonte `agente`).

**Ficam para depois da E1** (E2 a E5): número de esquemas e de voltas, implantação, envelope de 1,0 a 1,3 × alvos, quadrado de 2,0 m, layers de áreas e caminhos, campos novos do `save_plan`, formulação do abrigo de carro na malha, nomes dos avisos do abrigo e da churrasqueira, pesos de `outdoor` e das preferências fracas (6.3), e ordem de retirada (4.1).

## Medições

Preenchido na execução: linha de base, S1 e S2 (tarefa 0), portão intermediário (tarefa 8) e bancada final (tarefa 12).
