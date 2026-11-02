---
title: "State machines for legal combat transitions"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# State machines for legal combat transitions

## SMASH production guidance

Boolean flags such as attacking, guarding, stunned and cinematic can combine into states the design never intended. A transition model makes the legal next action explicit. For research purposes, describe states around meaningful authority: available, committed to an action, recovering, controlled by an approved G outcome, cinematic participant, dead and retired. Do not turn those proposed names into new move timings.

Transitions should name their trigger, guard and cleanup. Death cancels a pending cast; a late release belongs to its original action; cinematic exit restores only resources that the cinematic acquired. Keep orthogonal information, such as grounded status or a presentation fade, outside the main state if it does not change authority. Otherwise the state count grows faster than anyone can review.

A common failure is a cancellation restoring movement while a newer cinematic already owns it. The transition must release a token owned by that action, rather than set a shared Boolean to false. The G-only stun and knockdown rule belongs in a central transition guard and in move-definition validation, protecting it from hero-specific exceptions.

Validate with transition tables and event sequences, not just one successful combo. Include attack then death, guard then map change, G then disconnect, and stale release after respawn. Record both accepted and denied transitions and the owning action identifier. Preserve the current approved locomotion and timings when comparing any future implementation.

Basis: Tagged unions describe distinct state variants. [Luau union and intersection types](https://luau.org/types/unions-and-intersections/). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Typed records for actors moves and outcomes](Typed%20records%20for%20actors%20moves%20and%20outcomes.md), [Cancellation tokens across yielding operations](Cancellation%20tokens%20across%20yielding%20operations.md), [Movement ownership leases across combat systems](Movement%20ownership%20leases%20across%20combat%20systems.md), [Startup threat and recovery as promises](../../../14%20Studio%20Production/Knowledge/Concepts/Startup%20threat%20and%20recovery%20as%20promises.md)
