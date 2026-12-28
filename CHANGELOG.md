# Changelog

All notable changes to **`abeta-dev/layout-engine`** are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.5.4] - 2026-12-28

### Changed & Security
- **Ecosystem Dependency Upgrade (`go-libs@v0.24.0`, `pgx/v5@v5.14.0`)**:
  - Upgraded `github.com/abeta-dev/go-libs` `v0.17.0` → **`v0.24.0`** and `github.com/jackc/pgx/v5` `v5.13.0` → **`v5.14.0`** (pulling `github.com/jackc/puddle/v2 v2.2.4`, `golang.org/x/crypto v0.62.0`, and `golang.org/x/net v0.65.0`), superseding Dependabot `#13`.
- **GitHub Actions & AI-DLC Harness Upgrade (`v0.6.10`)**:
  - Upgraded SHA-pinned `Abeta-dev/abeta-aidlc` reusable workflows and `harness_ref` inputs in `.github/workflows/{aidlc-gates,ai-pr-review}.yml` from `v0.6.1` → **`v0.6.10`** (`e5275ff777f550369bcbf28e985b96800914688e`), `golangci/golangci-lint-action` `v9.3.0` → **`v10.0.0`**, and `softprops/action-gh-release` `v3.0.6` → **`v3.1.1`**, superseding Dependabot `#14`.
- Bumped `/openapi.json` to **`0.5.4`** and synchronized `go-libs@v0.24.0` and `pgx/v5@v5.14.0` across `README.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTRIBUTING.md`, `SECURITY.md`, `llms.txt`, `llms-full.txt`, `docs/*.md`, `skills/abeta-layout-engine/SKILL.md`, `agents/layout-engine-owner.md`, `.github/` references, `internal/handler/openapi.go`, and `scripts/check_docs_and_llms_freshness.py`.

## [0.5.3] - 2026-12-21

### Changed & Security
- **Ecosystem Dependency Upgrade (`go-libs@v0.17.0`)**:
  - Upgraded `github.com/abeta-dev/go-libs` from `v0.10.0` → **`v0.17.0`** (pulling `golang.org/x/crypto v0.61.0`, `golang.org/x/sys v0.51.0`, `golang.org/x/text v0.45.0`, and canonical `ratelimit`/`ginmw` hardening), superseding stale Dependabot `#8`.
- **GitHub Actions Security Maintenance (`#9`)**:
  - Updated SHA-pinned `github/codeql-action/{init,analyze,upload-sarif}` `v4.39.6` → **`v4.39.7`** (addressing `GHSA-r4rr-x8p7-qv2x`) and `softprops/action-gh-release` `v3.0.5` → **`v3.0.6`**.
- Bumped `/openapi.json` to **`0.5.3`** and synchronized `README.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTRIBUTING.md`, `SECURITY.md`, `llms.txt`, `llms-full.txt`, `docs/*.md`, `skills/abeta-layout-engine/SKILL.md`, `agents/layout-engine-owner.md`, `.github/` references, and `scripts/check_docs_and_llms_freshness.py` (`v0.5.3`, `go-libs@v0.17.0`, `kmp/bff@v0.11.3`).

## [0.5.2] - 2026-12-14

### Changed
- **Ecosystem Dependency Upgrade (`go-libs@v0.10.0`, `kmp/bff@v0.11.3`)**:
  - Upgraded `github.com/abeta-dev/go-libs` from `v0.8.1` → **`v0.10.0`** and `github.com/abeta-dev/kmp/bff` from `v0.11.2` → **`v0.11.3`**.
- **Container & GitHub Actions Maintenance (Dependabot `#3`, `#4`)**:
  - Updated `Dockerfile` base images from `golang:1.26.0-alpine` → **`golang:1.27.5-alpine`** and `alpine:3.21` → **`alpine:3.25`** (`#3`).
  - Updated SHA-pinned GitHub Actions in `.github/workflows/release.yml` (`#4`): `softprops/action-gh-release` (`2.6.2` → `3.0.5`), `docker/setup-qemu-action` (`3.7.0` → `4.4.0`), `docker/setup-buildx-action` (`3.12.0` → `4.4.1`), `docker/login-action` (`3.7.0` → `4.8.0`), `docker/metadata-action` (`5.10.0` → `6.2.0`), and `docker/build-push-action` (`6.19.2` → `7.4.0`).
