---
title: "Roblox FOV as a lens kit"
tags: [research, cinematography, lens, fov, claude-campaign, track-j]
date: 2026-10-25
---

# Roblox FOV as a lens kit

**Purpose:** give Claude and the owner a shared "lens" vocabulary. A director can then say "shoot this on a 50 mm" and the Roblox implementer knows which `FieldOfView` to set.

## Mechanism (own words)

A film lens is described by its focal length in mm. On a full-frame camera (a 36 × 24 mm sensor) the vertical angle of view is `2·atan(12 / f)`. Roblox gives you the angle directly: vertical by default, and widened horizontally by the window's aspect ratio. So every Roblox FOV equals some full-frame focal length:

| Roblox vertical FOV | ≈ full-frame focal length | Horizontal at 16:9 | Film feel |
|---|---|---|---|
| 90 | 12 mm | 121° | extreme wide, warped edges |
| 80 | 14 mm | 114° | action-cam, fists balloon toward the lens |
| **70 (default)** | **17 mm** | **102°** | wide; what players see in game |
| 60 | 21 mm | 91° | wide but calmer |
| 50 | 26 mm | 79° | "wide normal": establishing shots, group fights |
| 40 | 33 mm | 67° | normal, close to the eye's sense of space |
| 30 | 45 mm | 54° | classic "50 mm" look, honest proportions |
| 20 | 68 mm | 35° | short telephoto: portraits, compressed depth |
| 15 | 91 mm | 27° | telephoto: compression, a background that looms |
| 10 | 137 mm | 18° | long lens: heat-haze chase shots, stacked depth |

The reverse direction, real lenses to Roblox, uses the same formula: 24 mm ≈ 53°, 35 mm ≈ 38°, 50 mm ≈ 27°, 85 mm ≈ 16°, 135 mm ≈ 10°.

What a lens *does* comes from camera distance, not from the number itself:
- **Wide (FOV 60 to 90), close:** big depth exaggeration. A fist moving toward the lens grows enormously, and the background drops away. This is the anime "foreshortened punch" look. It also stretches blocky R6 limbs near the frame edges.
- **Normal (FOV 30 to 45):** proportions read as they really are. This is the safest setting for showing an R6 body's acting.
- **Long (FOV 8 to 20), far:** depth compresses, so a background giant or a city skyline looks stacked right behind the hero. Small camera shake gets magnified, so use less of it.

Gameplay is played at 70, so any cutscene lens choice is read relative to 70. Narrower than 70 feels "cinematic", wider feels frantic.

## Application to Smash Universe
- Give every hero a lens personality. Example: Hulk is shot low and wide (FOV 55 to 75) to sell mass. Doctor Strange is shot normal to long (FOV 25 to 40) for composure. Black Panther is tracked long (FOV 15 to 25) for a predator's-eye view and then whipped wide for the strike.
- Keep extreme wide angles (80+) for under 0.5 s accents such as a fist-to-lens impact, because R6 edge stretching becomes obvious if held.
- Record every shot's FOV in the shot list, and record how the FOV changes inside a shot (see note 52).
- When importing a Blender camera, convert focal length with the sensor fit noted. The existing vault note on matching Blender lenses covers the calibration process.

## Failure checklist
- [ ] Every shot left at FOV 70 because nobody chose a lens, so the cutscene looks like gameplay.
- [ ] Telephoto paired with heavy shake, so the frame becomes unreadable.
- [ ] Wide-angle CU on the face for a long time, so the head looks bulbous.
- [ ] FOV changed mid-shot with no motivation, giving an accidental zoom.
- [ ] Horizontal width forgotten on phones (see note 58).

## Sources (what was read)
- Roblox Camera reference: FieldOfView (vertical, clamped 1 to 120, default 70) and FieldOfViewMode (Vertical, Diagonal, MaxAxis), from the creator-docs source: https://create.roblox.com/docs/reference/engine/classes/Camera, https://create.roblox.com/docs/reference/engine/enums/FieldOfViewMode (official).
- StudioBinder "Focal length explained": focal length sets angle of view and magnification: https://www.studiobinder.com/blog/focal-length-camera-lenses-explained/ (secondary, educational).
- The conversion table was computed locally (full-frame 24 mm sensor height).

## Evidence limits
"Film feel" is an editorial judgment, not a measurement. Roblox also has no depth-of-field link to lens choice unless DepthOfField is set by hand.

## Next exercise
Capture the same punch (fist moving toward camera) at FOV 80, 40 and 15, matching hero size by distance. Compare how foreshortening and the background change, and pick SMASH's "impact lens".

Related: [Shot sizes for R6 bodies in studs](01%20Shot%20sizes%20for%20R6%20bodies%20in%20studs.md) · [Matching Blender lenses to Roblox FOV](../../Development%20Studies/Cinematography/Matching%20Blender%20lenses%20to%20Roblox%20field%20of%20view.md) · [FOV curves](52%20FOV%20curves%20punch%20breathe%20and%20ramp.md) · [INDEX](INDEX.md)
