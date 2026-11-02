---
title: Import layered accessories — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/layered-accessories/import.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/layered-accessories/import.md
license: CC-BY-4.0 prose; MIT code samples
---

# Import layered accessories

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/layered-accessories/import.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Studio's Importer lets you import 3D assets into your projects, such as character bodies, makeup, and layered accessories. The following instructions detail how to import a layered accessory `.fbx` or `.gltf` file into Studio as a `Model` object and convert it into an `Accessory` object that you can use in your games, upload to the Marketplace, or share with other creators.

While the Importer provides object previews and error-checking to ensure that your creation meets Roblox's [general 3D requirements](../../art/modeling/specifications.md), it's important to ensure that your character model also meets Roblox's [layered accessory specifications](specifications.md) to use or sell this asset as an avatar-ready layered accessory, otherwise you can encounter errors at different points in the workflow.

## Import accessories

To import your asset as a layered accessory:

1. In the **Home** tab, click the **Import** button to open the Importer. A file browser opens.
1. Select your layered accessory's `.fbx` or `.gltf` file. The Importer loads a preview of the layered accessory.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/Import-Layered-Accessory.png)

1. Select **Import**. The asset populates in your workspace as a [Model](../../reference/engine/classes/Model.md) with the appropriate textures applied as a [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) or [MeshPart.TextureID](../../reference/engine/classes/MeshPart.md).

<BaseAccordion>

Textures didn't load correctly?



If your textures didn't load correctly, you can import them manually using the [Asset Manager](../../projects/assets/manager.md):

1. In the **Asset Manager**, click the **Import** button. If you are unable to access the Asset Manager, save and publish your game first.
1. Upload your image files.
1. After moderation clears your images, select the [MeshPart](../../reference/engine/classes/MeshPart.md) parented within your imported [Model](../../reference/engine/classes/Model.md).
1. If you are using a single basic texture, set the [MeshPart.TextureID](../../reference/engine/classes/MeshPart.md) property to your uploaded texture image.
1. If you are using PBR textures:

   1. Add a [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) child to your [MeshPart](../../reference/engine/classes/MeshPart.md).

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Avatar-Surface-Appearance.png)

   1. In the [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) properties, click each property value and assign the appropriate texture image from the asset dropdown:

      1. Set the **ColorMap** to the **\_ALB** texture image.
      1. Set the **MetalnessMap** to the **\_MTL** texture image.
      1. Set the **NormalMap** to the **\_NOR** texture image.
      1. Set the **RoughnessMap** to the **\_RGH** texture image.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Avatar-Roughness-Map.png)



</BaseAccordion>

## Convert layered accessories

After importing your asset into Studio, you can begin **converting** the [Model](../../reference/engine/classes/Model.md) object into a [Accessory](../../reference/engine/classes/Accessory.md) using the [Accessory Fitting Tool](../accessory-fitting-tool.md) (AFT) so that avatar character bodies can equip your layered accessory.



For shoes, you must convert the left shoe and the right shoe as separate layered accessories. Use the following instructions for each shoe before grouping both shoe accessories as a [Model](../../reference/engine/classes/Model.md) when [saving to Roblox](../../marketplace/publish-to-marketplace.md#upload-an-asset).



To generate your layered accessory:

1. In the toolbar's **Avatar** tab, click **Accessory** to open the AFT. The **Accessory Fitting Tool** panel displays.
1. In the panel:

   1. Select the **Part** field, then in the **Explorer** window, select the layered accessory [MeshPart](../../reference/engine/classes/MeshPart.md) object.
   1. Back in the panel, click the **Next** button. The **Asset Type** page displays.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/AFT-Select-Mesh-Pants.png)

1. In the **Asset Type** page:

   1. Set asset type to **Clothing**, then use the dropdown menu to choose the clothing type of your layered accessory.
   1. Click the **Next** button. A preview panel displays with a default character wearing your layered accessory.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/accessories/creating/AFT-Select-Type-Pants.png)

1. [Test](../accessory-fitting-tool.md#test-accessories) out various sample characters and animations to make sure your layered accessory is deforming and moving correctly.

   - If necessary, make minor cage adjustments using the editing features. Larger cage changes may require returning to your third-party modeling software and re-exporting the asset.

1. After previewing your asset, click the **Generate MeshPart Accessory** button. Your 3D model populates in your project as an [Accessory](../../reference/engine/classes/Accessory.md) object.

With this [Accessory](../../reference/engine/classes/Accessory.md) object, you can perform any of the following:

- Begin the process of [uploading and publishing](../../marketplace/publish-to-marketplace.md#upload-an-asset) the layered accessory to the Marketplace.

- Use the layered accessory in your current game by equipping it to character models with [HumanoidDescription](../../characters/appearance.md#manually-modify-appearance), or by dragging and dropping the layered accessory under the appropriate character [Model](../../reference/engine/classes/Model.md) object.

- Save the layered accessory to your [Toolbox](../../projects/assets/toolbox.md) or make it public on the [Creator Store](../../production/creator-store.md) to use within any of your games or share with other creators.

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
