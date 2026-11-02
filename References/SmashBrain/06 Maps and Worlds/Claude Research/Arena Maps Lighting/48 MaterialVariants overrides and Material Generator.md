---
title: MaterialVariants, overrides and the Material Generator
tags: [roblox, materials, materialvariant, material-generator, terrain, research, track-n]
date: 2026-10-25
---
# MaterialVariants, overrides and the Material Generator

## Purpose
Use Roblox custom materials (MaterialVariants) and Studio's text-to-material Material Generator for SMASH tiling surfaces (paving, asphalt, sand, marble, deck plating). Avoid the naming and override traps that silently change materials across the whole place.

## Mechanism (own words)
**What a MaterialVariant is**
- A custom material that lives in `MaterialService`. It only works there.
- `BaseMaterial` sets which built-in physics and behaviour it inherits.
- Maps: `ColorMap` (alpha unused), `NormalMap`, `RoughnessMap`, `MetalnessMap`.
- `StudsPerTile` sets scale; larger means bigger and fewer repeats.
- `MaterialPattern` can be Regular or Organic. Organic breaks up repetition.
- Emissive mask, strength and tint are supported.
- `CustomPhysicalProperties` applies only if built with explicit values.

**Applying them**
- Per part: through the Material widget or the part's `MaterialVariant` property, which also sets the base material.
- Parts store the variant **by name** ("adaptive materials"). Renaming a variant breaks existing parts. The upside is that a model moved into another place picks up that place's variant with the same name.
- The docs recommend PascalCase names starting with the base material (GrassWet, GrassDry). Duvall Drive used an `_MV` suffix.

**Overrides**
- **Set Override** makes a variant replace a base material everywhere in the place, including terrain, except parts with an explicit variant.
- Duvall Drive overrode about 10 base materials to get rain-soaked terrain.
- Classic terrain could only use overrides of the 22 built-in materials. Expanded Terrain now allows up to 62 custom terrain materials ([49](49%20Terrain%20Editor%20and%20Expanded%20Terrain.md)).

**TerrainDetail**
- Customises the top, side and bottom faces of terrain for a variant.

**Material Generator** (Window → 3D)
- Type keywords, click Generate, preview on the selected parts.
- Adjust **Studs Per Tile** and the **Organic** toggle.
- Choose a **Base Material** for physics, then **Save & Apply Variant**.
- Prompt tips from the docs:
  - "close up", "top down" or "texture" for close patterns;
  - "simple", "pattern", "symmetrical" or "flat" for clean repeats;
  - a style word ("photorealistic", "cartoon", "hand-drawn");
  - "grayscale" if you want to tint afterwards.

**Performance:** the docs note built-in materials use far less memory than custom textures, so save custom textures for surfaces central to the look.

## Application to Smash Universe
1. **Naming (proposal):** `<Base><Map><Descriptor>`, for example `SlateMetroTerrazzo`, `ConcreteGothamWetAsphalt`, `SandstoneKahndaqPaving`, `MarbleThemysciraWarm`, `MetalWatchtowerDeck`. Prefixing with the map stops a variant meant for one map from leaking into another through adaptive name matching.
2. **No global overrides in the live place without a check.** All maps and the lobby share one place, so overriding `Concrete` for Gotham would change Metropolis and Hall of Justice concrete too. Prefer per-part variants. If an override is needed, list every map that uses that base material first.
3. **Material Generator prompts for SMASH:**
   - Kahndaq: "dusty sandstone paving, worn, sand in cracks, top down, simple, muted beige".
   - Gotham: "wet asphalt with subtle cracks, top down, dark grey, grayscale".
   - Metropolis: "polished terrazzo plaza, cream and grey chips, top down, simple".
   Set StudsPerTile so one repeat is at least 16 studs, and turn Organic on for large floors. Generated results vary per click; screenshot the chosen one into the map note.
4. **Moderation:** generated materials are images too. Reject any with letter-like or logo artefacts.
5. **Blockout grid:** a MaterialVariant called `PlasticBlockoutGrid` at StudsPerTile 8 gives the world-aligned grid the Level Design Book recommends ([17](17%20Layout%20process%20from%20parti%20to%20blockout.md)).
6. **Physics:** pick the Base Material for footstep sound and physics. SMASH heroes don't slide on materials today, so keep CustomPhysicalProperties unset.

## Failure checklist
- [ ] A variant renamed after use, so parts silently revert.
- [ ] A global override changing other maps' materials.
- [ ] A generated texture with letter or logo artefacts.
- [ ] StudsPerTile so small that tiling shows at camera distance.
- [ ] Two variants with the same name from different maps.

## Sources (what was read)
- Roblox, [Materials](https://create.roblox.com/docs/parts/materials): custom materials, overrides, adaptive materials, naming, TerrainDetail.
- Roblox, [Material Generator](https://create.roblox.com/docs/studio/material-generator): read in full.
- Roblox, [MaterialVariant API](https://create.roblox.com/docs/reference/engine/classes/MaterialVariant).
- Roblox, [Materialize the world (Mystery of Duvall Drive)](https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/materialize-the-world): `_MV` suffix, about 10 overrides, terrain limit of 22.
- Roblox, [Design for performance](https://create.roblox.com/docs/performance-optimization/design): built-in vs custom texture memory.
- Vault: [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md) (moderation).

## Evidence limits
- The Material Generator wasn't run in this session.
- The prompt examples are untested.

## Next exercise
Read-only: list every MaterialVariant in MaterialService and every active override. Flag name collisions and overrides that touch more than one map.

Related: [47 SurfaceAppearance PBR](47%20SurfaceAppearance%20PBR%20emissive%20and%20trim%20sheets.md) · [49 Terrain Editor and Expanded Terrain](49%20Terrain%20Editor%20and%20Expanded%20Terrain.md) · [19 Floor readability](19%20Floor%20readability%20under%20a%20looking-down%20camera.md) · [INDEX](INDEX.md)
