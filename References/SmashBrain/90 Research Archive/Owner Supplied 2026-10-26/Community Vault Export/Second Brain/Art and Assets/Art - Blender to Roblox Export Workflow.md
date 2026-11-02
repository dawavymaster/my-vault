> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, art-assets, guide]
created: 2026-10-23
---
# Art - Blender to Roblox Export Workflow

**Use this for:** getting a Blender model into Studio as a `MeshPart` at the right size and facing the right way.

Back to [[Art and Assets Home]] · Related: Skill - Blender and Model Making · lesson_blender_to_studio_import · Video - RoBuilder Blender Is Easier Than You Think

## Before you export (model checks)
- **Triangle budget:** one mesh can't go over **20,000 triangles**. Avatar items have their own, separate budgets.
- **Watertight:** no exposed holes or backfaces. **No N-gons:** use quads where you can. **Volume:** meshes can't be 0 thickness.
- **One material per mesh** (a mesh can only have one material assigned).
- Rigged models: bones need scale `1,1,1` and rotation `0,0,0`, root bone at `0,0,0`, **4 bone influences per vertex at most**, and no weights on the Root bone.
- Only **one animation track** can be exported with a mesh. Export each extra animation separately.

## Blender scene setup (do once per file)
1. Properties editor → **Scene** tab → **Units**.
2. **Unit System = None**, **Rotation = Degrees**. (Blender's manual says "None" means the same as Metric, just without unit names.)

## FBX export settings (File → Export → FBX)
1. **Include:** turn on **Limit to Selected Objects** (the Blender manual calls it "Selected Objects").
2. **Path Mode = Copy**, then turn on the **Embed Textures** toggle next to it.
3. **Transform → Apply Scalings = FBX Unit Scale.** Leave every other scale value at the default `1.0`. This is what Roblox recommends.
4. **Forward / Up:** Roblox's Blender page says **Z Forward** and **Y Up**.
5. **Armature:** turn **Add Leaf Bones** off.
6. Turn **Bake Animation** off, unless you're exporting keyframes (a walk cycle, facial animation).

> [!warning] Scale fallbacks (only if FBX Unit Scale still imports wrong)
> - Export **Transform → Scale = 0.01**. If you bring the file back into Blender, it will come in tiny.
> - Or set **Scene → Units → Unit Scale = 0.01**. Roblox warns this can cause camera and modifier problems in Blender.
> - **glTF (.gltf/.glb) doesn't need these scaling fixes** (Roblox docs).

## Import into Studio (File → Import, the 3D Importer)
1. Choose the `.fbx`, `.obj` or `.gltf`. The **Import Preview** window opens.
2. **File General:** turn on **Import Only as a Model** if there are several objects, and **Upload to Roblox** if you want an asset ID. Set **Creator** to Me or the group that owns the game. Turn on **Insert Using Scene Position**.
3. **File Transform:** **World Forward = Front**, **World Up = Top**.
4. **File Geometry:** **Scale Unit = Stud**.
5. Click **Import**. The Importer flags errors and rejects broken meshes.

**Name suffixes the Importer converts:** `_Att` → `Attachment`, `_OuterCage` → `WrapTarget`, `_InnerCage` + `_OuterCage` → `WrapLayer`.

## After import
- Set `RenderFidelity` and `CollisionFidelity` (see [[Art - Asset Optimization]]).
- Add PBR maps with a `SurfaceAppearance` (see [[Art - UV Unwrapping and PBR Texturing]]).

## Notes and things I couldn't verify
- **Axis mismatch:** the Blender manual says Blender itself uses Y Forward, Z Up, and gives "-Z Forward, Y Up" as the usual setting for Y-up apps. Roblox's page says "Z Forward / Y Up". Test both on a simple cube if your model comes in facing backwards.
- In the **Blender 5.2** manual, the FBX exporter options are on the **"FBX (Legacy)"** page, and the new FBX page only covers import. Menu labels may be slightly different in your Blender version. The values for "Apply Scalings" (for example "FBX Unit Scale") are only listed in the Roblox docs, not the Blender manual.

## Sources (checked 2026-10-23)
- https://create.roblox.com/docs/art/modeling/specifications
- https://create.roblox.com/docs/art/modeling/export-requirements
- https://create.roblox.com/docs/art/blender
- https://create.roblox.com/docs/parts/meshes
- https://docs.blender.org/manual/en/latest/files/import_export/fbx_legacy.html
- https://docs.blender.org/manual/en/latest/scene_layout/scene/properties.html
