---
title: "Hit geometry and visible attack promises"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Hit geometry and visible attack promises

An attack's visible footprint is a promise about where danger exists. Investigate the difference between the authored power shape, the collision query and the target's visible body. A wide burst with a narrow effective hit region teaches players to distrust visuals; a tiny spark with a generous hidden hit region feels unfair to defenders.

For SMASH, compare footprints from the ordinary gameplay camera before reviewing cinematic close-ups. Document vertical reach, edge behavior and whether weapons or accessories count toward the target. Keep cosmetic costume proportions distinct from gameplay geometry so a paid skin does not quietly alter practical vulnerability.

Failure cases include a fast swing skipping across a target between samples, a decorative cape being treated as a reliable body boundary, or a spherical query hitting someone visibly behind the attacker. No single query shape automatically solves all three. The correct investigation depends on the move's intended path and existing implementation.

Validate a grid of near-edge placements, moving targets and different elevations in a future test scene. Record visible misses that count and visible contacts that do not. Review both sides at normal speed, then frame by frame. Tune the relationship between effect and accepted region deliberately; do not enlarge every hitbox until an attacker-only demonstration feels consistent.

Research basis: [Roblox — Raycasting](https://create.roblox.com/docs/workspace/raycasting) — raycasts query geometry along a defined direction and length; [Riot — Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) — recognition, effect hierarchy and hitbox readability are clarity concerns. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Combat design index](INDEX.md), [Projectile cover and line-of-sight rules](Projectile%20cover%20and%20line-of-sight%20rules.md), [Target selection during crowded fights](Target%20selection%20during%20crowded%20fights.md), [Cosmetic parity in competitive readability](Cosmetic%20parity%20in%20competitive%20readability.md)

<!-- development:bridge -->
## Cross-discipline consequence

[A contact ledger for changing support](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md) — Contact evidence should agree with the attack geometry players are asked to read.
<!-- /development:bridge -->