- Bumped `/openapi.json` to **`0.5.2`** and synchronized `README.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTRIBUTING.md`, `SECURITY.md`, `llms.txt`, `llms-full.txt`, `docs/*.md`, `skills/abeta-layout-engine/SKILL.md`, `agents/layout-engine-owner.md`, `.github/` agent/instruction/workflow/template references, and `scripts/check_docs_and_llms_freshness.py` (`v0.5.2`, `go-libs@v0.10.0`, `kmp/bff@v0.11.3`).

## [0.5.1] - 2026-12-14

### Security
- **Ecosystem Security Patch (`GO-2026-7051`, `go-libs@v0.8.1`, `kmp/bff@v0.11.2`)**:
  - Upgraded `github.com/abeta-dev/go-libs` from `v0.7.1` → **`v0.8.1`** and `github.com/abeta-dev/kmp/bff` from `v0.11.1` → **`v0.11.2`**, pulling **`golang.org/x/net v0.64.0`** (patching `GO-2026-7051`) and **`golang.org/x/crypto v0.60.0`**.
  - Updated `SECURITY.md` supported series (`0.5.x`), 23 canonical `SnippetTypes` validation coverage, and supply-chain controls.
- **Supply-Chain & Static Security Workflows (`.github/workflows/`, `.github/dependabot.yml`)**:
  - Added SHA-pinned **CodeQL** workflow (`.github/workflows/codeql.yml`) scanning both `go` (`build-mode: autobuild`) and `actions` (`build-mode: none`).
  - Added SHA-pinned **OpenSSF Scorecard** workflow (`.github/workflows/scorecard.yml`) publishing SARIF security findings and public badge results (`publish_results: true`).
  - Added weekly grouped **Dependabot** updates (`.github/dependabot.yml`) across `gomod`, `github-actions`, and `docker`.
  - Pinned all GitHub Actions in `.github/workflows/{ci,release}.yml` to full 40-character commit SHAs with `persist-credentials: false` and env-bound variables.

### Added
- **GitHub Copilot Custom Agents, Scoped Instructions & Fork-Safe Agent Workflows**:
  - Added `.github/copilot-instructions.md` and scoped instruction files under `.github/instructions/` (`go.instructions.md`, `docs.instructions.md`, `workflows.instructions.md`).
  - Added 4 official GitHub Custom Agents under `.github/agents/`: `pr-reviewer.agent.md`, `security-auditor.agent.md`, `docs-sync.agent.md`, and `sdui-platform-engineer.agent.md`.
  - Added `.github/workflows/copilot-setup-steps.yml` (`copilot-setup-steps` pre-warming Go `1.26.0`, `go mod download`, `govulncheck`, and SHA-256 verified `impeccable`), hardened maintainer-gated `.github/workflows/ai-pr-review.yml` (`/ai-review` with `admin`/`write` collaborator verification, trusted `main`-only checkout, `<UNTRUSTED_PR_DATA>` prompt-injection isolation, and multi-provider LLM auto-detection), and zero-secret deterministic `.github/workflows/issue-triage.yml`.
  - Added structured `.github/ISSUE_TEMPLATE/{bug_report.yml,feature_request.yml,config.yml}` routing security disclosures to GitHub Private Vulnerability Reporting.

### Changed
- Bumped `/openapi.json` to **`0.5.1`** and synchronized `README.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTRIBUTING.md`, `SECURITY.md`, `llms.txt`, `llms-full.txt`, `docs/*.md`, `skills/abeta-layout-engine/SKILL.md`, `agents/layout-engine-owner.md`, and `.github/copilot-instructions.md` (`v0.5.1`, `go-libs@v0.8.1`, `kmp/bff@v0.11.2`, 23 canonical `SnippetTypes`).

## [0.5.0] - 2026-12-10

