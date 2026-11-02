---
title: Batch 2 skin redesign plans (worked briefs)
tags: [skins, plans, batch2, superman, batman, captain-america, thor]
date: 2026-10-25
---
# Batch 2 skin redesign plans

## Purpose
Worked application of this track to the five 2026-10-25 skins, written as condensed [briefs](02%20Skin%20design%20brief%20template.md). Plans only; nothing was built or changed in the game.

## Reference packet opened (this session)
- `05 Models and Materials/References/skins-batch2-20261025/GreenLanternBatman.png`: black cowl and cape, green torso with sculpted abs, a glowing green lantern-symbol **collar ring** around the neck, black gloves/boots, grey utility belt, huge ragged cape with green rim light.
- `.../OGCaptainAmerica.png`: blue helmet, navy top with white star, red/white vertical stripes, white sleeves, brown leather harness and belt with pouches, olive trousers, brown boots, brown glove, thigh holster, striped heater shield with two stars.
- `.../SupermanPrime.png`: all-gold body drawn with **heavy black ink shadows**, oval chest emblem, flame hair, gold glints.
- `.../KingdomComeSuperman.png`: painted look, blue suit, angular black-and-red S on red, black belt with gold oval buckle, slicked black hair, darker lower body.
- `.../OGThor.png`: black chest plate with six light-blue discs, yellow belt, bare muscular arms with red wristbands, blue trunks, flared black boot cuffs, yellow/black striped boots, winged helm, long blond hair, red cape, hammer.
Current captures compared: `Blender/Lantern327/_play_checks/thor_cap_glbat_prime_kc.jpg`, `Blender/Skins327/_studio_review_20261025/*`.

## Key lesson from the references
**Superman-Prime's reference is not "all yellow": it is gold with black ink shadow shapes.** The value structure comes from the ink. The current Prime capture lost that and became one yellow mass. Likewise GL Batman's reference has a green collar *ring* (an emblem) - the rejected build turned it into a pale cyan collar shell. Read references for value structure, not only hue.

## Plans
### Green Lantern Batman
- Keep base cowl, cape (ragged hem, green rim as a thin printed/edge strip, glow via non-mesh VFX only if needed), belt.
- Shirt: black body, green torso field (front + sides) with cel-shaded abs and pec in darker green; black sleeves with glove cuffs; ink edge around the field.
- 3D: thin lantern-symbol collar ring (green, emissive-looking via colour, not cyan), ring on right hand, grey belt with pouches. No arm or shoulder shells.
- Value: dark 65%, mid green 30%, light (emblem, lenses) 5%.
### OG Captain America
- Keep helmet/cowl and goggles; **only the striped heater shield** (round shield hidden) per owner.
- Shirt: navy upper with white star on the chest, red/white stripes below, **white sleeves printed** (no rolled-sleeve shells), brown glove cuffs printed.
- Pants: olive canvas with stitched seams and printed pocket flaps; brown boots printed on the lower leg faces only.
- 3D: harness straps (thin), belt + pouches, thigh holster, heater shield.
### Superman-Prime
- Shirt/Pants: gold metal rendering with **bold dark-amber/near-black ink shadow shapes** following the reference (under pecs, sides of torso, inner legs), white-hot highlights at the chest.
- 3D: oval emblem plate with the yin-yang-like S as geometry (no letter), gold belt oval, cape.
- VFX: non-mesh glints and occasional glare; catalog hair in a light blond, fire hair only if an acceptable catalog hair exists (else plain slicked blond, note the gap).
### Kingdom Come Superman
- Shirt: mid-dark blue with a red chest field and black angular S shapes as a **3D plate**; darker blue on the lower torso (painted-style value gradient).
- Pants: blue, black belt with a gold oval buckle (3D buckle), red boots per reference/base.
- Hair: catalog slicked-back black hair; grey temples if a catalog option exists.
### OG Thor
- Shirt: black torso; discs as thin 3D plates or printed light-blue circles with highlight crescents; **bare arms printed skin tone with muscle shading** and red wristbands.
- Pants: blue trunks on upper legs, black flared boot cuff (small 3D ring allowed), yellow/black stripes wrapping the lower leg faces (aligned bands!).
- Keep winged helm, catalog long blond hair, cape, hammer.
- Value fix vs current capture: tone boot stripes so they are not the loudest area (darker yellow), keep discs brightest.

## Failure checklist
- [ ] Any plan item adds a limb/torso shell.
- [ ] Prime without dark ink shapes.
- [ ] GL Batman collar not green / not a ring.
- [ ] OG Cap shows the round shield.
- [ ] Letters anywhere (Cap helmet A, S emblems) printed.
- [ ] Hair not from the catalog.

## Sources
- Owner references and notes listed above (opened this session).
- Track notes 01-22 in this folder for methods.

## Evidence limits
Plans are untested; colour choices need Studio capture review. Fire hair availability in the catalog is unknown.

## Next exercise
Turn the GL Batman plan into flats in Figma and run the [test protocol](17%20Readability%20at%20distance%20test%20protocol.md).

Related: [INDEX](INDEX.md) · [Skins batch 2 references](../../../91%20Shared%20References/Reference%20Collections/Skins%20batch%202%20references.md) · [Skins as variations](22%20Skins%20as%20variations%20of%20a%20hero.md) · [Catalog hair selection guide](24%20Catalog%20hair%20selection%20guide.md)
