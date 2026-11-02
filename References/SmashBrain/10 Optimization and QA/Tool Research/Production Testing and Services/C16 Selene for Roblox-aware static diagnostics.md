---
title: "Selene for Roblox-aware static diagnostics"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# Selene for Roblox-aware static diagnostics

## Evidence and fit

[Selene’s Roblox guide](https://kampfkarren.github.io/selene/roblox.html) documents Roblox-specific standard-library definitions and TestEZ support. It also describes floating or pinned definitions. Those definitions affect what the linter recognizes; a bare Lua configuration can misclassify Roblox globals. The guide was read, but no local binary, cache or project configuration was inspected.

## Proposed adoption trial

Choose a copied, authorized source subset rather than linting the entire vault’s historical code. Include representative current Luau syntax and the project’s actual service patterns. Seed a small error that the chosen diagnostic is meant to catch, then verify the warning points to it. Also include valid Roblox globals to detect a misconfigured environment before hundreds of false alarms bury real issues.

Treat the configuration as part of the evidence. Record the linter version and definition source alongside results. If definitions change between runs, a changed warning count may reflect the tool rather than the code. A pinned definition snapshot improves reproducibility, while an intentional refresh can reveal newly recognized APIs. Neither choice should happen silently during a performance or correctness comparison.

## Acceptance and limits

Pass if the trial distinguishes seeded errors from valid project patterns and produces a manageable review queue. Fail if warnings are disabled globally to reach zero, if stale exports are linted as current source or if a clean result is called “bug free.” Static diagnostics cannot see the full live hierarchy, player timing or visual result.

Apply fixes individually when implementation is authorized. An unused variable may indicate dead code, a missed side effect or an incomplete branch; automatic deletion without context can change intended behavior. Keep formatting separate so the reviewer can understand semantic changes. No installation, configuration update or source mutation occurred in this research.

**Pilot prompt:** Inspect the current source language and definitions, then propose a narrow static-check trial. Explain each meaningful diagnostic and its uncertainty. Do not equate zero warnings with correct gameplay or bulk-disable rules to improve the report.



Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [TestEZ for focused Roblox logic contracts](C15%20TestEZ%20for%20focused%20Roblox%20logic%20contracts.md), [StyLua for controlled formatting and review clarity](C17%20StyLua%20for%20controlled%20formatting%20and%20review%20clarity.md), [Continuous checks without accidental publishing](W04%20Continuous%20checks%20without%20accidental%20publishing.md)
