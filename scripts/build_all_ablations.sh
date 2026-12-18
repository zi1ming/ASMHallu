#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/env.sh"
DS="${1:?dataset avhbench|cmm}"
for abl in asmhallu benchmark_format_only no_trace no_grounded no_pref; do
  if [ "$abl" = "asmhallu" ]; then
    "$PY" -m asmhallu.data.build_training --dataset "$DS" \
      --run-name "${DS}_${abl}_seed${SEED}" --set "run.seed=$SEED"
  else
    "$PY" -m asmhallu.data.build_training --dataset "$DS" \
      --config "configs/ablations/${abl}.yaml" \
      --run-name "${DS}_${abl}_seed${SEED}" --set "run.seed=$SEED"
  fi
done
