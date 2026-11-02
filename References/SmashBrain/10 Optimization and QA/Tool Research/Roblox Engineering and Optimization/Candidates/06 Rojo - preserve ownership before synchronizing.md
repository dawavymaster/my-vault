---
title: "Rojo - preserve ownership before synchronizing"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Rojo - preserve ownership before synchronizing

**Type:** CLI plus Studio synchronization plugin. **Disposition:** Existing pipeline reference; do not reinstall or silently migrate.

## Source-backed capability
Rojo supports filesystem-based scripts/models, build and synchronization workflows. The inspected README now documents syncback and an optional two-way Studio setting, while acknowledging limits to automatic conversion of existing games. Those features must not be assumed present in an older installed version merely because current documentation mentions them.

## Original SMASH fit assessment
The first task is an ownership map: which script or subtree is authored on disk, which is authored in Studio, and which is generated. Without it, an automated sync can overwrite legitimate current work with a historical export. This project has substantial live content, so treating every Studio object as disposable output is unacceptable.

Keep the current pipeline intact. A fresh project can choose a disciplined filesystem layout; an established place needs a comparison against current scripts before adopting any extra mapping. Avoid blanket ignore-unknown settings or blanket full-tree ownership as convenient fixes. Either can conceal the exact mismatch the pilot should expose.

## Exact proposed pilot
Use a separate fixture with a named source-owned folder, a Studio-owned sibling, an attribute, a reference and a representative ModuleScript. Build the fixture and compare class, path, source and selected properties. Change only the source-owned script and verify that the sibling remains intact. If evaluating syncback, test an explicitly supported Studio edit and a deliberately unsupported case, recording what is skipped or lost. Verify on the installed version rather than upgrading first.

## Failure and acceptance
Stop if the mapping removes unrelated children, changes classes unexpectedly, duplicates scripts or makes both sides believe they own the same edit. Accept only a bounded subtree contract with a reversible before/after diff. Asset permissions, script runtime behavior and authoring-tool data require separate checks; a valid build file does not establish them. Existing download and owner exclusion records remain authoritative about installation scope.

## Claude task prompt
“Read the current source ownership contract, compare live code with disk, and propose only the smallest mapping needed. Do not replace the game with an old export.”

## Current local inventory handoff
The coordinator verified Rojo 7.7.1 on 2026-10-24. These are existing tools, not missing installation recommendations. The installed configuration and target-specific behavior still need the proposed pilot; newer upstream documentation does not authorize an update. This helper did not rerun the executable checks.

## Source, maintenance and cost receipt

- [rojo-rbx/rojo pinned README](https://github.com/rojo-rbx/rojo/blob/7e60406373faf82887353164543540d054d84d92/README.md); revision `7e60406373faf82887353164543540d054d84d92`, 2026-10-06T01:02:34Z; archived: false; repository-reported license: **MPL-2.0**. Default-branch activity is not a release-compatibility test.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Wally - review dependency closure not just a package name](07%20Wally%20-%20review%20dependency%20closure%20not%20just%20a%20package%20name.md) · [pesde - evaluate cross-runtime packages without migrating blindly](08%20pesde%20-%20evaluate%20cross-runtime%20packages%20without%20migrating%20blindly.md) · [Luau Language Server - editor intelligence tied to the real tree](18%20Luau%20Language%20Server%20-%20editor%20intelligence%20tied%20to%20the%20real%20tree.md) · [Read-only to reviewed change - a small engineering evidence loop](../Workflows/W01%20Read-only%20to%20reviewed%20change%20-%20a%20small%20engineering%20evidence%20loop.md) · [Research index](../INDEX.md)
