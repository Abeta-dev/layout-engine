---
applyTo: ".github/workflows/**"
---

# GitHub Actions Security & Supply-Chain Instructions

Every workflow under `.github/workflows/` MUST pass **CodeQL (`actions`)** and **OpenSSF Scorecard** with zero security findings:

1. **Minimal Permissions**:
   - Always declare top-level `permissions: contents: read`.
   - Escalate permissions (`security-events: write`, `id-token: write`, `issues: write`, `pull-requests: write`, `packages: write`) ONLY at the specific job level that requires them.
2. **Full Commit-SHA Pinning**:
   - Pin EVERY `uses:` action reference to its full 40-character commit SHA accompanied by a version comment (e.g., `actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1`).
   - Always set `persist-credentials: false` on `actions/checkout` unless git push is explicitly required.
3. **Zero Script Injection**:
   - NEVER interpolate `${{ github.event.* }}`, `${{ inputs.* }}`, or untrusted PR/issue metadata directly inside `run:` shell scripts.
   - Always pass dynamic values through step `env:` variables and reference them with double quotes (`"${VAR}"`) or read them from `os.environ` in Python.
4. **Fork Safety & Prompt-Injection Isolation**:
   - Never run `pull_request_target` with checkout of untrusted PR head code.
   - Maintainer-triggered workflows (such as `issue_comment` `/ai-review`) MUST double-verify `admin`/`write` collaborator permission via the GitHub API, check out trusted `main` ONLY (`ref: main`, `persist-credentials: false`), fetch PR metadata/diffs via the GitHub API as read-only data, and wrap untrusted PR text inside `<UNTRUSTED_PR_DATA>` delimiters with breakout escaping.
   - Deterministic workflows (such as `issue-triage.yml`) MUST use zero secrets and zero checkout.
5. **Binary Verification & Concurrency**:
   - Every workflow MUST define an explicit `concurrency:` block.
   - Any downloaded binary (`gitleaks`, `impeccable`, etc.) MUST be verified against a pinned SHA-256 checksum (`sha256sum -c`) before execution.
   - Preserve the unified `CI Quality Gate` (`ci-quality-gate`) aggregator job in `.github/workflows/ci.yml`.
