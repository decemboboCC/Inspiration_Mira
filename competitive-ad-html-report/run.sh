#!/bin/bash
# Skill entry point for competitive-ad-html-report
set -e

if [ $# -ne 1 ]; then
  echo "Usage: $0 <input_json>"
  exit 1
fi

INPUT_JSON="$1"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

python3 "$SCRIPT_DIR/generate_report.py" "$INPUT_JSON"
