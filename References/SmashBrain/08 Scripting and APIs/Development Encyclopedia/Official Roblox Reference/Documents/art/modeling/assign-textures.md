---
title: Blender and Maya texture settings — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/assign-textures.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/assign-textures.md
license: CC-BY-4.0 prose; MIT code samples
---

# Blender and Maya texture settings

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/assign-textures.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

This guide covers the process to assign texture images in Blender or Maya to your 3D model so that they import seamlessly into Studio. The import process supports both basic textures and realistic PBR textures, as long as they meet Roblox's [texture specifications](texture-specifications.md).



The following information is **specific for applying makeup textures generic meshes**. For more information on reassigning textures for makeup assets, see [Reassign textures in Blender and Maya](../../avatar/makeup/reassign-textures.md).



## Blender

To assign Roblox-supported textures to your 3D model in Blender:

1. In the Outliner, select your mesh object.
1. In the Properties panel, navigate to the **Materials tab**.
1. Verify that your object has a Material assigned with the Surface set to `Principled BSDF`.

	 [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Blender-Material-Check.png)

1. If no material is assigned, click the + symbol to add a material.
   1. Click the New button. A new `Principled BSDF` material populates.

      [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Blender-Create-New-Material.png)

1. Navigate to the **Shading tab**.
1. With your mesh object selected, check the node graph. There may already be texture image nodes connected to the `Principled BSDF` node.
1. In the node graph area, add a texture image node with right-click ⟩ **Add** ⟩ **Texture** ⟩ **Image Texture**.

	 [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Blender-Add-Image-Texture.png)

1. In the new Image Texture node, click Open to open a file browser and insert your custom texture.

	 [Upstream media: ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Blender-Image-Texture-No-Assignment.png)

   

	 Alternatively to steps 7-8, you can **drag and drop** texture file from another window into the graph editor space.
	 


1. After adding image texture nodes and assigning the appropriate files, drag the `Image Texture` sockets to the appropriate sockets in the `Principled BSDF` node:

	 [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Blender-Expected-Nodes.png)

   - **Basic texture** or **PBR color/albedo**: connect `Color` to `Base Color`.
   - **Metallic texture**: connect `Color` to `Metallic`.
   - **Roughness texture**: connect `Color` to `Roughness`.
   - **Normal texture** images need to be added to a NormalMap node:
     1. Right-click in the graph-editor area and select **Add** ⟩ **Vector** ⟩ **Normal Map**.
     2. Connect Image Texture `Color` to NormalMap's `Color`.
     3. Connect NormalMap's `Normal` to PrincipledBSDF's `Normal` socket.



After replacing your PBR textures, [export the entire model](export-requirements.md#blender) and follow instructions to [import into Studio](../../studio/importer.md)



## Maya

To assign Roblox-supported textures to your 3D model in Maya:

1. In the Status Line near the top of the default layout, click on the Hypershade icon.

	 [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Maya-Select-Hypershade.png)

1. In the Create Window panel on the Hypershade popup, navigate to **Maya** ⟩ **Surface** and click **Standard Surface**. A surface node appears in the node editor.

	 [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Maya-Create-Surface.png)

   1. If adding a normal map, navigate to **Maya** ⟩ **Utilities** and click **Bump 2d**. A node required for normal maps appears in the node editor.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Maya-Bump-2D.png)

1. Drag and drop your PBR textures to the graph network.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/makeup/resources/Maya-Select-Graph-Network.png)

   1. If adding a normal map, select the Bump 2d node, and change to Tangent Space Normals.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Maya-Tangent-Space-Normals.png)

1. Select your model and navigate to your material you intend to assign. Right-click and hold over the material and select **Assign Material to Selection**.

	 [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/textures-decals/Maya-Assign-Material.png)



After replacing your PBR textures, [export the model](export-requirements.md#maya) and follow instructions to [import into Studio](../../studio/importer.md).

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
