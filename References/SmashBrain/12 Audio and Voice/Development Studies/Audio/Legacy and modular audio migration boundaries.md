---
title: "Legacy and modular audio migration boundaries"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Legacy and modular audio migration boundaries

Related: [Discipline index](INDEX.md) · [Routing ownership and duplicate playback](Routing%20ownership%20and%20duplicate%20playback.md) · [Player volume settings and safe defaults](Player%20volume%20settings%20and%20safe%20defaults.md) · [Project constraints and evidence freshness](../../../14%20Studio%20Production/Knowledge/Concepts/Project%20constraints%20and%20evidence%20freshness.md)

Migration is a compatibility task, not an invitation to rewrite every sound. First inventory which features use legacy Sound objects, which already use modular audio, and where volume settings, cleanup and event ownership reside. Identify one isolated candidate whose behavior can be compared before and after. Keep a reversible path until timing, routing and player settings agree.

Current Roblox documentation presents modular audio objects as the direction for expanded functionality while retaining documentation for legacy Sound behavior. [Audio objects](https://create.roblox.com/docs/audio/objects) [Legacy sound objects](https://create.roblox.com/docs/sound/objects) This does not establish that SMASH's current implementation is obsolete or broken. The decision should follow a needed capability, maintainability problem or measured limitation rather than the age of an API name.

Build a parity sheet for startup delay, audience, spatial impression, interruption, volume preference and unavailable asset behavior. Test the candidate with other legacy cues active to expose double routing or inconsistent category gain. Compare normal completion and abrupt character removal. If parity fails, classify whether the difference is intentional, an unsupported assumption or a defect. Keep changes out of unrelated locomotion, UI art and combat outcomes. The eventual handoff should state exactly which event migrated and which systems remain on their prior path so later contributors do not accidentally run both implementations.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
