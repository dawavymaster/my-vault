---
title: "Lune - offline authoring automation with honest engine limits"
tags: [research, roblox, engineering, tools, integration, candidate]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Lune - offline authoring automation with honest engine limits

**Type:** Standalone Luau runtime and tooling libraries. **Disposition:** Useful for pure logic and file tooling; not a Roblox game emulator.

## Source-backed capability
Lune supplies a standalone Luau runtime with filesystem, networking and task APIs plus an optional Roblox place/model manipulation library. Its README explicitly excludes running full Roblox games as a goal. Familiar syntax and instance serialization do not provide Roblox physics, replication or actual rendering.

## Original SMASH fit assessment
Good candidates include checking a generated ability manifest, summarizing asset dependencies or converting an authored timing table into a reviewable report. These are offline operations with explicit inputs and outputs. A bad candidate is asserting that an R6 kick feels correct because a headless script generated the expected keyframes.

Give each automation an input root, output root and dry-run behavior. Refuse paths outside the intended workspace and avoid silently rewriting source assets. Record hashes of input manifests and output reports so a later reviewer can tell whether the report belongs to the current candidate. A scripting runtime with networking and filesystem access should not execute an unreviewed package merely because it is written in Luau.

## Exact proposed pilot
Create three tiny text fixtures: a valid timing manifest, one with an out-of-order event and one with an unresolved asset reference. Have the proposed checker emit a structured result without touching its inputs. Repeat the valid case and compare normalized output. Include Windows paths with spaces and Unicode, a missing input and an output path outside the allowed directory. This is a future test plan; no Lune executable was run in this research pass.

## Failure and acceptance
Fail on silent omission, overwriting the source, success despite malformed data or claims about simulated Studio behavior. Accept when useful errors identify the exact offending field and valid input produces stable, attributable output. A later Studio test must cover engine-dependent behavior separately. Prefer this bounded capability over adding an entire alternative game framework for a small authoring job.

## Claude task prompt
“Use offline checks for data contracts, label engine behavior untested, and bind each report to the exact inputs. Never promote serialization success into animation-quality evidence.”

## Source, maintenance and cost receipt

- [lune-org/lune pinned README](https://github.com/lune-org/lune/blob/0ea48037a3aa4396ffb372c58ee7b80cea39779c/README.md); revision `0ea48037a3aa4396ffb372c58ee7b80cea39779c`, 2026-10-21T13:11:19Z; archived: false; repository-reported license: **MPL-2.0**. Default-branch activity is not a release-compatibility test.

Open-source repository license identified above; no license purchase is required for the research or proposed local evaluation. Dependency licenses, distribution obligations and any hosting/runner costs require their own checks.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [pesde - evaluate cross-runtime packages without migrating blindly](08%20pesde%20-%20evaluate%20cross-runtime%20packages%20without%20migrating%20blindly.md) · [Luau analyzer - catch type contracts before runtime](11%20Luau%20analyzer%20-%20catch%20type%20contracts%20before%20runtime.md) · [darklua - transformation as a reviewed build step](17%20darklua%20-%20transformation%20as%20a%20reviewed%20build%20step.md) · [Reproducible authoring build and a release that stays gated](../Workflows/W05%20Reproducible%20authoring%20build%20and%20a%20release%20that%20stays%20gated.md) · [Research index](../INDEX.md)
