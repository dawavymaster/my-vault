---
title: Recipe - helmets, cowls and masks
tags: [research, claude-campaign, track-o, recipe, head, cowl, helmet, r6]
date: 2026-10-25
---
# Recipe - helmets, cowls and masks

## Purpose
Build head pieces (Batman cowl, Thor's winged helm, Cap's WWII helmet, GL domino mask, Magneto's helmet) that fit the R6 head, work with catalog hair, and change the head silhouette the way the hero needs.

## Mechanism
Head pieces are the biggest identity lever after colour: Track E lists "changes the head silhouette" as a reason a piece earns 3D. The R6 head is a rounded shape about 1.19 studs across inside a 2 x 1 x 1 part box. Roblox's classic accessory bounds give a hat box of 3 x 4 x 3 studs and a face box of 3 x 2 x 2; staying well inside them keeps camera clipping and avatar scale sane.

Hair is always a real catalog item (owner, 2026-10-24 and 2026-10-25; quality hairs, UGC allowed). So a helmet must either leave room for hair or replace it visibly (full cowls hide hair).

## Application to Smash Universe
**Fit**: model on an exact copy of the R6 head mesh (export it once from Studio or match its rounded-box shape). Offset 0.02 to 0.06 stud from the head surface; masks hug tighter (0.01 to 0.02).

**Cowl (Batman)**: shell over the head top and back, open lower face; ears as two tapered prisms (length tuned to the version); brow ridge folded down over the eyes; jaw line ends where the printed face skin begins. Smooth shading, 24+ segment curvature, no facets. Matte black.

**Winged helm (Thor)**: dome cap (UV sphere half, 32 segments), rim band, two wings as thin beveled feather-shaped plates (solidify 0.04) angled back. Wings are silhouette elements: check at gameplay distance and with RenderFidelity Precise if they thin out. Leave the catalog hair visible below the rim.

**WWII helmet (OG Cap)**: owner's reference shows a plain helmet with no letter (build.py comment). Simple dome + brim; goggles as two short cylinders on a strap band.

**Domino mask (GL)**: thin plate following the face front curvature with real eye openings; white lenses inset inside the openings (owner 2026-10-24); mask thickness 0.02 to 0.03.

**Steps**: blockout on the head proxy, silhouette check front and side against reference; then shells via solidify; bevel open edges 1 segment; weld to Head bone; manifest offset.

**Budget**: 800 to 4,000 tris. RenderFidelity Precise (always near camera in cutscenes).

## Failure checklist
- [ ] Hair modelled into the helmet (forbidden; use catalog hair).
- [ ] Helmet clipping the catalog hair, untested on the actual hair.
- [ ] Lenses floating on the mask surface.
- [ ] Faceted dome (too few segments).
- [ ] Cowl ears or helm wings exceeding the classic hat box.
- [ ] Base head pieces replaced when the skin should keep them (lantern method).

## Sources
- [vault] Owner preferences (hair rules 2026-10-24/25; GL lens rule 2026-10-24; lantern method keeps base head pieces 2026-10-25). Read.
- [vault] Blender/Skins327/OGCaptainAmerica/src/build.py line 2 (helmet plain, no letter). Read.
- [official] Roblox, Rigid accessory specifications (classic hat and face boxes), https://create.roblox.com/docs/avatar/rigid-accessories/specifications. Read.
- [vault] E 18 What earns a 3D piece; F 32 (head 1.19 studs). Read.

## Evidence limits
Offsets are proposals. Exporting the R6 head mesh from Studio was not attempted here.

## Next exercise
Export the R6 head as glTF from Studio (beta glTF export, own asset) or rebuild it from measurements, and save it in `Blender/Common/` as the fit proxy.

Related: [Track O index](INDEX.md) · [Recipe - lantern-method costume pieces](52%20Recipe%20-%20lantern-method%20costume%20pieces.md) · [Hair loading and fitting on R6](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/25%20Hair%20loading%20and%20fitting%20on%20R6.md) · [Rigid accessory specs for skin pieces](08%20Rigid%20accessory%20specs%20for%20skin%20pieces.md)
