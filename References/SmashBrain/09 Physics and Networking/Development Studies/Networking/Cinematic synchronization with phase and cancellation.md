---
title: "Cinematic synchronization with phase and cancellation"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Cinematic synchronization with phase and cancellation

## SMASH production guidance

A cinematic should synchronize its meaningful phase rather than rely on every client executing the same chain of waits. A proposed start message can include cinematic identifier, participants, generation, start time and approved timeline version. Each client derives the current phase when it receives the message, then handles a late arrival according to the shot's purpose.

Some shots can begin partway through; others require a safe entry or immediate skip to aftermath. Specify that policy per cinematic instead of fast-forwarding camera motion blindly. The server retains authority over participant control and final outcomes. Camera, letterbox, subtitles and cosmetic effects belong to client presentation scopes with explicit cancellation.

A serious failure occurs when a participant dies or leaves and only one client receives cleanup. Another is a stale finish message unlocking a camera now owned by a different cinematic. Use generation and ownership tokens for both start and end, and ensure an expiry or snapshot can recover from missing presentation messages.

Validate two clients receiving the same cinematic at different delays, a late spectator, a participant disconnect and a map transition. Inspect camera return, movement restoration and effect cleanup independently from visual timing. Preserve the approved cinematic motion and fast punchy pacing; synchronization research must not introduce smoothing that dulls the authored strikes.

Basis: A shared approximate server time can align presentation phases. [Workspace time reference](https://create.roblox.com/docs/reference/engine/classes/Workspace#GetServerTimeNow). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Movement ownership leases across combat systems](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Movement%20ownership%20leases%20across%20combat%20systems.md), [Clock domains for cooldowns deadlines and presentation](Clock%20domains%20for%20cooldowns%20deadlines%20and%20presentation.md), [Interest management by gameplay relevance](Interest%20management%20by%20gameplay%20relevance.md), [Camera ownership and safe return](../../../14%20Studio%20Production/Knowledge/Concepts/Camera%20ownership%20and%20safe%20return.md)
