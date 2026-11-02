---
title: "Pooling costs and retained resources"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Pooling costs and retained resources

Related: [Discipline index](INDEX.md) · [Memory plateaus after repeated sessions](Memory%20plateaus%20after%20repeated%20sessions.md) · [Queue bursts and bounded work](Queue%20bursts%20and%20bounded%20work.md) · [Temporary objects and interruption cleanup](../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)

Pooling trades creation work for retained memory and more complicated ownership. Use it only where measured churn justifies that trade. Define a reset contract covering transforms, visibility, attachments, collision state, callbacks, timers and any player-specific data. An object returning to a pool must be safe for a different owner, not merely hidden from the camera.

Roblox's performance guidance discusses script memory and unreleased references as investigation areas. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) The proposal here is a pool audit, not a blanket recommendation to pool all effects. Compare an unpooled baseline with a bounded pool under ordinary and burst load. Track retained object count after the burst so the pool does not permanently preserve its worst-ever peak.

Create an interruption test in which an effect is returned early and immediately reused by another hero. Any delayed callback from its previous use must be unable to alter the new effect. Verify that character references and event connections are released or replaced according to ownership. If the reset is more complex than recreating the object, the maintenance cost may outweigh a small timing gain. Choose an explicit overflow policy and verify it preserves essential cues. A pool that is fast in a controlled demo but occasionally displays the wrong player's effect is not a successful production optimization.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
