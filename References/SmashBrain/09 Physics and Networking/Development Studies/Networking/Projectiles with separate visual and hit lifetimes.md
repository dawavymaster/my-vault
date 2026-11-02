---
title: "Projectiles with separate visual and hit lifetimes"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Projectiles with separate visual and hit lifetimes

## SMASH production guidance

A fast projectile needs a clear relationship between its visual path and the authoritative collision decision. Sending a model and relying only on its touch events can miss thin obstacles or trust client-owned physics. A proposed architecture can simulate or query the consequential trajectory on the server while clients render a matching visual from compact launch data and confirmed termination.

The launch record should identify the action, origin policy, direction, approved speed model and generation. Decide how curves, homing and ricochets are represented before compressing them into a generic projectile message. A cosmetic tracer may start promptly, but the confirmed hit point must reconcile it without playing a second impact. Preserve existing hero behavior; this is a networking study, not permission to change projectile mechanics.

A failure occurs when the visual keeps traveling after the server hit a wall, or an old termination message destroys a newly reused pooled projectile. Tie every update and cleanup to a unique action instance. If visual prediction is uncertain, fade or correct the cosmetic representation without changing the authoritative result.

Validate thin cover, moving targets, high projectile speed, target death and map replacement. Compare server query records with observer recordings. Use segment or swept-query investigations appropriate to the actual move, and test query filters against Terrain and decorative effects so the projectile's collision world is intentional.

Basis: Raycasts support filtered queries against parts and Terrain. [Raycasting](https://create.roblox.com/docs/workspace/raycasting). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Physics ownership and gameplay authority](Physics%20ownership%20and%20gameplay%20authority.md), [Prediction that can be corrected without duplicate effects](Prediction%20that%20can%20be%20corrected%20without%20duplicate%20effects.md), [Unreliable streams for replaceable presentation state](Unreliable%20streams%20for%20replaceable%20presentation%20state.md), [Beam endpoints and power paths](../../../14%20Studio%20Production/Knowledge/Concepts/Beam%20endpoints%20and%20power%20paths.md)
