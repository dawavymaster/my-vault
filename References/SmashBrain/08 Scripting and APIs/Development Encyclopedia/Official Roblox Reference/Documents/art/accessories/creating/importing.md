---
title: Import — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating/importing.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/importing.md
license: CC-BY-4.0 prose; MIT code samples
---

# Import

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating/importing.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

After creating your t-shirt in Blender, import the `.fbx` using Studio's Importer tool to add the t-shirt to your project as a [Model](../../../reference/engine/classes/Model.md).

Use the Importer to import your `.fbx` into Studio:

1. In the **Home** tab, click the **Import** button to open the Importer. A file browser opens.
1. Select your t-shirt's `.fbx` file. The Importer loads a preview of the layered accessory.
1. Select **Import**. The asset populates in your workspace as a [Model](../../../reference/engine/classes/Model.md) with the appropriate textures applied as a [MeshPart.TextureID](../../../reference/engine/classes/MeshPart.md).

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Exporting-Clothing-In-Studio.png)

<BaseAccordion>

Textures didn't load correctly?




If your textures didn't load correctly, you can import them manually using the [Asset Manager](../../../projects/assets/manager.md):

1. In the **Asset Manager**, click the **Import** button. If you are unable to access the Asset Manager, save and publish your game first.
1. Upload your image file.
1. After moderation clears your image, select the [MeshPart](../../../reference/engine/classes/MeshPart.md) parented within your imported [Model](../../../reference/engine/classes/Model.md).
1. In the **TextureID** property, select the value field and add the asset ID of the texture image.



</BaseAccordion>

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
