---
title: "Combat cue priority and masking"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Combat cue priority and masking

Related: [Discipline index](INDEX.md) · [Ducking with explicit ownership](Ducking%20with%20explicit%20ownership.md) · [Voice concurrency in crowded fights](Voice%20concurrency%20in%20crowded%20fights.md) · [Confirmed outcomes and visual feedback](../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md)

An arena mix has a finite attention budget. Give each cue a job before selecting an impressive recording: an incoming danger announces a decision, a confirmed contact reports an outcome, ambience establishes place, and a victory sting closes a state. The proposed priority ledger should identify audience, timing, cancellation and the information lost if the cue cannot be heard. A loud explosion is not automatically the most important event.

Roblox exposes equalization and compression in its modular effect system; this supplies processing tools, not a ready-made SMASH priority policy. [Audio effects](https://create.roblox.com/docs/audio/effects) Build the policy around competing moments. If an ultimate starts while another player's attack approaches, preserve the warning's identifiable rhythm rather than raising every sound. Reserve a short, dry confirmation transient for actual contact and allow decorative low-frequency tails to recede. Do not imply a hit from a merely predicted attack.

For validation, prepare the same crowded fight with music, ambience, voice and effects independently removable. Ask a listener to identify the threatened direction and confirmed result without seeing the picture, then repeat with the full image. Record which cue concealed which other cue. A mix that sounds spectacular alone but hides a nearby threat fails this comparison even if its peaks never distort. Use these findings to revise priorities, not to alter combat timings.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
