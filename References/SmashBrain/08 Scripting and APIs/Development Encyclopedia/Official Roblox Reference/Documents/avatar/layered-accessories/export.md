---
title: Export layered accessories — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/layered-accessories/export.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/layered-accessories/export.md
license: CC-BY-4.0 prose; MIT code samples
---

# Export layered accessories

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/layered-accessories/export.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

When you are ready to export a layered accessory model that meets Roblox's [layered accessory specifications](specifications.md), it's important to review the following prerequisite information and step-by-step instructions for the `.fbx` or `.gltf` export files so that your creation takes advantage of all of Studio's [Importer](../../studio/importer.md) features.

This is particularly important for layered accessory models because they contain all the mesh and texture data, including the rig and influence data that's essential for accessories to move and animate properly with character bodies across the platform.



<AlertTitle>For other types of 3D models:</AlertTitle>
<ul>
<li>[General mesh](../../art/modeling/export-requirements.md) export settings.</li>
<li>[Rigid accessory](../rigid-accessories/export.md) export settings.</li>
</ul>



## Prerequisites

Before you export your custom layered accessory, ensure that you are only exporting the Roblox supported objects related to your model. If you have any modifiers to your mesh or project objects, make sure to apply or delete them before export.

You can export layered accessory models with the following object structure:

<table>
<tbody>
  <tr>
    <td><ul><li>Armature parent<ul>
<li>Bones / joints</li><li>Primary mesh object</li></ul></li><li>Cage parent object<ul>
<li>Inner cage mesh object</li><li>Outer cage mesh object</li></ul></li></ul></td>
    <td>[Upstream media: Blender layered accessory data model example](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Clothing-Data-Model.png)</td>
  </tr>
</tbody>
</table>

You can also export shoes together. Even though left and right shoes are separate layered accessories, you can either export the left and right shoe individually, or export both shoes at the same time using the following structure:

<table>
<tbody>
  <tr>
    <td><ul><li>Armature parent<ul>
<li>Bones / joints</li><li>Left shoe mesh object</li><li>Right shoe mesh object</li></ul></li><li>Cage parent object<ul>
<li>Left shoe inner cage</li><li>Left shoe outer cage</li><li>Right shoe inner cage</li><li>Right shoe outer cage</li></ul></li></ul></td>
    <td>[Upstream media: Shoe layered accessory data model example](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Shoe-Data-Model.png)</td>
  </tr>
</tbody>
</table>



Each shoe must include their own inner and outer cage.



## Blender export settings

Blender allows you to export your layered accessory as either a `.fbx` or `.gltf` file. If you are exporting it as a `.fbx` file, familiarize yourself with [Blender's FBX scaling](../../art/blender.md#adjust-scale-fbx) to ensure that you successfully import the model into Studio at the correct scale.

To export your layered accessory in Blender as a `.fbx` file:

1. In the topbar, click **File** > **Export** > **FBX (.fbx)**. The **Blender File View** window displays.
1. On the right-hand side, set **Path Mode** to **Copy**, then toggle the **Embed Textures** button.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Blender-Export-Settings-1.png)

1. In the **Transform** section, set **Apply Scalings** to **FBX Unit Scale**. If you run into scaling issues on import, see [Blender FBX scaling](../../art/blender.md#adjust-scale-fbx) for alternative approaches.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Blender-Export-Settings-5.png)

1. In the **Armature** section, uncheck **Add Leaf Bones**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Blender-Export-Settings-3.png)

1. Click the **Export FBX** button and save the `.fbx` to the directory of your choice.



You now have a `.fbx` file that you can [import into Studio](import.md) as a [Model](../../reference/engine/classes/Model.md) layered accessory. Once the layered accessory is in Studio, you can use the [Accessory Fitting Tool](../accessory-fitting-tool.md) to convert the model into an accessory.



## Maya export settings

To export your layered accessory in Maya as a `.fbx` file:

1. In the topbar, click **File** > **Export All**. The **Export All** window displays.
1. Near the bottom of the window, click the **Files of type** dropdown, then select **FBX export**.
1. On the right-hand side of the window, navigate to the **Options...** section.
1. In the **Geometry** section, enable **Smooth Mesh** and **Referenced Asset Content**.
1. If you need to import textures as a `.png`, in the **Embed Media** section, enable **Embed Media**.
1. In the **Advanced Options** section,
   - Navigate to **Units**, then enable **Automatic**.
   - Navigate to **Axis Conversion**, then set the **Up Axis** property to **Y**.
1. Click the **Export All** button and save the `.fbx` to the directory of your choice.

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/accessories/lc-requirements-maya-settings-with-animation-layeredaccessories.png)



You now have a `.fbx` file that you can [import into Studio](import.md) as a [Model](../../reference/engine/classes/Model.md) layered accessory. Once the layered accessory is in Studio, you can use the [Accessory Fitting Tool](../accessory-fitting-tool.md) to convert the model into an accessory.

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
