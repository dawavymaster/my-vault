---
title: Layered accessory specifications — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/layered-accessories/specifications.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/layered-accessories/specifications.md
license: CC-BY-4.0 prose; MIT code samples
---

# Layered accessory specifications

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/layered-accessories/specifications.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Layered accessories require a specific set of components and configuration standards to ensure they are able to stretch and fit on character bodies and include optimizations for performance and quality. Because you must apply many of these requirements as you're designing and modeling the layered accessory in a third-party modeling program like [Blender](https://www.blender.org/) or [Maya](https://www.autodesk.com/products/maya/overview), it's important to review these specifications early and often as you work.

When you're ready to export your layered accessory, reference all [export setting requirements](export.md) for Blender and Maya.



<AlertTitle>For other types of 3D models:</AlertTitle>
<ul>
<li>[General mesh](../../art/modeling/specifications.md) specifications.</li>
<li>[Rigid accessory](../rigid-accessories/specifications.md) specifications.</li>
</ul>



## Geometry and budgets

- **Single Mesh** - Layered accessories must be a single mesh.
- **Budgets** - Layered accessories can't exceed **4k** triangles.
- **Watertight** - All geometry must be watertight without exposed holes or backfaces.
- Use **quads** whenever possible. Avoid faces with 5 or more sides.
- **Mesh Size** - Meshes must adhere to the following maximum size requirements (in studs, centered on attachment point) according to the type of layered accessory you're designing.

<table>
<thead>
  <tr>
    <th>Asset Type</th>
    <th>Width (X)</th>
    <th>Height (Y)</th>
    <th>Depth (Z)</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>T-Shirt, Shirt, Sweater, Jacket, Pants, Shorts, Dress &amp; Skirt</td>
    <td>8</td>
    <td>8</td>
    <td>8</td>
  </tr>
  <tr>
    <td>Eyebrow and Eyelashes</td>
    <td>1.5</td>
    <td>0.5</td>
    <td>0.5</td>
  </tr>
</tbody>
</table>

## Textures

- Layered accessory textures must meet Roblox's general [texture specifications](../../art/modeling/texture-specifications.md). High resolution textures are automatically converted to lower-resolution textures to optimize performance.
- Layered accessory textures for Marketplace assets cannot exceed 2048x2048 resolution.

## Attachment points

[Attachment](../../reference/engine/classes/Attachment.md) objects for layered accessories set which body part the accessory is attached to when the character body ragdolls or dismembers in a game. Whether you are creating [rigid](../rigid-accessories/index.md) or layered accessories, Studio's [Accessory Fitting Tool](../accessory-fitting-tool.md) (AFT) automatically adds and configures the appropriate [Attachment](../../reference/engine/classes/Attachment.md) with the following specifications:

- **One attachment** - Each layered accessory requires at least one attachment point to its associated body part.
- **Naming convention** - The [Attachment](../../reference/engine/classes/Attachment.md) name must follow a specific naming convention depending on the [Accessory.AccessoryType](../../reference/engine/classes/Accessory.md). The AFT automatically generates an appropriate [Attachment](../../reference/engine/classes/Attachment.md) name.

If setting or configuring attachments manually in Studio, use the following names for your [Attachment](../../reference/engine/classes/Attachment.md) object according to the accessory type:

  <table>
  <thead>
    <tr>
      <th>Accessory Type</th>
      <th>Attachment Name</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Hat</td>
      <td>`HatAttachment`</td>
    </tr>
    <tr>
      <td>Back</td>
      <td>`BodyBackAttachment`</td>
    </tr>
    <tr>
      <td>Waist</td>
      <td>`WaistFrontAttachment`, `WaistCenterAttachment`, `WaistBackAttachment`</td>
    </tr>
    <tr>
      <td>Shoulder</td>
      <td>`RightShoulderAttachment`, `RightCollarAttachment`, `NeckAttachment`, `LeftCollarAttachment`, `LeftShoulderAttachment`</td>
    </tr>
    <tr>
      <td>Face, Eyelash, Eyebrow</td>
      <td>`FaceFrontAttachment`, `FaceCenterAttachment`</td>
    </tr>
    <tr>
      <td>Neck</td>
      <td>`NeckAttachment`</td>
    </tr>
    <tr>
      <td>Front</td>
      <td>`BodyFrontAttachment`</td>
    </tr>
    <tr>
      <td>Layered tops (Shirt, TShirt, Sweater, Jacket)</td>
      <td>`BodyFrontAttachment`</td>
    </tr>
    <tr>
      <td>Layered bottoms (Pants, Shorts, DressSkirt)</td>
      <td>`WaistCenterAttachment`</td>
    </tr>
  </tbody>
  </table>

  

  The Importer automatically recognizes mesh objects as attachment points if the objects include the affix `\_Att`. This only applies when importing meshes with caging data, such as layered accessories or character bodies.
  


## Face accessories

Face accessories, such as eyebrows and eyelashes, are unique layered accessories that you can bundle with an avatar body upload. Eyebrows and eyelashes cannot be uploaded as standalone accessories and must be bundled either with a [character body](../character-bodies/index.md) or [makeup assets](../makeup/specifications.md). For more information on bundling your face accessories with avatar models, see [Publish bodies with eyelashes and eyebrows](../../art/accessories/publish-eyebrows-eyelashes.md).

