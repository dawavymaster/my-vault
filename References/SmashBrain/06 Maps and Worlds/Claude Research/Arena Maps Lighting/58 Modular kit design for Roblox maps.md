---
title: Modular kit design for Roblox maps
tags: [maps, modular, kits, blender, pipeline, research, track-n]
date: 2026-10-25
---
# Modular kit design for Roblox maps

## Purpose
Design reusable building kits for SMASH maps (deco facades, Gotham brick, Kahndaq sandstone, Watchtower panels). New districts and map variants then come from snapping pieces together instead of modelling every building from scratch, while staying cheap through instancing.

## Mechanism (own words)
**What a kit is (Joel Burgess, Skyrim and Fallout)**
- A **system**, not a pile of meshes. A four-piece pipe kit yields endless configurations.
- Kits let 2 kit artists support 8 level designers: 7 kits built 400+ dungeon cells in about 2.5 years.
- Fix uniform door frames and a minimum width early.
- Reach a "functional-but-ugly" kit fast, so design can start while art direction catches up.

**Building and testing a kit (the Level Design Book's modular page)**
- Common modules: floor, ceiling, wall, single and double doorway, window, corner, platform, glue, flange and arch, shell.
- Keep each piece inside its footprint.
- Agree on naming.
- Stress tests:
  - **loopback**: halls that loop back on themselves;
  - **stack**: floors with real thickness;
  - **gap**: glue pieces for off-angle joins.
- Make variants only after the basic pieces work. Texture variants are cheap because geometry doesn't need re-testing.

**Roblox specifics**
- Modular assets need **consistent pivot locations** so they snap at fixed increments. The default centre pivot causes half-stud overlaps once a piece is rotated.
- The Modern City kit uses a 7.5-stud minimum with lengths in multiples of 7.5, pivots at the forward-most lower corner, and snapping set to match.
- The laser-tag kit uses 5-stud snapping, 5-stud minimum sizes, and one trim sheet across all modules.
- Customise with custom materials, swapped SurfaceAppearance trims with tint, grunge decals to break tiling, and decorative props (fire escapes, AC units, balconies).
- Check from many angles for clashing geometry, which usually means a bad pivot.

## Application to Smash Universe
SMASH today builds landmark buildings uniquely in headless Blender (`Blender/Metro186/*`), with `CityFill/` as a kit-fill builder and `truth.json` for sizes.

**Kit proposal per city:**

| Kit | Grid | Core modules | Trim sheet |
|---|---|---|---|
| Metro Deco | 8 studs (doors 8×12 from [03](03%20Building%20metrics%20for%20SMASH%20arenas.md)) | wall 8×12, wall 16×12, corner, setback cap, deco band, window bay, shopfront, doorway, roof parapet, fin | limestone + bronze |
| Gotham Brick | 8 | brick wall, iron fire escape, arched window, gargoyle corner, alley door, roof water tank (prop) | brick + iron |
| Kahndaq Sandstone | 8 | mud-brick wall, flat-roof parapet, arch doorway, souk shade frame, stair flight, two-exit house core | sandstone + timber |
| Orbital Panel | 8 | deck panel, rail, bulkhead, window ring segment (radial, angle-based) | white panel + metal |

**Rules:**
1. **Pivot at the bottom-front-left corner, sizes in multiples of 8.** Blender export sets the object origin there, and Studio snaps at 8. Document it in each job's `BRIEF.md`.
2. **Export each module once at the origin** and place copies in Studio from a layout JSON, which preserves instancing ([51](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md)). Landmark buildings stay unique.
3. **Run the stress tests** (loopback, stack, gap) in a scratch place before a builder uses the kit for a district.
4. **Collision proxies come per module** (one box or a few boxes), so assembled buildings get honest collision automatically ([54](54%20Part%20settings%20collision%20fidelity%20and%20query%20flags.md)).
5. **Variation through trims, tints and props,** not new geometry ([59](59%20Fighting%20art%20fatigue%20and%20kit-bashing.md)).
6. Keep each module under the existing 10k-triangle rule. Most should be well under 2k.

## Failure checklist
- [ ] Inconsistent pivots between modules.
- [ ] A module size that isn't a grid multiple.
- [ ] Every building baked as a unique world-position mesh.
- [ ] Variants made before the base kit passes stress tests.
- [ ] No collision proxy per module.
- [ ] Doorways in the kit differing from the game-wide frame.

## Sources (what was read)
- Joel Burgess, [Skyrim's Modular Approach to Level Design (GDC 2013 write-up)](http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html): read the first half (benefits, drawbacks, art fatigue, team ratios, kit setup).
- The Level Design Book, [Modular kit design](https://book.leveldesignbook.com/process/blockout/metrics/modular): read in full.
- Roblox, [Assemble modular environments](https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments): read the pivots, snapping, customisation and repetition sections.
- Roblox, [Develop polished assets](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/develop-polished-assets): modular kits and props.
- Vault: [Metropolis](../../SMASH%20Maps/Metropolis.md) (Blender builder folders), [Reusable world kits with controlled local variation](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Reusable%20world%20kits%20with%20controlled%20local%20variation.md).

## Evidence limits
- No SMASH kit exists in this form. The grid of 8 is a proposal tied to the note 03 metrics.

## Next exercise
Define the Metro Deco kit module list with exact sizes and pivots as a `KIT.md` draft for the Blender builder, without building it yet.

Related: [59 Fighting art fatigue and kit-bashing](59%20Fighting%20art%20fatigue%20and%20kit-bashing.md) · [61 Packages as the map asset backbone](61%20Packages%20as%20the%20map%20asset%20backbone.md) · [03 Building metrics](03%20Building%20metrics%20for%20SMASH%20arenas.md) · [INDEX](INDEX.md)
