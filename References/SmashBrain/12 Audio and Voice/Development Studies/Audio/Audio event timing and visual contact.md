---
title: "Audio event timing and visual contact"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Audio event timing and visual contact

Related: [Discipline index](INDEX.md) · [Combat cue priority and masking](Combat%20cue%20priority%20and%20masking.md) · [Material response sound families](Material%20response%20sound%20families.md) · [Startup threat and recovery as promises](../../../14%20Studio%20Production/Knowledge/Concepts/Startup%20threat%20and%20recovery%20as%20promises.md)

Separate whoosh, contact and aftermath when reviewing an attack. The whoosh belongs to accelerating motion; the contact transient belongs to the accepted collision; the aftermath describes material or power decay. Sliding all three together to make a montage feel heavier can turn an early sound into a false promise of damage.

Roblox audio sources and processing objects provide playback building blocks. [Audio objects](https://create.roblox.com/docs/audio/objects) They do not determine the combat truth. Create a timing sheet with animation pose, predicted movement cue, confirmed result and optional decorative tail on separate rows. If latency delays confirmation, investigate a neutral local motion cue rather than playing a damaging impact in advance. Preserve the existing ability and locomotion behavior while studying this presentation contract.

For review, capture one attack against a valid target, one miss and one rejected attempt. Compare at normal speed first, then inspect the contact region slowly. The miss must not sound like a successful hit merely because its animation reaches the expected contact pose. The rejected attempt should not produce a victory-like sting. Log the event source for each transient so an apparent timing problem can be traced to either the animation marker, network outcome or audio start. Sound can strengthen weight without adding unauthorized stun or knockdown to non-G actions.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*

<!-- development:bridge -->
## Cross-discipline consequence

[Prediction that can be corrected without duplicate effects](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Prediction%20that%20can%20be%20corrected%20without%20duplicate%20effects.md) — Predicted motion and confirmed impact need separate sound/event ownership.
<!-- /development:bridge -->
