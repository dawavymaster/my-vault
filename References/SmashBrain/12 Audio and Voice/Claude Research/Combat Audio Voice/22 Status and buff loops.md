---
title: Status and buff loops
tags: [research, audio, status, buff, loops]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Status and buff loops

**Purpose:** sound states that last (rage, shields, stun, burning, flight power-ups, Superman-Prime's gold glow) so players notice them without a constant drone.

## Mechanism
God of War Ragnarok has a "momentum" system: when the buff is active, real-time parameters and states change how the player's sounds behave, so the player can tell the buff is on without a separate alarm. That is the elegant model: **modify existing sounds** rather than add a new loop. When a loop is needed, the professional pattern is start / quiet loop / end, with the loop sitting well below combat and ending with a distinct "off" sound so the player hears the state end.

Long loops fatigue. A loop that runs for 10+ seconds should be quiet, mostly mid-high texture (not low drones that mask impacts), and ideally evolve slowly.

## Application to Smash Universe
| State | Approach | Notes |
|---|---|---|
| Stun / knockdown (G only) | short "dazed" ring at start, very quiet loop, clear recovery cue | G-only rule; the recovery cue matters most |
| Shield/armour up | on-sound, hits on the shield use the energy-barrier family ([09](09%20Target%20material%20response%20families.md)), off-sound | no loop needed |
| Rage / power mode | modify own M1 sounds: add a sweetener layer, +3% speed; small start roar; end exhale | GoW momentum model |
| Burning / DoT | quiet crackle on the victim, ticks only if each tick has meaning | attribute to the source ([DoT attribution](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Damage-over-time%20attribution%20and%20interruption.md)) |
| Superman-Prime gold glow (owner request 2026-10-25) | soft shimmer one-shot when the glare flares, not a constant loop | pairs with [D36 gold shine](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/36%20Recipe%20gold%20shine%20and%20glare.md) |
| Flight power | see [18](18%20Traversal%20flight%20and%20glide%20audio.md) | speed-driven |

Rules:
- Every state loop is on the lifecycle stop list (death, respawn, round end, cutscene, leave).
- Own state loops play 2D and quiet; others' state loops play 3D with a short audible radius (20-30 studs).
- No two state loops on the same hero at once; the higher-priority one wins.

## Failure checklist
- [ ] Constant low drone masking impacts.
- [ ] State ends with no audible cue.
- [ ] Loop survives death or respawn.
- [ ] Every buff gets its own loud loop (stacked drones).
- [ ] A stun sound on a non-G move.

## Sources
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary (momentum system via parameters and states).
- [A Sound Effect: God of War (2018)](https://asoundeffect.com/god-of-war-sound/): read via fetch summary (Start/Loop/Release).
- Vault: [Loop lifecycle and cancellation](../../Development%20Studies/Audio/Loop%20lifecycle%20and%20cancellation.md), owner preferences (Superman-Prime glow, G-only stun).

## Evidence limits
State list is illustrative; check each hero's actual kit before applying.

## Next exercise
Inventory every looping sound in current SMASH scripts and list its stop conditions; anything without death and respawn stops is a defect.

Related: [Index](INDEX.md) · [13 Choke and cut-off rules](13%20Choke%20and%20cut-off%20rules.md) · [15 Charge-up loops](15%20Charge-up%20loops%20and%20releases.md) · [39 Annoyance audit](39%20Annoyance%20audit%20and%20the%20Battle%20Beast%20lesson.md)
