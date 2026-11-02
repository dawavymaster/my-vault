---
title: Reimport and stable mesh names
tags: [research, claude-campaign, track-o, roblox, importer, iteration, naming]
date: 2026-10-25
---
# Reimport and stable mesh names

## Purpose
Use Studio's Reimport to update an asset in place after a Blender fix, instead of importing a new copy, re-applying truth.json, re-welding and creating duplicate asset IDs.

## Mechanism
Reimport (right-click a Model > Reimport > Reimport, or Alt+Shift+R) remembers the source file, preset and upload target from the first import. That memory lives on the local device, keyed by a Reimport ID stored on the Model; file paths are never saved in the place.

How it matches:
- A mesh whose path/name in the 3D file matches a MeshPart path/name in Studio gets its mesh content and transform updated. Other Roblox properties are preserved, including CollisionFidelity and RenderFidelity. If the incoming mesh has no texture, the existing texture stays.
- A new name in the file creates a new MeshPart. A MeshPart missing from the file is left untouched.
- Renaming `Mesh1` to `Mesh2` in Blender creates a new `Mesh2` and leaves `Mesh1` stale.
- Unchanged meshes are detected and not re-uploaded. A known-asset cache reuses IDs for repeated imports within a session.
- "Reimport relative to this" anchors the update on one MeshPart's pivot, for models with custom pivots.

**SurfaceAppearance reimport** picks up all PBR maps in a folder by filename suffix: colour (`color`, `col`, `diffuse`, `albedo`, `base`...), metalness (`metal`, `metallic`, `mtl`...), roughness (`rough`, `rgh`), normal (`normal`, `nor`, `nrm`...), emissive (`emissive`, `glow`, `emit`...). An unrecognised file becomes the colour map.

## Application to Smash Universe
- The pipeline already relies on stable names: code finds MeshParts by name, and object names carry job prefixes (`C189_<Hero>_<Element>`) ([Blender pipeline](../../Production%20Guides/Blender%20pipeline.md)). Reimport rewards exactly this.
- Name textures `<Asset>_Color.png`, `<Asset>_Rough.png`, `<Asset>_Normal.png`, `<Asset>_Metal.png`, `<Asset>_Emissive.png` so reimport and humans both understand them.
- Open question: whether reimport preserves the project's per-MeshPart yaw and truth sizes. It "updates transform properties", which may overwrite the truth.json fix. Test it before relying on it ([Axis and yaw test matrix](14%20Axis%20and%20yaw%20test%20matrix.md)).
- Reimport memory is per device. A helper on a different machine, or a fresh Studio profile, will see the Configure dialog instead.

## Failure checklist
- [ ] Renamed objects in Blender between iterations.
- [ ] Two objects with the same name in different collections.
- [ ] Reimported and assumed truth.json scale and yaw survived, without checking an asymmetric witness piece.
- [ ] Texture files named without recognised suffixes, so maps land in the wrong slot.
- [ ] Imported fresh instead of reimporting, leaving the old asset referenced elsewhere.

## Sources
- [official] Roblox, Reimport, https://create.roblox.com/docs/art/modeling/reimport. Read in full (markdown): matching rules, preserved properties, suffix table, pivot option, device-local memory.
- [vault] 05 Models and Materials/Production Guides/Blender pipeline.md (naming conventions). Read.

## Evidence limits
Reimport has not been used in SMASH as far as the vault records. Interaction with the 100x scale and 180° yaw quirks is unknown.

## Next exercise
In a scratch place: import a two-mesh test FBX, apply truth sizes and yaw, edit one mesh in Blender, reimport, and record whether size, CFrame and yaw survived.

Related: [Track O index](INDEX.md) · [Studio 3D Importer settings](10%20Studio%203D%20Importer%20settings.md) · [Batch export with manifest](70%20Batch%20export%20with%20manifest.md) · [Texture streaming memory and duplicate IDs](06%20Texture%20streaming%20memory%20and%20duplicate%20IDs.md)
