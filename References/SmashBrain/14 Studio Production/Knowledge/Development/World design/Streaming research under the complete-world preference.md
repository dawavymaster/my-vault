---
title: "Streaming research under the complete-world preference"
tags: [development, art, world-design]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Streaming research under the complete-world preference

Roblox streaming can vary model presence and replication focus. [Official streaming controls](https://create.roblox.com/docs/workspace/streaming).

The owner wants environments to remain visually complete, including distant scenery and map edges. SMASH research should treat that as an acceptance requirement when considering streaming, not as a preference to discard for an easy optimization. Separate essential gameplay geometry, skyline context, distant decorative detail and cinematic dependencies. Those categories can have different presence requirements without assuming a specific setting is already approved.

Prepare a content-presence map showing what must remain visible from common viewpoints and high or cinematic positions. A small arena may justify keeping a coherent core available while simplifying distant detail; a distant stage may need a different readiness strategy. These are alternatives to investigate with memory and loading measurements, not instructions to enable or disable streaming in the live place.

The failure case is a player reaching a rooftop and seeing an empty horizon, or a camera cut exposing a missing arena edge while the local fight remains intact. Another is marking too much content persistent and losing the intended memory benefit. For future validation, compare representative devices and first-entry conditions while walking, dashing and changing viewpoint. Record visible gaps, content arrival and memory separately. Verify the viewing client's actual scene rather than relying on server presence. A successful proposal must preserve the owner's no-void result and clearly document any unavoidable limitation before implementation is considered complete.

Related: [Discipline index](INDEX.md) · [Horizon construction that survives high viewpoints](Horizon%20construction%20that%20survives%20high%20viewpoints.md) · [Atmospheric depth without erasing navigation cues](Atmospheric%20depth%20without%20erasing%20navigation%20cues.md) · [World acceptance routes before a detailed art sign-off](World%20acceptance%20routes%20before%20a%20detailed%20art%20sign-off.md)

## Sources and evidence scope

- [Roblox - Instance streaming](https://create.roblox.com/docs/workspace/streaming)

<!-- development:bridge -->
## Cross-discipline consequence

[Distant cinematic staging and streamed content](../../../../01%20Cutscenes/Development%20Studies/Cinematography/Distant%20cinematic%20staging%20and%20streamed%20content.md) — Distant shots depend on content presence and the owner’s complete-world constraint.
<!-- /development:bridge -->