### Changed
- **Wire Protocol & Dependency Upgrade (`github.com/abeta-dev/kmp/bff@v0.11.1`, `github.com/abeta-dev/go-libs@v0.7.1`)**:
  - Upgraded core dependencies from `kmp/bff@v0.6.0` → **`kmp/bff@v0.11.1`** (aligned with `Abeta-dev/kmp` `v0.10.1`), `go-libs@v0.4.0` → **`go-libs@v0.7.1`**, `github.com/jackc/pgx/v5` → **`v5.13.0`**, and `modernc.org/sqlite` → **`v1.64.0`**.
  - Migrated all `TrackingMeta.Properties` allocations (`pkg/transformer`, `internal/infra/persistence`) to compile-time `map[string]string` matching `kmp/bff@v0.11.1` and Kotlin `Map<String, String>` 1:1 while preserving safe string coercion for raw Studio JSON inputs.
  - Delegated `CompressionMiddleware()` and `ETagMiddleware()` (`internal/handler/{compression,caching}.go`) to **`github.com/abeta-dev/kmp/bff/pkg/sdui/server`**, replacing per-request unpooled Brotli allocations with pooled `LGWin=18` quality-4 writers, an 8 MiB buffer cap, SSE passthrough, auth-safe `Cache-Control` downgrade, and `X-Client-App-Version` mismatch bypass.
  - Upgraded GitHub Actions workflows (`.github/workflows/{ci,release}.yml`) to `actions/checkout@v7`, `actions/setup-go@v7`, and `actions/upload-artifact@v7`, with automated `CHANGELOG.md` release notes extraction and `proxy.golang.org` warming on tag publish.

### Added
- **23 Canonical KMP `v1` `SnippetTypes` (`custom_slot` & `graph_canvas`)**:
  - Extended `DefaultLayoutValidator` (`internal/engine/validator.go`, `validator_interactive.go`) from 21 to **23** canonical `SnippetTypes` with schema validation for `custom_slot` (`slot_type`, `min_height_dp`, `aspect_ratio`, inline `fallback` envelope) and `graph_canvas` (`nodes`, `edges`, edge styles `bezier`/`straight`/`dashed`, `height_dp`, and `min_zoom`/`max_zoom` range validation).
  - Registered `transformCustomSlot` and `transformGraphCanvas` in `pkg/transformer` with canonical KMP wire defaults (`DefaultGraphHeightDp`, `DefaultGraphMinZoom`, `DefaultGraphMaxZoom`, `AllowPan`/`AllowZoom`/`AllowNodeDrag`, `GraphEdgeBezier`) and full round-trip test coverage.
  - Seeded `tmpl_custom_slot` and `tmpl_graph_canvas` across all 7 multi-tenant vertical workspaces (`internal/infra/persistence/seed_templates.go`).
- **Visual Layout Studio (`/studio`) Polish & 23-Snippet Authoring (`internal/handler/studio_assets`)**:
  - Added authoring selectors, template badges, CSS styling (`.kmp-custom-slot`, `.kmp-graph-canvas`), and live device preview rendering for `custom_slot` and `graph_canvas` in `index.html`, `app.js`, `app.css`, and `embed_test.go`.
  - Replaced left-border accent stripes on `.resource-card.selected` and `.slot-card.slot-pinned` with balanced full-border + surface-tint states, resolving all `/impeccable` CSS audit warnings (`0` findings).
- **Permanent PR Guardrails & Release Automation**:
  - Added `scripts/check_docs_and_llms_freshness.py` (enforced in `scripts/verify_all.sh` and `.github/workflows/ci.yml`), `scripts/extract_release_notes.py`, `.github/PULL_REQUEST_TEMPLATE.md`, and extended `scripts/check_brand_hygiene.sh` to guard against user-local Documents/Downloads paths.
  - Updated `/openapi.json` to `0.5.0` and synchronized `README.md`, `CHANGELOG.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTRIBUTING.md`, `llms.txt`, `llms-full.txt`, `docs/*.md`, `skills/abeta-layout-engine/SKILL.md`, and `agents/layout-engine-owner.md`.

## [0.4.0] - 2026-11-24

