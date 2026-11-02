---
title: "Network payload and audience cost"
tags: [development, performance]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Network payload and audience cost

Related: [Discipline index](INDEX.md) · [Client and server bottleneck separation](Client%20and%20server%20bottleneck%20separation.md) · [Queue bursts and bounded work](Queue%20bursts%20and%20bounded%20work.md) · [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)

Replication cost depends on what is sent, how often and to whom. A richly detailed effect does not necessarily need every visual component transmitted as changing state. Start with the authoritative facts required to reconstruct its meaning, then identify presentation that can be derived locally without changing accepted outcomes.

Roblox's improvement guidance distinguishes server outcome information from client-created visuals. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) For a proposed SMASH event, document its audience, lifetime, ordering assumptions and fallback if an optional update is missing. Avoid broadcasting a private UI change or a distant decorative detail to every client simply because a global event is convenient.

Test the same ability with increasing participants and observers. Measure event counts and payload sizes as well as visible behavior; a small payload repeated excessively can still be expensive. Include late arrival, target removal and rapid cancellation. Verify that local reconstruction does not fabricate damage or preserve an effect after its server-owned state ends. Compare what the owner, opponent and spectator each need to know. Any optimization should preserve the approved timing and G-only control rule. The acceptance packet should explain which data was removed, why it was redundant and how the remaining contract remains correct under delayed or reordered presentation.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
