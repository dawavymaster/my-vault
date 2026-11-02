---
title: Hair loading and fitting on R6
tags: [hair, accessories, technical, roblox, r6]
date: 2026-10-25
---
# Hair loading and fitting on R6

## Purpose
The technical side of using catalog hair in skins: how it gets into the game, attaches, and what breaks on R6.

## Mechanism
- **Loading**: Roblox docs state that benign asset types such as shirts, pants and avatar accessories are loadable from any game because they are public; `InsertService:LoadAsset(id)` returns a Model containing the Accessory. The LoadAsset capability is listed as "LoadOwnedAsset" in the API page, so behaviour should be confirmed in a test.
- **Alternative**: `HumanoidDescription:SetAccessories(...)` with entries (`AssetId`, `AccessoryType`, `Order`, `IsLayered`) then `Humanoid:ApplyDescription`. Fine for whole avatars; for our template-based skins, a pre-inserted Accessory stored in `ServerStorage` templates is simpler and avoids runtime loads.
- **Attachment**: rigid hair carries a `HairAttachment` in its Handle; the R6 Head also has `HairAttachment`, and `Humanoid:AddAccessory` welds them.
- **Body scale**: rigid accessories are authored for Classic, Normal (Rthro) or Slender scales; hair built for Rthro may sit too small or deep on the blocky head.
- **Layered** accessories require an R15 armature with cages; R6 support is not documented in what was read; treat layered hair as unsupported on our R6 bodies until tested.

## Application to SMASH
- Store chosen hairs as Accessories inside each skin template (`ServerStorage.SkinTemplates*/<id>`), inserted once during an authorised Studio session, so runtime does not depend on the catalog.
- Fit check: Handle size relative to the R6 head (2 x 1 x 1 studs), offset via the Handle's `HairAttachment` position if it floats; never scale meshes in a way that distorts strands.
- With headwear: Thor's winged helm and Cap's helmet must layer over the hair; adjust the helmet, not the hair, where possible.

## Failure checklist
- [ ] Hair loaded at runtime from the catalog each spawn (latency, failure if deleted).
- [ ] Hair floating above or sunk into the blocky head.
- [ ] Layered accessory used on R6 without a test.
- [ ] Accessory contains scripts or extra parts (unsafe; also against marketplace specs).
- [ ] Hair clipping through cowl/helm.

## Sources
- InsertService reference, https://create.roblox.com/docs/reference/engine/classes/InsertService (read: LoadOwnedAsset capability; search excerpt: accessories public/loadable). Official.
- HumanoidDescription reference, https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription (read: SetAccessories entries incl. IsLayered). Official.
- Rigid accessory specs, https://create.roblox.com/docs/avatar/rigid-accessories/specifications (attachments, body scales, no extra objects). Official.
- Layered clothing specs, https://create.roblox.com/docs/art/accessories/clothing-specifications (R15 armature, cages). Official.

## Evidence limits
No Studio test in this research pass (Studio is out of scope). R6 behaviour of layered accessories is unverified.

## Next exercise
In an authorised session, insert one shortlisted Superman hair into a private test R6 rig and record offset, fit and screenshots.

Related: [INDEX](INDEX.md) · [Catalog hair selection guide](24%20Catalog%20hair%20selection%20guide.md) · [Layered versus classic clothing](26%20Layered%20versus%20classic%20clothing%20on%20R6.md)
