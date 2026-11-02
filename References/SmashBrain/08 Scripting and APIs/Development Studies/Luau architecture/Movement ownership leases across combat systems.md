---
title: "Movement ownership leases across combat systems"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Movement ownership leases across combat systems

## SMASH production guidance

Several systems can legitimately influence an actor's movement: ordinary locomotion, a dash, an authored attack, a G control effect and a cinematic. Shared flags allow an older system to restore movement while a newer one still needs control. Represent temporary authority as an owned lease or token with an explicit release path, then derive the effective movement state from active owners.

Define precedence from existing approved behavior before refactoring. A cinematic may supersede ordinary steering; a non-G strike must not acquire a stun or knockdown lease. Keep presentation pauses separate from actual combat control so hit-stop research cannot silently become a gameplay stun. Restore the prior configuration only when the releasing operation still owns that setting.

The distinctive failure is a dash completion callback re-enabling bot steering during an ultimate. The actor starts walking out of its staged position even though both systems worked independently. Another is teardown leaving AutoRotate or a constraint in the wrong state after death. Ownership records should name the actor generation and system that acquired them.

Validate overlapping sequences rather than isolated moves: dash into G, cinematic into death, respawn during cleanup, and map transition during an authored movement. Inspect constraints, movement speed, rotation control and active leases afterward. Preserve Loco190 and the current smooth steering approach; this note proposes coordination architecture, not new movement or animation behavior.

Basis: Humanoid exposes movement and rotation-related controls. [Humanoid reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#MoveTo). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [State machines for legal combat transitions](State%20machines%20for%20legal%20combat%20transitions.md), [Lifecycle scopes for characters rounds and effects](Lifecycle%20scopes%20for%20characters%20rounds%20and%20effects.md), [Cancellation tokens across yielding operations](Cancellation%20tokens%20across%20yielding%20operations.md), [Movement and speed tiers](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Camera ownership as a temporary lease](../../../01%20Cutscenes/Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md) — Camera and movement restoration share explicit ownership and stale-release concerns.
<!-- /development:bridge -->
