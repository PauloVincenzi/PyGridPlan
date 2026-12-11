# M1.2 — Dimensionamento pelo mobiliário: plano de implementação

Versão: 0.3 · Criado em: 2026-11-22 · Atualizado em: 2026-12-11 · Status: **concluído** (aprovado em 2026-12-06, DEC-0195; fechado na S13, DEC-0195 a DEC-0205)

> **Para agentes:** sub-skill obrigatória: superpowers:subagent-driven-development, tarefa por tarefa, com superpowers:test-driven-development em cada uma e a skill `karpathy-guidelines`. Os passos usam checkbox (`- [ ]`).

**Objetivo:** o gerador só propõe cômodos em que o mobiliário mínimo do perfil escolhido cabe, e mostra os móveis no relatório e no DXF.

**Arquitetura:**
- `fits` é um oráculo CP-SAT pequeno por cômodo, com o alcance dentro do modelo (grafo de passagens).
- A partir dele sai uma escada (largura útil → menor profundidade útil) por conjunto, que entra no modelo da planta como uma restrição `element` por cômodo.
- Cada alternativa pronta passa por uma checagem exata, que grava o arranjo em `Plan.furniture`.

**Tecnologia:** Python 3.13, OR-Tools CP-SAT, pydantic, PyYAML e ezdxf, todas já no projeto.

**Design:** [docs/design/m1-2-furniture-sizing.md](../design/m1-2-furniture-sizing.md) (versão 0.3, aprovado). Cada tarefa cita a seção que implementa. Dados: [data/furniture.yaml](../../data/furniture.yaml), já promovidos e com teste (`tests/test_furniture_data.py`).

## O que mudou da versão 0.1

A 0.1 foi escrita antes da DEC-0139 e da calibração 2. Mudanças:

| Origem | Mudança | Tarefas |
|---|---|---|
| DEC-0139, resposta 5 | quartos pela ordem da NBR (casal, duplo, solteiro), e não todos de casal | 2 |
| DEC-0139, resposta 2 | o `room_types.yaml` **não muda**: nos cômodos com conjunto, o mínimo do catálogo sai do modelo e fica só como aviso | 7 |
| DEC-0168 | a quebra de simetria só junta cômodos com o mesmo conjunto; a diversidade continua sem o mobiliário | 7 |
| DEC-0169 | as paredes de porta do cômodo de entrada incluem a lateral da metade da frente | 6 |
| DEC-0171 | o portão de tempo compara com o M1.1 fechado, medido na mesma rodada, pelo método da DEC-0149 | 7 |
| decisão do agente | `target_below_furniture` só para alvo pedido; `warn` sem piso de mobiliário; `[]` com o piso do catálogo | 7 |
| leitura do código | o teste das camas de solteiro no `mcmv` deixa de dizer "qualquer profundidade" (camas giradas cabem em 2,50 de largura com profundidade grande); o mínimo da escada vira um retângulo, usado pela checagem, pelo relatório e pela mensagem de "não coube" | 3, 5, 6, 8 |
| pedido da S13 | duas tarefas fora do marco, no mesmo branch e em commits próprios | 11, 12 |

As respostas 1, 3, 4, 6, 7 e 8 confirmam o que a 0.1 já previa.

## O que mudou na versão 0.3

Desvios da execução em relação ao texto da 0.2, corrigidos no lugar:

- **Tarefa 4:** o laço de cortes em Python (`MAX_REACH_ROUNDS`, `REACH_GRID_MM`) foi trocado pelo grafo de passagens dentro do modelo (`PASSAGES = 2` retângulos opcionais, uma resolução por chamada, `SOLVE_BUDGET_S`). A zona da porta é sempre a raiz do alcance, e o alcance é exato na grade de 10 mm. `test_round_limit_returns_none` saiu. A calibração de k = 2 está em `docs/research/notes/Bancada do gerador/raw-data/m1-2/oracle/` (scripts, logs e tabelas).
- **Tarefa 5:** `staircase(spec, grid, wall_ext, max_aspect)` independe do lote (`STAIR_MAX_SIDE_MM = 8000`); `furniture_minimums(specs, wall_ext, max_aspect, grid=100)`; cache em disco em `out/cache`.
- **Tarefa 7:** a regra 4 tem dois casos (escada vazia; nenhuma entrada cabe no maior lote); o caso "só além da proporção 2,5" foi descartado por impossível.
- **Revisão final:** erros de ids de mobiliário inválidos na CLI, um só formatador de metros, título "Mobiliário" na tabela do relatório, nomes em português no `export-dxf` de um plano salvo, validação de assentos dos itens de preenchimento. Os achados e as correções ficam registrados no DECISOES.md.

## Restrições globais

- Nenhuma dependência nova.
- Medidas em **mm inteiros**. O oráculo trabalha em unidades de **10 mm**; o alcance é exato na grade de 10 mm do oráculo.
- Mensagens ao usuário e documentos em português; nomes de arquivos, código e commits em inglês, com Conventional Commits (CLAUDE.md).
- Teste antes do código (TDD). Testes que rodam o gerador inteiro levam `@pytest.mark.slow`; os do oráculo e da escada são rápidos.
- Nenhum valor numérico novo em `src/`: os números de mobiliário vêm de `data/furniture.yaml`. Constantes de calibração (passagens, orçamento de tempo) ficam no topo do módulo, com comentário.
- O oráculo é determinístico: `num_workers = 1`, semente fixa.
- **Comandos no worktree** (o venv é o da `main`): `PYTHONPATH=src ../../PyGridPlan/.venv/Scripts/python -m pytest -m "not slow" -q` e `pyright --pythonpath ../../PyGridPlan/.venv/Scripts/python.exe`. Cada tarefa fecha com os dois sem falhas. Linha de base da suíte rápida: 211 passam, 3 `xfail` (gabarito).
- Os testes existentes só mudam quando uma decisão aprovada muda o comportamento que eles fixam, e a tarefa diz qual.
- Commits autorizados pelo responsável, um por tarefa, depois do plano de commits mostrado a ele.

## Pontos para a revisão

Os cinco casos que o design implica e que nenhum teste principal cobre. Cada um tem teste na tarefa dona:

1. **Valor personalizado absurdo** (folga negativa, dimensão zero, id inexistente): erro de validação em português, nunca um modelo inviável silencioso. Tarefas 1 e 2.
2. **Lista explícita com id repetido** (`["criado_mudo", "criado_mudo"]`): duas unidades, não uma. Tarefa 2.
3. **Programa sem quarto:** leitos = 0, a sala fica com o conjunto base (4 assentos), sem erro. Tarefa 2.
4. **Alvo pedido menor que o mínimo do mobiliário** (lavabo pedido com 1 m²): aviso `target_below_furniture`, e o gerador usa o mínimo. Tarefa 7.
5. **Plano JSON antigo, sem `furniture`:** carrega e exporta igual a hoje. Tarefas 6, 8 e 9.

