---
applyTo: "{README.md,AGENTS.md,CHANGELOG.md,SECURITY.md,llms*.txt,docs/**}"
---

# Documentation, OpenAPI & `llms*.txt` Sync Instructions

1. **Lock-Step Version & Contract Synchronization**:
   - Whenever `layout-engine` version, Go toolchain version, `github.com/abeta-dev/kmp/bff`, `github.com/abeta-dev/go-libs`, canonical snippet count (`23`), atom count (`29` Wire / `31` UI), `ComposedNodeKind` count (`36`), `ActionType` count (`18`), or workspace count (`7`) changes, update ALL synchronized surfaces in the same PR:
     - `CHANGELOG.md` (Keep a Changelog format; top `## [X.Y.Z] - YYYY-MM-DD` must match `internal/handler/openapi.go`)
     - `README.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTRIBUTING.md`, `SECURITY.md`
     - `llms.txt` and `llms-full.txt` (embedded and served live at `GET /llms.txt` and `GET /llms-full.txt`)
     - `docs/architecture.md`, `docs/studio-and-rules.md`, `docs/kmp-integration.md`
     - `skills/abeta-layout-engine/SKILL.md`, `agents/layout-engine-owner.md`, `.github/copilot-instructions.md`
     - `internal/handler/openapi.go` (`version` and `description`)
2. **Release Notes Compatibility**:
   - Keep `CHANGELOG.md` headings strictly formatted as `## [X.Y.Z] - YYYY-MM-DD` so `scripts/extract_release_notes.py` extracts release notes deterministically on tag publish.
3. **Zero Brand Leaks & Zero Local Paths**:
   - Use strictly `abeta-dev` / `Abeta-dev` and `github.com/abeta-dev/layout-engine`.
   - Never include local home-directory paths, desktop/documents/downloads paths, or legacy brand words.
4. **Required Automated Checks**:
   - Run `python3 ./scripts/check_docs_and_llms_freshness.py` and `./scripts/check_brand_hygiene.sh` after every documentation edit.
