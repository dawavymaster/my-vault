---
title: "StyLua - stable review diffs without semantic promises"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# StyLua - stable review diffs without semantic promises

**Type:** CLI formatter with editor and language-server options. **Disposition:** Existing StyLua 2.5.2; evaluate scoped check-only use.

## Source-backed capability
StyLua supports Luau and a check-only mode. Its verify option reparses formatted output but explicitly does not guarantee absence of semantic changes. The README also notes that explicitly named files can bypass ignore filtering unless respect-ignores is selected. Require sorting is optional rather than automatically harmless.

## Original SMASH fit assessment
Formatting improves reviewability by removing incidental style differences from a patch. It should not enlarge a small combat fix into a repository-wide rewrite. Adopt a defined style only for the chosen scope, and keep generated/vendor files outside that scope unless they intentionally share the policy.

Do not automatically sort side-effectful requires. A module can register handlers or initialize shared state when loaded, so changing order may affect behavior even when every line still parses. This is a project-specific reason to leave optional sorting off until the relevant initialization contracts are understood. A formatting tool also cannot make vague variable names or tangled ownership professionally designed.

## Exact proposed pilot
Use copied representative scripts with type annotations, multiline strings, comments, generated sections and a side-effect-sensitive initialization sequence. Run check-only first, inspect the diff, then format the copies and check idempotence. Confirm ignored files remain unchanged even when supplied explicitly through the intended editor/task integration. Use a parser/targeted behavioral check for the meaningful code path rather than a test that merely compares formatter output to itself.

## Failure and acceptance
Fail if the tool configuration is inherited unexpectedly from a parent directory, if a generated artifact is rewritten, or if the second pass still changes the same file. Accept when diffs are deterministic, syntactically suitable for the target and limited to the approved files. Keep formatting separate from substantive behavior changes so regression review remains understandable.

## Claude task prompt
“Preview the formatting diff, preserve intentional initialization order, and report exactly which files would change. Formatting is a review aid, not a game-quality certification.”

## Current local inventory handoff
The coordinator verified StyLua 2.5.2 on 2026-10-24. These are existing tools, not missing installation recommendations. The installed configuration and target-specific behavior still need the proposed pilot; newer upstream documentation does not authorize an update. This helper did not rerun the executable checks.

## Source, maintenance and cost receipt

- [JohnnyMorganz/StyLua pinned README](https://github.com/JohnnyMorganz/StyLua/blob/d6562caedd4a45c2bd0e734574dd8ff200a44d63/README.md); revision `d6562caedd4a45c2bd0e734574dd8ff200a44d63`, 2026-10-11T13:07:23Z; archived: false; repository-reported license: **MPL-2.0**. Default-branch activity is not a release-compatibility test.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Rokit - pin tools before measuring reproducibility](09%20Rokit%20-%20pin%20tools%20before%20measuring%20reproducibility.md) · [Luau analyzer - catch type contracts before runtime](11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) · [Selene - reproducible linting with pinned Roblox definitions](13%20Selene%20-%20reproducible%20linting%20with%20pinned%20Roblox%20definitions.md) · [Read-only to reviewed change - a small engineering evidence loop](../Workflows/W01%20Read-only%20to%20reviewed%20change%20-%20a%20small%20engineering%20evidence%20loop.md) · [Research index](../INDEX.md)
