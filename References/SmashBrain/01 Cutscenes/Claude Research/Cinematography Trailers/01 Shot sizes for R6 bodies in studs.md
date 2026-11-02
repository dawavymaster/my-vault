---
title: "Shot sizes for R6 bodies in studs"
tags: [research, cinematography, shot-size, r6, claude-campaign, track-j]
date: 2026-10-25
---

# Shot sizes for R6 bodies in studs

**Purpose:** turn film shot names (wide, full, medium, close-up) into camera distances in studs, so a shot list can say "MS at FOV 50" and an implementer can place the camera without guessing.

## Mechanism (own words)

A shot size names how much of the body fills the frame's height. It isn't a distance. The distance you need depends on two things: how tall the framed region is, and the vertical field of view. Roblox `Camera.FieldOfView` is vertical by default (`FieldOfViewMode = Vertical`, range 1 to 120, default 70). The visible height at distance `d` is `2 · d · tan(FOV/2)`, so the distance for a target frame height `H` is `d = H / (2 · tan(FOV/2))`.

A classic R6 avatar is about 5 studs tall: legs 2, torso 2, head 1. The usual framing heights, with headroom included:

| Shot | What fills the frame height | H (studs) | d at FOV 70 | d at 50 | d at 35 | d at 25 | d at 15 |
|---|---|---|---|---|---|---|---|
| XWS (extreme wide) | arena landmark plus a tiny hero | 20 | 14.3 | 21.4 | 31.7 | 45.1 | 76.0 |
| WS (wide) | full body plus surroundings | 8 | 5.7 | 8.6 | 12.7 | 18.0 | 30.4 |
| FS (full) | head to feet, small margin | 6.2 | 4.4 | 6.6 | 9.8 | 14.0 | 23.5 |
| MS (medium) | waist up (top of legs) | 3.4 | 2.4 | 3.6 | 5.4 | 7.7 | 12.9 |
| MCU (medium close) | chest up | 2.4 | 1.7 | 2.6 | 3.8 | 5.4 | 9.1 |
| CU (close-up) | head and shoulders | 1.6 | 1.1 | 1.7 | 2.5 | 3.6 | 6.1 |
| ECU (extreme close) | face, fist or ring | 0.8 | 0.6 | 0.9 | 1.3 | 1.8 | 3.0 |

These are computed values, not measurements from the game.

Takeaways:
- At the default FOV of 70, a close-up puts the lens about 1 stud from the head. That is inside the reach of the hero's own arms and close to the near plane, so limbs clip and the wide lens bends blocky faces. Close-ups look better from further away at a narrower FOV, for example a CU at FOV 25 from 3.6 studs.
- The R6 head is a featureless 1-stud block with a decal face. A CU contains less information than it does for a human actor. Track B's note on faceless performers argues for whole-body framing, and this table explains why: an MS at FOV 35 already reads the posture and the face together.
- Moving the hero across shot sizes at a constant FOV changes perspective. Changing size by FOV alone (a zoom) flattens the image.

## Application to Smash Universe

- Write every shot list line as `size / FOV / distance / height`, for example `MS / 35 / 5.4 / chest height, 0.5 below eyeline`. The implementer reads the distance straight from this table.
- Default ladder for SMASH cutscenes: establish at WS or XWS with FOV 50 to 70, act at FS or MS with FOV 30 to 45, accent at CU or ECU with FOV 18 to 30, and return to FS or WS before handback.
- For giants (Hulk in Gamma Rage, Doomsday, Godzilla), scale H by the model's height, not by 5 studs.
- The playable shoulder camera sits 6.5 to 11.5 studs away at the default FOV ([Camera and controls](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Camera%20and%20controls.md)). That is close to "WS at 70", so a cutscene that ends at WS and FOV 70 lands near the gameplay framing (see note 55).

## Failure checklist
- [ ] A CU at FOV 70 placed under 1.5 studs from the face: distorted head, nose-to-lens look, clipping hands.
- [ ] Shot size written without an FOV, so the implementer guesses.
- [ ] A giant framed with human numbers, so its head is cut off.
- [ ] Every shot is the same size, so there is no scale contrast.
- [ ] An ECU held over 1 s on a static decal face, which reads as a frozen picture.

## Sources (what was read)
- Roblox Camera reference, FieldOfView and FieldOfViewMode entries, read from the creator-docs source YAML: https://create.roblox.com/docs/reference/engine/classes/Camera (official).
- Roblox "Customize the camera" guide, which gives the 1 to 120 range and default 70: https://create.roblox.com/docs/workspace/camera (official).
- StudioBinder "Ultimate guide to camera shots" (shot-size vocabulary): https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots/ (secondary, educational).
- Distances computed locally with the pinhole relation; no in-engine measurement.

## Evidence limits
These are geometry only. The real near plane, accessory sizes and dynamic heads change things. Nothing was checked in Studio.

## Next exercise
In a test place, put an R6 dummy at the origin, place cameras at the FS, MS and CU distances for FOV 70 and 35, and capture six stills. Confirm that the head and feet margins match the table, then record any correction factor.

Related: [Roblox FOV as a lens kit](02%20Roblox%20FOV%20as%20a%20lens%20kit.md) · [Shot pacing for faceless performers](../../../02%20R6%20Animation/Claude%20Research/Acting%20Locomotion%20Cinematic%20Motion/29%20Shot%20pacing%20and%20length%20for%20faceless%20performers.md) · [Choosing a dolly move or an FOV change](../../Development%20Studies/Cinematography/Choosing%20a%20dolly%20move%20or%20a%20field-of-view%20change.md) · [INDEX](INDEX.md)
