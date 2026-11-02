---
title: "Selene - reproducible linting with pinned Roblox definitions"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Selene - reproducible linting with pinned Roblox definitions

**Type:** CLI linter. **Disposition:** Existing Selene 0.32.0; verify pinned definitions and file coverage.

## Source-backed capability
Selene offers Lua/Luau linting with Roblox-specific standard-library definitions. Its documentation describes automatic definition updates and a pinned mode. TestEZ test globals require separate configuration. A linter is neither a Studio plugin nor a runtime security boundary, and an empty finding list depends on which files and definitions were actually used.

## Original SMASH fit assessment
Lint rules can expose accidental globals, suspicious expressions or unused values before they confuse a live debugging session. Use the findings to investigate intent, not as a mechanical demand to make every warning disappear. Removing an apparently unused connection handle could discard the only cleanup reference; the correct repair may be restoring lifecycle ownership.

Pin definitions for a reproducible acceptance run. Otherwise identical source can appear newly broken because the external API description changed between machines. Refresh definitions in a deliberate maintenance change, then review the new results. Keep the Roblox environment distinct from an offline Lune tool and from a test harness with injected globals.

## Exact proposed pilot
Select a copied source folder with a known accidental global, a legitimate Roblox API use and a test file. Confirm the accidental global is found, the legitimate API is recognized and test globals are accepted only under the intended test configuration. Record selected globs and inspect a sentinel changed file to prove the scanner actually included it. Repeat with networking unavailable using the pinned definitions.

## Failure and acceptance
Fail if the result depends silently on a developer cache, if a broad ignore suppresses the sentinel, or if the pipeline treats parse failures as warnings and returns success. Accept when findings are stable, output identifies file and location, and configuration changes are reviewable. Do not confuse automated lint checks with an audit of remote payload validation or economy logic; those require specific adversarial cases.

## Claude task prompt
“Use pinned environment definitions and prove file coverage. Explain each important finding in terms of ownership or behavior, and avoid suppressing warnings just to produce green output.”

## Current local inventory handoff
The coordinator verified Selene 0.32.0 on 2026-10-24. These are existing tools, not missing installation recommendations. The installed configuration and target-specific behavior still need the proposed pilot; newer upstream documentation does not authorize an update. This helper did not rerun the executable checks.

## Source, maintenance and cost receipt

- [Kampfkarren/selene pinned README](https://github.com/Kampfkarren/selene/blob/77986ebb6bd5ef9406b5dc5b6fb13cb972550833/README.md); revision `77986ebb6bd5ef9406b5dc5b6fb13cb972550833`, 2026-10-01T22:43:45Z; archived: false; repository-reported license: **MPL-2.0**. Default-branch activity is not a release-compatibility test.
- [Kampfkarren / Selene primary documentation](https://kampfkarren.github.io/selene/roblox.html); checked 2026-10-24. Living documentation; repo snapshot recorded separately.
- [Kampfkarren / Selene primary documentation](https://kampfkarren.github.io/selene/cli/usage.html); checked 2026-10-24. Living documentation checked on research date.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Luau analyzer - catch type contracts before runtime](11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) · [StyLua - stable review diffs without semantic promises](12%20StyLua%20-%20stable%20review%20diffs%20without%20semantic%20promises.md) · [TestEZ - legacy framework with an archived upstream](14%20TestEZ%20-%20legacy%20framework%20with%20an%20archived%20upstream.md) · [Read-only to reviewed change - a small engineering evidence loop](../Workflows/W01%20Read-only%20to%20reviewed%20change%20-%20a%20small%20engineering%20evidence%20loop.md) · [Research index](../INDEX.md)
