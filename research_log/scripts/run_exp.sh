#!/usr/bin/env bash
# Usage: bash run_exp.sh ID CONFIG_JSON [train.py flags]
set -u
ID=$1; CFG=$2; shift 2
CFG_WIN=$(cygpath -w "$(realpath "$CFG")")
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$HERE/../../rl2048"
PY="$ROOT/.venv/Scripts/python.exe"
cd "$ROOT"
mkdir -p outputs/exp/logs
start=$(date +%s)
"$PY" train.py --config "$CFG_WIN" --output "outputs/exp/$ID" "$@" > "outputs/exp/logs/$ID.train.log" 2>&1 \
  || { echo "[$ID] TRAIN FAILED (see outputs/exp/logs/$ID.train.log)"; exit 1; }
"$PY" evaluate.py --checkpoint "outputs/exp/$ID/final.pt" --output "outputs/exp/${ID}_eval" > "outputs/exp/logs/$ID.eval.log" 2>&1 \
  || { echo "[$ID] EVAL FAILED (see outputs/exp/logs/$ID.eval.log)"; exit 1; }
echo "[$ID] $(grep -E 'Mean score|>=512|>=1024' "outputs/exp/logs/$ID.eval.log" | tr '\n' ' ') ($(( $(date +%s) - start ))s)"
