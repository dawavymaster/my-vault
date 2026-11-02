---
title: 112 Spectator truth - contact and powers must agree across views
date: 2026-10-26
tags: [cutscenes, networking, testing, physics, optimization]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 112 Spectator truth - contact and powers must agree across views

## Why this belongs in cinematic research

An attractive local shot can conceal a disagreement between clients, object state and the actual move result. Official production fixes provide concrete examples. The [Marvel Rivals version20250207 notes](https://www.marvelrivals.com/m/gameupdate/20250204/41548_1210144.html) describe a Wolverine and Hulk carry state that appeared differently to teammates, and ultimate effects that could still trigger after absorption. The [version20250626 notes](https://www.marvelrivals.com/gameupdate/20250624/41548_1242746.html?pubDate=20250625) describe Magneto meteor jumping under high latency and a distant-contact error for Mister Fantastic. These are historical reports from another game, not verified defects in SMASH and not proof of their underlying code architecture.

The useful lesson is an acceptance requirement: a move's visual story should remain consistent for performer, receiver and observer. This is an inference from the examples. It does not require copying the other game's implementation or assuming its fixes transfer directly to Roblox.

## Original review matrix

For a future carried-character cinematic, define the authority for the attachment and the exact start, transition and release states. Observe the same event from the carrier, the carried participant and a third client. Compare where the carried root appears and when control returns. A close-up camera should not be the only place where the grip looks connected. Verify cancellation, death, departure and replacement by a newer cinematic generation.

For an absorbing shield, define a projectile's terminal outcome before adding the visual burst. It can be consumed, collide elsewhere, expire or be rejected by the mechanic. The actual game design chooses the valid outcomes; a single event should not silently complete two contradictory outcomes. An absorption flourish must not leave a second delayed explosion behind unless the move explicitly specifies that behaviour. Track effect cleanup and damage decisions separately.

For a launched object, distinguish the authoritative path from the visual smoothing used by clients. Record launch, correction, hit and destruction timestamps. Compare latency conditions with the same initial scene. If the object snaps only at destruction, examine terminal-state presentation before changing the entire trajectory. A rendered offline reference cannot validate this behaviour.

For apparent contact at a distance, include one deliberately short miss and one edge-of-range event in the review. Keep the witness camera perpendicular enough to expose separation. Do not stretch an arm, trail or camera perspective to disguise a hit test that reaches too far. Conversely, a dramatic perspective can make legitimate contact look separated; inspect actual positions and timing before assigning blame.

## R6, effects and measured quality

Preserve six rigid body parts, approved movement and current combat restrictions. A long cinematic visual hold is not permission to extend live stun. Distinguish a scripted research dummy demonstration from the actual multiplayer move. The owner's exceptions must be retrieved at implementation time; older shorthand in the vault is not sufficient.

Use effects to show state, with different presentation for charge, contact, interruption and completion. A cancelled charge should not leave the full completion halo. A carried actor should not keep a stale motion trail after release. In a repeated activation test, count active temporary objects and connections after every cycle. Define acceptable residual state explicitly; a visually empty screen does not prove resources have been released.

## Compact Claude instruction and evidence

“Before declaring a cinematic move finished, show performer, receiver and observer views under the chosen latency conditions. Log attachment and projectile terminal states. Include cancellation, repeated activation, edge-of-range miss and late-event cases. Confirm that visual outcome, damage and returned control agree. Preserve rigid R6 and current owner rules; separate offline-model checks from Studio multiplayer tests.”

Combine this matrix with [103 Cutscene ownership - cancellation cannot restore a stale camera](103%20Cutscene%20ownership%20-%20cancellation%20cannot%20restore%20a%20stale%20camera.md), [104 Streamed scenery - readiness is a shot requirement](104%20Streamed%20scenery%20-%20readiness%20is%20a%20shot%20requirement.md) and [110 R6 twitch diagnosis - authored snaps versus animation blending](110%20R6%20twitch%20diagnosis%20-%20authored%20snaps%20versus%20animation%20blending.md). No implementation or multiplayer test was performed in this research session. The deliverable is a more precise future validation brief, grounded in named production failures rather than a promise of zero bugs.

Related production check: [111 Magneto identity - separate character grammar from game balance](111%20Magneto%20identity%20-%20separate%20character%20grammar%20from%20game%20balance.md).
