---
title: Layered clothing and cages on an R6 game
tags: [research, claude-campaign, track-o, roblox, layered-clothing, cages, avatar]
date: 2026-10-25
---
# Layered clothing and cages on an R6 game

## Purpose
Explain how cage meshes and layered accessories work, what the rules are, and why SMASH (blocky R6 heroes) should mostly not use them. This prevents a helper from reaching for layered clothing as a "better skin" shortcut.

## Mechanism
**Cages** are invisible low-resolution surfaces that let one mesh stretch over another. A render mesh with an `_OuterCage` becomes a `WrapTarget` (something others can wrap onto). A render mesh with `_InnerCage` and `_OuterCage` becomes a `WrapLayer` (something that wraps). Roblox pairs cages by UV coordinates, not position, so any two cages with the same UV layout can wrap even if their shapes differ. That is why a single jacket fits many bodies. The importer creates these objects when "Uses Cages" is on.

**Layered accessory rules** (official):
- Single mesh, 4,000 triangles, watertight.
- Clothing bounds 8 x 8 x 8 studs.
- Skinned to an R15 armature, at most 4 bone influences per vertex.
- Inner cage defines how it sits on the body; outer cage defines how the next layer sits on it. Start with Roblox's caging templates. Never delete cage vertices or edit cage UVs.
- The clothing mesh lives between the inner and outer cage. Keep the outer cage close and evenly spaced, move vertices along normals, keep vertex counts identical to the template. Validation rejects collapsed vertices, missing limbs, an outer cage inside the inner one, and meshes fully outside the outer cage. Protrusions (hoods, shoulder pads, spikes) can be left outside the outer cage on purpose so they don't deform.

Layered clothing is designed for R15 bodies. Roblox has a separate page about layered accessories on non-R15 characters; it was listed in the docs index but not read for this note.

## Application to Smash Universe
- Every SMASH hero is a blocky R6 body (owner, 2026-10-24: same body for female heroes too). R6 has six rigid parts and no skinning, so layered clothing's stretch-and-deform model has nothing to deform onto in the standard setup.
- The approved skin method is the lantern method: Figma classic clothing printed on the body, plus a few rigid MeshParts welded to bones ([Lantern method versus shell method](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/01%20Lantern%20method%20versus%20shell%20method.md)). That is the correct tool. Bulky wrapped shells were rejected on 2026-10-25.
- What does transfer: the caging discipline. "Keep the outer surface close to the body, displace along normals, don't leave gaps" is exactly the discipline that keeps thin rigid panels from looking like armour shells. A belt should sit within about 0.1 to 0.35 stud of the torso, not float.
- If a catalog hair or accessory found for a hero turns out to be a layered item, test it on the R6 RosterWardrobe rig before promising it fits. See [Hair loading and fitting on R6](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/25%20Hair%20loading%20and%20fitting%20on%20R6.md).

## Failure checklist
- [ ] Proposed layered clothing for an R6 skin without testing it on R6.
- [ ] Edited cage UVs or deleted cage vertices.
- [ ] Made a "layered" jacket that is really a bulky shell.
- [ ] Forgot "Uses Cages" when importing caged meshes, so cages import as visible meshes.

## Sources
- [official] Roblox, Cage meshes, https://create.roblox.com/docs/art/modeling/cage-meshes. Read in full: WrapTarget and WrapLayer, UV pairing.
- [official] Roblox, Layered accessory specifications, https://create.roblox.com/docs/avatar/layered-accessories/specifications. Read in full.
- [official] Roblox, Layered accessory caging best practices, https://create.roblox.com/docs/avatar/layered-accessories/caging-best-practices. Read in full: outer cage rules, common validation failures.
- [official] Roblox, Export layered accessories, https://create.roblox.com/docs/avatar/layered-accessories/export. Read: armature and cage object structure, Add Leaf Bones off.

## Evidence limits
Behaviour of layered items on R6 rigs in SMASH was not tested. The non-R15 page was not read.

## Next exercise
Read https://create.roblox.com/docs/characters/appearance (layered accessories on non-R15) and test one catalog layered jacket on the R6 wardrobe rig in a scratch place; record what happens.

Related: [Track O index](INDEX.md) · [Rigid accessory specs for skin pieces](08%20Rigid%20accessory%20specs%20for%20skin%20pieces.md) · [Recipe - lantern-method costume pieces](52%20Recipe%20-%20lantern-method%20costume%20pieces.md) · [Layered versus classic clothing on R6](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/26%20Layered%20versus%20classic%20clothing%20on%20R6.md)
