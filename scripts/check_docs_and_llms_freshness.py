#!/usr/bin/env python3
"""Verify that README, CHANGELOG, AGENTS/CLAUDE/GEMINI, docs, skills, agents,
OpenAPI spec, and llms*.txt stay synchronized with go.mod and latest release metadata.

Run locally via ./scripts/verify_all.sh and in CI on every PR targeting main.
"""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def read_text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def parse_go_mod() -> tuple[str, str, str]:
    text = read_text("go.mod")
    go_ver = re.search(r"^go\s+([0-9]+\.[0-9]+(?:\.[0-9]+)?)", text, re.M)
    bff_ver = re.search(r"github\.com/abeta-dev/kmp/bff\s+(v[0-9]+\.[0-9]+\.[0-9]+)", text)
    golibs_ver = re.search(r"github\.com/abeta-dev/go-libs\s+(v[0-9]+\.[0-9]+\.[0-9]+)", text)
    if not (go_ver and bff_ver and golibs_ver):
        raise RuntimeError("Unable to parse go / kmp/bff / go-libs versions from go.mod")
    return go_ver.group(1), bff_ver.group(1), golibs_ver.group(1)


def parse_openapi_version() -> str:
    text = read_text("internal/handler/openapi.go")
    m = re.search(r'"version":\s*"([0-9]+\.[0-9]+\.[0-9]+)"', text)
    if not m:
        raise RuntimeError("Unable to parse OpenAPI version from internal/handler/openapi.go")
    return m.group(1)


def main() -> int:
    go_ver, bff_ver, golibs_ver = parse_go_mod()
    app_ver = parse_openapi_version()
    errors: list[str] = []

    def require(rel: str, needle: str, label: str) -> None:
        text = read_text(rel)
        if needle not in text:
            errors.append(f"{rel}: missing {label} ({needle!r})")

    # 1. CHANGELOG must contain top released entry matching OpenAPI/release version.
    changelog = read_text("CHANGELOG.md")
    m_top = re.search(r"^##\s+\[([0-9]+\.[0-9]+\.[0-9]+)\]", changelog, re.M)
    if not m_top or m_top.group(1) != app_ver:
        got = m_top.group(1) if m_top else "<none>"
        errors.append(f"CHANGELOG.md: top heading is [{got}], expected [{app_ver}]")

    # 2. Core docs & LLM indexes must advertise current versions and 23 snippet types.
    for rel in [
        "README.md",
        "AGENTS.md",
        "CLAUDE.md",
        "GEMINI.md",
        "llms.txt",
        "llms-full.txt",
        "docs/architecture.md",
        "docs/kmp-integration.md",
        "docs/studio-and-rules.md",
        "skills/abeta-layout-engine/SKILL.md",
        "agents/layout-engine-owner.md",
        ".github/copilot-instructions.md",
    ]:
        require(rel, f"kmp/bff@{bff_ver}", "kmp/bff version")
        require(rel, "23", "23 canonical snippet types count")

    for rel in ["README.md", "AGENTS.md", "llms.txt", "llms-full.txt", ".github/copilot-instructions.md"]:
        require(rel, f"go-libs@{golibs_ver}", "go-libs version")
        require(rel, f"v{app_ver}", "layout-engine release version")
        require(rel, go_ver, "Go toolchain version")

    # 3. OpenAPI must match bff & go-libs versions.
    require("internal/handler/openapi.go", f"bff@{bff_ver}", "OpenAPI kmp/bff version")
    require("internal/handler/openapi.go", f"go-libs@{golibs_ver}", "OpenAPI go-libs version")
    require("internal/handler/openapi.go", "23 snippet types", "OpenAPI 23 snippet types")

    # 4. Studio UI must advertise all 23 snippet types.
    require("internal/handler/studio_assets/index.html", "All 23 Snippet Types", "Studio filter 23 snippet types")
    require("internal/handler/studio_assets/index.html", "23 built-in", "Studio template selector 23 built-in")

    # 5. Guard against stale previous kmp/bff or go-libs versions in non-changelog docs.
    stale_tokens = [
        "kmp/bff@v0.6.0",
        "bff@v0.6.0",
        "go-libs@v0.4.0",
        "kmp/bff@v0.11.1",
        "bff@v0.11.1",
        "go-libs@v0.7.1",
        "kmp/bff@v0.11.2",
        "bff@v0.11.2",
        "go-libs@v0.8.1",
        "go-libs@v0.17.0",
        "21 KMP `v1`",
        "21 canonical",
        "21 snippet types",
        "All 21 Snippet Types",
    ]
    for rel in [
        "README.md",
        "AGENTS.md",
        "CLAUDE.md",
        "GEMINI.md",
        "CONTRIBUTING.md",
        "SECURITY.md",
        "llms.txt",
        "llms-full.txt",
        "docs/architecture.md",
        "docs/kmp-integration.md",
        "docs/studio-and-rules.md",
        "skills/abeta-layout-engine/SKILL.md",
        "agents/layout-engine-owner.md",
        ".github/copilot-instructions.md",
        "internal/handler/openapi.go",
    ]:
        text = read_text(rel)
        for tok in stale_tokens:
            if tok in text:
                errors.append(f"{rel}: contains stale reference {tok!r}")

    if errors:
        print("FAILED: Docs, OpenAPI & llms*.txt freshness check found drift:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"PASSED: Docs, OpenAPI, Studio UI, CHANGELOG & llms*.txt match "
        f"v{app_ver} (Go {go_ver}, kmp/bff@{bff_ver}, go-libs@{golibs_ver}, 23 SnippetTypes)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
