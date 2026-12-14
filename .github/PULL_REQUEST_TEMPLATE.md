## Summary

<!-- Describe what changed, why, and any breaking or migration notes. -->

## Mandatory PR Guardrails Checklist

Every pull request targeting `main` is verified by automated CI gates (`./scripts/check_brand_hygiene.sh`, `./scripts/check_docs_and_llms_freshness.py`, `gofmt`, `go vet`, `go test -count=1 -race ./...`, PostgreSQL 17 integration tests, and OCI Docker build). Please confirm all applicable items before requesting merge:

- [ ] **Clean Architecture & Wire Parity**: Zero HTTP/Gin/SQL imports inside `internal/domain` and `internal/engine` (`arch_test.go`), 1:1 `v1` wire parity with `github.com/abeta-dev/kmp/bff` across all canonical `SnippetTypes` (`23`), `ComposedNodeKinds` (`36`), and `ActionTypes` (`18`), and `ginmw.Envelope` compliance.
- [ ] **Visual Layout Studio UI (`/studio`) & `/impeccable`**: Updated embedded `internal/handler/studio_assets/{index.html,app.css,app.js}` and `embed_test.go` for any new snippet types, atoms, or authoring controls, and verified zero `/impeccable` CSS/UI antipatterns.
- [ ] **Docs, OpenAPI & `llms*.txt` Freshness**: Updated `README.md`, `CHANGELOG.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTRIBUTING.md`, `SECURITY.md`, `.github/copilot-instructions.md`, `llms.txt`, `llms-full.txt`, `docs/*.md`, `skills/abeta-layout-engine/SKILL.md`, `agents/layout-engine-owner.md`, and `/openapi.json` version/description (verified by `./scripts/check_docs_and_llms_freshness.py`).
- [ ] **Local-Path & Brand Hygiene**: Zero legacy brand names, zero secrets (`gitleaks`), and zero machine-specific or user-local home/Documents/Downloads paths, verified by `./scripts/check_brand_hygiene.sh`.

## Verification Evidence

```bash
./scripts/verify_all.sh
```
