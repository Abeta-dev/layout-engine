# GitHub Copilot Repository Instructions — `Abeta-dev/layout-engine`

This repository is **`github.com/abeta-dev/layout-engine`** (`v0.5.2`), an open-source, multi-tenant, rule-driven **Server-Driven UI (SDUI) Layout Engine & Visual Layout Studio** built with **Go `1.26.0`** and strict Clean Architecture.

---

## 1. Mandatory Grounding Order

Before generating or reviewing code, read in this order:
1. [AGENTS.md](../AGENTS.md) — Authoritative architectural truth gates & verification commands.
2. [docs/architecture.md](../docs/architecture.md) — Clean Architecture layers, domain ports, dual SQLite/PostgreSQL persistence, and resolution pipeline.
3. [docs/studio-and-rules.md](../docs/studio-and-rules.md) — Embedded Visual Layout Studio (`/studio`), targeting rules, UTC schedule windows, slotting, and publish/rollback governance.
4. [docs/kmp-integration.md](../docs/kmp-integration.md) — 1:1 `abeta-dev/kmp` wire protocol contracts and drop-in BFF integration.
5. [skills/abeta-layout-engine/SKILL.md](../skills/abeta-layout-engine/SKILL.md) & [agents/layout-engine-owner.md](../agents/layout-engine-owner.md) — Domain skill and Code Owner checklist.
6. [llms-full.txt](../llms-full.txt) & target source files for direct verification.

---

## 2. Non-Negotiable Engineering Invariants

1. **Go `1.26.0` Clean Architecture (`internal/domain/arch_test.go`)**:
   - Dependencies flow strictly inward:
     `cmd/layout-engine` -> `internal/handler` -> `internal/usecase` -> `internal/engine` -> `internal/domain` <- `internal/infra`.
   - `internal/domain` and `internal/engine` MUST NEVER import `github.com/gin-gonic/gin`, `net/http`, `database/sql`, `modernc.org/sqlite`, `github.com/jackc/pgx`, `internal/infra`, or `internal/handler`.
2. **1:1 SDUI `v1` Wire Schema Parity (`github.com/abeta-dev/kmp/bff@v0.11.3`)**:
   - Emit typed `v1` contracts directly from `github.com/abeta-dev/kmp/bff@v0.11.3` (`pkg/sdui/{actions,atoms,snippets,molecules,server,theming}`): **23 canonical `SnippetTypes`** (including `composed_block`, `custom_slot`, and `graph_canvas`), **29 Wire Atoms / 31 UI Atoms** (incl. `MediaPagerAtom`), **36 `ComposedNodeKind`s** with 9-position `box_alignment` and `maxDepth <= 6`, `SnippetEnvelope.Sticky`, deterministic `snippets.EnsureComponentIDs`, **18 `ActionTypes`**, and **7 ambient `MotionLoopEffect`s**.
   - Wrap all `/api/v1/*` JSON responses in `github.com/abeta-dev/go-libs@v0.10.0` `ginmw.Envelope` (`ginmw.RespondSuccess`, `ginmw.RespondError`, `ginmw.RespondErrorWithDetail`).
   - Delegate Brotli/gzip compression and `ETag`/`304` handling to `github.com/abeta-dev/kmp/bff/pkg/sdui/server`.
3. **Dual-Database Parity (SQLite + PostgreSQL 17)**:
   - Default zero-config startup uses pure-Go SQLite (`modernc.org/sqlite`, WAL mode, `CGO_ENABLED=0`) and production supports PostgreSQL 17 (`github.com/jackc/pgx/v5`).
   - Every schema or query change MUST keep `migrations/sqlite/` and `migrations/postgres/` in lock-step, scope all records by `tenant_id`, and use parameterized SQL queries exclusively.
   - Maintain idempotent starter seeding across all 7 multi-tenant vertical workspaces (`abeta-fresh`, `abeta-bites`, `abeta-pulse`, `abeta-mart`, `abeta-spark`, `abeta-trade`, `abeta-pay`).
4. **Governed Publishing, Rollback & Automatic Fallback**:
   - Runtime endpoints (`/api/v1/screens/:screenId`, `/api/v1/pages/:slug`) MUST serve immutable `PublishedSnapshot` records—never unvalidated drafts (draft evaluation is strictly scoped to `POST /api/v1/studio/layouts/:slug/preview` with `draft: true`).
   - On runtime resolution or composition failure, `ResolveService` MUST fail over cleanly to `FallbackLayout`, set `X-Layout-Fallback: true`, and populate `ResolutionTrace.UsedFallback`.
5. **Visual Layout Studio (`/studio`) & `/impeccable` Quality**:
   - Studio UI assets live in `internal/handler/studio_assets/{index.html,app.css,app.js}` and are embedded into the single Go binary (zero Node build required).
   - Keep all 23 snippet renderers, 36 `ComposedNodeKind` molder selectors, and `embed_test.go` synchronized, and verify `0` findings with `impeccable detect --json internal/handler/studio_assets/index.html`.
6. **Security, Brand & Local-Path Hygiene**:
   - Preserve fail-closed `AUTH_REQUIRED=true` / `JWT_SECRET` startup checks, non-root container UID `10001`, SHA-pinned GitHub Actions (`persist-credentials: false`), and zero `${{ github.event.* }}` inside workflow `run:` blocks.
   - NEVER commit legacy brand names, secrets, or local machine paths (`scripts/check_brand_hygiene.sh`).

---

## 3. Scoped Instructions & Custom Agents

- **Path-Scoped Instructions (`.github/instructions/`)**:
  - [go.instructions.md](instructions/go.instructions.md) — Go `1.26.0` architecture, wire parity, concurrency, and persistence rules.
  - [docs.instructions.md](instructions/docs.instructions.md) — Documentation, OpenAPI, `llms*.txt`, and freshness rules.
  - [workflows.instructions.md](instructions/workflows.instructions.md) — Fork-safe, SHA-pinned, CodeQL + Scorecard clean GitHub Actions rules.
- **Official Custom Agents (`.github/agents/`)**:
  - `pr-reviewer` ([pr-reviewer.agent.md](agents/pr-reviewer.agent.md)) — Read-only pull request & architecture reviewer.
  - `security-auditor` ([security-auditor.agent.md](agents/security-auditor.agent.md)) — Read-only application & supply-chain security auditor.
  - `docs-sync` ([docs-sync.agent.md](agents/docs-sync.agent.md)) — Docs, OpenAPI, `llms*.txt`, and changelog synchronization engineer.
  - `sdui-platform-engineer` ([sdui-platform-engineer.agent.md](agents/sdui-platform-engineer.agent.md)) — Full-stack Go SDUI engine & Visual Layout Studio implementer.

---

## 4. Mandatory Verification Gate

Run the full verification pipeline before completing any change or opening a PR:

```bash
./scripts/verify_all.sh
```

This enforces:
1. `./scripts/check_brand_hygiene.sh` (zero legacy brand leaks, zero machine paths)
2. `python3 ./scripts/check_docs_and_llms_freshness.py` (docs, OpenAPI, Studio UI, CHANGELOG & `llms*.txt` lock-step sync)
3. `gofmt -l .` (clean Go formatting)
4. `go vet ./...`
5. `go test -count=1 -race -cover ./...` (Clean Architecture AST guard, engine/transformer/handler/SQLite tests)
6. `CGO_ENABLED=0 go build -trimpath -o /dev/null ./cmd/layout-engine`

For Studio UI edits, additionally run:

```bash
impeccable detect --json internal/handler/studio_assets/index.html
```