---

### Tarefa 1: Campos de mobiliário no pedido (design 9)

**Arquivos:** modificar `src/pygridplan/model/request.py`; testar em `tests/test_request.py`.

**Interfaces:**
- Produz:
  - `FurnitureOverrides(clearances: dict[str, int], items: dict[str, ItemSize], room_min_width: dict[str, int])`, com `ItemSize(w: int > 0, d: int > 0)`, folgas `>= 0` e larguras `> 0`, todos com padrão vazio;
  - `Request.furniture_profile: Literal["nbr", "mcmv", "ergonomico", "folgado"] = "ergonomico"`;
  - `Request.furniture_rule: Literal["enforce", "warn"] = "enforce"`;
  - `Request.furniture_overrides: FurnitureOverrides = FurnitureOverrides()`;
  - `RoomRequest.furniture: str | tuple[str, ...] | None = None`.

- [ ] **Testes que falham:**
  - `test_request_furniture_defaults`: os padrões acima;
  - `test_room_furniture_accepts_set_id_list_or_empty`: `"quarto_duplo"`, `["cama_king", "criado_mudo"]` e `[]` passam;
  - `test_furniture_overrides_reject_non_positive_sizes`: `{"items": {"cama_casal": {"w": 0, "d": 1900}}}` e `{"clearances": {"lateral_cama": -1}}` levantam `ValidationError`.
- [ ] **Rodar** `tests/test_request.py`. Esperado: FALHA.
- [ ] **Implementar** os modelos pydantic congelados, no padrão `_Frozen` do arquivo. A existência dos ids é checada na tarefa 2, que conhece os dados.
- [ ] **Rodar de novo.** Esperado: PASSA; suíte rápida verde.
- [ ] **Commit:** `feat: add furniture profile, rule and overrides to the request`.

### Tarefa 2: Modelo de mobiliário: perfis, personalização e conjunto de cada cômodo (design 4, 6, 9)

**Arquivos:** criar `src/pygridplan/model/furniture.py`; testar em `tests/test_furniture_model.py`.

**Interfaces:**
- Consome: `Request`, `RoomRequest` e `FurnitureOverrides` (tarefa 1); `load_sources`, `check_sourced` e `DATA_DIR` (`model/sources.py`).
- Produz:
  - `ItemSpec(id, name, w, d, wall: bool, zones: dict[str, int], side_zone: int | None, nightstand: bool, short_side_on_wall: bool, sleeps: int, seats: int)`. As folgas já vêm resolvidas em mm; o lado `side` fica em `side_zone`, e uma folga ausente na cadeia de perfis não entra no dicionário;
  - `RoomSpec(items: tuple[ItemSpec, ...], min_width: int | None, door_width: int, door_depth: int, circulation: int, free_zones: tuple[FreeZone, ...])`, congelado e hashável (chave de cache da tarefa 5 e comparação da tarefa 7), com `FreeZone(w: int, d: int)` e o círculo convertido no quadrado do diâmetro;
  - `load_furniture(path=DATA_DIR / "furniture.yaml") -> FurnitureData`;
  - `set_spec(set_id: str, profile: str, data: FurnitureData, overrides: FurnitureOverrides = FurnitureOverrides()) -> RoomSpec`: os itens base do conjunto, sem as regras do programa (usado pela CLI da tarefa 5);
  - `room_specs(request: Request, data: FurnitureData) -> dict[str, RoomSpec]`, só para os cômodos com conjunto ou com lista explícita não vazia;
  - `profile_label(request, data) -> str`, ex.: `"ergonômico · impor · 2 valores personalizados"`.

- [ ] **Testes que falham:**
  - `test_profile_fallback_resolves_missing_values`: no `ergonomico`, `frente_pia` = 850 (vem do `nbr`) e `lateral_cama` = 600; no `folgado`, `entre_camas` = 600 (vem do `ergonomico`);
  - `test_missing_clearance_means_no_zone`: no `nbr`, o box não tem zona `front`;
  - `test_mcmv_profile_uses_its_own_sizes_and_free_zones`: cama de solteiro com `w == 900`; banheiro com `min_width == 1500` e um `FreeZone(1500, 1500)`; quarto com `FreeZone(1200, 1500)`; varanda sem módulo;
  - `test_door_zone_depth_uses_door_front_or_circulation`: `mcmv` 1200, `ergonomico` 600, `nbr` 500; `door_width == 800`;
  - `test_overrides_replace_profile_values`: `lateral_cama: 700` e `guarda_roupa_casal: {w: 2100, d: 600}` aparecem no `RoomSpec` do 1.º quarto;
  - `test_unknown_ids_raise_portuguese_error`: folga, item ou conjunto inexistente levanta `ValueError` com o id na mensagem;
  - `test_explicit_list_counts_repeats`: `["criado_mudo", "criado_mudo", "cama_casal"]` dá 3 itens;
  - `test_empty_list_skips_the_room`: `[]` tira o cômodo do resultado;
  - `test_bedrooms_follow_nbr_order`: 4 cômodos `quarto` sem `furniture` recebem os itens de `quarto_casal`, `quarto_duplo`, `quarto_solteiro` e `quarto_solteiro`, nessa ordem; um cômodo `quarto_solteiro` no meio deles não muda a contagem;
  - `test_explicit_set_overrides_bedroom_order`: com `"furniture": "quarto_duplo"` no 1.º quarto, ele é duplo e o 2.º continua duplo (a posição conta todos os `quarto`);
  - `test_seats_follow_beds`: 3 quartos (casal 2 + duplo 2 + solteiro 1 = 5 leitos) dão sofá de 3 + poltrona + sofá de 2; 2 quartos (4 leitos) dão o conjunto base;
  - `test_program_without_bedrooms_keeps_base_living_set`;
  - `test_dining_table_goes_to_living_room_without_dining_room`: a mesa de 4 está na sala sem `sala_jantar`/`copa` e não está quando há um dos dois;
  - `test_types_without_set_are_not_checked`: escritório sem lista não aparece; com `["mesa_4"]`, aparece.
