---
title: "TestEZ - legacy framework with an archived upstream"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# TestEZ - legacy framework with an archived upstream

**Type:** Roblox Lua test framework/library. **Disposition:** Legacy compatibility only; not an actively maintained default.

## Source-backed capability and maintenance correction
TestEZ offers describe/it/expect-style tests and a runner for Roblox Lua. The official repository is archived; its inspected default-branch commit is dated 2023-01-30. The README's historical statement that Roblox used it must not be presented as a current support commitment. Archived does not automatically mean unusable, but it changes adoption risk.

## Original SMASH fit assessment
If existing project tests already rely on a pinned TestEZ copy, retaining those tests may be sensible. A new project should first compare the actual maintenance burden and available supported testing surfaces rather than installing TestEZ from habit. There is no benefit in replacing a working small assertion harness solely to match a familiar framework name.

Meaningful targets are cooldown arithmetic, schema migrations, duplicate-request handling and cleanup idempotence. Do not write hundreds of assertions that a VFX script set the same numbers it contains. A passing assertion cannot assess anticipation, planted feet or a readable composition. Those require the saved/exported candidate and appropriate visual evidence.

## Exact proposed pilot
For an existing pinned dependency only, run a tiny suite in an isolated Studio fixture with one passing example, one intentional failure, one thrown error and one skipped test. Verify how the reporting surface distinguishes all four and that a failing suite cannot be reported as successful by the surrounding process. Add a timeout at the harness boundary for a deliberately noncompleting case; do not let a hung test leave a Studio session uncontrolled.

## Failure and acceptance
Fail on swallowed errors, ambiguous counts, unexpected global state between examples or a runner that reports success before asynchronous work finishes. Accept continued use only with an owned compatibility record and a clear migration boundary if Studio changes break it. This study did not execute TestEZ or assess a community fork. Do not infer a maintained replacement from a similarly named repository without inspecting its ownership and revisions.

## Claude task prompt
“Use the current test harness if it works, disclose the archived dependency, and test behavior that can actually fail. Keep visual acceptance separate.”

## Source, maintenance and cost receipt

- [Roblox/testez pinned README](https://github.com/Roblox/testez/blob/26a5247631279154c74425b94583c189b8447d0f/README.md); revision `26a5247631279154c74425b94583c189b8447d0f`, 2023-01-30T18:06:41Z; archived: true; repository-reported license: **Apache-2.0**. Default-branch activity is not a release-compatibility test.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Network Simulator - asymmetric latency and recovery](05%20Network%20Simulator%20-%20asymmetric%20latency%20and%20recovery.md) · [Luau analyzer - catch type contracts before runtime](11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) · [run-in-roblox - old runner requiring a compatibility gate](16%20run-in-roblox%20-%20old%20runner%20requiring%20a%20compatibility%20gate.md) · [Multiplayer ability evidence - late messages and legal cleanup](../Workflows/W04%20Multiplayer%20ability%20evidence%20-%20late%20messages%20and%20legal%20cleanup.md) · [Research index](../INDEX.md)
