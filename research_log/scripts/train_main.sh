#!/usr/bin/env bash
# Run nt6.py training with six threads that share the same weights.
cd "$(dirname "$0")" || exit 1
exec ../../rl2048/.venv/Scripts/python.exe nt6.py train --threads 6 "$@"
