---
title: Rigid accessory specs for skin pieces
tags: [research, claude-campaign, track-o, roblox, accessories, ugc, skins]
date: 2026-10-25
---
# Rigid accessory specs for skin pieces

## Purpose
Summarise Roblox's rigid accessory rules and say which of them SMASH should borrow for skin pieces, even though SMASH welds its own MeshParts instead of uploading catalog accessories.

## Mechanism
A rigid accessory is a single mesh that rides on one attachment point and does not deform.
- **Budget**: 4,000 triangles, single mesh, watertight, quads preferred, no 5+ sided faces.
- **Bounds**: each type has a maximum box centred on its attachment. For the Classic (default, about 4.75 studs tall) scale: hat 3 x 4 x 3, face 3 x 2 x 2, neck 3 x 3 x 2, shoulder 3 x 3 x 3 (7 wide on the neck attachment), front 3 x 3 x 3, back 10 x 7 x 4.5 (1.5 front, 3 behind), waist 4 x 3.5 x 7. Rthro Normal and Slender have smaller boxes.
- **Attachments**: at least one, named by type: `HatAttachment`, `HairAttachment`, `FaceFrontAttachment`, `FaceCenterAttachment`, `NeckAttachment`, `BodyFrontAttachment`, `BodyBackAttachment`, `WaistFrontAttachment`, `WaistCenterAttachment`, `WaistBackAttachment`, the shoulder and collar attachments. Shoulder attachments move with the arm; collar attachments don't.
- **Textures**: general specs, 2048 maximum for Marketplace.
- **Validation**: Material Plastic, Transparency 0, VertexColor 1,1,1, nothing extra inside the Accessory. Hats and hair must sit on the head surface, not float.
- **Export**: FBX with Path Mode Copy, Embed Textures, Apply Scalings FBX Unit Scale; apply or delete modifiers first. Then the Accessory Fitting Tool converts the Model into an Accessory.

## Application to Smash Universe
SMASH skin pieces are MeshParts with per-bone offsets, welded by the skin module, not catalog accessories (Skins327 contract). The useful borrowings are:
- **The 4k ceiling** per piece, which is much tighter than the house 10k and keeps a 12-player match cheap.
- **The Classic bounding boxes** as a sanity limit for how far a piece may stick out from a 1 x 2 x 1 R6 limb or 2 x 2 x 1 torso. A back piece larger than 10 x 7 x 4.5 is outside what Roblox itself allows on a classic avatar; a cape or wings that big will clip the camera in tight arenas.
- **Shoulder versus collar logic**: pauldrons follow the arm (weld to the arm), collars and capes follow the torso.
- **Attachment names** if a piece ever ships as a catalog-style accessory, or if the team uses Roblox's attachment system for hats.

Hair is never modelled; real catalog hair is used (owner, 2026-10-24 and 2026-10-25). The hair bounding box above is only useful for checking whether a catalog hair will clash with a cowl. See [Catalog hair selection guide](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/24%20Catalog%20hair%20selection%20guide.md).

## Failure checklist
- [ ] A skin piece over 4k tris with no reason.
- [ ] A pauldron welded to the torso, so it floats when the arm swings.
- [ ] A back piece larger than the classic back box.
- [ ] Modifiers not applied before export.
- [ ] Assumed SMASH pieces are validated by Roblox the way UGC is. They aren't; nobody will catch mistakes except our checks.

## Sources
- [official] Roblox, Rigid accessory specifications, https://create.roblox.com/docs/avatar/rigid-accessories/specifications. Read in full: all bounding tables, attachment names, validation.
- [official] Roblox, Export rigid accessories, https://create.roblox.com/docs/avatar/rigid-accessories/export. Read: Blender and Maya export steps.
- [vault] Blender/Skins327/CONTRACT.md (skin piece structure, per-bone offsets). Read.

## Evidence limits
SMASH uses R6 with classic proportions; the classic boxes are the closest official reference but were written for accessories, not welded pieces.

## Next exercise
Measure the bounding boxes of the approved lantern-style pieces (YellowBatman099, Skin089, LanternCorpsSuit115) in a read-only Studio pass and compare with the classic boxes.

Related: [Track O index](INDEX.md) · [Recipe - lantern-method costume pieces](52%20Recipe%20-%20lantern-method%20costume%20pieces.md) · [Layered clothing and cages on an R6 game](09%20Layered%20clothing%20and%20cages%20on%20an%20R6%20game.md) · [What earns a 3D piece](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/18%20What%20earns%20a%203D%20piece.md)