### Changed
- **Wire Protocol Upgrade (`github.com/abeta-dev/kmp/bff@v0.6.0`)**:
  - Upgraded dependency from `kmp/bff@v0.5.0` to `kmp/bff@v0.6.0`, delivering full parity across all **29 Wire Atoms / 31 UI Atoms** (adding `MediaPagerAtom`), **21 KMP `v1` `SnippetTypes`**, **36 `ComposedNodeKind`s**, per-child 9-position `box_alignment`, `SnippetEnvelope.Sticky`, `ComposedNode.Tracking`/`ClickTracking`, deterministic `snippets.EnsureComponentIDs`, and **18 `ActionTypes`**.

### Added
- **36 `ComposedNodeKind`s, `box_alignment`, `Sticky`, and Deterministic Component IDs (`internal/domain`, `internal/engine`, `pkg/transformer`)**:
  - Extended `validComposedNodeKinds` in `internal/engine/validator_interactive.go` from 29 to **36** (`scroll_row`, `grid`, `text_field`, `switch`, `checkbox`, `slider`, `media_pager`) and added strict 9-position `box_alignment` validation (`top_start`, `top_center`, `top_end`, `center_start`, `center`, `center_end`, `bottom_start`, `bottom_center`, `bottom_end`) plus exported `IsValidBoxAlignment` and `SupportedBoxAlignments`.
  - Updated `pkg/transformer/nudge_transformers.go` (`isComposedContainerKind` including `scroll_row` and `grid` for non-nil `Children`, shorthand/nested promotions for `text_field`, `switch`, `checkbox`, and `media_pager.items`), propagated `SnippetEnvelope.Sticky` from `widget.Props["sticky"]`, `LayoutSlot.Sticky`, and `LayoutSlot.Overrides["sticky"]`, and invoked **`snippets.EnsureComponentIDs(&page)`** in `PageComposer.Compose` so every composed page guarantees deterministic component & action IDs.
  - Extended unit test coverage in `internal/engine/validator_nudges_test.go` and `pkg/transformer/nudge_transformers_test.go`.
- **Express Molecules & Sticky Search Bar Seeding (`internal/infra/persistence`)**:
  - Updated `tmpl_composed_block` schema metadata in `seed_templates.go` with all **36 `composed_node_kinds`** and **9 `box_alignments`**.
  - Added `w_fresh_express_upsell` in `seed_widgets_nudges.go` molded via `github.com/abeta-dev/kmp/bff/pkg/sdui/molecules.ImpulseUpsellRail` (`ExpressProductTile` cards inside a horizontal `scroll_row` with `box_alignment` badges and node tracking) and marked `w_fresh_search_bar` / `slot_fresh_search` as `sticky: true` on `abeta-fresh/fresh-home`.
- **Visual Layout Studio & OpenAPI 3.1 (`internal/handler`)**:
  - Upgraded `studio_assets/{app.js,index.html,app.css}` and `embed_test.go` to render all **36 `ComposedNodeKind`s** (adding `scroll_row`, responsive `grid`, `text_field`, `switch`, `checkbox`, `slider`, `media_pager`), 9-position `box_alignment` overlays, and CSS sticky wrappers for `SnippetEnvelope.Sticky`, and expanded the Atomic Snippet Molder picker (`#wf-composed-molder-bar`) to all 36 kinds.
  - Updated `/openapi.json` to `0.4.0`.
- **Unified `CI Quality Gate` (`.github/workflows/ci.yml`)**:
  - Added the final `ci-quality-gate` job (`name: CI Quality Gate`, `if: always()`, `needs: [hygiene-and-security, go-test-sqlite, go-test-postgres, docker-build]`) matching `Abeta-dev/go-libs` 1:1 for single-check branch protection.
- **Documentation**:
  - Updated `README.md`, `CHANGELOG.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONTRIBUTING.md`, `llms.txt`, `llms-full.txt`, `docs/*.md`, `skills/abeta-layout-engine/SKILL.md`, and `agents/layout-engine-owner.md` to `v0.4.0` / `kmp/bff@v0.6.0`.

## [0.3.0] - 2026-11-23

