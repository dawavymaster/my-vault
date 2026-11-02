---
title: Makeup specifications — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/makeup/specifications.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/makeup/specifications.md
license: CC-BY-4.0 prose; MIT code samples
---

# Makeup specifications

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/makeup/specifications.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Makeup requires a specific set of components and configuration standards to ensure it displays properly on avatar faces of all shapes and sizes. Before you start the export process, verify that your makeup meets the following specifications and guidelines for proper Studio compatibility.

When you're ready to export your makeup, reference all [export setting requirements](reassign-textures.md) for Blender and Maya.



<AlertTitle>For other types of 3D models:</AlertTitle>
<ul>
<li>[General mesh](../../art/modeling/specifications.md) specifications.</li>
<li>[Rigid accessory](../rigid-accessories/specifications.md) specifications.</li>
<li>[Layered accessory](../layered-accessories/specifications.md) specifications.</li>
</ul>



## General

If you are following the best practice [creation process](index.md#creation-process), ensure that your template file submission includes the following objects that are correctly configured and named in their respective third-party modeling software:

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Blender-Datamodel.png)

- A **head mesh object** and associated **cage mesh object**.
  - These two objects must include the prefix "TransferTarget_" in their name.
- **TransferTexture mesh objects** for each region: `Eyes`, `Face`, `Lips`.
  - These three objects must follow the following naming conventions.
    - `TransferTexture_Eyes_01`
    - `TransferTexture_Lips_01`
    - `TransferTexture_Face_01`
    - Any for multiple regions, increment the affix number: `TransferTexture_Face_02`
- Optional [eyebrows and eyelashes](#eyebrows-and-eyelashes).



The [provided Roblox makeup template head](https://github.com/Roblox/avatar/tree/main/Makeup) should already be properly configured with the correct objects and naming conventions. To prevent issues with import, avoid renaming or deleting the data model of the template head when creating your own makeup.



## Decals and textures

All accessory textures must meet Roblox's [texture specifications](../../art/modeling/texture-specifications.md), but makeup textures include two additional considerations:

- There is a 4K texture limit for [in-game](../in-experience-creation.md) makeup creation.
- There is a 1K texture limit for makeup that you upload to the [Marketplace](https://www.roblox.com/catalog).

For additional information on PBR textures, see [PBR textures](../../art/modeling/surface-appearance.md).

## Eyebrows and eyelashes

Eyebrows and eyelashes are optional layered accessories for makeup looks. If you choose to include them in your creations, they must meet all [layered accessory requirements](../layered-accessories/specifications.md), notably:

- **Cage data** - Eyebrows and eyelashes each require their own inner and outer cage.

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/Makeup-Eye-Accessory-Datamodel.png)

  - Eyebrows and eyelashes can also take advantage of automatic skinning, specifically with [special skinning joints](../automatic-skinning-transfer.md#special-skinning-transfer-joints).

- **Geometry size** - Eye accessories can't exceed the [maximum dimensions](../layered-accessories/specifications.md) for their asset type.
- **Budgets** - Eye accessories can't exceed 4k triangles each.

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
