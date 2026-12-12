#!/usr/bin/env bash
# Run in the foreground, or background and save $! for cleanup.
set -euo pipefail
set +x
umask 077
if [[ ! ${S06_TOKEN:-} =~ ^sk-[0-9a-f]{64}$ || "$S06_TOKEN" == "${SIU_AI_KEY:-}" ]]; then
  echo 'Generate a separate S06_TOKEN as described in stack/README.md.' >&2
  exit 2
fi
export VLLM_API_KEY="$S06_TOKEN"
unset SIU_AI_KEY S06_TOKEN
cd "$HOME/.local/share/siu-s06"
[[ -x .venv/bin/vllm && -r weights/model.safetensors ]] || { echo 'Run bash stack/prepare.sh first.' >&2; exit 2; }
export HF_HUB_OFFLINE=1 HF_HUB_DISABLE_TELEMETRY=1 VLLM_NO_USAGE_STATS=1 DO_NOT_TRACK=1
export HF_HOME="$PWD/.cache/hf" VLLM_CACHE_ROOT="$PWD/.cache/vllm"
export VLLM_CPU_KVCACHE_SPACE=1 VLLM_CPU_OMP_THREADS_BIND=nobind OMP_NUM_THREADS=4
iomp=$(find .venv -name libiomp5.so -print -quit)
[[ -n "$iomp" ]] || { echo 'Missing Intel OpenMP. Repeat stack/prepare.sh.' >&2; exit 2; }
export LD_PRELOAD="$PWD/$iomp"
echo 'Starting tiny-local on 127.0.0.1:18634. Wait for HTTP 200 from /health.'
exec .venv/bin/vllm serve "$PWD/weights" --served-model-name tiny-local \
  --host 127.0.0.1 --port 18634 --dtype bfloat16 --max-model-len 512 \
  --max-num-seqs 2 --enforce-eager --disable-uvicorn-access-log
