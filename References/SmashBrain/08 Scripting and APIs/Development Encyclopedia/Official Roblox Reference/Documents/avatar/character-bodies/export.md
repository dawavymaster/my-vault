---
title: Export character bodies — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/character-bodies/export.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/export.md
license: CC-BY-4.0 prose; MIT code samples
---

# Export character bodies

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/export.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

When you are ready to export a character body model that meets Roblox's [character body specifications](specifications.md), it's important to review the following prerequisite information and step-by-step instructions for the `.fbx` or `.gltf` export files so that your creation takes advantage of all of Studio's [Importer](../../studio/importer.md) features.

This is particularly important for character body models because they contain all the mesh and texture data, including the rig and influence data that's essential for characters to move and animate properly across the platform.



If you are using Roblox's avatar template files, you must perform the [cleanup steps](../../art/characters/creating/combine-head-geometry.md) in order for the assets to properly validate.





<AlertTitle>For other types of 3D models:</AlertTitle>
<ul>
<li>[General mesh](../../art/modeling/export-requirements.md) export settings.</li>
<li>[Rigid accessory](../rigid-accessories/export.md) export settings.</li>
<li>[Layered accessory](../layered-accessories/export.md) export settings.</li>
</ul>



## Prerequisites

Before you export your custom character body:

- Ensure that you are only exporting the Roblox-supported objects related to your model. If you have any modifiers to your mesh or project objects, make sure to apply or delete them before export.

- While your mesh objects must be parented within an armature object, you can also parent your outer cage objects to a single empty object to simplify your workspace.

  [Upstream media: Screenshot of a Blender project Outliner with parent objects collapsed.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Character-Data-Model-Collapsed.png)

- In the cage parent object, ensure you have an [outer cage](specifications.md#outer-cages) for each of your 15 body parts with appropriate naming affix.

  [Upstream media: Screenshot of the 15 outer cage meshes that you must include with a character export.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Character-Data-Model-Cages.png)

- In the armature object, ensure that you include the all [15 mesh objects](specifications.md#body-parts) and [19 attachments](specifications.md#attachments) with the appropriate naming affix.

  [Upstream media: Screenshot of 15 child objects parented within an Armature object.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Character-Data-Model-Joints.png)



For more information on supported modeling objects and proper configuration, see [Character specifications](specifications.md).



- When exporting character bodies with animation or FACS animation, ensure that your animation timeline **Start** and **End** include the entire range of your animations.

[Upstream media: Zoom-in of Blender animation track indicating a Start value of 0 and End value of 308.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Blender-Animation-Start-End.png)

## Blender export settings

Blender allows you to export your character body as either a `.fbx` or `.gltf` file. If you are exporting it as a `.fbx` file, familiarize yourself with [Blender's FBX scaling](../../art/blender.md#adjust-scale-fbx) to ensure that you successfully import the model into Studio at the correct scale.

To export your character body in Blender as a `.fbx` file:

1. In the topbar, click **File** > **Export** > **FBX (.fbx)**. The **Blender File View** window displays.
1. On the right-hand side, set **Path Mode** to **Copy**, then toggle the **Embed Textures** button.
1. In the **Include** section, enable **Custom Properties**.
1. In the **Transform** section, set **Apply Scalings** to **FBX Unit Scale**. If you run into scaling issues on import, see [Blender FBX scaling](../../art/blender.md#adjust-scale-fbx) for alternative approaches.
1. In the **Armature** section, uncheck **Add Leaf Bones**.
1. Enable and expand **Animation**, then:

   1. Uncheck **NLA Strips**, **All Actions**, and **Force Start/End Keyframes**.

      

      Ensure your project animation timeline has the correct **Start** and **End** range of all your keyframes.
      

   1. Set **Simplify** to `0.0`.

1. Click the **Export FBX** button and save the `.fbx` to the directory of your choice.

[Upstream media: Screenshot of Blender export settings](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Export-Settings.png)



You now have a `.fbx` file that you can [import into Studio](import.md) as a [Model](../../reference/engine/classes/Model.md) character. Once the character body is in Studio, you can:

- [Test your character](test.md) using various Studio tooling and workflows.
- [Upload the character](../../marketplace/publish-to-marketplace.md) to the Marketplace.
- Use the character in an existing game project by applying a [HumanoidDescription](../../characters/appearance.md#manually-modify-appearance) to the [Model](../../reference/engine/classes/Model.md) object.
- [Save the character](../../projects/assets/toolbox.md) to your **Toolbox** to use within any of your games or share with other creators.




## Maya export settings

To export your character body in Maya as a `.fbx` file:

1. In the topbar, click **File** > **Export All**. The **Export All** window displays.
1. Near the bottom of the window, click the **Files of type** dropdown, then select **FBX export**.
1. On the right-hand side of the window, navigate to the **Options...** section.
1. In the **Geometry** section, enable **Smooth Mesh** and **Referenced Asset Content**.
1. In the **Animation** section, enable **Animation**. Avatar characters with [dynamic heads](../dynamic-heads/index.md) require animation data.
1. Enable **Bake Animation**.
1. If you need to import textures as a `.png`, in the **Embed Media** section, enable **Embed Media**.
1. In the **Advanced Options** section,

   1. Navigate to **Units**, then enable **Automatic**.
   1. Navigate to **Axis Conversion**, then set the **Up Axis** property to **Y**.

1. Click the **Export All** button and save the `.fbx` to the directory of your choice.

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/accessories/lc-requirements-maya-settings-with-animation.png)



You now have a `.fbx` file that you can [import into Studio](import.md) as a [Model](../../reference/engine/classes/Model.md) character. Once the character body is in Studio, you can:

- [Test your character](test.md) using various Studio tooling and workflows.
- [Upload the character](../../art/accessories/creating-rigid/publishing.md) to the Marketplace.
- Use the character in an existing game project by applying a [HumanoidDescription](../../characters/appearance.md#manually-modify-appearance) to the [Model](../../reference/engine/classes/Model.md) object.
- [Save the character](../../projects/assets/toolbox.md) to your **Toolbox** to use within any of your games or share with other creators.

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