- [ ] **Rodar** `tests/test_furniture_model.py`. Esperado: FALHA.
- [ ] **Implementar.**
  - `load_furniture` valida com pydantic e chama `check_sourced` em cada medida.
  - O fallback segue `profiles.<p>.fallback`.
  - Quartos: os cômodos `quarto`, na ordem do pedido, levam `quarto_casal`, `quarto_duplo` e, do 3.º em diante, `quarto_solteiro`, salvo `furniture` explícito (design 6, regra 4). A ordem fica numa constante do módulo, com comentário.
  - Os assentos seguem a ordem do design 6.1: sofá de 3 + poltrona, depois sofá de 2, depois poltronas.
  - Os leitos somam `sleeps` dos conjuntos **resolvidos** de todos os cômodos, inclusive das listas explícitas.
  - O `paired_side` vira `side_zone = max(lateral, entre_camas)` quando o conjunto tem 2 ou mais camas de solteiro.
- [ ] **Rodar de novo.** Esperado: PASSA.
- [ ] **Commit:** `feat: resolve furniture profiles, overrides and room sets`.

### Tarefa 3: Oráculo `fits`, sem o alcance (design 5, regras 1–5 e 7–9; design 7.2)

**Arquivos:** criar `src/pygridplan/validation/furniture.py`; testar em `tests/test_fits.py`.

**Interfaces:**
- Consome: `RoomSpec`, `ItemSpec` e `set_spec` (tarefa 2); `Rect` (`model/plan.py`).
- Produz:
  - `Placed(item: str, body: Rect, rotation: int, zones: tuple[Rect, ...])`, em coordenadas locais do cômodo, origem no canto inferior esquerdo;
  - `Segment = tuple[str, int, int]`: (lado `"left" | "right" | "bottom" | "top"`, início, fim) em mm locais;
  - `fits(spec: RoomSpec, width: int, depth: int, door_walls: Sequence[Segment] | None = None) -> tuple[Placed, ...] | None`; `None` em `door_walls` libera qualquer parede;
  - `arrangement_errors(spec, width, depth, placed) -> list[str]`, conferência independente das regras, sem CP-SAT.

- [ ] **Testes que falham** (casos do design 5, conferidos à mão):
  - `test_double_bedroom_nbr_fits_240_by_290`;
  - `test_double_bedroom_nbr_does_not_fit_240_by_280`;
  - `test_double_bedroom_nbr_needs_240_width`: 2300 × 3500 dá `None` (cama com a cabeceira em qualquer parede pede 2400 numa direção);
  - `test_arrangement_respects_rules`: para cada caso que cabe, `arrangement_errors(...) == []`;
  - `test_nightstand_may_sit_in_bed_side_zone`: casal `nbr` em 2400 × 2900 cabe **só** com essa regra: com `nightstand=False`, dá `None`;
  - `test_table_short_side_may_touch_wall`: `RoomSpec` só com `mesa_4` no `nbr` cabe em 1950 × 2300 (1200 + 750 por 800 + 2 × 750); com `short_side_on_wall=False`, dá `None` (precisaria de 2700);
  - `test_twin_beds_mcmv_side_by_side`: `quarto_duplo` no `mcmv` cabe em 2600 × 3600 (0,90 + 0,80 + 0,90, a conta da D2) e não cabe em 2500 × 3000. Se o oráculo discordar de um dos dois, refazer a conta à mão e relatar antes de mudar o teste;
  - `test_free_zone_blocks_bodies_not_zones`: no banheiro `mcmv`, o quadrado de 1500 não cruza corpo nenhum;
  - `test_door_zone_restricted_to_given_walls`: com `door_walls=[("left", 0, 900)]`, a zona da porta fica nesse trecho; com um trecho de 700 mm, dá `None`;
  - `test_fits_is_deterministic`: duas chamadas devolvem o mesmo arranjo.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar** com `cp_model` em unidades de 10 mm, `num_workers = 1` e `random_seed = 0`.
  - Cada móvel tem giro em 4 valores e, por giro, intervalos opcionais (`new_optional_interval_var`).
  - Corpos não se sobrepõem entre si (`add_no_overlap_2d`). Corpos também não cruzam zonas, módulos nem a zona da porta: use booleanos de separação por par, porque zona pode sobrepor zona.
  - O encosto (`wall`) liga o lado de trás a uma das 4 paredes.
  - A largura mínima do cômodo vale para o lado menor: `min(width, depth) >= spec.min_width`.
- [ ] **Rodar de novo.** Esperado: PASSA, e o arquivo de teste inteiro em menos de 10 s.
- [ ] **Commit:** `feat: add furniture fit oracle with composition rules`.

### Tarefa 4: Alcance no oráculo (design 5, regra 6; design 7.2)

**Arquivos:** modificar `src/pygridplan/validation/furniture.py`; testar em `tests/test_fits.py`.

**Interfaces:**
- Consome: `fits` e `Placed` (tarefa 3).
- Produz:
  - `reachable(width, depth, placed, door: Rect, circulation: int) -> bool`;
  - constantes `PASSAGES = 2` e `SOLVE_BUDGET_S` (execução: o laço com `REACH_GRID_MM` e `MAX_REACH_ROUNDS` foi trocado pelo grafo de passagens);
  - `fits` passa a garantir o alcance.

- [ ] **Testes que falham:**
  - `test_reachable_false_when_body_splits_room`: um corpo de parede a parede separa uma zona da porta;
  - `test_reachable_respects_circulation_width`: uma passagem de 450 mm falha com `circulation=500`; uma de 500 mm passa com `circulation=500`; a de 450 passa com `circulation=400`;
  - `test_fits_rejects_layout_without_reach`: um conjunto montado para que o único arranjo sem sobreposição deixe uma zona isolada dá `None`;
  - `test_round_limit_returns_none` (removido na execução, junto com o laço de cortes).
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
  - Rasterizar na grade de 10 mm (`UNIT`), exata em múltiplos dela.
  - Erodir o espaço livre por meia `circulation` e fazer o flood fill a partir da zona da porta. Toda zona de uso precisa tocar uma célula alcançada. Uma passagem com exatamente `circulation` de largura passa.
  - No modelo, em vez de um laço de cortes: grafo de passagens (zona da porta como raiz, zonas de uso grossas e `PASSAGES` retângulos opcionais), uma resolução só.
- [ ] **Rodar de novo.** Esperado: PASSA, incluindo os testes da tarefa 3.
- [ ] **Commit:** `feat: require reachable use zones in the fit oracle`.

### Tarefa 5: Escada, medição de custo e `furniture-minimums` (design 7.3, 7.5, 7.6)

**Arquivos:**
- modificar `src/pygridplan/validation/furniture.py` e `src/pygridplan/__main__.py`;
- testar em `tests/test_staircase.py`;
- relatório na seção "Medições" deste plano.

