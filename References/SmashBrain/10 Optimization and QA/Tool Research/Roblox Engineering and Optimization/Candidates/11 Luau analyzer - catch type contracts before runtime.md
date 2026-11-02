---
title: "Luau analyzer - catch type contracts before runtime"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Luau analyzer - catch type contracts before runtime

**Type:** Official language CLI and static analyzer. **Disposition:** High-value narrow checks with correct environment definitions.

## Source-backed capability
The official Luau repository provides the language runtime and luau-analyze, a command-line type checker/linter configurable through file comments and .luaurc. The standalone runtime is not Roblox Studio. The currently inspected upstream revision can be newer than the language version or feature rollout inside the installed Studio.

## Original SMASH fit assessment
Use static analysis to make ability boundaries explicit: request payload, validated server command, cooldown result and cleanup handle should be different contracts. This catches mistakes before a multiplayer playtest, but it does not make data from a remote trustworthy. A type annotation cannot establish that a client owns a target or that a timestamp is legal.

Start with a pure module or a small subsystem with controlled dependencies. Do not respond to thousands of missing-environment diagnostics by converting everything to any. Establish the correct definitions and resolver first. Track newly introduced findings separately from inherited debt, and never suppress a finding without a reason tied to the code's actual contract.

## Exact proposed pilot
Analyze one schema-validation module containing a valid return, an intentionally wrong field type and a missing required branch. Confirm that the intended defects are reported and the known-valid case is accepted. Include a use of a Roblox global to show the environment boundary clearly. Compare the selected tool version and definitions against the Studio target; if they differ, document which result is advisory until Studio checks it.

## Failure and acceptance
Fail if the configured analyzer never includes the changed file, if a broad suppression hides a seeded error, or if a language feature accepted offline is unavailable in the target runtime. Accept when the targeted contract defect is caught predictably and developer feedback remains actionable. Follow with runtime tests for state changes, concurrency, authority and performance; these are beyond static proof.

## Claude task prompt
“State the environment assumptions, demonstrate one defect the checker catches, and keep type correctness separate from trust, gameplay correctness and visual quality.”

## Source, maintenance and cost receipt

- [luau-lang/luau pinned README](https://github.com/luau-lang/luau/blob/32c28089305f488f901aaf1dbf3fd1cb65fa3d11/README.md); revision `32c28089305f488f901aaf1dbf3fd1cb65fa3d11`, 2026-10-23T21:02:05Z; archived: false; repository-reported license: **MIT**. Default-branch activity is not a release-compatibility test.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Selene - reproducible linting with pinned Roblox definitions](13%20Selene%20-%20reproducible%20linting%20with%20pinned%20Roblox%20definitions.md) · [TestEZ - legacy framework with an archived upstream](14%20TestEZ%20-%20legacy%20framework%20with%20an%20archived%20upstream.md) · [Luau Language Server - editor intelligence tied to the real tree](18%20Luau%20Language%20Server%20-%20editor%20intelligence%20tied%20to%20the%20real%20tree.md) · [Read-only to reviewed change - a small engineering evidence loop](../Workflows/W01%20Read-only%20to%20reviewed%20change%20-%20a%20small%20engineering%20evidence%20loop.md) · [Research index](../INDEX.md)
