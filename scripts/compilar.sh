#!/bin/bash
set -e

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"

"$ROOT_DIR/scripts/montar-relatorio.sh"
python3 "$ROOT_DIR/scripts/compilar_pdf.py"