**Interfaces:**
- Consome: `fits`, `RoomSpec`, `set_spec`, `room_specs` e `load_furniture`.
- Produz:
  - `Staircase(min_depth: dict[int, int])`, de largura útil (mm) para a menor profundidade útil (mm), na grade `grid·k − wall_ext`;
  - `staircase(spec: RoomSpec, grid: int, wall_ext: int, max_aspect: float) -> Staircase`, com `@lru_cache` e cache em disco; independe do lote (`STAIR_MAX_SIDE_MM = 8000`);
  - propriedades `Staircase.min_side` (mm) e `Staircase.min_rect` (`(w, d)` em mm, o de menor área, com `w ≤ d`; empate: o menor `w`), as duas `None` quando a escada é vazia;
  - `furniture_minimums(specs: Mapping[str, RoomSpec], wall_ext: int, max_aspect: float, grid: int = 100) -> dict[str, tuple[int, int]]`: o `min_rect` de cada cômodo com escada não vazia, para a checagem, o relatório e as mensagens;
  - CLI `python -m pygridplan furniture-minimums [--profile P]`, que imprime uma linha por conjunto de `room_sets`: `tipo  conjunto  largura mín.  área mín.`, com `set_spec` e o lado máximo de 8000 mm.

- [ ] **Testes que falham:**
  - `test_staircase_is_monotone_and_symmetric`;
  - `test_staircase_matches_exhaustive_search`: num conjunto de 2 itens, compara com `fits` em toda a grade de 1,0 a 3,0 m;
  - `test_override_grows_double_bedroom`: com `lateral_cama: 900`, o casal `nbr` tem área do `min_rect` estritamente maior e `min_side` maior ou igual ao da escada sem personalização. Só monotonia: com a cabeceira na parede longa, o menor lado é cama + pé, e não 0,90 + 1,40 + 0,90;
  - `test_nbr_bathroom_is_narrower_than_mcmv`: o `min_side` do `banheiro` no `nbr` é menor que no `mcmv`, que é pelo menos 1500;
  - `test_cli_furniture_minimums_lists_types`: a saída tem `quarto`, `banheiro` e `cozinha`, com números positivos.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar** a varredura em escada (design 7.3), só na metade largura ≤ profundidade, espelhando o resto.
- [ ] **Rodar de novo.** Esperado: PASSA.
- [ ] **Medir** com um script no scratchpad os 10 conjuntos × 4 perfis: tempo por escada, nº de chamadas a `fits` e voltas do laço de alcance. Registrar a tabela em "Medições".
  - **Portão:** se alguma escada passar de 2 s, ou o pré-cálculo de um pedido da bancada passar de 5 s, parar e aplicar a saída da tabela 7.6 do design (grade de 20 mm ou cache em disco) antes da tarefa 7.
- [ ] **Commit:** `feat: derive minimum room sizes from furniture (staircase and CLI)`.

### Tarefa 6: Arranjo no `Plan` e checagem exata (design 7.4, 8.1)

**Arquivos:**
- modificar `src/pygridplan/model/plan.py` e `src/pygridplan/validation/furniture.py`;
- testar em `tests/test_plan.py` e `tests/test_fits.py`.

**Interfaces:**
- Consome: `fits` (tarefas 3 e 4); `furniture_minimums` (tarefa 5); `useful_bounds` (`model/walls.py`); `passages` e `entrances` (`validation/access.py`).
- Produz:
  - `PlacedItem(room_id: str, item: str, rect: Rect, rotation: Literal[0, 90, 180, 270], zones: tuple[Rect, ...] = ())`, em mm absolutos;
  - `Plan.furniture: tuple[PlacedItem, ...] = ()`;
  - `door_walls(plan, room_id, catalog, defaults) -> list[Segment]`;
  - `check_furniture(plan, specs: Mapping[str, RoomSpec], catalog, defaults, minimums: Mapping[str, tuple[int, int]]) -> tuple[Plan, list[Issue]]`: devolve o plano com `furniture` preenchido e um `Issue(code="furniture_no_fit", room_ids=(id,), recommended=área mínima em m², actual=área útil em m²)` por cômodo que não cabe. A mensagem diz o mínimo e o atual: "q1: o mobiliário não cabe em 2,50 × 3,20 m úteis (mínimo 2,40 × 2,90 m)".

- [ ] **Testes que falham:**
  - `test_old_plan_json_without_furniture_loads`: `tests/fixtures/plans/basic-house.json` carrega com `furniture == ()`;
  - `test_door_walls_follow_access_rules`: o quarto recebe só os trechos compartilhados com a circulação (≥ 900 mm), e não a parede com outro quarto;
  - `test_door_walls_include_side_entrance`: numa planta à mão com a sala encostada no recuo lateral livre e na metade da frente (DEC-0169), a sala recebe o trecho dessa lateral, além da frente;
  - `test_check_furniture_fills_plan`: numa planta à mão com quarto de 2,60 × 3,10 útil, os itens ficam dentro de `useful_bounds`;
  - `test_check_furniture_reports_no_fit_with_sizes`: um quarto de 2,20 m dá `furniture_no_fit`, com o mínimo na mensagem.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.** `door_walls` reaproveita a regra de vizinhança do `check_access` (atravessável, ou `suite_access` para privativo) e, num atravessável, soma os lados de `entrances(room, plan, defaults)` como trechos de parede externa. Os trechos são recortados ao retângulo útil e convertidos para coordenadas locais.
- [ ] **Rodar de novo.** Esperado: PASSA.
- [ ] **Commit:** `feat: store furniture arrangement in the plan and check it exactly`.

### Tarefa 7: Gerador: restrição, checagem e mensagens (design 7.3–7.6)

**Arquivos:**
- modificar `src/pygridplan/generators/cpsat.py` e `src/pygridplan/scoring/diversity.py`;
- testar em `tests/test_cpsat.py`, `tests/test_generate.py` e `tests/test_diversity.py`;
- `data/room_types.yaml` **não muda** (DEC-0139, resposta 2).

**Interfaces:**
- Consome: `room_specs` e `load_furniture` (tarefa 2); `staircase`, `Staircase` e `furniture_minimums` (tarefa 5); `check_furniture` (tarefa 6).
- Produz:
  - `generate_alternatives(..., furniture: FurnitureData | None = None)` e `solve_layout(..., furniture: FurnitureData | None = None)`, que carregam o padrão quando `None`;
  - `room_floor(kind: RoomType, furnished: bool, stair: Staircase | None) -> tuple[int, int]`: (lado útil mínimo em mm, área útil mínima em mm²) que o modelo exige do cômodo, antes do lado mínimo universal;
  - `interchangeable(request, specs: Mapping[str, RoomSpec] | None = None)`: com `specs`, só junta cômodos com o mesmo `RoomSpec` (ou os dois sem);
  - `Alternative.plan.furniture` preenchido;
  - avisos `furniture_no_fit` (modo `warn`) e `target_below_furniture`.

