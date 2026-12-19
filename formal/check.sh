#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
if ! command -v uv >/dev/null; then
    echo '{"error":"uv unavailable"}' >&2
    exit 2
fi
exec uv run --offline --no-project python formal/check.py "$@"
