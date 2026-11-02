---
title: Use Studio's Importer — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/accessories/creating-rigid/importing.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating-rigid/importing.md
license: CC-BY-4.0 prose; MIT code samples
---

# Use Studio's Importer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/accessories/creating-rigid/importing.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating-rigid/Importing.mp4)


Studio's Importer provides a quick and easy way to import third-party 3D `.fbx` or `.gltf` assets into your projects. The importer provides object previews and error-checking to ensure that your asset meets Studio's general 3D requirements.




To import your asset ([downloadable reference](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating-rigid/Chest-Texturing-Complete.fbx%29):

1. In the **Home** tab, click the **Import** button to open the Importer. A file browser opens.
1. Select your asset's `.fbx` file. The Importer loads a preview of the rigid accessory.
1. Select **Import**. The asset populates in your workspace as a [Model](../../../reference/engine/classes/Model.md) with the appropriate textures applied as a [MeshPart.TextureID](../../../reference/engine/classes/MeshPart.md).

<BaseAccordion>

Textures didn't load correctly?




If your textures didn't load correctly, you can import them manually using the [Asset Manager](../../../projects/assets/manager.md):

1. In the **Asset Manager**, click the **Import** button. If you are unable to access the Asset Manager, save and publish your game first.
1. Upload your image file.
1. After moderation clears your image, select the [MeshPart](../../../reference/engine/classes/MeshPart.md) parented within your imported [Model](../../../reference/engine/classes/Model.md).
1. In the **TextureID** property, select the value field and add the asset ID of the texture image.



</BaseAccordion>



After successful import, your model object populates in your project as a [Model](../../../reference/engine/classes/Model.md) with the appropriate textures applied. See [Importer](../../../studio/importer.md) for additional information on import settings and troubleshooting.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
