---
title: Motion and the leading edge
tags: [vfx, principles, motion, direction]
date: 2026-10-25
---
# Motion and the leading edge

## Purpose
Make moving effects (projectiles, dashes, beams, sparks) read as travelling in a definite direction at a definite speed.

## Mechanism (own words)
- Riot's movement rule: motion blur makes shapes read as moving and carries direction, power and duration. A projectile's **leading tip** gets the brightest value and sharpest contrast, set against dark, low-frequency values behind it, so the eye is pulled forward.
- Genshin's slashes stretch the tail along the arc to fake motion blur.
- Game Developer's combat-impact article notes that weapon trails join the separate frames of a fast swing so the whole attack area is visible.
- In anime, smears join two poses that are far apart (AnimSchool).

Roblox has no motion-blur post effect for particles. You build blur from geometry: stretched sprites, trails and beams whose brightness falls off from head to tail.

## Roblox recipe
**Directional sparks (stretched along velocity):**
- `Orientation` = VelocityParallel, `Squash` = NumberSequence (0, 1.5) → (1, 0.5): long at birth, shortening as they slow.
- `Texture` = T_Streak, heavy end first. Check which texture axis aligns to velocity with an arrow test texture before final art.
- `Speed` 30-60, `Drag` 6-10, `Lifetime` 0.12-0.3, `SpreadAngle` (25, 25) around the force direction.

**Head-to-tail gradient on a projectile or beam:**
- Beam or Trail `Transparency` = (0, 0) at the head → (0.3, 0.4) → (1, 1) at the tail. Trails age segments, so key 0 is the newest segment.
- `Color` = (0, white-hot) → (0.2, hero hue) → (1, dark hue).
- Width tapers: Trail `WidthScale` (0, 1) → (1, 0); Beam `Width0` > `Width1` with Attachment0 at the head.

**Speed cues around the body:** 3-6 short-lived streaks (`Lifetime` 0.08-0.15) emitted on a cylinder shell around the mover. `VelocityInheritance` 0 so they stay behind in world space (see [particle motion controls](17%20Particle%20motion%20controls.md)).

## Failure checklist
- The brightest part of a projectile is its middle or tail.
- Round sparks with no stretch on a fast hit.
- A trail at the same width and opacity along its whole length, so it reads as a ribbon, not motion.
- Streaks pointing in random directions on a directional hit.
- Speed lines locked to the character (LockedToPart on) so they move with it and stop reading as passing air.

## Sources
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): read; movement and leading-tip rules.
- [Genshin stylized VFX breakdown](https://www.vfxapprentice.com/blog/genshin-impact-stylized-vfx-breakdown): read; stretched tails.
- [Game Developer: improving combat impact](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games): read; weapon trails.
- Roblox ParticleEmitter reference (Orientation, Squash), Trail reference (WidthScale, Transparency over lifetime), Beam reference (Width0/Width1): local imports under `90 Research Archive/Campaigns/Roblox Development Encyclopedia 2026-10-17/.../reference/engine/classes/`.
- AnimSchool blog on smears (blog.animschool.edu/2024/03): search-result summary only.

## Evidence limits
The texture-axis behaviour of VelocityParallel plus Squash isn't confirmed by the docs text. Test it first.

## Next test
Emit 10 arrow-texture particles with VelocityParallel and Squash 1, moving along +X, and screenshot to confirm the arrow points along velocity.

Related: [Track index](INDEX.md) · [Orientation and Squash](19%20Orientation%20and%20Squash%20for%20directional%20particles.md) · [Speed lines and smears](10%20Speed%20lines%20smears%20and%20directional%20streaks.md)
