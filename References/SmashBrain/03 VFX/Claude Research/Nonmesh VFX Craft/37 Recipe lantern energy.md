---
title: "Recipe: lantern energy (non-construct)"
tags: [vfx, recipe, lantern, green-lantern, energy, non-mesh]
date: 2026-10-25
---
# Recipe: lantern energy (non-construct)

## Purpose
The energy language around Lantern heroes (Green Lantern, plus yellow, red and other Corps skins): ring charge, energy streams to constructs, construct lock-in flares and dissolve motes, battery charge. **The constructs themselves are the only allowed mesh VFX in SMASH.** This recipe covers the non-mesh energy that surrounds and connects them.

## Mechanism (own words)
Lantern energy is willpower made solid: hard-edged, geometric, emissive, and ring-sourced. The owner's 2026-10-16 "improve VFX" notes for the GL cutscene asked for lock-in flares on construct pieces, dissolve motes, layered impact stacks (burst + shockwave + arc + sparks + ground cracks), and beam ripples. So the energy has clear phases:
1. the ring charges;
2. a stream flows from the ring to the construct's location;
3. the construct locks in with a flare;
4. it acts, with impact stacks;
5. it dissolves into motes.

The shape family is clean lines, rectangles and hard glows, no organic flames.

## Roblox recipe
Corps colour C: GL green 60,255,110 · Sinestro yellow 255,220,40 · Red 255,40,40 · White 240,245,255.

| # | Phase / layer | Settings | Timing |
|---|---|---|---|
| 1 | Ring charge | on the ring socket: T_Core hard square-star, LockedToPart true, Size 0.4 → 1.4, Rate 15, Lifetime 0.2, Brightness 3; inward motes (Sphere r 1.2 Inward, Speed 5, Lifetime 0.22, Size 0.1) | −0.3 → 0 |
| 2 | Ring-to-construct stream | Beam A0 = ring socket, A1 = construct anchor, CurveSize0 2 (arcs out of the fist), Width0 0.5 → Width1 0.9, T_EnergyBand (straight hard-edged bands), TextureSpeed 5, LightEmission 1, FaceCamera true; Width grows 0 → full over 0.06 s, shrinks over 0.12 s | 0 → 0.25 (or sustained while the construct is held) |
| 3 | Lock-in flare | at each construct piece's attach point: T_Core Size (0, 0.5) → (0.1, 3) → (1, 0), Lifetime 0.15, Brightness 4; 4-6 square sparks VelocityParallel Speed 15, Lifetime 0.12 | Emit as each piece snaps in, 0.03 s apart |
| 4 | Construct edge shimmer | 2-4 attachments on construct edges: small square motes, LockedToPart true, Rate 4, Lifetime 0.3, Transparency 0.4 → 1 | while the construct exists |
| 5 | Impact stack | burst (core) + ring ([haymaker](30%20Recipe%20heavy%20haymaker%20shockwave.md) layers 1, 3, 4) + arc (short Beam with curve) + square sparks + ground crack flash (cleared by 0.6 s) in C | on hit |
| 6 | Dissolve motes | Box carrier matching the construct bounds, Volume, Speed 2-4, Acceleration (0, 3, 0), Drag 2, small square motes Size 0.15-0.3, Lifetime 0.5-0.8, Transparency (0, 0) → (1, 1), Color C → white; Emit 25-40 as the construct mesh fades | construct end |
| 7 | Battery charge (cutscene) | battery attachment: vertical Beams from the battery to the ring, Width 0.3, TextureSpeed 6; rising squares (Cylinder Surface, Speed 4, Lifetime 0.6); sky emblem uses Beams forming the symbol outline | as directed |
| 8 | Ambient aura | per the [aura recipe](35%20Recipe%20aura%20without%20outline.md), in C | always (low) |

## Failure checklist
- Non-GL heroes using mesh constructs or a mesh energy body.
- Organic fire-like licks (wrong shape family).
- Constructs popping in with no stream or lock-in flare.
- Constructs vanishing with no dissolve motes.
- Stream texture flowing from construct to ring (A0 must be the ring).
- Ground cracks lingering.

## Sources
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (GL v253 beats and "improve vfx" layers 2026-10-16; GL aura 2026-10-17; non-mesh except GL 2026-10-17), [Green Lantern](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Green%20Lantern.md).
- Roblox Beam reference (curve, TextureSpeed direction), local import.
- [10 League VFX design tips](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips): shape and value hierarchy.

## Evidence limits
An untested original recipe. Corps colour values are proposals. Check the GL note for the current live construct set.

## Next test
Stage a fist construct: charge, stream, lock-in, punch, dissolve. Record at normal speed from the gameplay camera and confirm each phase is visible in order.

Related: [Track index](INDEX.md) · [Energy beam recipe](33%20Recipe%20energy%20beam.md) · [Aura recipe](35%20Recipe%20aura%20without%20outline.md)
