---
title: Reimport — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/reimport.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/reimport.md
license: CC-BY-4.0 prose; MIT code samples
---

# Reimport

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/reimport.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Reimport** allows you to update existing custom models and their textures from an external 3D file. Unlike regular [import](../../studio/importer.md#import-files), which creates brand new instances, the reimport function updates existing objects non-destructively to help support the iterative nature of 3D development.





Along with asset updates, reimport remembers the file and settings used to import the original asset. This means you can easily update an imported asset with a single click or hotkey without going through all the initial import settings. This memory persists across Studio sessions.

## Supported instances

Reimport supports the following entry points in the Explorer. Reimport also supports [packages](../../projects/assets/packages.md), allowing you to reimport batches of asset instances at once.

- [Model](../../reference/engine/classes/Model.md) - The reimport feature scans the container, updating any changed [MeshPart](../../reference/engine/classes/MeshPart.md) and [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) instances and adding newly created ones, while leaving your existing properties unchanged. Reimport replaces meshes based off of mesh names saved in Studio and the external 3D file (see [MeshPart detection](#meshpart-detection)). It replaces images for PBR textures based off of filenames (see [SurfaceAppearance detection](#surfaceappearance-detection)).
- [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) or [Decal](../../reference/engine/classes/Decal.md) (selected directly) - Reimport uploads all texture maps found in the same folder as the selected file in one operation.



Reimport memory is local to your device. A Reimport ID is stored on the [Model](../../reference/engine/classes/Model.md) instance and referenced locally. Keep in mind the following:

- Filepaths are never saved in the place file.
- Reimport supports different reimport paths on different devices for the same instance.
- Reimport supports copy-pasting, saving and loading from `.rbxm`/`.rbxl`, and [Asset Manager](../../projects/assets/manager.md) workflows.




### MeshPart detection

Reimport updates meshes based off of the path and name of the 3D source file, and the path and name of the mesh object in Studio. Reimport only updates the mesh content and transform properties and preserves other Roblox-specific properties, including [CollisionFidelity](../../reference/engine/classes/MeshPart.md) and [RenderFidelity](../../reference/engine/classes/MeshPart.md). If the incoming mesh has no texture assigned, reimport keeps the existing [MeshPart](../../reference/engine/classes/MeshPart.md) texture rather than clearing it.

Reimport relies on matching mesh names between the Studio and the 3D source file:

- If a mesh's `path/name` in the 3D source file **matches** a [MeshPart](../../reference/engine/classes/MeshPart.md) `path/name` in Studio, reimport updates the matching [MeshPart](../../reference/engine/classes/MeshPart.md).
- If a mesh's `path/name` in the 3D source file **doesn't exist** as [MeshPart](../../reference/engine/classes/MeshPart.md) `path/name` in Studio, reimport creates a new [MeshPart](../../reference/engine/classes/MeshPart.md) within the [Model](../../reference/engine/classes/Model.md).
- If a [MeshPart](../../reference/engine/classes/MeshPart.md) `path/name` in Studio **doesn't exist** in the 3D source file, reimport does not modify the [MeshPart](../../reference/engine/classes/MeshPart.md) in Studio.

#### Known asset cache

Studio uses a **known asset cache** which helps detect duplicate imports in the same Studio session. If an imported or reimported asset is detected, Roblox reuses the existing asset ID instead of creating and uploading a new asset.

If you attempt to reimport a single mesh object, but the 3D file contains a larger number of meshes or textures, Roblox only applies a single asset upload for that object.

#### Duplicates

Reimport detects duplicate meshes, and doesn't reupload matching meshes that are the same in both Studio and the 3D source file. In the scenario where a mesh in Blender is renamed from `Mesh1` to `Mesh2`, reimport creates a new [MeshPart](../../reference/engine/classes/MeshPart.md) named `Mesh2` and doesn't apply changes to the original `Mesh1`.

#### Pivot points

In cases where you may want to use the pivot point of the [MeshPart](../../reference/engine/classes/MeshPart.md) and not the [Model](../../reference/engine/classes/Model.md), right-click any [MeshPart](../../reference/engine/classes/MeshPart.md) with reimport information and select **Reimport**&nbsp;⟩ **Reimport relative to this**. Doing so triggers a reimport for the entire model using the pivot point of right-clicked [MeshPart](../../reference/engine/classes/MeshPart.md) as an anchor instead of the [Model](../../reference/engine/classes/Model.md) pivot point. You can use this for models that have custom pivots by reimporting relative to a mesh that has not changed position in the 3D file.

### SurfaceAppearance detection

Reimport can quickly batch update the textures of a model with [PBR textures](surface-appearance.md) based off of the naming convention of the image files.

Reimport detects a set of known suffixes for color, metalness, normal, roughness, and emissive maps. You can find the full list of supported suffixes in the following table:

<table><thead>
  <tr>
    <th>Map Type</th>
    <th>Suffixes</th>
    <th>Example</th>
  </tr></thead>
<tbody>
  <tr>
    <td>[Color](surface-appearance.md#color-albedo)</td>
    <td>`color`, `col`, `diffuse`, `diff`, `albedo`, `alb`, `base`</td>
    <td>`Tree_Color.png`</td>
  </tr>
  <tr>
    <td>[Metalness](surface-appearance.md#metalness)</td>
    <td>`metal`, `metallic`, `metalness`, `mtl`, `met`</td>
    <td>`Tree_Metal.png`</td>
  </tr>
  <tr>
    <td>[Roughness](surface-appearance.md#roughness)</td>
    <td>`rough`, `roughness`, `rgh`</td>
    <td>`Tree_Rough.png`</td>
  </tr>
  <tr>
    <td>[Normal](surface-appearance.md#normal)</td>
    <td>`normal`, `nor`, `nrm`, `nrml`, `norm`</td>
    <td>`Tree_Normal.png`</td>
  </tr>
  <tr>
    <td>[Emissive Mask](surface-appearance.md#emissive-mask)</td>
    <td>`emissive`, `emission`, `emiss`, `emit`, `glow`, `illum`, `selfillum`, `light`, `luminance`, `emissivemask`</td>
    <td>`Tree_Emissive.png`</td>
  </tr>
</tbody>
</table>

When reimporting an asset with a [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) selected, a file dialog displays allowing you to select a new image file to use as a PBR texture. Reimport automatically detects other PBR images in the directory based off of naming and maps them to the [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) object.

Texture files without a recognized material map suffix are accepted as the color map for [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) reimport.

## Reimport models

When you bring an asset into Studio through the [importer](../../studio/importer.md#import-files), reimport automatically stores the filepath, import preset, and upload inventory, so subsequent reimports require no manual setup.

To reimport a configured [Model](../../reference/engine/classes/Model.md):

1. Right-click the [Model](../../reference/engine/classes/Model.md) and select **Reimport** ⟩ **Reimport** from the context menu.

   - Alternatively, when selecting the object, use the reimport hotkey <kbd>Alt</kbd><kbd>Shift</kbd><kbd>R</kbd>.
   - A loading indicator appears after selecting reimport. If there are any issues, an error dialog displays with a **Configure Reimport Settings** button that opens the **Configure** dialog.

If a [Model](../../reference/engine/classes/Model.md) has no saved reimport configuration (for example, a model imported on a different device or before reimport was available), triggering **Reimport** opens the **Configure** dialog instead of starting the reimport. You can also open it directly at any time through **Reimport**&nbsp;⟩ **Configure**. In this dialog, you can set the file path, upload target, and import presets.



Since reimport relies on matching mesh paths/names to update a [Model](../../reference/engine/classes/Model.md) from a 3D file, it’s important to maintain unique naming of meshes and their paths in your external 3D tools. In Studio, you should also maintain the naming/tree structure of the [MeshPart](../../reference/engine/classes/MeshPart.md) objects within your model in order for reimport to update correctly.

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
