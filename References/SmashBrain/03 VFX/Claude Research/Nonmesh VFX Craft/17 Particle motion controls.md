---
title: "Particle motion controls: Speed, Drag, Acceleration, inheritance, locking, TimeScale"
tags: [vfx, roblox, particleemitter, motion]
date: 2026-10-25
---
# Particle motion controls

## Purpose
Separate **where a particle is born** from **how it moves afterwards**, which decides whether an effect looks attached, shed, thrown or frozen. Most "effect looks glued on" or "effect slides with the player" bugs come from these settings.

## Mechanism (own words), from the official reference
- **Speed:** initial speed only. Later edits don't affect live particles.
- **Drag:** exponential braking. The docs call it "the rate in seconds" at which particles lose half their speed. In practice higher values brake harder, but confirm the units visually (see evidence limits). Negative values make particles speed up.
- **Acceleration:** a world-space vector applied to live and future particles. Use it for gravity, buoyancy and wind.
- **VelocityInheritance:** the fraction of the parent BasePart's velocity added at birth. Combined with Drag, it makes a moving part "shed" particles.
- **LockedToPart:** particles move rigidly with the parent; the docs suggest VelocityInheritance 1 as an alternative.
- **TimeScale:** 0-1 playback speed; 0 freezes the emitter's particles in time.
- **WindAffectsDrag:** with Drag > 0, particles follow Workspace.GlobalWind.

## Roblox recipe: motion archetypes
| Archetype | Settings | Use |
|---|---|---|
| Thrown sparks | Speed 30-60, Drag 8-12, Acceleration (0,-20,0), LockedToPart false, VelocityInheritance 0 | punch contact |
| Shed embers | Speed 1-3, VelocityInheritance 0.3, Drag 3, Acceleration (0,4,0) | moving aura, dash |
| Body-glued glint | Speed 0, LockedToPart true, Lifetime 0.2-0.4 | gold glint on Prime, ring glow |
| Rising aura licks | Speed 2-5, Acceleration (0,6,0), Drag 1, LockedToPart true for short Lifetime (≤0.4 s) so the shape follows the body, else false | aura |
| Ballistic debris | Speed 20-35, Acceleration (0,-60,0), Drag 0.5 | slam |
| Drifting smoke | Speed 6-12, Drag 4, Acceleration (0,1.5,0) | dust, after-smoke |
| Frozen peak | TimeScale 0 for 0.05-0.12 s, then 1 | hit-stop |

**Locked or not locked, by phase.** Source-phase layers (charge glow on the hand) are locked or emitted from the moving attachment. Released layers (blast smoke, dropped embers) are never locked; they belong to the world once born. The vault's 2026-10-16 lifecycle note makes the same point as "birth versus carrier motion".

## Failure checklist
- Explosion smoke with LockedToPart true slides with the attacker.
- Speed lines with VelocityInheritance 1 (they travel with the body and stop reading as speed).
- Gravity set with Speed instead of Acceleration.
- Global wind pushing combat dust sideways (WindAffectsDrag left true).
- TimeScale left at 0 after a cancelled hit-stop.

## Sources
- Roblox ParticleEmitter reference, local import: Speed, Drag, Acceleration, VelocityInheritance, LockedToPart, TimeScale, WindAffectsDrag text. Online: https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter
- Roblox custom particle tutorial, local import `.../tutorials/use-case-tutorials/vfx/custom-particle-effects.md`: Acceleration (2,2,0) drift and Rate 40 smoke example.
- Vault: [Specify particle birth and carrier motion separately](../../Non-mesh%20Production/Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md).

## Evidence limits
The docs wording for Drag ("rate in seconds at which particles lose half their speed") is ambiguous about units. Verify that higher Drag stops particles faster with a side-by-side test before relying on exact numbers.

## Next test
Emit sparks at Speed 40 with Drag 2, 6 and 12 side by side and measure the travel distance from a top-down capture.

Related: [Track index](INDEX.md) · [ParticleEmitter property atlas](15%20ParticleEmitter%20property%20atlas.md) · [Pooling, cleanup and lifecycle](24%20Pooling%20cleanup%20and%20lifecycle.md)