**Regras** (design 7.3 a 7.5):
1. **Piso** (`room_floor`): cômodo com conjunto em `enforce` → o `min_side` e a área do `min_rect` da escada; com conjunto em `warn` → `(0, 0)`; sem conjunto (tipo sem conjunto ou `[]`) → `min_width_mm` e `min_area_m2` do catálogo, como hoje. O aviso do catálogo (`check_recommendations`) não muda.
2. **No modelo** (`_phase`), por cômodo com escada em `enforce`: `hk >= hmin[wk]` via `m.add_element`, com valor acima do domínio nas larguras inviáveis; `smallest` vem da escada. A escada é calculada uma vez por pedido, sem depender do lote (só a proporção máxima), e passa para `_phase` pronta. Vale em todas as tentativas de janela e de forma e no encosto automático, porque `wk` e `hk` são os mesmos.
3. **Simetria:** a ordem fixa de `_phase` usa `interchangeable(request, specs)`. A diversidade de `generate_alternatives` (padrões proibidos, espelho) continua com `interchangeable(request)` [X, design 7.3].
4. **Conjunto que não cabe**, em `enforce`: `GenerationError` antes de resolver, com o id do cômodo e os nomes dos itens, em dois casos: (a) escada vazia (nenhum lado até 8,00 m, na proporção máxima) e (b) nenhuma entrada da escada cabe no maior lote. O caso "só além da proporção 2,5" foi descartado por impossível: a escada já respeita a proporção. Em `warn`, o cômodo segue sem piso e recebe `furniture_no_fit`.
5. **Checagem exata** logo depois de `check_access`: em `enforce`, falha = `continue`, como hoje; em `warn`, falha = aviso. O arranjo vai para o plano da alternativa.
6. **`target_below_furniture`** só quando `target_area_m2` foi pedido e é menor que a área do `min_rect`.
7. **`_no_fit_message`:** a área do `min_rect` nos cômodos com conjunto; o mínimo do catálogo nos demais.

- [ ] **Testes que falham:**
  - rápidos:
    - `test_room_floor_rule`: `banheiro` com conjunto e escada em `enforce` dá os valores da escada, e não 1500; com conjunto em `warn`, `(0, 0)`; `quarto` sem conjunto (`[]`), `(2400, 7_600_000)`;
    - `test_interchangeable_requires_same_furniture` (`test_diversity.py`): no `small-lot`, `quarto1` e `quarto2` saem do grupo com os conjuntos (casal e duplo) e ficam juntos sem eles; dois quartos com o mesmo conjunto explícito ficam juntos;
    - `test_empty_staircase_raises_named_error`: `["cama_king", "guarda_roupa_casal"]` com o guarda-roupa personalizado em 7000 × 500 mm, num lote de 6 × 6 m, levanta `GenerationError` com o id do cômodo;
  - lentos:
    - `test_target_below_furniture_warns`: num pedido pequeno, um lavabo pedido com 1 m² dá o aviso, e o retângulo útil dele comporta o `min_rect`; um lavabo sem alvo não dá o aviso;
    - `test_benchmark_rooms_hold_their_furniture`: nos 5 pedidos, `ergonomico`, todo cômodo com conjunto tem itens em `plan.furniture` e nenhum `furniture_no_fit`;
    - `test_mcmv_bathroom_holds_the_turning_square`: no `one-bedroom` com `mcmv`, o banheiro tem lado útil ≥ 1500 e os itens dele no plano;
    - `test_warn_rule_keeps_plans_and_warns`: no `one-bedroom` com `warn` e o quarto pedido com 6 m² e `["cama_king", "guarda_roupa_casal", "guarda_roupa_casal"]`, sai planta, com `furniture_no_fit` no quarto.
  - **Teste existente que muda:** `test_cpsat.py::test_respects_minimums` passa a exigir o aviso do catálogo só nos cômodos sem conjunto, e, nos com conjunto, lado útil ≥ o `min_side` da escada (DEC-0139, resposta 2).
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar** as regras 1 a 7.
- [ ] **Rodar de novo** a suíte rápida e os lentos de `test_cpsat.py`, `test_generate.py`, `test_diversity.py`, `test_orientation.py` e `test_owner_rankings.py`. Esperado: PASSA. Um teste lento antigo que falhe passa por superpowers:systematic-debugging antes de qualquer mudança, e a mudança, se houver, é relatada com o motivo.
- [ ] **Medir** as 4 alternativas nos 5 pedidos (tempo e rejeições da checagem exata) e registrar em "Medições".
  - **Método da DEC-0149:** o lançador de `docs/research/notes/Bancada do gerador/raw-data/` (prioridade alta, carga antes de cada execução, nenhum outro Python), alternando a `main` (`e27c3b8`) e o branch na mesma rodada. Antes, perguntar à `pygridplan-3b` se outra conversa usa o solver. Dados brutos em `raw-data/m1-2/` (DEC-0141).
  - **Portão** da tabela 7.6: ≤ +20 % de tempo total e ≤ 1 rejeição em 4 por pedido. Se passar, parar e relatar antes da tarefa 8.
- [ ] **Commit:** `feat: generate only rooms that hold their minimum furniture`.

### Tarefa 8: Relatório HTML e SVG (design 8.2)

**Arquivos:** modificar `src/pygridplan/export/svg.py`, `src/pygridplan/export/report.py` e `src/pygridplan/__main__.py`; testar em `tests/test_report.py`.

**Interfaces:**
- Consome: `Plan.furniture`, `profile_label` (tarefa 2), `furniture_minimums` (tarefa 5) e os avisos da tarefa 7.
- Produz: `write_report(alternatives, catalog, path, furniture_label: str = "", minimums: Mapping[str, tuple[int, int]] = {})`. A CLI `generate` passa o rótulo e os mínimos.

- [ ] **Testes que falham:**
  - `test_report_shows_profile_and_furniture_table`: o HTML tem `Perfil de mobiliário:` e uma linha por cômodo de `minimums`, com `cabe` quando o cômodo tem itens no plano e `não cabe` quando tem `furniture_no_fit`, o mínimo e as medidas úteis;
  - `test_svg_draws_furniture_with_titles`: um `<rect>` por `PlacedItem`, com `<title>` igual ao nome do item; zonas com `stroke-dasharray`;
  - `test_report_without_furniture_is_unchanged`: um plano sem móveis e sem `minimums` não ganha a seção.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar** seguindo o estilo de cores e fontes de `STYLE` e `CATEGORY_STYLE`; nada de JavaScript.
- [ ] **Rodar de novo.** Esperado: PASSA.
- [ ] **Commit:** `feat: show furniture, clearances and profile in the HTML report`.

