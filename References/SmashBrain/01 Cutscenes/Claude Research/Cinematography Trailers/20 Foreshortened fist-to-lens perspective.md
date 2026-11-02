---
title: "Foreshortened fist-to-lens perspective"
tags: [research, cinematography, anime, perspective, wide-angle, claude-campaign, track-j]
date: 2026-10-25
---

# Foreshortened fist-to-lens perspective

**Purpose:** recreate the anime and comic "fist flying into the lens" perspective with a blocky R6 arm, using lens geometry rather than mesh deformation.

## Mechanism (own words)

In anime layouts, an attack aimed at the viewer is drawn with extreme perspective. The fist is huge, the shoulder small and the body tiny behind it. That's exaggerated foreshortening, and a 3D camera gets it for free when it uses a **wide FOV very close to the object**. Apparent size scales with 1/distance, so with the fist 1 stud from the lens and the head 3 studs away, the fist looks three times bigger than it really is relative to the head.

Numbers for R6 (an arm is about 2 studs long, a fist about 1 stud):
- FOV 80 (≈14 mm), fist 0.9 studs from the lens, head 2.9 studs: fist-to-head size ratio ≈ 3.2×.
- FOV 40 (≈33 mm), with the head moved back to 6.7 studs so it stays the same size on screen, and the fist still 2 studs in front of it (4.7 studs): ratio ≈ 1.4×. Much tamer.

So the effect comes from **closeness plus width**, not from the zoom number alone.

Practical constraints in Roblox:
- **The near plane.** The camera clips geometry closer than its near-plane distance (`NearPlaneZ` is read-only and negative in camera space). A fist closer than roughly 0.5 studs may slice. Keep it 0.7 studs or more away.
- **Edge stretch.** At FOV 80 or more, objects near the frame edge stretch noticeably. Keep the fist near the frame centre, and the body slightly off-centre.
- **Duration.** It's an accent. Hold 4 to 12 frames, then cut or pull back. A long hold shows R6 limb distortion.

## Recipe
1. Camera on the victim's side of the axis, lens at the victim's head height, looking down the attacker's arm line.
2. FOV 75 to 85.
3. Animate the punch so the fist ends 0.8 to 1.0 studs from the lens at contact (cheat the victim out of the way; see note 29).
4. On contact: an impact frame (note 15), a hitstop jolt (note 19), then cut to the side-on receiver shot.
5. Optional: a radial speed-line flipbook behind the fist (non-mesh) for motion.

## Application to Smash Universe
- **Hulk:** a fist-to-lens shot is ideal for "Meteor Crash" (note 63) as the opening punch.
- **Black Panther:** a claw rake toward the lens, with three trails converging on it.
- **Do not overuse.** Once per cutscene. Twice reads as a template.

## Failure checklist
- [ ] Fist clipped by the near plane (a sliced cube).
- [ ] Fist at the frame edge, so it's stretched into a trapezoid.
- [ ] Held too long, so R6 proportions look broken.
- [ ] Used without a following side-on shot, so the viewer never sees *who* was hit (the receiver must complete it).
- [ ] VFX over the fist hides the very shape the shot is about.

## Sources (what was read)
- Roblox Camera reference: `NearPlaneZ` (read-only), `FieldOfView` range: https://create.roblox.com/docs/reference/engine/classes/Camera (official).
- StudioBinder "Focal length explained" (same distance with different lenses vs different distances): https://www.studiobinder.com/blog/focal-length-camera-lenses-explained/ (secondary).
- Size ratios computed locally (1/distance).

## Evidence limits
The near-plane clipping distance wasn't measured. 0.5 studs is an assumption to verify.

## Next exercise
In a test place, move a fist toward the camera at FOV 80 and record the distance at which clipping starts. Write the number back into this note.

Related: [Near-plane clipping in close-ups](../../Development%20Studies/Cinematography/Near-plane%20clipping%20in%20costume%20and%20weapon%20close-ups.md) · [Roblox FOV as a lens kit](02%20Roblox%20FOV%20as%20a%20lens%20kit.md) · [Cheating to camera](29%20Cheating%20to%20camera%20teleports%20and%20scale%20cheats.md) · [INDEX](INDEX.md)
