---
title: "What bystanders see during a cinematic ultimate"
tags: [research, cinematography, multiplayer, ultimate, readability, claude-campaign, track-j]
date: 2026-10-25
---

# What bystanders see during a cinematic ultimate

**Purpose:** design the experience of the *other* players in a SMASH free-for-all while two players are inside a 40-second cinematic. Fighting-game supers never face this problem, because only two players exist.

## The problem
In Injustice, Tekken or MK, both players watch the super, and nobody else exists. In SMASH:
- the caster and target are removed from play during the cinematic (`CinematicUntil`, server-side);
- the cinematic itself plays on far stages or doubles (CineSet132, PrimeActor184);
- **everyone else keeps playing in the arena.** For them, two fighters seem to freeze, vanish or stand idle for 40 s unless something deliberate happens.

The server already protects targets in cinematics from extra damage, and aborts on arena changes ([Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md)). The *visual* presentation for bystanders isn't documented in the vault.

## Design options (proposal)

| Option | What bystanders see | Pros | Cons |
|---|---|---|---|
| **A. Sealed dome** | a world-space energy dome in the caster's colour forms over both bodies (non-mesh Beams and particles on a sphere-shell emitter); silhouettes visible inside | readable ("they're in an ultimate"), protects the space, cheap | static for 40 s; should pulse or animate in phases |
| **B. Phase echoes** | the dome flares at each cinematic contact (c1, c2…) in sync with the master clock | bystanders feel the fight's rhythm | needs clock sync (note 49) |
| **C. Picture-in-picture** | a small optional HUD window streams the cinematic camera | spectacle shared | costs performance, and UI clutter mid-fight |
| **D. Hide and reappear** | bodies vanish with a flash, then reappear at the end | simple | confusing and unreadable, and a hidden player feels like a bug |

**Recommendation:** A plus B. A dome with **phase echoes on contacts** and a clear **end burst** when the participants return (matching the cinematic's return gate). It respects owner rules: element colour, nothing blocking the screen (keep the dome translucent and low-alpha in its middle, like the arena barrier gradient preference), and effects that clear fast at the end.

**Audio for bystanders:** muffled impacts from the dome at the contact times, quieter than local combat. Track M covers mixing.

## Camera rules for bystanders
- Never take a bystander's camera. Only participants (caster and target) see the cinematic.
- If a bystander is spectating the caster (dead or spectate mode), offer the cinematic camera *or* keep the dome view. Default to the dome to avoid taking control unexpectedly.

## Failure checklist
- [ ] Participants freeze in place with no visual explanation.
- [ ] Dome opaque or flashing at full intensity, blocking bystanders' view (owner: nothing blocks the screen).
- [ ] Echoes out of sync with the cinematic.
- [ ] A bystander's camera hijacked.
- [ ] End burst missing, so participants "pop" back in.

## Sources (what was read)
- Vault: [Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md) (CinematicUntil, remote sets, doubles, abort conditions), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (barrier gradient, nothing blocks the screen).
- Fighting-game comparison from notes 22 to 27 (supers are two-player experiences).

## Evidence limits
The vault doesn't record what SMASH currently shows bystanders. This note proposes a design and doesn't describe the game.

## Next exercise
In a 3-player Studio test (read-only observation), record what a bystander sees during an ultimate, then document it in the Ultimates note before proposing changes.

Related: [Anatomy of a super](22%20Anatomy%20of%20a%20fighting-game%20super%20camera.md) · [Cinematic synchronization with phase and cancellation](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Cinematic%20synchronization%20with%20phase%20and%20cancellation.md) · [Interruption and cleanup contract](56%20Interruption%20and%20cleanup%20contract.md) · [INDEX](INDEX.md)