### Tarefa 9: DXF (design 8.3)

**Arquivos:** modificar `src/pygridplan/export/dxf.py`; testar em `tests/test_dxf.py`.

**Interfaces:**
- Consome: `Plan.furniture` e `load_furniture` (para o nome do item).
- Produz: o layer `A-MOBILIARIO-FOLGAS` em `LAYERS`; blocos `MOB-<item>-<w>x<d>`.

- [ ] **Testes que falham:**
  - `test_dxf_furniture_blocks_on_mobiliario_layer`: um `INSERT` por `PlacedItem` no `A-MOBILIARIO`, com a rotação certa;
  - `test_dxf_clearances_on_non_plot_layer`: as zonas são `LWPOLYLINE` no `A-MOBILIARIO-FOLGAS`, e o layer tem `plot == 0`;
  - `test_dxf_without_furniture_has_no_blocks`.
- [ ] **Rodar.** Esperado: FALHA.
- [ ] **Implementar.**
- [ ] **Rodar de novo.** Esperado: PASSA.
- [ ] **Commit:** `feat: export furniture blocks and clearances to DXF`.

### Tarefa 10: Fechamento do marco

**Arquivos:**
- modificar `README.md`, `data/README.md`, `docs/design/mvp.md` (seção 20.2: só a referência às decisões aprovadas), este plano e o design (status) e `DECISOES.md`;
- gerar `out/m1-2/<perfil>/<pedido>/` (fora do git).

- [ ] **Suíte completa** e `pyright`. Esperado: 0 falhas, 0 erros.
- [ ] **Gerar** os 5 pedidos nos perfis `ergonomico` e `nbr` em `out/m1-2/` e montar a tabela de notas, áreas, tempos e rejeições em "Medições".
- [ ] **Revisão final independente** (superpowers:requesting-code-review) e correção dos achados críticos e importantes.
- [ ] **Conferência visual** do relatório e do DXF pelo responsável (`out/m1-2/*/*/report.html` e um `alt-1.dxf`).
- [ ] **Documentação e registro.** README e `data/README.md` (o validador "cabe?" deixa de ser "M8" e passa a ser o M1.2). O DECISOES.md e o README só na hora do commit, depois de perguntar à `pygridplan-3b` a ponta da fila; ela passa também as decisões aprovadas para registrar junto.
- [ ] **Commit:** `docs: record M1.2 results, measurements and decisions`.

## Fora do marco, no mesmo branch

Commits próprios, antes da tarefa 1.

### Tarefa 11: Pendência da DEC-0177 em `src/`

**Arquivos:** modificar `src/pygridplan/validation/site.py`, `src/pygridplan/model/catalog.py` e `src/pygridplan/model/request.py` (só comentário); testar em `tests/test_site.py`.

- [ ] **Teste que falha:** `test_permeability_warning_cites_the_curitiba_decree`: a mensagem do aviso `permeability` cita "Decreto 1733/2020" e não cita "15.511".
- [ ] **Implementar:** a mensagem passa a "referência municipal de Curitiba, Decreto 1733/2020, art. 5º, II; confira a lei do seu município", como `site_defaults.yaml`. O comentário de `window_need` em `catalog.py` e o de `window_rule` em `request.py` deixam de dizer "fonte federal": a janela obrigatória é decisão de projeto apoiada no MCMV, cuja redação sugere edifício (DEC-0163, DEC-0176, pergunta 11), como o comentário de `room_types.yaml`.
- [ ] **Rodar** a suíte rápida e o `pyright`. Esperado: PASSA.
- [ ] **Commit:** `fix: cite the Curitiba decree in the permeability warning`.

### Tarefa 12: Caminhos relativos no `err.log` da E0

**Arquivo:** `docs/research/notes/Spikes do M1.3/raw-data/err.log`.

- [ ] Trocar os prefixos absolutos da máquina do responsável (o worktree `docs-m1-3-e0-spikes` e a `main`) por caminhos relativos à raiz do repositório, sem mudar mais nada: separadores, quebras de linha (CRLF) e o resto do texto ficam iguais. Conferir com `git diff --stat` e um `diff` byte a byte em que só os prefixos mudam.
- [ ] **Commit:** `docs: make paths in the E0 spike error log relative`.

## Medições

(Preenchida nas tarefas 5, 7 e 10.)

### Tarefa 5: escada (2026-12-10)

**Como foi medido.**
- Scripts `measure.py` e `measure2.py` no scratchpad da sessão (fora do repositório), na máquina do responsável (Windows 11, venv da `main`).
- Um processo por vez, sem outro Python do agente rodando. A carga da máquina não foi controlada, e outras conversas podem ter usado o processador. Os tempos são indicativos e variaram até cerca de 10 % entre medidas iguais. O número de chamadas a `fits` é determinístico.
- **Frio:** pasta de cache vazia e `lru_cache` limpo. **Quente:** a mesma pasta, com o `lru_cache` limpo, de modo que a escada sai do arquivo.

**Escada medida** (decisão do controlador sobre o portão):
- metade largura ≤ profundidade, sempre subindo até o primeiro "cabe";
- **teto de cada largura:** a proporção máxima do gerador nas células da grade (`10·j ≤ round(10·MAX_ASPECT)·k`), e no máximo 8000 mm;
- **largura mais estreita:** o lado mínimo universal do gerador (`ceil((MIN_PASSAGE_MM + parede) / GRID)`, 950 úteis);
- **sonda:** depois de um "não cabe", uma chamada no teto da largura; se ela também não cabe, a varredura para;
- independente do lote, com cache em disco em `out/cache/`;
- grade de 100 e parede de 150.

**1. Escada por conjunto, no frio:** tempo · chamadas a `fits`.

| Conjunto | nbr | mcmv | ergonomico | folgado |
|---|---|---|---|---|
| quarto_casal | 0,79 s · 18 | 1,94 s · 29 | 0,70 s · 21 | 0,92 s · 27 |
| quarto_duplo | 2,82 s · 28 | 16,26 s · 46 | 2,41 s · 29 | 6,76 s · 45 |
| quarto_solteiro | 0,93 s · 23 | 1,14 s · 33 | 0,54 s · 21 | 0,59 s · 21 |
| sala_estar | 0,07 s · 3 | 0,06 s · 3 | 0,04 s · 3 | 0,07 s · 3 |
| sala_jantar | 0,05 s · 3 | 0,05 s · 3 | 0,05 s · 3 | 0,05 s · 3 |
| copa | 0,39 s · 18 | 0,48 s · 21 | 0,39 s · 18 | 0,36 s · 17 |
| cozinha | 0,41 s · 13 | 0,27 s · 10 | 0,32 s · 13 | 0,26 s · 15 |
| banheiro | 0,25 s · 17 | 0,50 s · 25 | 0,56 s · 23 | 0,40 s · 20 |
| lavabo | 0,16 s · 11 | 0,26 s · 17 | 0,17 s · 12 | 0,21 s · 17 |
| lavanderia | 0,20 s · 16 | 0,31 s · 16 | 0,16 s · 16 | 0,15 s · 18 |

