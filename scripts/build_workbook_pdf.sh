#!/usr/bin/env bash
# Compatibility wrapper: the PDF build now lives in scripts/build_pdfs.py (two-pass, with a verified contents page).
# Usage: bash scripts/build_workbook_pdf.sh [participant|facilitator|all]
set -euo pipefail
exec python3 "$(cd "$(dirname "$0")" && pwd)/build_pdfs.py" "${1:-all}"
