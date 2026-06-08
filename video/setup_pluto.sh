#!/usr/bin/env bash
# One-time setup of the F5-TTS environment on the GPU box (pluto, 12 GB CUDA).
# Creates a dedicated venv with f5-tts installed and runs a one-line smoke test.
#
#   video/setup_pluto.sh [VENV_DIR]      # default: ~/.f5
#
# Afterwards, synthesize with:
#   "$VENV/bin/python" video/synth_f5.py --deck full --ref /path/aaron_ref.wav
set -euo pipefail
VENV="${1:-$HOME/.f5}"

command -v nvidia-smi >/dev/null && nvidia-smi --query-gpu=name,memory.total --format=csv,noheader \
  || echo "WARN: no nvidia-smi — is the CUDA driver installed?"

if command -v uv >/dev/null; then
  echo "== creating venv with uv at $VENV =="
  uv venv --python 3.11 "$VENV"
  "$VENV/bin/python" -m ensurepip --upgrade || true
  uv pip install --python "$VENV/bin/python" f5-tts
else
  echo "== creating venv with python -m venv at $VENV =="
  python3.11 -m venv "$VENV" 2>/dev/null || python3 -m venv "$VENV"
  "$VENV/bin/pip" install --upgrade pip
  "$VENV/bin/pip" install f5-tts
fi

echo "== smoke test: import + CUDA visibility =="
"$VENV/bin/python" - <<'PY'
import torch
from f5_tts.api import F5TTS          # noqa: F401  (import is the test)
print("torch", torch.__version__, "cuda?", torch.cuda.is_available())
if torch.cuda.is_available():
    print("device:", torch.cuda.get_device_name(0))
print("F5TTS import OK")
PY
echo "DONE — venv ready at $VENV"