### Changed
- **Wire Protocol Upgrade (`github.com/abeta-dev/kmp/bff@v0.5.0`)**:
  - Upgraded dependency from `kmp/bff@v0.3.0` to `kmp/bff@v0.5.0`, unlocking full parity across all **28 Wire Atoms / 30 UI Atoms**, **21 KMP `v1` `SnippetTypes`**, **29 `ComposedNodeKind`s**, and **18 `ActionTypes`**.

### Added
- **29 `ComposedNodeKind` Validation & Transformer Parity (`internal/engine`, `pkg/transformer`)**:
  - Extended `validComposedNodeKinds` in `internal/engine/validator_interactive.go` with all 12 new extended atom node kinds (`radio_group`, `select`, `otp_input`, `chip`, `segmented_control`, `rating`, `price`, `badge`, `alert_banner`, `stat_tile`, `key_value_row`, `qr_code` — 29 total) plus exported `IsValidComposedNodeKind` and `SupportedComposedNodeKinds`.
  - Updated `pkg/transformer/nudge_transformers.go` (`promoteComposedNodeMap`) to promote shorthand strings and nested fields (`chip.leading_icon`, `alert_banner.icon`, `stat_tile.icon`, `key_value_row.value_color`) across all 29 `ComposedNodeKind`s.
  - Added full unit test coverage in `internal/engine/validator_nudges_test.go` and `pkg/transformer/nudge_transformers_test.go`.
- **7th Multi-Tenant Vertical Workspace (`abeta-pay` — `internal/infra/persistence/seed_vertical_pay.go`)**:
  - Seeded **`abeta-pay`** (`Abeta Pay — Instant Payments & Smart Cards`) with 4 published layouts (`pay-home`, `pay-transfer`, `pay-cards`, `pay-receipt`), Abeta Metal VIP targeting & slotting rules, dual splash/token presets, `#PAY-3081` 4-step live settlement `order_tracker`, and molded `composed_block` widgets showcasing all 12 new extended atoms (`QrCode`, `OtpInput`, `RadioGroup`, `SegmentedControl`, `StatTile`, `KeyValueRow`, `AlertBanner`, `Badge`, `Price`, `Rating`, `Select`, `Chip`).
  - Enriched `tmpl_composed_block` schema metadata in `seed_templates.go` with `max_depth: 6` and all 29 `composed_node_kinds`.
- **Visual Layout Studio & OpenAPI 3.1 Upgrades (`internal/handler`)**:
  - Added full interactive live-preview rendering and styling in `studio_assets/{app.js,index.html,app.css}` for all 12 new `ComposedNodeKind`s (including deterministic inline SVG QR codes, OTP PIN boxes, star ratings, semantic alert banners/badges, KPI stat tiles, key-value receipt rows, segmented controls, radio groups, selects, chips, prices, plus `form_v1` switches/sliders).
  - Added the **Atomic Snippet Molder** node-kind picker (`#wf-composed-molder-bar`, all 29 `ComposedNodeKind`s) inside the Studio Widget Editor modal.
  - Updated `/openapi.json`, `README.md`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `llms.txt`, `llms-full.txt`, and `docs/*.md` for `v0.3.0`.

## [0.2.0] - 2026-11-22

### Added
- Upgraded to `github.com/abeta-dev/kmp/bff@v0.3.0` covering all **21 KMP `v1` `SnippetTypes`** (adding `nudge_bar`, `marquee_strip`, `order_tracker`, and the `composed_block` Atomic Snippet Molding Engine with `maxDepth <= 6`), `FloatingCartSpec` free-delivery threshold nudges, and 7 ambient `MotionLoopEffect`s.
- Seeded 6 multi-tenant vertical workspaces (`abeta-fresh`, `abeta-bites`, `abeta-pulse`, `abeta-mart`, `abeta-spark`, `abeta-trade`) and added `/llms.txt` & `/llms-full.txt` endpoints.

## [0.1.0] - 2026-11-21

