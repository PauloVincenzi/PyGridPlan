# Fases da E0 (Git Bash, no Windows). Cada execução é um processo, em prioridade alta e sem EcoQoS (high_priority.py
# da bancada); antes de cada uma, load.log recebe a carga da CPU (instantâneo), os processos Python e a memória livre.
# Uso: bash run.sh <fase>, com a fase: base, s1, s2, s3, seeds, s6, s4 (com solver) ou post (sem solver).
# As fases acrescentam (>>) em out/e0: apague a pasta antes de repetir uma. Os arquivos de raw-data vieram de out/e0,
# com três trocados à mão: s1-repeat.jsonl é `spike s1-repeat large-house largo-6x6`; s4-first.jsonl é a 1ª versão do
# modelo de implantação, sem âncora e só na configuração reprodutível de 100 mm; s4-unanchored.jsonl é a fase s4 antes
# da âncora da casa no recuo frontal.
# A fase post refaz, a partir de raw-data, o s5.jsonl, o orient.jsonl, o summary.md e o plantas.html em out/e0/post,
# para comparar com os daqui; o s5 lê as plantas da calibração 2 em out/calibration-2 do checkout principal (fora do git).
WT=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
MAIN=$(dirname "$(git -C "$WT" rev-parse --path-format=absolute --git-common-dir)")
PY=${PY:-$MAIN/.venv/Scripts/python.exe}
HERE="$WT/docs/research/notes/Spikes do M1.3/raw-data"
HIGH="$WT/docs/research/notes/Bancada do gerador/raw-data/high_priority.py"
OUT=$WT/out/e0
export PYTHONPATH="$WT/src;$HERE" PYTHONUTF8=1
mkdir -p "$OUT"
pythons() { powershell -NoProfile -Command "@(Get-Process python* -EA SilentlyContinue).Count"; }
# espera não haver Python de outra conversa (a suíte da tarefa R chegou a rodar no meio do S1)
idle() { while [ "$(pythons)" != "0" ]; do sleep 15; done; }
load() { idle; powershell -NoProfile -Command "'{0} load={1} python={2} freeMB={3}' -f '$1', (Get-CimInstance Win32_Processor).LoadPercentage, @(Get-Process python* -EA SilentlyContinue).Count, [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)" >> "$OUT/load.log"; }
after() { echo "  depois: python=$(pythons)" >> "$OUT/load.log"; }  # > 0: outro processo pode ter corrido junto
bench() { load "hoje $1"; $PY "$HIGH" "$WT/docs/research/notes/Bancada do gerador/raw-data/bench.py" hoje "$WT/tests/fixtures/requests" "$1" >> "$OUT/base.jsonl" 2>> "$OUT/err.log"; after; }
spike() { load "$1 $2 $3 b${4:-9}"; $PY "$HIGH" "$HERE/spikes.py" "$WT/tests/fixtures/requests" "$OUT/plans" "$2" "$3" ${4:-9} ${5:-0} >> "$OUT/$1.jsonl" 2>> "$OUT/err.log"; after; }
siting() { load "s4 $1 $2"; $PY "$HIGH" "$HERE/siting.py" 4 $1 $2 >> "$OUT/s4.jsonl" 2>> "$OUT/err.log"; after; }
case $1 in
  base) bench large-house; bench three-bedroom ;;
  s1) for c in comprido-6x6 comprido-4x8 largo-6x6; do spike s1 large-house $c; spike s1 three-bedroom $c; done ;;
  s2) for c in L-fixo-6x6 livre2-6x6 L-canto-6x6; do spike s2 large-house $c; spike s2 three-bedroom $c; done ;;
  s3) spike s3 large-house U-8x8; spike s3 three-bedroom U-8x8
      spike s3 large-house U-raso-8x8; spike s3 three-bedroom U-raso-8x8 ;;  # depois da conferência visual
  s4) siting 10 rep; siting 2 rep; siting 10 padrao ;;  # grade de 100 e de 500 mm; configuração reprodutível e padrão
  seeds) for s in 1 2; do for c in comprido-6x6 comprido-4x8 L-fixo-6x6 livre2-6x6; do  # ruído de semente do S1 e do S2
        spike seeds large-house $c 9 $s; spike seeds three-bedroom $c 9 $s; done; done ;;
  s6) for c in comprido-6x6 comprido-4x8 largo-6x6 L-fixo-6x6 livre2-6x6 L-canto-6x6 U-8x8; do
        spike s6 large-house $c 2; spike s6 three-bedroom $c 2; done ;;
  post) P="$OUT/post"; mkdir -p "$P"
        $PY "$HERE/s5.py" "$MAIN/out/calibration-2" "$WT/tests/fixtures/plans/s08-calibration" "$HERE/plans" > "$P/s5.jsonl"
        $PY "$HERE/orient.py" "$WT/tests/fixtures/requests" "$HERE/plans" "$HERE"/{s1,s1-repeat,s2,s3,seeds,s6}.jsonl > "$P/orient.jsonl"
        $PY "$HERE/summary.py" "$HERE" > "$P/summary.md"
        $PY "$HERE/sheet.py" "$HERE/plans" "$P/plantas.html" "$HERE"/{s1,s2,s3,s4}.jsonl ;;
esac
