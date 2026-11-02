---
title: "Target selection during crowded fights"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Target selection during crowded fights

Target assistance should help the player express an intention, not secretly replace that intention. In a crowded arena, nearest distance, camera alignment and current target history can disagree. Define which evidence matters for each move category and how the interface communicates the selected subject.

For a SMASH proposal, distinguish free-aim attacks, explicitly targeted actions and movement grapples. Use the approved controls and existing target indicators as constraints. A cinematic G that captures one opponent needs a clearer commitment boundary than an untargeted area effect. Do not infer targeting behavior from a hero's comic powers.

Failure cases include switching targets during startup because another fighter moved closer, selecting someone behind the camera, or choosing a protected opponent while an exposed opponent is centered. Overly persistent locking can be as frustrating as rapid switching, especially when the selected subject disappears.

Validate controlled crossings: two opponents swap distance, one passes behind cover, a bot is replaced, and the intended target dies. Record selected identity before request, at acceptance and during effect playback. Ask the player to predict the target before revealing the internal result. A useful tuning proposal states which class of mistaken selection it reduces and which tradeoff it introduces, rather than simply increasing aim-assist strength.

Research basis: [Roblox — Raycasting](https://create.roblox.com/docs/workspace/raycasting) — raycasts query geometry along a defined direction and length; [Roblox — Input Action System](https://create.roblox.com/docs/input/input-action-system) — input contexts can be prioritized, enabled and disabled. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Combat design index](INDEX.md), [Grapple eligibility as a readable contract](Grapple%20eligibility%20as%20a%20readable%20contract.md), [G initiation and victim participation](G%20initiation%20and%20victim%20participation.md), [Outnumbered fights and stacked pressure](Outnumbered%20fights%20and%20stacked%20pressure.md)