- **Naming Convention when bundled** - When including these assets with an avatar body upload, the layered accessory objects must use the following name conventions:
  - `EyebrowAccessory`
  - `EyelashAccessory`
  - `HairAccessory`

## Layerable properties

Layered accessories require additional configuration in a 3D modeling software, such as [Blender](https://www.blender.org) or [Maya](https://www.autodesk.com/products/maya/overview). To achieve the layering effect, your layered accessories must meet the following requirements:

- Layered accessories must be [weighted and bound](#rigging-and-skinning) to a [R15 rigging armature](../character-bodies/specifications.md#rigging).
- Layered accessories must contain an [inner mesh cage](#inner-cage) and an [outer mesh cage](#outer-cage).
- Layered accessories must continue to follow any applicable [custom mesh requirements](../../art/modeling/specifications.md), such as best practices on watertightness, textures, and polycount budgets.

See [Create your first layered accessory](../../art/accessories/creating/index.md) for a step-by-step tutorial on applying these requirements to a reference asset in Blender. Once the `.fbx` file is [exported](export.md), see [Accessory Fitting Tool](../accessory-fitting-tool.md) for instructions on converting your model into an [Accessory](../../reference/engine/classes/Accessory.md) object.

### Rigging and skinning

Rigging and skinning layered accessories allows them to move and deform naturally with character bodies as they move in the 3D space. You can rig and skin your layered accessories manually using third-party 3D modeling tooling, or [use automatic skinning transfer](../automatic-skinning-transfer.md) to generate an accessory's skinning data at runtime.

When you use third-party 3D modeling tooling to skin your accessories, keep in mind that **Joint Influences** (Maya) or **Bone Assignments** (Blender) per vertex should be limited to **4**.

For more information on basic skinning in a third-party 3D modeling software, such as Blender's [Automatic Weights](https://docs.blender.org/manual/en/latest/animation/armatures/skinning/parenting.html#with-automatic-weights), see the [Skin a simple mesh](../../art/modeling/skin-a-simple-mesh.md) tutorial for instructions on rigging, applying weights, and skinning a basic mesh.

### Cage meshes

**Cage meshes**, or **cages**, are non-rendered meshes that define the inner and outer surfaces of a layered accessory, and they are fundamental to the layerable properties. For a basic overview on caging, see [Create your first layered accessory - Caging setup](../../art/accessories/creating/caging-setup.md) and the relevant section of the tutorial video at [8:32](https://www.youtube.com/watch?v=C-DwGRBHvmE&t=512s):





Roblox provides template cages meshes in [layered accessory project files](project-files.md) for you to use as you create your own custom layered accessories. Note that the outer cage is identical to the inner cage by default and must be the only cage adjusted to fit over your custom layered accessory. As a best practice, the shape of the inner and outer cage should match each other before editing the outer cage to completely cover your asset.



The vertexes and UVs of the inner and outer cage meshes should not be deleted or removed, as they are used to match coordinates between other cages.





Layered accessories with invalid cage configurations can fail validation and are subject to moderation. For examples and instructions on how to fix caging issues, see [Caging best practices](caging-best-practices.md).



#### Inner cage

The inner cage is a mesh that defines the inner surface of your accessory model and how your layered accessory stretches and fits over a character body. The inner cage mesh object must have the same name as the accessory model appended with **\_InnerCage**.

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/accessories/lc-requirements-innercage.png)


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/accessories/lc-requirements-innercage-outliner.png)

</GridContainer>

#### Outer cage

The outer cage is a mesh that defines the outer surface of your accessory model and how other layered accessories can stretch and fit over your layered accessory. The outer cage mesh object must have the same name as the accessory model appended with **\_OuterCage**.

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/accessories/lc-requirements-outercage.png)


  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/accessories/lc-requirements-outercage-outliner.png)

</GridContainer>



Avatar [character bodies](../character-bodies/index.md) must include an outer cage in order to be compatible with layered accessories. All character bodies on the [Marketplace](https://www.roblox.com/catalog) include a properly configured outer cage and are compatible with layered accessories.



## Marketplace requirements

Layered accessories must meet the following requirements before you upload them to the Marketplace:

- Ensure that your layered accessories adhere to [Marketplace policies](../../marketplace/marketplace-policy.md).
- Whenever applicable, ensure that your layered accessories adhere to Roblox's [custom mesh specifications](../../art/modeling/specifications.md).
- Object [Material](../../reference/engine/classes/MeshPart.md) is set to `Plastic`.
- Object [Transparency](../../reference/engine/classes/MeshPart.md) is set to 0.
- Object [VertexColor](../../reference/engine/classes/MeshPart.md) is the default `1, 1, 1`.
- Your [Accessory](../../reference/engine/classes/Accessory.md) object does not contain extraneous objects, like [Script](../../reference/engine/classes/Script.md) or additional [Part](../../reference/engine/classes/Part.md) objects.

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
