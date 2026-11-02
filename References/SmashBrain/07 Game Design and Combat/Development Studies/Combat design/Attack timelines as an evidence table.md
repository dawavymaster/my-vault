---
title: "Attack timelines as an evidence table"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Attack timelines as an evidence table

Combat tuning becomes unreliable when input time, visible contact and accepted damage are described as one event. For each investigated move, build a timeline that distinguishes input request, accepted activation, visible anticipation, active threat, confirmed hit and return to useful control. Record whose view supplied each observation: attacker, defender or server.

In SMASH, this table should preserve the approved animation and locomotion while exposing mismatches. A defender seeing contact late is a different problem from the server accepting a hit late. The next proposal might concern feedback timing, network handling or authored motion; it should not automatically slow the move or lengthen a hitbox.

Failure occurs when a dramatic contact frame is treated as proof of a valid collision, or when a locally responsive effect is interpreted as confirmed damage. A second failure is importing a frame count from another game without matching playback rate, input behavior or camera conditions.

Validate using synchronized recordings and event markers in a future authorized test. Include a clean hit, miss, block, rejected activation and interrupted G. Mark uncertainty when clocks cannot be aligned. Compare both participants' ability to explain the exchange. The resulting table is useful when it identifies which stage broke the promise; an average total duration alone usually hides the cause.

Research basis: [Roblox — Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) — device and network simulation support controlled testing; [Riot — VALORANT Gameplay Consistency Update](https://playvalorant.com/en-us/news/game-updates/valorant-gameplay-consistency-update/) — felt combat inconsistency can have several competing explanations. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Startup threat and recovery as promises](../../../14%20Studio%20Production/Knowledge/Concepts/Startup%20threat%20and%20recovery%20as%20promises.md) — extends the existing phase model with observer clocks and acceptance evidence.

Related: [Combat design index](INDEX.md), [Confirmed hits versus predicted contact](Confirmed%20hits%20versus%20predicted%20contact.md), [Simultaneous attacks and trade expectations](Simultaneous%20attacks%20and%20trade%20expectations.md), [Recovery windows that remain actionable](Recovery%20windows%20that%20remain%20actionable.md)
