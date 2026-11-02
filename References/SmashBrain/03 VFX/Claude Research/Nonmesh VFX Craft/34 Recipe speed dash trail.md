---
title: "Recipe: speed dash trail"
tags: [vfx, recipe, dash, trail, speed, non-mesh]
date: 2026-10-25
---
# Recipe: speed dash trail

## Purpose
The Q-dash effect (owner 2026-10-10: every special is a no-damage movement dash on Q; dashes need effects that make sense for the hero), shown here as the speedster version (Flash and Reverse-Flash), with swaps for other heroes. No avatar copies.

## Mechanism (own words)
A dash tells you where the character left from, the path, where they arrived, and how fast. The path comes from a short trail and world-space speed lines that stay behind (VelocityInheritance 0). Departure and arrival are marked with small bursts. Lightning crackle for speedsters uses short-lived beams along the path. The leading edge is brightest.

## Roblox recipe (speedster)
Dash duration example 0.25 s; t=0 is dash start.

| # | Layer | Settings | Timing |
|---|---|---|---|
| 1 | Departure puff | ground attachment: flat T_Ring Size 1 → 6, Lifetime 0.25; dust Disc Emit(8) Speed 8-14 opposite the dash direction | Emit at 0.00 |
| 2 | Body wake trail | Trail between shoulder-height attachments 2.5 studs apart across the torso, Lifetime 0.22, WidthScale (0, 1) → (1, 0.2), Transparency (0, 0.2) → (1, 1), Color (0, white) → (0.2, yellow 255,210,60) → (1, red 200,40,20), LightEmission 1, MaxLength 20 | enable 0.00, disable at end; Clear 0.3 s after |
| 3 | Limb streaks | 4 thin Trails on hands and feet, Lifetime 0.12, Width about 0.2, same colours | 0.00 → end |
| 4 | World speed lines | Cylinder carrier around the body (Surface), Rate 70, Lifetime 0.1, Speed 0, VelocityInheritance 0, LockedToPart false, VelocityParallel with Speed 0.1 backward, Squash 3, Size 0.2, LightEmission 1 | while dashing |
| 5 | Path lightning | every 0.05 s spawn a short Beam (2-3 stud chord between two path points sampled 0.1 s apart, CurveSize ±0.8 random), Width 0.15, Lifetime 0.08 (destroy or pool), yellow-white | while dashing |
| 6 | Arrival burst | small T_Core Size 2.5, Lifetime 0.12; streaks Emit(6) forward | Emit at end |
| 7 | Camera (dasher only) | FOV +6 during the dash, ease back 0.2 s | 0 → end + 0.2 |

About 25-40 live particles plus 6 trails.

**Hero swaps (same structure, different layers 2-5):**
- **Iron Man:** thruster jets: particle cones at palms and boots, EmissionDirection opposite travel, Speed 25, Lifetime 0.1, orange-white plus cyan; thin smoke trail behind.
- **Thor:** blue-white lightning arcs instead of yellow; a thunder ring at departure.
- **Superman:** sonic-boom ring at departure (VelocityPerpendicular along the dash axis, Size 2 → 12, 0.3 s), clean blue-white wake, no lightning.
- **Batman:** no glowing trails; dark smoke puff, cape-tip air streams ([trails](21%20Trails%20for%20swings%20and%20dashes.md)).

## Failure checklist
- Avatar copies or afterimages (owner rule).
- Speed lines travelling with the hero.
- No Clear on the trail after the dash, or a trail stretching across a teleport.
- Glowing effects on Batman or anyone in Gotham.
- Dust spawned in mid-air.
- Effects longer than the dash plus 0.3 s.

## Sources
- Roblox Trail reference (Lifetime, WidthScale, MaxLength, Clear) and ParticleEmitter reference (VelocityInheritance, LockedToPart), local imports.
- [Game Developer: improving combat impact](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games): trails link frames.
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): motion and the leading tip.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (Q dash 2026-10-10, newer dash-effects line, Gotham no-glow), [The Flash](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/The%20Flash.md), [Q dash](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Q%20dash.md).

## Evidence limits
An untested original recipe. Read each hero's note for the current approved dash before applying a swap.

## Next test
Dash 30 studs and record the dasher camera and a third-person side view. Confirm the lines stay in world space and everything is gone by end + 0.3 s.

Related: [Track index](INDEX.md) · [Speed lines and smears](10%20Speed%20lines%20smears%20and%20directional%20streaks.md) · [Lightning recipe](38%20Recipe%20lightning.md)
