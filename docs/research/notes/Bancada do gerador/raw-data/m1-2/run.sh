# Bancada da tarefa 7 do M1.2: main (e27c3b8, "before") contra o branch (5980fab, "after"), alternando a ordem a cada
# pedido. Os caminhos apontam para o scratchpad da conversa: w/main e w/branch saíram de `git archive` dos dois commits.
cd "$(dirname "$0")"
PY=/c/Users/paulo/AREA_DE_TRABALHO/PyGridPlan/.venv/Scripts/python.exe
REQ="$(cygpath -w "$PWD/main/tests/fixtures/requests")"
export PYGRIDPLAN_CACHE_DIR="$(cygpath -w "$PWD/cache")"  # só o branch a lê; o cache das escadas fica aqui
load() { powershell -NoProfile -Command "'{0} load={1} python={2} freeMB={3}' -f '$1', (Get-CimInstance Win32_Processor).LoadPercentage, @(Get-Process python* -EA SilentlyContinue).Count, [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)" >> load.log; }
run() { load "$2 $3"; PYTHONPATH="$(cygpath -w "$PWD/$1/src")" $PY high_priority.py bench.py $2 "$REQ" $3 >> bench.jsonl 2>> bench.err; }
# 1. frio: o pré-cálculo das escadas no branch, com a pasta vazia; deixa o cache quente para a bancada
load "cold"; PYTHONPATH="$(cygpath -w "$PWD/branch/src")" $PY high_priority.py cold.py "$REQ" >> cold.jsonl 2>> bench.err
# 2. bancada, com o cache quente
run main before one-bedroom; run branch after one-bedroom
run branch after small-lot; run main before small-lot
run main before basic-program; run branch after basic-program
run branch after three-bedroom; run main before three-bedroom
run main before large-house; run branch after large-house
