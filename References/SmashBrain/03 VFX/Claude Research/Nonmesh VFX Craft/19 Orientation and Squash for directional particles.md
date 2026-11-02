---
title: Orientation and Squash for directional particles
tags: [vfx, roblox, particleemitter, orientation, squash]
date: 2026-10-25
---
# Orientation and Squash for directional particles

## Purpose
Use the four Orientation modes and Squash to break the "every particle is a camera-facing sticker" look, which is the main reason Roblox effects read flat.

## Mechanism (own words), from the official reference
- **FacingCamera:** standard billboard, the default.
- **FacingCameraWorldUp:** faces the camera but rotates only around world Y, so it stays upright. Good for vertical flames, aura licks and pillars.
- **VelocityParallel:** aligned parallel to the movement direction. Good for streaks, sparks and rain.
- **VelocityPerpendicular:** aligned perpendicular to the movement direction. A particle moving up lies flat like a ground decal; one moving forward becomes a disc facing the travel axis (a muzzle ring or sonic boom ring).
- **Squash:** a curve over life. >0 makes the sprite thinner and taller, <0 wider and shorter. The docs recommend it for rain, noting that stretching makes textures much less recognisable.

## Roblox recipe
| Need | Orientation | Speed and direction | Squash | Notes |
|---|---|---|---|---|
| Spark streaks | VelocityParallel | 30-60 outward | (0, 2) → (1, 0.3) | shorten as they slow |
| Ground ring or crack flash | VelocityPerpendicular | 0.01 up | 0 | flat on ground ([rings](12%20Shockwaves%20and%20rings.md)) |
| Sonic boom ring around a dasher (Superman) | VelocityPerpendicular | 0.01 along the dash direction (attachment +Y along the motion) | 0 | Size 2 → 10 over 0.3 s; a ring facing the travel axis |
| Upright aura licks | FacingCameraWorldUp | 2-5 up | (0, 0.5) → (1, 1.5) | stays vertical with an orbiting camera |
| Rain or fast debris blur | VelocityParallel | as needed | 1.5-3 | |
| Squash-and-stretch impact pop | FacingCamera | 0 | (0, −0.6) → (0.15, 0.4) → (1, 0) | wide pop, then tall rebound reads elastic |

Orientation logic for VelocityPerpendicular: the particle's velocity sets the plane's normal, so point the emitter's direction (attachment +Y for EmissionDirection Top, or rotate the attachment) along the normal you want and keep SpreadAngle (0, 0).

## Failure checklist
- A ground ring done with FacingCamera tilts when the camera moves.
- VelocityParallel with Speed 0: there's no direction to align with (undefined facing).
- Squash so high the streak flickers to a line at oblique angles.
- Upright flames with FacingCamera, which roll when the camera rolls in cutscenes.
- Spread above 0 on a perpendicular ring, so the ring wobbles off-plane.

## Sources
- Roblox ParticleEmitter reference and particle guide, local imports: Orientation table, Squash text, rain example. Online: https://create.roblox.com/docs/effects/particle-emitters#orientation
- [DevForum: Introduction to VFX particles](https://devforum.roblox.com/t/introduction-to-vfx-particles/2068650): read; the four view modes and squash use (community).

## Evidence limits
The behaviour at near-zero speed and the exact texture axis alignment aren't specified by the docs and weren't tested in Studio here.

## Next test
A one-scene test board: five emitters, one per row of the table, recorded from three camera angles.

Related: [Track index](INDEX.md) · [Motion and the leading edge](06%20Motion%20and%20the%20leading%20edge.md) · [Shockwaves and rings](12%20Shockwaves%20and%20rings.md)
