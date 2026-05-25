#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

export PYTHONPATH="$PWD"
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
export QT_ENABLE_HIGHDPI_SCALING=1
export OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES
export DEEPFACELIVE_COREML_CACHE_DIR="$PWD/userdata/coreml_cache"

mkdir -p "$PWD/userdata"

if [[ ! -f "modelhub/onnx/InsightFaceSwap/inswapper_128.onnx" ]]; then
  echo "Merging bundled model parts."
  python main.py dev merge_large_files
fi

exec python main.py run DeepFaceLive --userdata-dir "$PWD/userdata" --no-cuda
