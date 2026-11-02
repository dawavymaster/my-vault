---
title: Meshes — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: parts/meshes.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/meshes.md
license: CC-BY-4.0 prose; MIT code samples
---

# Meshes

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/meshes.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

[MeshPart](../reference/engine/classes/MeshPart.md) objects are descendants of the [BasePart](../reference/engine/classes/BasePart.md) class. They represent **meshes**, which are collections of vertices, edges, and faces that make up a 3D object. Unlike parts, which you can directly create in Studio, you need to use a third-party modeling application like Blender or Maya to create meshes, then import them into Studio as [MeshPart](../reference/engine/classes/MeshPart.md) objects.

After importing a mesh into Studio, you can customize its rendering properties, such as textures, level of detail, and collision fidelity. In addition to importing your own meshes, you can also browse and select from user-uploaded meshes using the [Creator Store](../production/creator-store.md).

Roblox supports many types of meshes, as long as they adhere to the [general mesh specifications](../art/modeling/specifications.md). A basic mesh consists of at least one mesh object and one texture:

<GridContainer numColumns="3">
  

    [Upstream media: A tree mesh object without a texture.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Basic-Mesh-Example.png)
    
A mesh object sets the shape and geometry of the 3D object

  

  

    [Upstream media: The texture image map for the leaves of the tree in the previous image.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Basic-Texture-Example.png)
    
A texture image map applies a surface appearance and color

  

  

    [Upstream media: A tree mesh object with the leaves texture applied.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Basic-Mesh-Combined-Example.png)
    
The mesh and texture combine to make a unique custom 3D object

  

</GridContainer>

