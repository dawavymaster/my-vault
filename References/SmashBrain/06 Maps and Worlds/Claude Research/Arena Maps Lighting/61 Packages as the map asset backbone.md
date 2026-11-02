---
title: Packages as the map asset backbone
tags: [roblox, packages, pipeline, performance, maps, research, track-n]
date: 2026-10-25
---
# Packages as the map asset backbone

## Purpose
Use Roblox Packages so that SMASH's repeated map assets (kit modules, trim SurfaceAppearances, lamps, collision proxies) are one versioned source with one asset ID. That avoids duplicate-ID performance loss and lets fixes roll out everywhere at once.

## Mechanism (own words)
**What a package is (Roblox docs)**
- Any single object, or one parent with its children, converted into a reusable asset. Wrap single objects in a Model first.
- All copies can be **mass-updated** or set to **auto-update** when a new version is published.
- Edit and Use permissions can be shared.
- Full version history, comparison and restore.
- **Don't delete or move the `PackageLink`**; that turns the copy back into a normal object.
- Modifying a copy disables its auto-update until you publish or revert.
- Root-node name, position and rotation changes don't count as modifications.
- **Attributes at the root** become default configurations; copies can override them, and scripts read them.
- **Nested packages** are allowed. Publish the nested one before its parent.
- Scripts inside unmodified packages are read-only until unlocked.

**Why it matters for performance**
- The environmental-art optimise chapter and the performance guide both recommend packages: each re-import of an identical mesh or texture otherwise creates a new asset ID that the engine treats as unique, which breaks instancing and adds memory.
- When simplifying geometry later, update the package rather than importing a new asset.

**Duvall Drive's use**
- Packaged SurfaceAppearances (one metal look updated everywhere).
- Whole rooms as packages with auto-update.
- A separate asset-storage place whose package edits flowed into the game.
- Version restores saved hours.

## Application to Smash Universe
SMASH's large world lives in one place file, the owner does saves and publishing, and helpers edit in Studio with backups (`ServerStorage.UltimateBackups`).

**Package plan (proposal):**
1. **Package these:**
   - each kit module (with its collision proxy as a child);
   - each trim SurfaceAppearance;
   - each repeated prop (lamp, bench, brazier, palm);
   - each map's `LightingPreset` ModuleScript ([69](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md)).
2. **Don't package unique landmarks** unless they're reused in the lobby dioramas. The Hall of Justice holds a `Diorama_EgyptianVillage`, and a packaged landmark would keep the diorama in sync automatically.
3. **Root attributes for variation:** a lamp package with `LightColor` and `Brightness` attributes, read by one script, so copies vary without "modifying" the package.
4. **Auto-update with care.** Auto-update applies changes live in the place the next time it's opened. Since the owner controls publishing, auto-updates should be announced in the session report.
5. **Ownership:** create packages under the game's owner account or group so the owner keeps control. Don't use helper accounts.
6. **Backups still apply.** Package version history is an extra safety net, not a replacement for the vault's backup rule for scripts.
7. **Moderation:** packaged textures are uploaded assets and follow the same text rules.

## Failure checklist
- [ ] The same prop re-imported per map instead of packaged.
- [ ] PackageLink deleted by accident, breaking updates.
- [ ] Copies modified locally, so auto-update silently stops.
- [ ] Packages owned by a helper account.
- [ ] Auto-update changes not reported to the owner.
- [ ] A nested package published in the wrong order.

## Sources (what was read)
- Roblox, [Packages](https://create.roblox.com/docs/projects/assets/packages): create, insert, modify, configurations, nested packages, package scripts.
- Roblox, [Optimize your experience](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/optimize-your-experience): duplicate textures, updating packages.
- Roblox, [Design for performance](https://create.roblox.com/docs/performance-optimization/design): packages against duplicate IDs.
- Roblox, [Construct the house (Mystery of Duvall Drive)](https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/construct-the-house): the "Utilize packages" section.
- Vault: [Hall of Justice anchors](../../SMASH%20Maps/Hall%20of%20Justice%20anchors.md), [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md).

## Evidence limits
- Whether SMASH uses packages today wasn't checked.
- The auto-update interaction with the owner-only publishing workflow needs owner input.

## Next exercise
Read-only: count PackageLink instances in the place per map, and list the five most-repeated mesh names that aren't packaged.

Related: [51 Draw calls and instancing](51%20Draw%20calls%20and%20instancing%20for%20map%20kits.md) · [58 Modular kit design](58%20Modular%20kit%20design%20for%20Roblox%20maps.md) · [47 SurfaceAppearance PBR](47%20SurfaceAppearance%20PBR%20emissive%20and%20trim%20sheets.md) · [INDEX](INDEX.md)
