---
title: Recipe - heater shield
tags: [research, claude-campaign, track-o, recipe, shield, captain-america, skins]
date: 2026-10-25
---
# Recipe - heater shield

## Purpose
Build the OG (WWII-era) Captain America striped heater shield, held on the forearm, as the owner asked on 2026-10-25, with an improvement path over the first Skins327 build.

## Mechanism
A heater shield has a flat top edge, sides that curve down to a point, and a convex body. Cap's classic version carries vertical red and white stripes under a blue chief (top band) with white stars. The identity read is: heater outline plus vertical stripes plus blue chief.

The current build (`Blender/Skins327/OGCaptainAmerica/src/build.py`) is good structure: a 90-point outline, a convex steel body, 7 raised stripes split into red and white meshes, a raised blue chief, raised stars, a rolled rim, strap hardware and rivets, mounted on the left arm with a mount matrix (face turned 25° outward, top tipped back 6°). It ships as about seven MeshParts (body, red stripes, white stripes, chief, stars, rim, strap), which is about seven draw calls per player wearing the skin.

## Application to Smash Universe
**Keep**: the outline construction, raised stripes (they catch light and fix the "blank face"), rolled rim, strap and rivets, mount angles if the owner approved the in-game look.

**Improve** (proposals, test before shipping):
1. **Draw calls**: merge body, stripes, chief, stars and rim into one mesh with a palette atlas (steel, red, white, navy, leather cells). Keep raised geometry for the light catch. One or two MeshParts instead of seven ([Palette atlas texturing](37%20Palette%20atlas%20texturing.md)).
2. **Pivot**: put the origin at the strap centre on the back instead of baking the mount into vertices, so the weld offset is readable and adjustable ([Pivots and origins by asset type](16%20Pivots%20and%20origins%20by%20asset%20type.md)).
3. **Value**: stripes and chief at clearly separated values; stars the brightest small spots; rim mid-value steel.
4. **Wear**: a few chips on stripe edges showing steel; roughness variation on the steel rim. Painted lightly in the atlas or a small map.
5. **Hidden base shield**: the skin must hide VibraniumShield116Held (code note already in the manifest).

**Dimensions** (from the build and R6 scale): height about 2.5 studs, width about 1.7 to 1.9 studs, body convexity modest so the arm silhouette stays readable.

**Checks**: front view must show stripes and stars; side view must show the convexity and rim; idle and block poses on the R6 proxy: shield must not hide the face in idle.

## Failure checklist
- [ ] Stripes only painted on a flat face (the original "blank face" issue in another form).
- [ ] Seven separate MeshParts kept without a reason recorded.
- [ ] Mount baked into vertices, so adjusting the angle means rebuilding.
- [ ] Round shield still visible on the OG skin.
- [ ] Star or stripe colours outside the hero palette.

## Sources
- [vault] Blender/Skins327/OGCaptainAmerica/src/build.py lines 75 to 174 (outline, stripes, chief, stars, rim, strap, mount, hide-base-shield note). Read.
- [vault] Owner preferences 2026-10-25 (heater shield only; GL Batman and OG Cap rejected first look, "blank shield face"). Read.
- [vault] Skins327 `_studio_review_20261025` capture names (owner shop screenshot exists). Listed, images not opened for this note.

## Evidence limits
The improvements are untested proposals; the current shield's in-game look after the owner's feedback was not re-inspected for this note.

## Next exercise
Open the owner's review captures in `Blender/Skins327/_studio_review_20261025/`, then build the merged-atlas variant in a copy of build.py and render both versions side by side.

Related: [Track O index](INDEX.md) · [Recipe - round vibranium shield](46%20Recipe%20-%20round%20vibranium%20shield.md) · [Draw calls and batching for props](07%20Draw%20calls%20and%20batching%20for%20props.md) · [Batch 2 skin redesign plans](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/23%20Batch%202%20skin%20redesign%20plans.md)
