#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "==> [1/6] Brand & machine-path hygiene"
./scripts/check_brand_hygiene.sh

echo "==> [2/6] Docs, OpenAPI, Studio UI, CHANGELOG & llms*.txt freshness"
python3 ./scripts/check_docs_and_llms_freshness.py

echo "==> [3/6] Verifying gofmt formatting"
UNFORMATTED="$(gofmt -l .)"
if [ -n "$UNFORMATTED" ]; then
  echo "ERROR: Unformatted Go files detected:"
  echo "$UNFORMATTED"
  exit 1
fi
echo "PASSED: All Go files are gofmt-clean."

echo "==> [4/6] Running go vet ./..."
go vet ./...

echo "==> [5/6] Running go test -count=1 -race -cover ./..."
go test -count=1 -race -cover ./...

echo "==> [6/6] Verifying static binary build (./cmd/layout-engine)"
CGO_ENABLED=0 go build -trimpath -o /dev/null ./cmd/layout-engine

echo ""
echo "ALL VERIFICATION GATES PASSED for abeta-dev/layout-engine."