### Added
- **Clean Architecture Core (`internal/domain`, `internal/engine`, `internal/usecase`)**:
  - Multi-tenant entities and ports (`Tenant`, `WidgetTemplate`, `Widget`, `TargetingRule`, `ScheduleWindow`, `Layout`, `LayoutSlot`, `SlottingRule`, `PublishedSnapshot`, `FallbackLayout`, `SplashConfig`, `TokenOverride`, `ChangeLogEntry`, `RequestContext`, `ResolutionTrace`).
  - Automated Dependency Rule enforcement in `internal/domain/arch_test.go`.
  - Pure deterministic `DefaultRuleEvaluator` supporting `all`/`any` match modes, 13 operators (`eq`, `neq`, `in`, `not_in`, `gt`, `gte`, `lt`, `lte`, `semver_gte`, `semver_lt`, `contains`, `regex`, FNV-1a `bucket_pct`), and UTC `ScheduleWindow` evaluation including overnight hour wrap-around.
  - Dynamic `DefaultSlottingEngine` supporting `insert`, `prepend`, `append`, and `replace` rules with priority ordering, `Pinned` slot protection, and widget deduplication.
  - Pre-publish `DefaultLayoutValidator` checking all 14 KMP `v1` `SnippetTypes`, adaptive layout modes, inline envelopes, and cyclic `child_widget_ids` detection.
  - Immutable `PublishedSnapshot` versioning, instant historical rollback, field-level JSON diff auditing (`ChangeLogEntry`), and automatic `FallbackLayout` failover (`X-Layout-Fallback: true`).
- **Drop-In `abeta-dev/kmp` Runtime SDUI API & Authoring API (`internal/handler`)**:
  - Runtime endpoints emitting `github.com/abeta-dev/kmp/bff@v0.1.0` `v1` contracts inside `github.com/abeta-dev/go-libs@v0.4.0` `ginmw.Envelope`: `GET /api/v1/screens`, `GET /api/v1/screens/:screenId`, `GET /api/v1/pages/:slug` (`?include_trace=true`), `GET /api/v1/config/splash`, `GET /api/v1/catalog/tokens`, `POST /api/v1/actions/execute`, `POST /api/v1/orders/express`.
  - Complete Studio CMS & governance API at `/api/v1/studio/{tenants,templates,widgets,layouts,rules,slotting,splash,tokens,changelog}` including `validate`, `publish`, `versions`, `rollback`, `fallback`, and `preview`.
  - Embedded zero-build Visual Layout Studio SPA at `GET /studio`.
  - Live OpenAPI 3.1 spec at `GET /openapi.json` and interactive Scalar API Reference UI at `GET /docs`.
  - Negotiated Brotli (`br`) & gzip compression, SHA-256 `ETag`/`304`, HTTP/1.1 + `h2c` + TLS HTTP/2, `/healthz`, `/readyz`, and `/metrics`.
- **Dual Persistence & Starter Seed (`internal/infra`, `migrations/`)**:
  - Zero-config pure-Go SQLite WAL (`modernc.org/sqlite`) default on `:8090` plus production PostgreSQL 17 (`pgx`) support with embedded schema migrations.
  - Idempotent `abeta-fresh` starter seed containing 14 KMP snippet templates, 16+ widgets, 5 targeting rules, 2 dynamic slotting rules, and 5 published pages (`store-home`, `flash-sale`, `home`, `catalog`, `watch-status`).
- **DevOps, Containers, CI/CD & Documentation**:
  - Multi-stage non-root `Dockerfile`, healthchecked PostgreSQL 17 `docker-compose.yaml`, `Makefile`, `.env.example`, and `.gitleaks.toml`.
  - GitHub Actions CI (`ci.yml`: brand/path hygiene, SHA-256 verified `gitleaks` CLI `v8.30.1`, SQLite + PostgreSQL 17 race tests, OCI build) and SemVer Release (`release.yml`: cross-platform static binaries + multi-arch GHCR container publishing).
  - Full documentation suite (`docs/architecture.md`, `docs/studio-and-rules.md`, `docs/kmp-integration.md`), AI coding agent guides (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`), skill (`skills/abeta-layout-engine/SKILL.md`), and Code Owner persona (`agents/layout-engine-owner.md`).
