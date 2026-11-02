---
title: ParticleEmitter property atlas with production values
tags: [vfx, roblox, particleemitter, reference]
date: 2026-10-25
---
# ParticleEmitter property atlas with production values

## Purpose
A one-page, production-oriented summary of every ParticleEmitter property: what it really does, the gotcha, and the SMASH starting range. Use it while filling recipe tables.

## Mechanism (own words), checked against the imported official reference
| Property | Behaviour (official) | Gotcha | SMASH starting range |
|---|---|---|---|
| Rate | particles per second while Enabled | **cap 400/s per emitter, 100/s on mobile** | 0 for bursts; 10-60 for sustained |
| Enabled | stops new spawns; existing particles live out their lifetime | use `Clear()` to remove instantly | false on burst emitters |
| Emit(n) | instantly spawns n | default count 16 if omitted | per recipe |
| Lifetime | random min-max per particle; 0 = no emission | **capped at 20 s**; changing it doesn't affect live particles | 0.1-1.5 s gameplay |
| Speed | random initial speed (studs/s) along EmissionDirection | negative reverses; changes don't affect live particles | 0-80 |
| SpreadAngle | X/Y random cone in degrees | 360 on one axis = circle; both = sphere | (0-45) directional, (180,180) radial |
| EmissionDirection | face of the parent part | on an Attachment, rotate the attachment instead | Top |
| Acceleration | world-axis studs/s², applies to live and future particles | global axes, not local | gravity −30 to −60 Y for debris |
| Drag | seconds to lose half the speed (exponential) | negative grows speed | 3-12 for snappy stops |
| VelocityInheritance | fraction of parent part velocity inherited | needs a moving BasePart | 0 (left behind) to 1 (carried) |
| LockedToPart | particles move rigidly with the parent | makes trails of particles impossible | true only for auras/glints on the body |
| Shape / ShapeStyle / ShapeInOut / ShapePartial | Box, Sphere, Cylinder, Disc; Volume or Surface; Outward, Inward, both; partial cone, annulus or dome | **Sphere and Cylinder display wrongly on Attachments; parent to a BasePart** | see [emission shapes](16%20Emission%20shapes%20and%20spatial%20distribution.md) |
| Size | NumberSequence over life, keypoint envelopes randomise per particle | bigger means more fill-rate cost | 0.2-6 studs |
| Squash | non-uniform scale over life; >0 taller and thinner, <0 wider and shorter | stretches texture recognisability | 0 to 3 |
| Transparency | NumberSequence over life with envelopes | fade in and out to stop popping | always ≥3 keys on primary layers |
| Color | ColorSequence over life | with LightEmission >0, darker = more transparent | hero palette |
| LightEmission | 0 normal blend, 1 additive | doesn't light the world; use PointLight | 1 energy, 0 smoke/dust |
| LightInfluence | 0 unaffected by lighting, 1 fully lit | **default 1 via Studio insert, 0 via Instance.new()** | 0 energy, 0.6-1 smoke |
| Brightness | scales emitted light when LightInfluence is 0 | | 1-4 cores |
| Orientation | FacingCamera, FacingCameraWorldUp, VelocityParallel, VelocityPerpendicular | | see [orientation note](19%20Orientation%20and%20Squash%20for%20directional%20particles.md) |
| Rotation / RotSpeed | initial angle range; degrees/s range | very high RotSpeed can alias to "no rotation" | (0,360); (−90,90) |
| ZOffset | render offset toward the camera in studs, size unchanged | negative can hide inside the parent | +0.5 to +2 cores; −1 smoke |
| TimeScale | 0-1 playback speed; 0 freezes | can't exceed 1 | 1, or 0 during hit-stop |
| Flipbook* | layout, framerate (max 30), mode, StartRandom, BlendFrames | low-memory devices disable flipbooks | see [flipbooks](07%20Flipbook%20authoring%20for%20Roblox.md) |
| Texture / TextureContent | image; TextureContent is the Content-type equivalent (asset URIs) | assigning TextureContent updates Texture | own Figma textures |
| WindAffectsDrag | follows Workspace.GlobalWind when Drag > 0 | arena wind may push combat dust | false for combat |
| LocalTransparencyModifier | client-only multiplier, not replicated | | hide effects for a specific client |
| VelocitySpread | **deprecated**; use SpreadAngle | | never |

## Roblox recipe: default starting emitter (copy, then change)
`Rate` 0, `Enabled` false, `LightInfluence` 0 (set explicitly; never rely on the insert default), `LightEmission` 1, `Lifetime` (0.2, 0.35), `Speed` (10, 20), `Drag` 6, `SpreadAngle` (20, 20), `Size` (0, 0.6) → (0.1, 1) → (1, 0.8), `Transparency` (0, 0) → (0.6, 0.4) → (1, 1), `ZOffset` 0.5, `Orientation` FacingCamera, `TimeScale` 1.

## Failure checklist
- Scripts creating emitters with Instance.new() look different from Studio-inserted ones (LightInfluence default differs).
- Rate-driven bursts instead of Emit (timing jitter, spill after disable).
- Sphere or Cylinder shapes on Attachments.
- Lifetime set above 20 expecting longer.
- Using VelocitySpread.

## Sources
- Roblox ParticleEmitter class reference, local import `08 Scripting and APIs/Development Encyclopedia/Official Roblox Reference/Documents/reference/engine/classes/ParticleEmitter.md` (snapshot of creator-docs commit 70a0110); online https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter. All properties above read.
- Roblox particle emitter guide, local import `.../Documents/effects/particle-emitters.md`: 400/100 rate cap, 20 s lifetime cap, attachment shape warning, fill-rate and overdraw notes.

## Evidence limits
The docs snapshot is from 2026-10-17. Re-check the live page before relying on caps. The SMASH ranges are proposals.

## Next test
In Studio, insert one emitter via the Explorer and one via `Instance.new`, then print LightInfluence for both to confirm the default difference.

Related: [Track index](INDEX.md) · [Particle motion controls](17%20Particle%20motion%20controls.md) · [Blending, brightness and render order](18%20Blending%20brightness%20and%20render%20order.md) · [Encyclopedia ParticleEmitter page](../../../08%20Scripting%20and%20APIs/Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ParticleEmitter.md)
