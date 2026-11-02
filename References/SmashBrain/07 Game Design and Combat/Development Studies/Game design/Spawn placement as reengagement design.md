---
title: "Spawn placement as reengagement design"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Spawn placement as reengagement design

Respawning should return a player to a legible choice, not simply to an empty coordinate. Describe each candidate spawn by nearby threat visibility, cover, escape directions, route to the fight, and relationship to other spawns. A distance-only rule can select a location that is technically far from opponents but immediately visible down a dominant firing lane.

For future SMASH map reviews, keep the approved movement set fixed while evaluating routes. A spawn that is usable only after an unapproved dash adjustment is a map problem being disguised as a movement fix. Consider both ordinary and exceptional mobility when judging how quickly an attacker can revisit a victim.

Failure occurs when one protected exit funnels every respawning player into the same fight, or when safe placement creates so much travel that repeated deaths become mostly walking. Simultaneous respawns can invalidate an otherwise reasonable single-player safety check.

Validate through annotated route sketches and later controlled playtests from every spawn. Include two enemies approaching from different directions, an occupied nearby roof, and several players reappearing together. Ask the respawning player to identify an immediate safe action and a route back to meaningful play. If they cannot, fix orientation, placement or route structure before increasing protection duration as a blanket answer.

Research basis: [Roblox — Greybox your environment](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment) — layout playtests examine orientation and positional advantage. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [Late join expectations and fair starts](Late%20join%20expectations%20and%20fair%20starts.md), [Map and mode compatibility questions](Map%20and%20mode%20compatibility%20questions.md), [The repeatable fight decision loop](The%20repeatable%20fight%20decision%20loop.md)
