---
title: "Roster slices for useful playtests"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Roster slices for useful playtests

A large roster makes exhaustive first-pass comparison expensive and can hide shared-system defects behind character variety. Build a research slice around interaction extremes: close reach versus long reach, broad versus narrow attacks, ordinary movement versus an approved mobility specialty, and large versus small visible silhouettes. Use verified current implementations before naming heroes in a test plan.

The slice is a coverage device, not a new release roster. Document why each selected hero represents a risk and which other heroes would be affected by the same finding. A slow-loading preview, for example, might implicate shared selection UI; a particular weapon obstruction might belong to only one costume. Treat those as different scopes.

Failure occurs when the familiar hero becomes the permanent balance reference. Its movement, camera and attack geometry can all be unusually forgiving, making the rest of the roster appear broken only after content production has finished. Testing only staff-owned accounts also bypasses ownership and eligibility paths.

Validate a proposed slice against an interaction inventory. Every major input family, damage presentation, movement exception and selection state should have a representative or an explicit gap. Rotate a small number of boundary examples into later sessions. Record the build and cosmetic version so a later result does not imply that every historical incarnation of a character was checked.

Research basis: [Roblox — Prototyping](https://create.roblox.com/docs/production/game-design/prototyping) — narrow prototypes investigate rules and edge cases; [Riot — Champion Balance Framework](https://www.leagueoflegends.com/en-us/news/dev/dev-champion-balance-framework/) — balance observations differ across skill groups. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [Map and mode compatibility questions](Map%20and%20mode%20compatibility%20questions.md), [Party skill gaps and shared fun](Party%20skill%20gaps%20and%20shared%20fun.md), [Novelty versus learned combat language](Novelty%20versus%20learned%20combat%20language.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Risk based test selection](../../../10%20Optimization%20and%20QA/Development%20Studies/Quality%20assurance/Risk%20based%20test%20selection.md) — A representative roster slice should expose the variation relevant to the changed behavior.
<!-- /development:bridge -->