Studio also supports meshes with components for creating avatar character models or accessories, such as [rigging and skinning](#rigging-and-skinning) data.



You can sell [MeshPart](../reference/engine/classes/MeshPart.md) assets as avatar bodies, accessories, and clothing on the Marketplace. See [Avatar](../avatar/index.md) for more information.



## Import meshes

You can import meshes into Studio using the [Importer](../studio/importer.md). With this tool, you can preview and examine meshes before importing them into your workspace or **Toolbox**, such as verifying texture, rigging, skinning, and animation data. It also flags issues and rejects meshes with error.

If the mesh file you are importing contains objects using specific naming conventions or contains facial animation data, the Importer automatically detects and converts them into the following objects instead of [MeshPart](../reference/engine/classes/MeshPart.md):

- [Attachment](../reference/engine/classes/Attachment.md) — Objects with `_Att` at the end of their names.
- [WrapTarget](../reference/engine/classes/WrapTarget.md) — Objects with `_OuterCage` at the end of their names.
- [WrapLayer](../reference/engine/classes/WrapLayer.md) — Objects with both `_InnerCage` `_OuterCage` at the end of their names.
- [FaceControls](../reference/engine/classes/FaceControls.md) — Objects containing avatar character heads and the appropriate facial animation data.

If you want to bulk-import meshes along with non-3D assets, such as images and audio, you can use the [Asset Manager](../projects/assets/manager.md); note, however, that it doesn't support importing meshes with rigging, skinning, and animation data, accessories, or characters with facial animations.

## Customize meshes

Unlike basic parts, meshes have more customization options that you can adjust for advanced rendering fidelity.

### Texture

**Textures** contribute to the visual appearance of meshes by adding 2D details such as color and patterns. Studio allows you to either apply one texture using the [MeshPart.TextureID](../reference/engine/classes/MeshPart.md) property, or apply up to four physically-based rendering (PBR) textures within a [SurfaceAppearance](../reference/engine/classes/SurfaceAppearance.md) child object of the mesh or made with a [MaterialVariant](../reference/engine/classes/MaterialVariant.md) and set in the mesh's [MeshPart.MaterialVariant](../reference/engine/classes/MeshPart.md) property. PBR textures allow you to represent realistic shading and lighting by using multiple types of texture images, or maps, on a single object.





### PBR Textures


Studio supports four PBR texture maps, each corresponding to a visual characteristic of an object's surface appearance. Combining multiple texture maps can more accurately simulate color, roughness, and reflectivity in any lighting environment, and enhance the visual elements of your assets and environment. For more information on PBR textures and the texture maps, see [PBR Textures](../art/modeling/surface-appearance.md).

<GridContainer numColumns="2">
  [Upstream media: Example of SurfaceAppearance applied to a Bush Mesh](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Example-1.jpg)
  [Upstream media: Example of SurfaceApperance applied to a Rock Mesh](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Example-3.jpg)
</GridContainer>

You can apply PBR textures using one of the following objects:

- [SurfaceAppearance](../reference/engine/classes/SurfaceAppearance.md) — Applies PBR textures to the mesh surface and doesn't affect its geometry.
- [MaterialVariant](../reference/engine/classes/MaterialVariant.md) — Represents a custom material that not only applies PBR textures to the mesh surface but also adds physical properties.

To add PBR textures to a mesh:





### SurfaceAppearance


1. In the [Explorer](../studio/explorer.md) window, hover over the [MeshPart](../reference/engine/classes/MeshPart.md) object. Click the **⊕** button and select [SurfaceAppearance](../reference/engine/classes/SurfaceAppearance.md).
2. In the [Properties](../studio/properties.md) window, edit the properties corresponding to the PBR texture maps.




### MaterialVariant


1. In the [Explorer](../studio/explorer.md) window, hover over the [MaterialService](../reference/engine/classes/MaterialService.md). Click the **⊕** button and select [MaterialVariant](../reference/engine/classes/MaterialVariant.md).
2. In the [Properties](../studio/properties.md) window, edit the properties corresponding to the PBR texture maps.
3. Name the new [MaterialVariant](../reference/engine/classes/MaterialVariant.md) to a name of your choice.
4. Select the [MeshPart](../reference/engine/classes/MeshPart.md) and, in the [Properties](../studio/properties.md) window, set the [MaterialVariant](../reference/engine/classes/MaterialVariant.md) to the one you just created.







If you both add [SurfaceAppearance](../reference/engine/classes/SurfaceAppearance.md) as a child object and set the [MaterialVariant](../reference/engine/classes/MaterialVariant.md) in the mesh's properties, Studio only applies the texture map settings of the [SurfaceAppearance](../reference/engine/classes/SurfaceAppearance.md) object to the mesh. The mesh still has all other settings of the [MaterialVariant](../reference/engine/classes/MaterialVariant.md) object, such as custom physical properties.







### Single Texture


If the mesh you import to Studio doesn't come with texture data, or you want to change the existing texture, use the following steps to add a single texture:

1. [Import the texture file](../projects/assets/manager.md#asset-import). The file must follow the [texture specifications](../art/modeling/texture-specifications.md). Upon completion, Studio automatically assigns and prompts an asset ID.
2. Copy the asset ID.
3. In the **Explorer** window, select the **MeshPart** object.
4. In the **Properties** window, select the **TextureID** field and paste the asset ID of the texture.



If your mesh has existing PBR textures, setting a Texture ID can't override the PBR textures.








### Level of detail

You can dynamically control a mesh's level of detail using its [RenderFidelity](../reference/engine/enums/RenderFidelity.md) property. The default value is [Automatic](../reference/engine/enums/RenderFidelity.md), meaning the mesh's detail is based on its distance from the camera as outlined in the following table.

<table>
<thead>
  <tr>
    <th>Distance&nbsp;from&nbsp;camera</th>
    <th>Render fidelity</th>
    <th>Example</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Less than 250 studs</td>
    <td>Highest</td>
    <td>[Upstream media: A potion mesh object that is rendered in the highest level of detail.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Render-Fidelity-High.jpg)</td>
  </tr>
  <tr>
    <td>250-500 studs</td>
    <td>Medium</td>
    <td>[Upstream media: A potion mesh object that is rendered in a medium level of detail. Its edges are more jagged than the previous image.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Render-Fidelity-Medium.jpg)</td>
  </tr>
  <tr>
    <td>500 or more studs</td>
    <td>Lowest</td>
    <td>[Upstream media: A potion mesh object that is rendered in the lowest level of detail. Its edges are more jagged than the previous image, and the liquid is no longer shiny.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Render-Fidelity-Low.jpg)</td>
  </tr>
</tbody>
</table>

### Collision fidelity

**Collision fidelity** determines how closely the visual representation of a mesh matches its physical bounds. The [MeshPart.CollisionFidelity](../reference/engine/classes/MeshPart.md) property has the following options:

- **Box** — Creates a bounding collision box, ideal for small or non‑interactive objects.
- **Hull** — Generates a convex hull, suitable for objects with less pronounced indentations or cavities.
- **Default** — Produces an approximate collision shape that supports concavity, suitable for complex objects with semi-detailed interaction needs.
- **PreciseConvexDecomposition** — Offers the most precise fidelity but still not a 1:1 representation of the visual. This option has the most expensive performance cost and takes longer for the engine to compute.
- **Tunable** — Setting [MeshPart.CollisionFidelity](../reference/engine/classes/MeshPart.md) to [Tunable](../reference/engine/enums/CollisionFidelity.md) reveals a [CollisionPrecision](../reference/engine/classes/MeshPart.md) slider in the **Properties** window. Sliding up produces more precise, more expensive collision geometry, while sliding down produces coarser, cheaper geometry, all without switching to a different fidelity option. The default [CollisionPrecision](../reference/engine/classes/MeshPart.md) value isn't fixed; the engine intelligently picks the appropriate precision, and therefore cost, based on the size of the mesh.



  

### Original Mesh


    [Upstream media: Original mesh of castle tower](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/collisions/Collision-Fidelity-MeshPart.jpg)
  

	

### Default


    [Upstream media: Collision fidelity of Default shown for mesh](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/collisions/Collision-Fidelity-Default.jpg)
  

  

### Box


    [Upstream media: Collision fidelity of Box shown for mesh](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/collisions/Collision-Fidelity-Box.jpg)
  

	

### Hull


    [Upstream media: Collision fidelity of Hull shown for mesh](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/collisions/Collision-Fidelity-Hull.jpg)
  

	

### Precise


    [Upstream media: Collision fidelity of PreciseConvexDecomposition shown for mesh](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/collisions/Collision-Fidelity-Precise.jpg)
  

	

### Tunable


    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/physics/collisions/Collision-Fidelity-Tunable.mp4)

  






To view collision fidelity in Studio, toggle on **Collision&nbsp;fidelity** from the [Visualization&nbsp;Options](../studio/ui-overview.md#visualization-options) widget in the upper‑right corner of the 3D viewport.



For more information on the performance impact of collision fidelity options and how to mitigate them, see [Improve performance](../performance-optimization/improve.md#physics-computation). For an in-depth walkthrough on how to choose a collision fidelity option that balances your precision and performance requirements, see [Set physics and rendering parameters](../tutorials/curriculums/environmental-art/optimize-your-experience.md#review-physics-and-rendering-parameters).

## Rigging and skinning

**Rigging** is the process of connecting a mesh with an internal poseable skeleton rig. Rigged meshes allow mesh surfaces to rotate and move using internal bones within a model, such as a character's knee or elbow. **Skinning** a rigged mesh allows the rigged mesh object to deform, stretch, and bend in a more realistic manner.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Head-Rigid-Example.mp4)

    
Without skinning, the entire head mesh rotates on a single axis

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Head-Skinned-Example.mp4)

    
With skinning, the head mesh bends naturally at the neck, and the bottom of the neck stays connected to the torso

  

</GridContainer>

For more information on rigging and skinning, see [Rigging and skinning](../art/modeling/rigging.md). After rigging a mesh, you can add animation and poses to it using the **Animation Editor**. See [Create an animation](../animation/editor.md#create-an-animation) for more information. Marketplace 3D assets, such as avatar clothing and bodies, also require rigging and skinning. See [Avatar](../avatar/index.md) for more information on requirements for Marketplace assets.

Related: [Subject index](../../Indexes/parts.md) · [Reference home](../../INDEX.md)
