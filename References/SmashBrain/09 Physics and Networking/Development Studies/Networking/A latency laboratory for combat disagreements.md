---
title: "A latency laboratory for combat disagreements"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# A latency laboratory for combat disagreements

## SMASH production guidance

Networking quality cannot be judged from a single local play session. Build a proposed test matrix around the kinds of uncertainty that matter: steady delay, variable delay, loss, frame stalls and different observer roles. Keep the combat scenario constant while changing one condition, so a result can be attributed to that condition rather than a different move or map.

Choose observable questions. Does guard begin when the server accepts it? Does a predicted windup play twice after confirmation? Can a late release hit a respawn? Does an observer see the target behind the confirmed impact? Record command identifiers and authoritative timestamps alongside short recordings, without treating a video frame estimate as exact server timing.

A failure of the investigation itself is testing only the attacker. Improvements for the attacker can worsen the defender's experience, especially with rewind or excessive visual smoothing. Use paired perspectives and include a spectator where cinematic or scoreboard synchronization matters. Keep bots as an additional case, not a substitute for real clients.

Define acceptance criteria before changing code: bounded correction, no duplicate outcomes, eventual snapshot convergence and preserved approved move timing. Report device, test mode and network conditions with every conclusion. Studio simulation is useful evidence, but production geography and low-end devices remain separate verification gaps. No network impairment tests were performed during this written research.

Basis: Studio supports separate client and server test sessions. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Lag compensation as a bounded fairness decision](Lag%20compensation%20as%20a%20bounded%20fairness%20decision.md), [Remote fighter interpolation without changing move timing](Remote%20fighter%20interpolation%20without%20changing%20move%20timing.md), [Network observability with action correlation](Network%20observability%20with%20action%20correlation.md), [Controlled comparisons and useful conclusions](../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md)
