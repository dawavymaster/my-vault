---
title: SunRays and DepthOfField in gameplay and cinematics
tags: [roblox, lighting, sunrays, depth-of-field, cinematics, research, track-n]
date: 2026-10-25
---
# SunRays and DepthOfField in gameplay and cinematics

## Purpose
Decide where `SunRaysEffect` and `DepthOfFieldEffect` help SMASH and where they hurt. In short: rays are a light touch on day maps, and depth of field belongs in cutscenes and menus, not in live fights.

## Mechanism (own words)
**SunRaysEffect**
- Draws a halo with rays around the sun. Its position follows ClockTime.
- Objects between the camera and the sun shape the rays.
- `Intensity` sets opacity (around 0 to 1).
- `Spread` sets how wide the rays reach. It should stay between 0 and 1; values outside are undefined.
- May not render on low-end devices.

**DepthOfFieldEffect**
- Blurs what is out of focus.
- `FocusDistance` (studs) is where things are sharp.
- `InFocusRadius` is a sharp band on both sides of the focus distance.
- `NearIntensity` and `FarIntensity` set blur strength in front of and behind the band.
- Can differ on low-end devices and by quality setting.

**Placement**
- Parented to the camera, either effect is per-player.
- The docs' examples include blurring the world behind an open menu, and focusing on a shop item.

## Application to Smash Universe
**SunRays (map-level, proposal):**

| Map | Intensity | Spread | Why |
|---|---|---|---|
| Metropolis | 0.06 | 0.6 | a hint of heroic sunlight behind towers |
| Kahndaq | 0.08 | 0.5 | dusk rays through ruins, kept low because the sun is low and in view |
| Themyscira | 0.05 | 0.6 | coastal light |
| Gotham, Batcave, Watchtower | 0 (disabled) | — | night or space; the Batcave shafts are Beams, not SunRays |

Low sun maps (Kahndaq at 16.4) put the sun near the horizon, inside the gameplay view. Rays at high intensity wash out fighters looking west. That's a fairness issue ([14](14%20Symmetry%20and%20balance%20for%20FFA%20and%202v2.md)), so keep Intensity under 0.1.

**DepthOfField:**
- **Never in live gameplay at map level.** Blurring fighters 40+ studs away hides threats and ranged telegraphs. The Smash team's rule that fighters stay readable at any distance points the same way.
- **Cutscenes and MVP shots:** a camera-parented DoF with FocusDistance set to the hero (for example 12 to 20 studs), InFocusRadius 6 to 10, FarIntensity 0.3 to 0.5 and NearIntensity 0.1 to 0.2 separates the hero from busy city backdrops. Restore it on exit. This hands off to track J and [Ultimates and cutscenes system](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md).
- **Menus:** BlurEffect or DoF behind menu UI on the camera. The lobby and shop may already do this; check before adding.
- **Low-end devices:** neither effect is guaranteed, so cutscenes must still read without them.

## Failure checklist
- [ ] Map-level DoF blurring distant fighters.
- [ ] SunRays high on a low-sun map.
- [ ] A cutscene DoF left on after the cutscene ends or is cancelled.
- [ ] A cutscene composition that depends on blur to read (fails on low-end).
- [ ] Spread set above 1.

## Sources (what was read)
- Roblox, [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects): sun rays, depth of field, Lighting vs camera.
- Roblox, [SunRaysEffect API](https://create.roblox.com/docs/reference/engine/classes/SunRaysEffect) and [DepthOfFieldEffect API](https://create.roblox.com/docs/reference/engine/classes/DepthOfFieldEffect).
- Nintendo Everything, [CEDEC 2019 Ultimate art report](https://nintendoeverything.com/super-smash-bros-ultimate-devs-on-the-art-and-graphical-style-keeping-the-file-size-low-more/): readability at any distance.
- Vault: [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md), [MVP cutscene](../../../01%20Cutscenes/SMASH%20Production/MVP%20cutscene.md).

## Evidence limits
- The values are untested.
- Whether SMASH cutscenes already use DoF wasn't checked.

## Next exercise
Grep cutscene scripts (read-only) for DepthOfFieldEffect and BlurEffect usage, and list where each one is restored.

Related: [42 Bloom without blinding](42%20Bloom%20without%20blinding.md) · [43 ColorCorrection and ColorGrading](43%20ColorCorrection%20and%20ColorGrading%20for%20map%20mood.md) · [64 Recipe Kahndaq](64%20Recipe%20Kahndaq%20desert%20late%20afternoon.md) · [INDEX](INDEX.md)
