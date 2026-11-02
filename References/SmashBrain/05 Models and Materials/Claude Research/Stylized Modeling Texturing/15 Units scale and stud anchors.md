---
title: Units, scale and stud anchors
tags: [research, claude-campaign, track-o, blender, units, scale, r6]
date: 2026-10-25
---
# Units, scale and stud anchors

## Purpose
Keep every SMASH model at the right size by modelling in studs from the start and checking against a few fixed anchors.

## Mechanism
Studio does not convert units. Beyond the Dark's team notes that Studio simply replaces incoming units with studs: 2 metres in the DCC becomes 2 studs. They suggest treating your DCC unit as a stud, and give about 28 cm as the closest real-world size of one stud. Roblox's Blender page recommends Scene Units set to None so Blender's grid reads as raw units.

The project already works this way: 1 Blender unit = 1 stud, an R6 character about 5 studs tall, a storey about 12 studs ([Blender pipeline](../../Production%20Guides/Blender%20pipeline.md)).

**R6 anchors** (classic R6 part sizes; head width measured 2026-10-25 per Track F):
| Part | Size (studs, X x Y x Z) |
|---|---|
| Torso | 2 x 2 x 1 |
| Each arm | 1 x 2 x 1 |
| Each leg | 1 x 2 x 1 |
| Head (visual) | about 1.19 across (mesh), 2 x 1 x 1 part box |
| Total height | about 5 |

Note the blocky body is "realistic" in nothing: a 28 cm stud makes a 1.4 m hero, and a real 40 cm hammer head would look tiny. Stylised props are sized against the body, not against the real world. See [Prop scale on a blocky R6 body](21%20Prop%20scale%20on%20a%20blocky%20R6%20body.md).

## Application to Smash Universe
- Put a proxy R6 rig (six boxes at the sizes above) in every prop and skin `.blend`. The Skins327 kit already renders on an R6 proxy; keep that habit for weapons too.
- Add a 1-stud cube and a 12-stud storey marker in map files.
- Check `obj.dimensions` in a script rather than eyeballing; record dimensions in the manifest, which truth.json uses.
- Apply scale (Ctrl+A) before export so the mesh, not the object transform, carries the size. Unapplied scale also breaks bevel widths and modifier behaviour.

## Failure checklist
- [ ] Modelled at real-world metres, then scaled down by eye.
- [ ] Object scale not applied before export.
- [ ] No R6 proxy in the file, so the hammer was sized in a vacuum.
- [ ] Scene unit scale changed to 0.01 (breaks cameras and modifiers, per Roblox).
- [ ] Dimensions not written to the manifest.

## Sources
- [official] Roblox, Beyond the Dark building architecture, https://create.roblox.com/docs/resources/beyond-the-dark/building-architecture. Read: units imported as studs, 28 cm per stud, 16-stud grid.
- [official] Roblox, Blender, https://create.roblox.com/docs/art/blender. Read: Unit System None, scale alternatives and their drawbacks.
- [vault] Workflows/Blender pipeline.md; F 32 (head measurement). Read.
- [background] R6 part sizes are long-standing Roblox defaults known from prior work, not re-read from a doc page this session.

## Evidence limits
R6 part sizes were not re-verified in Studio for this note except the head measurement cited by Track F.

## Next exercise
Export the six-box R6 proxy as a tiny reusable `.blend` in `Blender/Common/` and reference it from every new job's CONTRACT.md.

Related: [Track O index](INDEX.md) · [Prop scale on a blocky R6 body](21%20Prop%20scale%20on%20a%20blocky%20R6%20body.md) · [Pivots and origins by asset type](16%20Pivots%20and%20origins%20by%20asset%20type.md) · [Proportion ratio checks](60%20Proportion%20ratio%20checks.md)
