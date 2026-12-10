# Dados brutos da bancada do gerador (S08)

Criado em: 2026-11-24 · Sessão S08 · Origem: scratchpad da conversa `fix/generator-adjustments`, copiado sem alteração de conteúdo. Três arquivos trocaram de nome: `hi.py` → `high_priority.py`, `hi.jsonl` → `high-priority-probe.jsonl` e `run2.sh` → `run.sh` (que ainda chama `hi.py`).

Compara o gerador antes (`old`, commit `8c6dd64`) e depois (`new`) da DEC-0126: 5 pedidos × 4 alternativas, semente 0, OR-Tools 9.15.6755, i5-1335U, Windows 11. Conclusões na DEC-0149 do [DECISOES.md](../../../../../DECISOES.md).

- `bench.py`: gera as alternativas e grava uma linha JSON por pedido (tempo de relógio e de CPU, nota, área, hash das plantas, cada resolução do CP-SAT).
- `high_priority.py`: roda o `bench.py` em prioridade alta e sem economia de energia (EcoQoS).
- `run.sh`: ordem das execuções, com antes e depois trocados a cada par. Os caminhos apontam para o scratchpad.
- `bench.jsonl`: **a bancada que vale**. `load.log`: carga da CPU, processos Python e memória livre antes de cada execução.
- `bench-throttled.jsonl`: 1ª tentativa, **descartada para tempo**: sem `high_priority.py`, o Windows rebaixou o processo lançado em segundo plano (os 3 quartos levaram 605 e 696 s, contra 117 e 120 s). As plantas são as mesmas.
- `high-priority-probe.jsonl`: o teste que sustenta essa causa (2 pedidos, só o código novo). Prioridade e EcoQoS mudaram juntos, então ele não separa uma da outra.

**Limites:** outros programas do responsável seguiram abertos (carga de 3 a 45 % antes das execuções, memória livre de 472 a 914 MB de 8 GB). O lote pequeno tem 3 execuções por lado; os outros pedidos, 1. A variação de −2 a +3 % neles é ruído: o código faz exatamente as mesmas resoluções.

## Calibração 2 do M1.1 (S11) — pasta `calibration-2/`

Criado em: 2026-11-25 · Origem: scratchpad da conversa `feat/m1-1-calibration-2`, sem alteração de conteúdo. Compara a `main` em `b502a43` (`before`) com o branch da calibração 2 (`after`): 5 pedidos × 4 alternativas, semente 0, mesmo `bench.py` e mesmo `high_priority.py` desta pasta. Conclusões na seção 3.1 do plano ([docs/plans/m1-1-calibration-2.md](../../../../plans/m1-1-calibration-2.md)) e no DECISOES.md (S11).

- `bench.jsonl` e `load.log`: **a bancada que vale**, com o código final (`after`). É uma execução por pedido e por lado, alternando a ordem, com 5 a 73 % de carga antes das execuções e 528 a 903 MB livres. Havia um 2º processo Python de outra conversa, parado.
- `bench-1-before-review.jsonl` e `bench-2-area-weight-2.jsonl`, com os `load-*.log` correspondentes: as duas bancadas anteriores, de antes das correções da revisão e de antes do peso 3 da área. O lado `before` é o mesmo código nas três; a variação dele (437,8, 488,7 e 472,8 s no total) é a da máquina.
- As notas de `before` e `after` **não se comparam**: a régua mudou (critérios e pesos novos). A comparação na mesma régua está no plano.
- `run.sh`: a ordem das execuções; os caminhos apontam para o scratchpad e para os dois `src/`.

## Tarefa 7 do M1.2 — pasta `m1-2/`

Criado em: 2026-12-10 · Origem: scratchpad da conversa do branch `feat/m1-2-furniture-sizing`. Compara a `main` em `e27c3b8` (`before`, idêntica em `src/` e `data/` à `main` em `e256d83`) com o branch em `5980fab` (`after`): 5 pedidos × 4 alternativas, semente 0, OR-Tools 9.15.6755, com o `high_priority.py` desta pasta. Conclusões na seção "Medições / Tarefa 7" do plano ([docs/plans/m1-2-furniture-sizing.md](../../../../plans/m1-2-furniture-sizing.md)).

- `bench.py`: o `bench.py` desta pasta, mais o nº de workers de cada resolução (8 = gerador; 1 = oráculo `fits`) e, no branch, cada checagem exata (cômodos reprovados e tempo) e o nº de itens de mobiliário de cada planta.
- `cold.py`: o pré-cálculo das escadas no branch, com a pasta de cache vazia (o custo do primeiro uso). Deixa o cache quente para a bancada.
- `run.sh`: a ordem das execuções, com caminhos relativos (`PY` escolhe o Python); `main/` e `branch/` ao lado do script saem de `git archive` dos dois commits.
- `bench.jsonl`, `cold.jsonl` e `load.log`: a bancada que vale, uma execução por pedido e por lado, com 19 a 45 % de carga antes das execuções, nenhum outro Python e 909 a 1185 MB livres.

### Oráculo de encaixe do M1.2 — pasta `m1-2/oracle/`

Scripts, logs e tabelas das medições da tarefa 4 (calibração de `PASSAGES = 2`, monotonia, verificador e força bruta no solteiro). Reprodutíveis com os comandos do [README da pasta](m1-2/oracle/README.md); os `.json` brutos (~1 h para regenerar) não foram versionados.