- Frio: 42,5 s e 698 chamadas nas 40 escadas. Acima de 2 s, só o `quarto_duplo`: 2,4 a 16,3 s.
- Quente: de 1,4 a 92 ms por escada, sem nenhuma chamada a `fits`; 0,5 s nas 40.
- O orçamento do CP-SAT (`SOLVE_BUDGET_S = 1,0`) só se esgota no duplo `mcmv`, em 4 chamadas (2150 × 4550 a 4850). Refeitas com 60 s, as 4 dão INFEASIBLE, de 1,6 a 2,7 s.

**2. Mínimos**, em mm úteis: lado mínimo · retângulo mínimo (o de menor área, `w ≤ d`, dentro da proporção). O `furniture-minimums` imprime a largura e a área desse retângulo, em m e m².

| Conjunto | nbr | mcmv | ergonomico | folgado |
|---|---|---|---|---|
| quarto_casal | 2450 · 2450 × 2950 | 2450 · 2450 × 3650 | 2550 · 2550 × 3150 | 2850 · 2850 × 3750 |
| quarto_duplo | 1950 · 1950 × 3350 | 1950 · 2450 × 3350 | 1950 · 1950 × 3350 | 1950 · 2450 × 3150 |
| quarto_solteiro | 1350 · 1350 × 2950 | 1550 · 1950 × 2650 | 1450 · 1950 × 2050 | 1750 · 1950 × 2250 |
| sala_estar | 2450 · 2450 × 2450 | 2450 · 2450 × 2450 | 2450 · 2450 × 2450 | 2450 · 2450 × 2450 |
| sala_jantar | 2450 · 2450 × 2450 | 2450 · 2450 × 2450 | 2450 · 2450 × 2450 | 2450 · 2450 × 2450 |
| copa | 1950 · 1950 × 2350 | 1950 · 1950 × 2750 | 1950 · 1950 × 2350 | 2050 · 2050 × 2350 |
| cozinha | 1550 · 1550 × 2050 | 1850 · 1950 × 2050 | 1550 · 1550 × 2050 | 1550 · 1750 × 1950 |
| banheiro | 1150 · 1350 × 1450 | 1550 · 1550 × 2750 | 1150 · 1450 × 1650 | 1450 · 1450 × 2450 |
| lavabo | 950 · 1150 × 1250 | 1250 · 1250 × 2250 | 950 · 1050 × 1350 | 950 · 1050 × 1550 |
| lavanderia | 950 · 1150 × 1150 | 1250 · 1250 × 2150 | 950 · 1150 × 1250 | 950 · 1150 × 1450 |

O que mudou em relação à escada sem teto:
- o lado mínimo do duplo foi de 1450/1750 para 1950, e o do solteiro `mcmv`, de 1450 para 1550. Os lados antigos só cabiam com mais de 2,5 : 1;
- o lavabo e a lavanderia passaram para 950, no mínimo. Nos retângulos, o lavabo `nbr` foi de 650 × 1850 para 1150 × 1250, o `ergonomico` de 650 × 1850 para 1050 × 1350 e o `folgado` de 850 × 1850 para 1050 × 1550; a lavanderia `ergonomico` foi de 650 × 2050 para 1150 × 1250;
- os outros retângulos não mudaram.

**3. Pré-cálculo dos 5 pedidos da bancada.** Perfil `ergonomico` em todos; o frio de cada pedido começa com a pasta vazia.

| Pedido | conjuntos distintos | frio · chamadas | quente |
|---|---|---|---|
| basic-program | 6 | 9,1 s · 120 | 40,9 ms |
| large-house | 8 | 4,8 s · 129 | 12,6 ms |
| one-bedroom | 4 | 6,7 s · 75 | 4,9 ms |
| small-lot | 5 | 8,9 s · 104 | 6,6 ms |
| three-bedroom | 7 | 11,5 s · 148 | 33,1 ms |

- **Primeiro uso da bancada inteira** (custo para o responsável): os 5 pedidos em sequência, com uma pasta só, levam 17,2 s.
  - As escadas não dependem mais do lote, e os pedidos as dividem: são 10 arquivos.
  - Por pedido: basic-program 10,0 s; large-house 0,65 s; one-bedroom e small-lot 0 s; three-bedroom 6,5 s (a sala com sofá de 2 e mesa).
  - O que custa no frio é a sala com a mesa de 4 (de 4,8 a 6,6 s) e o duplo.

**4. Portão (design 7.6), julgado no quente porque a saída do design é o cache: passa.** No quente, cada escada leva no máximo 92 ms (meta: 2 s), e cada pedido no máximo 41 ms (meta: 5 s). No frio, os pedidos ainda levam de 4,8 a 11,5 s, uma vez por conjunto resolvido e por versão do código.

**Antes da correção** (escada sem teto de proporção, com o lado máximo do lote; números completos no histórico do git):
- escadas, 8000 mm: 54,9 s e 1433 chamadas; 5 acima de 2 s; duplo `mcmv` 16,7 s;
- pedidos: de 8,7 a 25,1 s, com 228 a 936 chamadas (subida final até 15 a 30 m);
- (a) unidade de 20 mm: sem ganho (razão 1,00); quebrou 3 âncoras e 9 mínimos; revertida;
- (b) cache, ainda dependente do lote: de 9,2 a 18,7 s no frio e de 0,02 a 0,07 s no quente;
- P1 (a sonda, sozinha): as 40 escadas idênticas; 767 chamadas; pedidos de 6,3 a 13,0 s.

### Tarefa 7: gerador com o mobiliário (2026-12-10)

**Como foi medido** (método da DEC-0149).
- `generate_alternatives(k=4)`, semente 0, nos 5 pedidos da bancada, perfil `ergonomico` e regra `enforce` (os padrões).
- **Antes:** a `main` em `e27c3b8`. A base `e27c3b8` é idêntica em `src/` e `data/` à `main` atual (`e256d83`): os PRs #19 e #20 só mudaram documentos. **Depois:** o branch em `5980fab`.
- Uma execução por pedido e por lado, alternando a ordem a cada pedido, pelo `high_priority.py` (prioridade alta, sem EcoQoS). Carga de 19 a 42 % antes das execuções, nenhum outro Python, de 909 a 1185 MB livres. A orquestradora confirmou que nenhuma outra conversa usava o solver.
- **Cache das escadas quente:** antes da bancada, o pré-cálculo das escadas rodou uma vez com a pasta vazia (o frio, abaixo). O portão é julgado no quente (decisão da tarefa 5).
- Dados brutos, scripts e ordem das execuções em `docs/research/notes/Bancada do gerador/raw-data/m1-2/` (DEC-0141).

