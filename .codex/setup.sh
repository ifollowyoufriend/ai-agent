#!/usr/bin/env bash
set -euo pipefail

if python -m pip install -e ".[dev]"; then
    exit 0
fi

cat >&2 <<'MSG'
WARNING: pip editable install failed. This Codex image may block package index
access or lack build tooling such as setuptools. The repository is configured
with pytest pythonpath support, so validation can still run when runtime and dev
dependencies are already present in the image.
MSG

python - <<'PY'
import importlib.util
import sys

missing = [name for name in ("pytest", "typer", "rich", "dotenv", "markdown", "paramiko") if importlib.util.find_spec(name) is None]
if missing:
    print("Missing required modules after fallback setup: " + ", ".join(missing), file=sys.stderr)
    sys.exit(1)
PY
