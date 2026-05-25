#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

export PYTHONPATH="$PWD"
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
export QT_ENABLE_HIGHDPI_SCALING=1
export OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES
export DEEPFACELIVE_COREML_CACHE_DIR="$PWD/userdata/coreml_cache"

if [[ ! -x ".venv/bin/python" ]]; then
  echo "Virtualenv .venv is missing. Run: /opt/homebrew/bin/python3.10 -m venv .venv && .venv/bin/python -m pip install -r requirements-macos-apple-silicon.txt"
  exit 1
fi

mkdir -p "$PWD/userdata"

if [[ ! -f "modelhub/onnx/InsightFaceSwap/inswapper_128.onnx" ]]; then
  echo "Merging bundled model parts."
  .venv/bin/python main.py dev merge_large_files
fi

exec .venv/bin/python main.py run DeepFaceLive --userdata-dir "$PWD/userdata" --no-cuda
