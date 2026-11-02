---
title: "Network adversity without changing rules"
tags: [development, quality-assurance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Network adversity without changing rules

Related: [Discipline index](INDEX.md) · [Multi client observation matrices](Multi%20client%20observation%20matrices.md) · [Cancellation matrix for temporary features](Cancellation%20matrix%20for%20temporary%20features.md) · [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)

Delay and unstable delivery can expose assumptions hidden in a local test. Define which messages are requests, accepted outcomes and optional presentation updates. Then ask what happens when a response arrives after the player changes character, leaves the match or starts a newer action. The scenario should challenge ownership and ordering rather than merely making everything feel slow.

Roblox's hardware guidance recommends combining network simulation with real connection testing. [Test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) Use simulated conditions for repeatability and actual clients for confirmation of the selected target conditions. Record the configuration used; “tested with lag” is not precise enough for another developer to repeat.

For SMASH, verify that an old confirmation cannot damage a new target, reactivate an ended camera sequence or replay a stale reward animation. Check the opponent and spectator views, not only the initiating player. Preserve server validation and existing combat rules while investigating responsiveness. A common failure is hiding latency by playing a successful hit cue before the result is known. Prefer neutral anticipation feedback where appropriate and test its meaning. Finish with a recovery sequence after conditions improve, ensuring queued work does not produce a sudden flood of obsolete effects. This note proposes a test plan; it does not claim current networking has passed it.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
