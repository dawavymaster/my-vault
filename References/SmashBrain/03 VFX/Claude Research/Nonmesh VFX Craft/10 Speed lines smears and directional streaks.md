---
title: Speed lines, smears and directional streaks
tags: [vfx, anime, speed-lines, smear, trail]
date: 2026-10-25
---
# Speed lines, smears and directional streaks

## Purpose
Build anime speed language in 3D: streaks that show the path and speed of a fist, a dash or a launched body, without a mesh and without a flat screen overlay doing all the work.

## Mechanism (own words)
- **Smears** join two poses that are far apart so the eye sees the path. Fast actions at 24 fps need them because the frames are too sparse (AnimSchool).
- **Speed lines** are many thin parallel or radial strokes. Parallel lines show travel direction. Radial or focus lines show impact or zoom toward a point.
- Genshin puts radial "manga action lines" on camera-locked planes for impacts.
- Riot's movement rule: motion blur carries direction, power and duration.

In SMASH, these must exist in world space with depth: streaks sit at different distances around the mover, so the camera sees parallax.

## Roblox recipe
**A. Limb smear (fist or kick):** a Trail between two attachments on the striking limb, about 0.6 studs apart across the limb.
- `Lifetime` 0.08-0.12, `MinLength` 0.05, `FaceCamera` false.
- `WidthScale` (0, 1) → (1, 0.2); `Transparency` (0, 0.1) → (1, 1).
- `LightEmission` 0.6, `Color` hero hue.
- Enable 0.05 s before contact and disable at contact + 0.03 s.

**B. World-space parallel speed lines (dash or launch):** a ParticleEmitter on an attachment at the mover's chest.
- `Shape` Cylinder, `ShapeStyle` Surface, parented to an invisible, non-colliding carrier part about 4x6x4 studs welded to HumanoidRootPart (sphere and cylinder shapes need a BasePart parent).
- `Rate` 40-80 while moving, `Lifetime` 0.08-0.14, `Speed` 0, `VelocityInheritance` 0, `LockedToPart` false. Lines stay where born and the body leaves them behind, which reads as rushing air.
- `Orientation` FacingCameraWorldUp for vertical moves or VelocityParallel with a tiny Speed (0.1) pointing backward along the move, `Squash` 2-3 so lines are thin and long.
- `Size` 0.15-0.3, `Transparency` (0, 0.3) → (1, 1), `LightEmission` 1, white tinted to hero hue.

**C. Radial focus burst on impact:** a ParticleEmitter at the contact point.
- `Emit(10-16)`, T_Streak, `Orientation` VelocityParallel, `SpreadAngle` (180, 180), `Speed` 40-70, `Drag` 12.
- `Lifetime` 0.1-0.18, `Squash` (0, 2) → (1, 0.5), `Size` 0.4-0.8.
- This reads as radial lines in 3D, seen from any side.

**D. Cinematic-only screen lines:** an ImageLabel ring of focus lines on a ScreenGui for 2-4 frames on ultimates. Allowed because the shot camera is known, but never instead of B or C in gameplay.

## Failure checklist
- Speed lines locked to the body (LockedToPart true), so they travel with the hero and read as a cage.
- Lines all at one depth plane (screen-flat).
- Trail lifetime over 0.2 s on a jab, leaving a ribbon that hides the recovery pose.
- Radial lines that keep spawning after the hit (use Emit, not Rate).
- Flash's streaks replaced with avatar copies (owner rule: no avatar copies for dashes).

## Sources
- AnimSchool blog on smears (blog.animschool.edu/2024/03): search-result summary.
- [Genshin stylized VFX breakdown](https://www.vfxapprentice.com/blog/genshin-impact-stylized-vfx-breakdown): read; radial action lines.
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): read; motion blur rule.
- Roblox particle emitter guide (shape needs BasePart parent for sphere and cylinder), Trail reference (Lifetime 0.01-20 s, MinLength, WidthScale): local imports.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (dash effects 2026-10-10).

## Evidence limits
Recipe values are proposals and haven't been run in Studio. The VelocityParallel orientation with near-zero speed needs a visual check.

## Next test
Dash a test rig 30 studs with recipe B and record from the side and from behind. Confirm the lines stay in world space and show parallax.

Related: [Track index](INDEX.md) · [Speed dash trail recipe](34%20Recipe%20speed%20dash%20trail.md) · [Trails for swings and dashes](21%20Trails%20for%20swings%20and%20dashes.md)
