---
title: "Timed parries from visible cues and imperfect reactions"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Timed parries from visible cues and imperfect reactions

## SMASH production guidance

Occasional bot parries should arise from observable attack cues and imperfect decisions. Detect a relevant visible windup, confirm range and facing, then schedule a possible guard input with a personality-dependent reaction policy. Use the normal combat input adapter so the same legal guard timing and cooldown rules apply. Do not directly set invulnerability or a successful-parry flag.

Keep perception, intent and outcome separate. A bot can notice a threat, attempt a parry and still fail because the opponent delays, changes range or attacks from another direction. Record attempts independently from confirmed parries. The owner's request for active bots does not imply flawless defense or a new stun effect; only G may stun or knock down.

A failure occurs when the AI reads the server's future hit time and blocks with impossible precision. Another is a queued parry firing after the target disappears or the bot enters an authored movement. Revalidate the cue's generation, visibility and current action eligibility before issuing the input.

Validate predictable windups, feints or delayed contacts where the existing moves allow them, attacks from outside view and simultaneous threats. Compare attempt and success rates by personality without assuming a historical sample proves balance. Inspect the visible fight for counterplay. No parry timings, percentages or combat outcomes were changed or measured during this research.

Basis: Humanoid exposes health and movement state. [Humanoid reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#MoveTo). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Bot perception with honest last-known information](Bot%20perception%20with%20honest%20last-known%20information.md), [Bots use the same combat policy through an adapter](Bots%20use%20the%20same%20combat%20policy%20through%20an%20adapter.md), [Bot personalities as bounded decision policies](Bot%20personalities%20as%20bounded%20decision%20policies.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)
