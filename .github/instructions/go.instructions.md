---
applyTo: "**/*.go"
---

# Go `1.26.0` Engineering Instructions (`Abeta-dev/layout-engine`)

1. **Strict Clean Architecture (`internal/domain/arch_test.go`)**:
   - Respect inward-only layering: `cmd/layout-engine` -> `internal/handler` -> `internal/usecase` -> `internal/engine` -> `internal/domain` <- `internal/infra`.
   - Never import `github.com/gin-gonic/gin`, `net/http`, `database/sql`, `modernc.org/sqlite`, `github.com/jackc/pgx`, `internal/infra`, or `internal/handler` from `internal/domain` or `internal/engine`.
2. **1:1 `kmp/bff@v0.11.3` Wire Contracts & `go-libs@v0.17.0` Envelopes**:
   - Reuse wire structs directly from `github.com/abeta-dev/kmp/bff/pkg/sdui/{actions,atoms,snippets,molecules,server,theming}`—never duplicate wire definitions.
   - Keep `TrackingMeta.Properties` statically typed as `map[string]string` (coercing raw Studio JSON values safely in `pkg/transformer`).
   - Preserve `snippets.EnsureComponentIDs(&page)` in `PageComposer.Compose` and `SnippetEnvelope.Sticky` propagation.
   - Wrap all `/api/v1/*` HTTP responses using `github.com/abeta-dev/go-libs/ginmw` (`ginmw.RespondSuccess`, `ginmw.RespondError`, `ginmw.RespondErrorWithDetail`).
3. **Deterministic Engine & Validation Guarantees**:
   - Keep `RuleEvaluator` and `SlottingEngine` pure and deterministic given `RequestContext.Now` and `RequestContext.UserID` (FNV-1a 32-bit `bucket_pct`).
   - Enforce pre-publish validation across all **23** canonical `SnippetTypes` (`custom_slot`, `graph_canvas`, `composed_block` with **36** `ComposedNodeKind`s, 9-position `box_alignment`, `maxDepth <= 6`, and container `cycle_detected`).
   - Never leak unvalidated drafts from runtime endpoints; preserve `FallbackLayout` failover (`X-Layout-Fallback: true`).
4. **Dual SQLite + PostgreSQL 17 Persistence**:
   - Every SQL query MUST scope by `tenant_id`, use parameterized placeholders across both dialects, and avoid string interpolation.
   - Store SQLite timestamps as fixed-width UTC RFC3339Nano strings for exact lexical ordering.
   - Any schema change MUST update both `migrations/sqlite/` and `migrations/postgres/` identically and pass `migrations/embed_test.go`.
5. **Security, Concurrency & Quality Gates**:
   - Keep `CGO_ENABLED=0` static builds working (`modernc.org/sqlite`).
   - Avoid shared mutable global state; ensure `go test -count=1 -race -cover ./...`, `go vet ./...`, and `gofmt -l .` pass cleanly after every edit.
   - Preserve fail-closed `AUTH_REQUIRED=true` / `JWT_SECRET` validation and bounded allocations (pooled `LGWin=18` Brotli/gzip via `kmp/bff/pkg/sdui/server`).