**1. Tempo de 4 alternativas e checagem exata.**

| Pedido | antes | depois | variação | checagens · rejeições | tempo da checagem | nota média antes → depois |
|---|---|---|---|---|---|---|
| one-bedroom | 1,7 s | 6,5 s | +282 % | 4 · 0 | 1,0 s | 0,940 → 0,953 |
| small-lot | 37,2 s | 41,4 s | +11 % | 4 · 0 | 1,5 s | 0,776 → 0,924 |
| basic-program | 79,8 s | 116,8 s | +46 % | 4 · 0 | 1,5 s | 0,926 → 0,948 |
| three-bedroom | 173,0 s | 201,5 s | +16 % | 4 · 0 | 1,9 s | 0,942 → 0,947 |
| large-house | 220,2 s | 242,2 s | +10 % | 4 · 0 | 1,9 s | 0,925 → 0,922 |
| **total** | **511,9 s** | **608,4 s** | **+18,9 %** | 20 · 0 | 7,7 s | |

- As resoluções do gerador são as mesmas em número (8 por pedido; no small-lot, 15 antes e 14 depois, com as formas provadas inviáveis). O tempo a mais está nelas, não na checagem: a checagem exata custa de 1,0 a 1,9 s por pedido (as chamadas a `fits`, uma por cômodo com conjunto em cada alternativa).
- Todo cômodo com conjunto saiu com o arranjo no plano (13 a 26 itens por planta), e nenhuma planta foi rejeitada pela checagem exata.
- As notas usam a mesma régua nos dois lados (o mobiliário não entra na nota). A diferença vem das plantas, que mudaram com os pisos novos.

**2. Primeiro uso (frio).** O pré-cálculo das escadas dos 5 pedidos em sequência, com uma pasta só, levou 15,0 s: one-bedroom 6,0 s, small-lot 2,3 s, basic-program 0,2 s, three-bedroom 6,4 s e large-house 0,1 s (os pedidos dividem as escadas: 10 arquivos). Depois disso, cada pedido lê as escadas do cache.

**3. Portão (design 7.6): passa, com folga pequena.**
- Tempo total: +18,9 %, para o teto de +20 %. Por pedido, o one-bedroom fica 3,8 vezes mais lento (4,8 s a mais) e o basic-program, 46 % mais lento. Uma rodada só por lado: a variação entre medidas iguais nesta máquina chegou a cerca de 10 % (tarefa 5), então o resultado está dentro do ruído do teto.
- Rejeições da checagem exata: 0 em 4, nos 5 pedidos (teto: 1 em 4).

### Tarefa 10: saídas para a conferência visual (2026-12-10)

**Como foi gerado.** A CLI `generate` (k = 4, semente 0), com o branch em `3501478`, roda os 5 pedidos da bancada nos perfis `ergonomico` e `nbr`, com regra `enforce`.
- Saída em `out/m1-2/<perfil>/<pedido>/`, fora do git: `report.html` e, por alternativa, `alt-N.json` e `alt-N.dxf`.
- Execução pelo `high_priority.py`, em sequência, com o cache real das escadas (`out/cache`). O `ergonomico` já estava quente; parte das escadas do `nbr` foi calculada nesta rodada.
- Os tempos incluem a CLI inteira: geração, checagem exata, JSON, DXF e relatório.

| Pedido | ergonomico: tempo · notas | nbr: tempo · notas | checagens · rejeições (cada perfil) | itens por planta |
|---|---|---|---|---|
| one-bedroom | 13,1 s · 0,95–0,96 | 12,1 s · 0,96 | 4 · 0 | 13 |
| small-lot | 44,2 s · 0,90–0,96 | 55,8 s · 0,90–0,96 | 4 · 0 | 17 |
| basic-program | 116,6 s · 0,94–0,96 | 116,2 s · 0,94–0,96 | 4 · 0 | 19 |
| three-bedroom | 211,0 s · 0,90–0,97 | 205,9 s · 0,96–0,97 | 4 · 0 | 26 |
| large-house | 242,2 s · 0,90–0,94 | 236,6 s · 0,91–0,94 | 4 · 0 | 26 |
| **total** | **627,1 s** | **626,6 s** | 40 · 0 | |

- Nenhum aviso `furniture_no_fit` e nenhuma planta rejeitada pela checagem exata, nos dois perfis.
- No `ergonomico`, o critério de área (`area_fit`) vai de 0,72 a 0,98; no `nbr`, de 0,74 a 0,98.
- O DXF do `three-bedroom` alt-1 (`ergonomico`) passa no `audit()` do ezdxf sem erros:
  - 26 `INSERT` em `A-MOBILIARIO`, de 19 blocos `MOB-<item>-<l>x<p>`;
  - 30 zonas em `A-MOBILIARIO-FOLGAS`, com cor 8, `DASHED` e `plot = 0`.
- Suítes no fechamento:
  - **rápida:** 332 passam, 3 `xfail`;
  - **lenta:** 84 passam em `ea719a0` (26 min). O único teste que falhou ali (`test_orientation`, por uma regressão da correção M6) passa em `3501478`, com o arquivo inteiro: 6 passam;
  - **pyright:** 0 erros.

**Versão final, depois da conferência visual** (2026-12-11; DEC-0203 a DEC-0205):
- O branch em `9833315` traz a regra `warn` na opção B′, o lado e a área mínimos e as folgas discretas.
- Rodou a mesma CLI, com o mesmo método. A saída ficou no checkout principal, em `out/plans/m1-2/<perfil>/<pedido>/`.
- **Tempos:**
  - `ergonomico`: 638,4 s (13,1 / 48,5 / 119,4 / 211,5 / 245,9 s);
  - `nbr`: 624,0 s (10,8 / 53,5 / 115,6 / 206,7 / 237,4 s).
- **Checagem exata:** 40 checagens, 0 rejeições e nenhum `furniture_no_fit`.
- **Antes e depois das folgas** (`three-bedroom` alt-1, inteiro e ampliado): `out/plans/m1-2/compare/`.
- **Testes depois das mudanças da conferência:**
  - suíte rápida: 335 passam, 3 `xfail`;
  - pyright: 0 erros;
  - `test_generate.py`: 28 passam;
  - `test_report.py`, `test_dxf.py`, `test_fits.py` e `test_staircase.py`, com os lentos: 114 passam.
