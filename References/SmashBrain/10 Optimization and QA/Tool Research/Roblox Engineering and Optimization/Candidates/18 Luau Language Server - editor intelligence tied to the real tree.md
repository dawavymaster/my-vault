---
title: "Luau Language Server - editor intelligence tied to the real tree"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Luau Language Server - editor intelligence tied to the real tree

**Type:** Language server, editor extension and optional Studio companion. **Disposition:** High-value if source maps match; earlier packages already archived.

## Source-backed capability
Luau LSP provides diagnostics, navigation and completion, supports Rojo-style source maps and offers standalone analysis. Its README documents an optional Studio companion for instances outside the filesystem tree. It also notes that default DataModel diagnostic typing can resolve to any; autocomplete precision should not be mistaken for equally strict diagnostics.

## Original SMASH fit assessment
The main benefit is reducing wrong-path and wrong-API guesses while editing a large project. That depends on freshness. A beautifully resolved symbol from an old sourcemap may point to an object that no longer exists in the actual place. Use the companion only if a verified need remains for Studio-authored data, and keep filesystem ownership consistent with Rojo.

Existing archive notes record a downloaded executable and companion package. Downloaded does not mean enabled, connected or current. Inspect the existing state before proposing another installation. Treat opt-in telemetry and editor settings as separate user preferences; this research does not change them.

## Exact proposed pilot
In a disposable mapped project, navigate to a known ModuleScript, rename one referenced symbol and inspect every proposed edit. Include a Studio-only instance and compare behavior with and without the intended mapping/companion. Seed an incorrect property access and observe whether the diagnostic mode actually catches it. Change the fixture tree and verify source-map regeneration before repeating navigation. Record version, definitions and diagnostic settings.

## Failure and acceptance
Fail if completion is current but diagnostics silently treat the target as any, if rename reaches generated/vendor files or if a stale tree passes as current. Accept when navigation and diagnostics agree with the fixture's actual structure and the chosen strictness produces useful feedback. Do not enable strict DataModel diagnostics across the whole game before understanding its false positives and unmapped content.

## Claude task prompt
“Verify the resolver against current paths and demonstrate a diagnostic with a seeded defect. Use editor intelligence to reduce guessing, while keeping live evidence authoritative.”

## Source, maintenance and cost receipt

- [JohnnyMorganz/luau-lsp pinned README](https://github.com/JohnnyMorganz/luau-lsp/blob/7a10f6d2dc6067934c66f9e3ad6cb4095594ac62/README.md); revision `7a10f6d2dc6067934c66f9e3ad6cb4095594ac62`, 2026-10-21T04:53:13Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Official Studio MCP - verify the actual session](01%20Official%20Studio%20MCP%20-%20verify%20the%20actual%20session.md) · [Rojo - preserve ownership before synchronizing](06%20Rojo%20-%20preserve%20ownership%20before%20synchronizing.md) · [Luau analyzer - catch type contracts before runtime](11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) · [Read-only to reviewed change - a small engineering evidence loop](../Workflows/W01%20Read-only%20to%20reviewed%20change%20-%20a%20small%20engineering%20evidence%20loop.md) · [Research index](../INDEX.md)
