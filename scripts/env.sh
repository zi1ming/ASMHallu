#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export ASMHALLU_ROOT="$ROOT"
export PYTHONPATH="${ASMHALLU_ROOT}${PYTHONPATH:+:$PYTHONPATH}"
PY="${PY:-python}"
TORCHRUN="${TORCHRUN:-torchrun}"
GPUS="${GPUS:-0,1}"
NPROC="${NPROC:-2}"
SEED="${SEED:-17}"
cd "$ASMHALLU_ROOT"
