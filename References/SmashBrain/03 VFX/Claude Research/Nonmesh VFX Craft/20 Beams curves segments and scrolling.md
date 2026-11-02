---
title: "Beams: curves, segments and texture scrolling"
tags: [vfx, roblox, beam, curves]
date: 2026-10-25
---
# Beams: curves, segments and texture scrolling

## Purpose
Author Beams correctly for energy beams, lightning arcs, rings, swirls and auras. Beams are the strongest non-mesh tool for continuous, directed energy.

## Mechanism (own words), from the official reference
- A Beam is a textured ribbon between **Attachment0** and **Attachment1** along a cubic Bézier:
  - P0 is Attachment0;
  - P1 is `CurveSize0` studs along Attachment0's **+X**;
  - P2 is `CurveSize1` studs along Attachment1's **−X**;
  - P3 is Attachment1.
  So the attachments' orientation shapes the curve.
- `Segments` (default 10) sets how many straight pieces approximate the curve. Colour and Transparency sequences need at least **n−1 segments** for n keypoints to display correctly.
- `Width0` and `Width1` set the width at each end, interpolated linearly.
- `FaceCamera` true keeps the ribbon facing the camera (always visible). False lets it be a real oriented ribbon that can vanish edge-on.
- `TextureMode`:
  - Wrap or Static: `TextureLength` is the studs per repeat.
  - Stretch: the texture repeats `TextureLength` times across the whole beam.
- `TextureSpeed` is texture cycles per second from A0 toward A1 (default 1); negative reverses it. `SetTextureOffset` sets the offset directly.
- `ZOffset` shifts the render toward or away from the camera; use it to separate several beams on the same attachments.
- Brightness 0-10000 applies when LightInfluence < 1. LightEmission and LightInfluence work as on particles.

## Roblox recipe: beam patterns
**1. Straight energy beam (core plus shell):**
- Core: `Width0` 1.2, `Width1` 1.0, Texture T_BeamCore (horizontal streaks), `TextureMode` Wrap, `TextureLength` 4, `TextureSpeed` 3, `LightEmission` 1, `LightInfluence` 0, `Brightness` 3, `FaceCamera` true, `Segments` 10.
- Shell: same attachments, `Width0` 3.0, `Width1` 2.4, softer texture, `TextureSpeed` −1.5 (counter-scroll adds turbulence), `Transparency` 0.5, `ZOffset` 0.05.

**2. Curved swirl around a body (aura ribbon):**
- A0 at the hip, A1 at the opposite shoulder, CurveSize0 = CurveSize1 = 2.5, attachments rotated so +X/−X point around the body.
- `FaceCamera` false, `Segments` 20, `Width0` 0.3 → `Width1` 0.05, `TextureSpeed` 2.
- Rotate the attachments over time (client RenderStepped, 90-180°/s) so the ribbon orbits.

**3. Ring:** two semicircle beams with CurveSize = 1.333·r ([rings note](12%20Shockwaves%20and%20rings.md)).

**4. Flipbook on a beam:** native Beams have no flipbook property. Swap `Texture` between frames on a timer, or use Forge's beam flipbook feature (listed on its itch page; runtime cost unverified).

**Segment budget:** 10 for straight beams; 16-24 for curves; 24 per half for rings; lightning uses many short straight beams instead of one curved one.

## Failure checklist
- A curve bending the wrong way (the attachment +X axis isn't pointing toward the bulge).
- A Transparency sequence with 6 keys on a 3-segment beam (banding).
- `FaceCamera` false on a gameplay beam, so it disappears edge-on.
- Texture stretched blurry along a 60-stud beam with Stretch mode (use Wrap for long beams).
- Texture scrolling the wrong way: energy must flow from source to target (positive speed runs A0 → A1, so put A0 at the source).
- Z-fighting between core and shell.

## Sources
- Roblox Beam reference and Beams guide, local imports `.../reference/engine/classes/Beam.md` and `.../Documents/effects/beams.md`: control points, Segments, n−1 rule, TextureMode, TextureSpeed, FaceCamera, ZOffset, Brightness. Online: https://create.roblox.com/docs/reference/engine/classes/Beam
- Roblox laser trap tutorial, local import: example beam with Width 4, LightEmission 0.5, TextureSpeed 2, FaceCamera true (official values).
- [VFX Forge itch page](https://zilibobi.itch.io/vfx-forge): read; beam flipbooks and 3D Béziers listed.
- Vault: [Beam paths need attachment axes and texture units](../../Non-mesh%20Production/Engine%20and%20Lifecycle/02%20Beam%20paths%20need%20attachment%20axes%20and%20texture%20units.md).

## Evidence limits
The texture-swap flipbook and Forge beam flipbooks haven't been tested here. Swirl rotation speeds are proposals.

## Next test
Build pattern 1 at 30 studs and record the counter-scroll from the side and from behind the caster.

Related: [Track index](INDEX.md) · [Energy beam recipe](33%20Recipe%20energy%20beam.md) · [Attachments as VFX rigs](22%20Attachments%20as%20VFX%20rigs.md)
