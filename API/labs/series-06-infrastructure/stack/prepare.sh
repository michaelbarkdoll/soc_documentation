#!/usr/bin/env bash
# Run with bash on a supported Linux x86-64 host. No SIU credential needed.
set -euo pipefail
unset SIU_AI_KEY S06_TOKEN VLLM_API_KEY
umask 077
if [[ $(uname -s) != Linux || $(uname -m) != x86_64 ]] || ! grep -qw avx512f /proc/cpuinfo || ! grep -qw avx512_bf16 /proc/cpuinfo; then
  echo "This CPU recipe requires Linux x86-64 with AVX512F and AVX512_BF16." >&2
  exit 2
fi
for p in curl python3 sha256sum; do command -v "$p" >/dev/null; done
root="$HOME/.local/share/siu-s06"
mkdir -p "$root/weights"
cd "$root"
export UV_CACHE_DIR="$root/.cache" UV_PYTHON_INSTALL_DIR="$root/python" UV_HTTP_TIMEOUT=600 UV_CONCURRENT_DOWNLOADS=5
if [[ ! -x uv-tools/bin/uv ]]; then
  python3 -m pip install --no-cache-dir --target "$root/uv-tools" uv==0.13.15
fi
uv="$root/uv-tools/bin/uv"
"$uv" --version | grep -F 'uv 0.13.15'
if [[ ! -x .venv/bin/python ]]; then
  "$uv" venv --python 3.12.16 --managed-python .venv
fi
"$uv" pip install --python .venv/bin/python \
  'https://github.com/vllm-project/vllm/releases/download/v0.24.0/vllm-0.24.0+cpu-cp38-abi3-manylinux_2_34_x86_64.whl' \
  --torch-backend cpu
"$uv" pip check --python .venv/bin/python
cd "$root/weights"
# Public, pinned Apache-2.0 model. No pickle weights or remote Python code.
url='https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/resolve/12fd25f77366fa6b3b4b768ec3050bf629380bac'
fetch() {
  local f="$1" digest="$2"
  if [[ ! -f "$f" ]] || ! echo "$digest  $f" | sha256sum -c --status; then
    curl --proto '=https' --proto-redir '=https' --retry 2 -fsSL -o "$f.part" "$url/$f"
    echo "$digest  $f.part" | sha256sum -c -
    mv "$f.part" "$f"
  fi
  echo "$digest  $f" | sha256sum -c -
}
fetch config.json 8eb740e8bbe4cff95ea7b4588d17a2432deb16e8075bc5828ff7ba9be94d982a
fetch tokenizer.json 9ca9acddb6525a194ec8ac7a87f24fbba7232a9a15ffa1af0c1224fcd888e47c
fetch tokenizer_config.json 4ec77d44f62efeb38d7e044a1db318f6a939438425312dfa333b8382dbad98df
fetch special_tokens_map.json 2b7379f3ae813529281a5c602bc5a11c1d4e0a99107aaa597fe936c1e813ca52
fetch generation_config.json 87b916edaaab66b3899b9d0dd0752727dff6666686da0504d89ae0a6e055a013
fetch model.safetensors 5af571cbf074e6d21a03528d2330792e532ca608f24ac70a143f6b369968ab8c
echo "Verified all six model files. Return to your series folder and run bash stack/serve.sh."
