---
title: Recipe - power rings and lanterns
tags: [research, claude-campaign, track-o, recipe, green-lantern, ring, emissive]
date: 2026-10-25
---
# Recipe - power rings and lanterns

## Purpose
Build Lantern Corps rings and power batteries (lanterns) as physical props, with the correct boundary between the prop, its glow, and Green Lantern's mesh constructs.

## Mechanism
A ring is a band plus a raised bezel holding a flat face with the corps emblem. A power battery is a lantern shape: a base, a barrel with vertical cage bars or panels, a glowing core, a top and a handle. Identity read: the ring's bezel face and emblem silhouette; the lantern's barrel-and-cage outline.

Owner rules that apply: Green Lantern's constructs are mesh (the only mesh-VFX exception); everything else glowing in effects is non-mesh VFX; physical props stay mesh; no text in textures, so the corps emblem is a shape (3D or a clean graphic). The lantern skins (YellowBatman099, Skin089 WhiteLanternSuperman, LanternCorpsSuit115) are the owner's approved style reference (2026-10-25).

## Application to Smash Universe
**Ring** (on a 1-stud arm end, no fingers on R6)
- Band: torus 24 x 8, outer diameter about 0.35 to 0.45 stud; position where a fist would be (the arm end).
- Bezel: short cylinder 24 segments on top; face disc with the emblem as a 2D outline extruded 0.01 to 0.02 stud, or a mask in an emissive map.
- Glow: emissive mask on the emblem face ([Emissive masks versus Neon](43%20Emissive%20masks%20versus%20Neon.md)); any light beam or aura is non-mesh VFX, except constructs for Green Lantern.
- Budget 400 to 900 tris. Weld to the arm.

**Power battery**
- Profile lathe for base and top (32 to 48 segments), barrel cylinder; cage bars by `radial_copies()` of one beveled bar (6 to 8 bars); handle as a tube along an arc.
- Core: inner cylinder with emissive mask, or a Neon inner part if animation is needed.
- Size for cutscenes (charging scenes): about 1.5 to 2 studs tall relative to R6.
- Budget 2,000 to 4,000 tris.

**Colours per corps**: green (GL), yellow (Sinestro), red (Atrocitus), white (White Lantern) and so on, using one greyscale map with TintMask or SurfaceAppearance.Color for the metal and a separate emissive tint per corps.

**Eye lenses** on GL masks sit recessed inside the mask openings (owner 2026-10-24); model the mask with real openings and inset lens geometry, not lenses floating on the surface.

## Failure checklist
- [ ] Ring sized for a real finger; invisible on R6.
- [ ] Emblem printed as letter-like text, or emblem as a texture with stray glyphs.
- [ ] A non-GL hero's energy effect built as a mesh.
- [ ] Cage bars single-sided planes.
- [ ] Lenses sitting on top of the mask.

## Sources
- [vault] Owner preferences 2026-10-17 (non-mesh except GL constructs), 2026-10-24 (GL lenses recessed), 2026-10-25 (lantern skins approved). Read.
- [official] Roblox, PBR textures (emissive mask, tint), https://create.roblox.com/docs/art/modeling/surface-appearance. Read.
- [vault] Blender/props_lib.py (`torus`, `lathe`, `radial_copies`, `tube`). Read signatures.
- Existing lantern work folders exist (`Blender/Lantern230`, `Lantern251`, `Lantern253`, `Lantern327`); not opened for this note.

## Evidence limits
Sizes are proposals; existing lantern and ring meshes were not measured.

## Next exercise
Open the Lantern327 folder and its manifest, record the ring and battery dimensions actually used, and update the sizes above.

Related: [Track O index](INDEX.md) · [Emissive masks versus Neon](43%20Emissive%20masks%20versus%20Neon.md) · [Recipe - 3D emblem plates](51%20Recipe%20-%203D%20emblem%20plates.md) · [Lantern method versus shell method](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/01%20Lantern%20method%20versus%20shell%20method.md)
