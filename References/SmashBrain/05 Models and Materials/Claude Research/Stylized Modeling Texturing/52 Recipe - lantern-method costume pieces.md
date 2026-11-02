---
title: Recipe - lantern-method costume pieces
tags: [research, claude-campaign, track-o, recipe, skins, r6, lantern-method]
date: 2026-10-25
---
# Recipe - lantern-method costume pieces

## Purpose
The modelling side of the owner's approved skin method: thin, few, well-fitted 3D pieces on a slim R6 body that wears a bold Figma-printed suit. Track E covers the design side; this note covers geometry, fit and export.

## Mechanism
Owner rule (2026-10-25): build skins like the lantern skins (YellowBatman099, Skin089 WhiteLanternSuperman, LanternCorpsSuit115): keep the hero's base head pieces (cowl, jaw, hair, cape) and slim blocky R6 body; print a bold flat comic suit as Figma clothing; add only thin fabric panels, belt, boots, gauntlets, ring or emblem and true signature props; do not wrap limbs and torso in bulky armour shells. The 327 shell skins were rejected.

Geometrically, "thin and fitted" means each piece hugs a box face of the R6 part, sits a small fixed distance off it, and stops at clean edges that match seams in the printed clothing.

## Application to Smash Universe
**Fit rules (proposals pending measurement of the lantern skins)**
- Offset from the body surface: 0.02 to 0.05 stud for panels and cuffs, up to 0.1 for belts; never more than about 0.15 except signature props.
- Coverage: a panel covers at most one face (or wraps one band around a limb); no full-limb sleeves.
- Edges: beveled 1 segment so they catch light; end on lines that the Figma clothing also draws (cuff line, boot top, belt line).
- Thickness: 0.03 to 0.06 stud (solidified), never single sheets.

**Piece patterns on the 1 x 2 x 1 limb and 2 x 2 x 1 torso**
| Piece | Geometry |
|---|---|
| Boot top / cuff | A rectangular ring (box with the inside removed) around the limb, 0.3 to 0.6 stud tall, wall 0.04 stud, slight outward flare at the top |
| Gauntlet fins (Batman) | Three small triangular prisms on the outer face of the forearm |
| Belt | Ring around the torso box with pouches ([Recipe - gadgets and utility gear](49%20Recipe%20-%20gadgets%20and%20utility%20gear.md)) |
| Chest emblem | Plate per [Recipe - 3D emblem plates](51%20Recipe%20-%203D%20emblem%20plates.md) |
| Shoulder trim / collar | Thin band along the torso top edge, follows torso (collar logic) |
| Glove top | Flared ring at the arm end |

**Build**: generate each ring from the R6 part's box dimensions in code (box size + 2 x offset), so every piece fits exactly; use `solidify` for thickness and `bevel(1 seg)`. Weld per bone with the offset in the manifest (Skin module convention). Total per skin 2,000 to 6,000 tris, 4 to 8 pieces.

**Colour**: flat colours or a shared palette atlas matching the Figma suit exactly; matte on large dark pieces.

**Review**: front, both 3/4 and side on a fresh RosterWardrobe rig in Studio, next to the lantern reference capture ([lantern previews](../../../../Blender/Skins327/_studio_review_20261025/lantern_style_reference_previews.jpg)). Ask: is any limb wrapped? Does it look like the lantern skins?

## Failure checklist
- [ ] A torso or limb shell (the rejected 327 look).
- [ ] Pieces floating more than about 0.15 stud off the body.
- [ ] Pieces modelled by eye instead of from the R6 box sizes.
- [ ] Edges that don't line up with the printed clothing.
- [ ] Hair modelled (never; catalog hair only).
- [ ] Base head pieces replaced without a request.

## Sources
- [vault] Owner preferences 2026-10-25 skin construction method and rejection notes. Read.
- [vault] E 01 Lantern method versus shell method; E 18 What earns a 3D piece. Read E 18 in full, E 01 index entry.
- [vault] Blender/Skins327/CONTRACT.md (pieces, offsets per R6 bone, Cape133 attribute). Read.

## Evidence limits
Offsets and thicknesses are proposals; the approved lantern pieces have not been measured.

## Next exercise
Measure YellowBatman099's pieces (offset from body, thickness, count) in a read-only Studio pass and write the real numbers into this recipe.

Related: [Track O index](INDEX.md) · [Rigid accessory specs for skin pieces](08%20Rigid%20accessory%20specs%20for%20skin%20pieces.md) · [Recipe - helmets cowls and masks](53%20Recipe%20-%20helmets%20cowls%20and%20masks.md) · [Lantern method versus shell method](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/01%20Lantern%20method%20versus%20shell%20method.md)
