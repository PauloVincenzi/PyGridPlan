cd "$(dirname "$0")"
PY=/c/Users/paulo/AREA_DE_TRABALHO/PyGridPlan/.venv/Scripts/python.exe
REQ='C:\Users\paulo\AREA_DE_TRABALHO\PyGridPlan-worktrees\feat-m1-1-calibration-2\tests\fixtures\requests'
run() { powershell -NoProfile -Command "'{0} load={1} python={2} freeMB={3}' -f '$2 $3', (Get-CimInstance Win32_Processor).LoadPercentage, @(Get-Process python* -EA SilentlyContinue).Count, [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)" >> load3.log
  PYTHONPATH="$1" $PY high_priority.py bench.py $2 "$REQ" $3 >> clean3.jsonl 2>> clean.err; }
OLD='C:\Users\paulo\AREA_DE_TRABALHO\PyGridPlan\src'; NEW='C:\Users\paulo\AREA_DE_TRABALHO\PyGridPlan-worktrees\feat-m1-1-calibration-2\src'
run "$OLD" before one-bedroom; run "$NEW" after one-bedroom
run "$NEW" after small-lot; run "$OLD" before small-lot
run "$OLD" before basic-program; run "$NEW" after basic-program
run "$NEW" after three-bedroom; run "$OLD" before three-bedroom
run "$OLD" before large-house; run "$NEW" after large-house
