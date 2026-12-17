#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 build.py
exec python3 -m http.server 8123 --bind 0.0.0.0 --directory dist