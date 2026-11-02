---
title: "StyLua for controlled formatting and review clarity"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# StyLua for controlled formatting and review clarity

## Evidence and fit

[StyLua’s README](https://github.com/JohnnyMorganz/StyLua) documents Lua and Luau formatting, a non-writing check mode and an optional verification pass. The verification description explicitly notes possible false positives and negatives, so it does not replace review or tests. Configuration and syntax selection matter. No binary or repository formatting was changed in this research.

## Proposed adoption trial

The strongest use is reducing irrelevant variation in a real source workflow. Choose a small current module with a known behavior contract. Run a proposed check-only comparison first and inspect the diff before any write. Agree on the project style rather than allowing an agent to reformat each file differently. Exclude vendor and generated content intentionally, with the reason visible.

Keep mechanical formatting in its own review unit when practical. Mixing a large whitespace rewrite with a two-line combat fix increases the chance that the meaningful change is missed. Conversely, do not create a separate formatting project when the source is already consistent and the task is urgent. The tool earns its place by making review easier, not by making the diff larger.

## Acceptance and limits

Pass if repeated formatting is stable, the meaningful source remains readable and the existing behavior checks still pass. Fail if the formatter is invoked with the wrong syntax dialect, ignores are unexpectedly bypassed or a successful parse is presented as a gameplay test. Review any configuration that sorts declarations or affects deliberately arranged code rather than assuming all options are cosmetic.

For code stored in the vault, distinguish executable current source from illustrative historical examples. Reformatting thousands of archived snippets is unlikely to improve the live game and can damage provenance. No mass rewrite is proposed. Version and installed-state checks belong to a later selected adoption task.

**Pilot prompt:** Determine whether formatting inconsistency is actually harming review. Propose a check-only trial on current source, preserve semantic changes as a separate diff and state the behavior checks that remain necessary after formatting.



Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Selene for Roblox-aware static diagnostics](C16%20Selene%20for%20Roblox-aware%20static%20diagnostics.md), [GitHub Actions for scoped repeatable checks](C08%20GitHub%20Actions%20for%20scoped%20repeatable%20checks.md), [Continuous checks without accidental publishing](W04%20Continuous%20checks%20without%20accidental%20publishing.md)
