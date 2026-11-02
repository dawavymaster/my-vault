---
title: Character body specifications — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/character-bodies/specifications.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/specifications.md
license: CC-BY-4.0 prose; MIT code samples
---

# Character body specifications

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/character-bodies/specifications.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Character body models require a specific set of components and configuration standards to ensure all avatar features work as expected across the platform. Before you start the export process, verify that your model meets the following modeling specifications and guidelines for proper Studio compatibility.

When you're ready to export your character body, reference all [export setting requirements](export.md) for Blender and Maya.



<AlertTitle>For other types of 3D models:</AlertTitle>
<ul>
<li>[General mesh](../../art/modeling/specifications.md) specifications.</li>
<li>[Rigid accessory](../rigid-accessories/specifications.md) specifications.</li>
<li>[Layered accessory](../layered-accessories/specifications.md) specifications.</li>
</ul>



## Geometry

Character body models for avatars are made up of 15 separate mesh objects and require additional geometry requirements to import into Studio and publish successfully. In addition to [body scale types](#body-scale), [body parts](#body-parts), and [triangle budget](#triangle-budgets) specifications, ensure that your models also fulfill the following general requirements when modeling your character's body:

- **Watertight** - All geometry must be watertight without exposed holes or backfaces. Meshes used as outer cages do not need to be watertight.
- **No N-gons** - Model your assets in quads where possible.
- **Transformations** - All translation, rotation, and scale values must be frozen and pivots set to `0`, `0`, `0`.
- **Orientation** - Characters must face positive Z and stand up in positive Y.
- **Pose** - Before exporting, set your character to an I-Pose, A-Pose, or T-Pose when possible.

### Body scale

Roblox supports 3 standards of character body scales: **Normal**, **Slender**, and **Classic**. These standards allow developers to create games and spaces with consistent body sizes for standardizing movement and interactions. You can select a body scale on import using [Rig Scale options](../../studio/importer.md#rig-general), or modify the [body scale manually](../rigid-accessories/specifications.md#avatarpartscaletype). Body scale persists when the asset is [uploaded to the Marketplace](../../marketplace/publish-to-marketplace.md#upload-an-asset).

<center>


   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/Body-Scale-Diagram.png)


A visualization of how Roblox combines the 15 body parts into 6 distinct assets.




</center>



Since body assets partially overlap with each other, the total body dimensions do not represent the sum of the avatar's asset dimensions. The total body dimension is the most important factor of each body scale to ensure a standard avatar size and scale.



#### Normal

<center>


   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Body-Scale-Rthro-Normal.png)


A Rthro Normal body scale [downloadable mannequin](../resources.md#references).




</center>

In the [Importer](../../studio/importer.md#avatar-general), use **Rig Type** > **Rthro** to import your model as a Normal body scale.




<GridContainer numColumns="2">



<center>Minimum (in studs)</center>

<table>
<thead>
  <tr>
    <th>Part</th>
    <th>X (width)</th>
    <th>Y (height)</th>
    <th>Z (depth)</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Head</td>
    <td>.5</td>
    <td>.5</td>
    <td>.5</td>
  </tr>
  <tr>
    <td>Arm</td>
    <td>.25</td>
    <td>1.5</td>
    <td>.25</td>
  </tr>
  <tr>
    <td>Torso</td>
    <td>.85</td>
    <td>1.7</td>
    <td>.7</td>
  </tr>
  <tr>
    <td>Leg</td>
    <td>.25</td>
    <td>1.4</td>
    <td>.5</td>
  </tr>
  <tr>
    <td>**Total**</td>
    <td>**1.35**</td>
    <td>**3.6**</td>
    <td>**.7**</td>
  </tr>
</tbody>
</table>





<center>Maximum (in studs)</center>

<table>
<thead>
  <tr>
    <th>Part</th>
    <th>X (width)</th>
    <th>Y (height)</th>
    <th>Z (depth)</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Head</td>
    <td>3</td>
    <td>2</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Arm</td>
    <td>2</td>
    <td>4.5</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Torso</td>
    <td>4.6</td>
    <td>3.5</td>
    <td>2.25</td>
  </tr>
  <tr>
    <td>Leg</td>
    <td>1.5</td>
    <td>4</td>
    <td>2</td>
  </tr>
  <tr>
    <td>**Total**</td>
    <td>**8.6**</td>
    <td>**9.5**</td>
    <td>**2.25**</td>
  </tr>
</tbody>
</table>


</GridContainer>

#### Slender

<center>


   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Body-Scale-Rthro-Slender.png)


A Rthro Slender (Narrow) body scale [downloadable mannequin](../resources.md#references).




</center>

In the [Importer](../../studio/importer.md#avatar-general), use **Rig Type** > **Rthro Narrow** to import your model as a Slender body scale.




<GridContainer numColumns="2">



<center>Minimum (in studs)</center>

<table>
<thead>
  <tr>
    <th>Part</th>
    <th>X (width)</th>
    <th>Y (height)</th>
    <th>Z (depth)</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Head</td>
    <td>.5</td>
    <td>.5</td>
    <td>.5</td>
  </tr>
  <tr>
    <td>Arm</td>
    <td>.25</td>
    <td>1.5</td>
    <td>.25</td>
  </tr>
  <tr>
    <td>Torso</td>
    <td>.85</td>
    <td>1.7</td>
    <td>.7</td>
  </tr>
  <tr>
    <td>Leg</td>
    <td>.25</td>
    <td>1.4</td>
    <td>.5</td>
  </tr>
  <tr>
    <td>**Total**</td>
    <td>**1.35**</td>
    <td>**3.6**</td>
    <td>**.7**</td>
  </tr>
</tbody>
</table>





<center>Maximum (in studs)</center>

<table>
<thead>
  <tr>
    <th>Part</th>
    <th>X (width)</th>
    <th>Y (height)</th>
    <th>Z (depth)</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Head</td>
    <td>2</td>
    <td>2</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Arm</td>
    <td>1.5</td>
    <td>4</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Torso</td>
    <td>3</td>
    <td>3.5</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Leg</td>
    <td>1.5</td>
    <td>4</td>
    <td>2</td>
  </tr>
  <tr>
    <td>**Total**</td>
    <td>**6**</td>
    <td>**9.5**</td>
    <td>**2**</td>
  </tr>
</tbody>
</table>


</GridContainer>

#### Classic

<center>


   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/resources/Body-Scale-Classic.png)


A Classic body scale [downloadable mannequin](../resources.md#references).




</center>

In the [Importer](../../studio/importer.md#avatar-general), use **Rig Type** > **Default** to import your model as a Classic body scale.




<GridContainer numColumns="2">



<center>Minimum (in studs)</center>

<table>
<thead>
  <tr>
    <th>Part</th>
    <th>X (width)</th>
    <th>Y (height)</th>
    <th>Z (depth)</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Head</td>
    <td>.5</td>
    <td>.5</td>
    <td>.5</td>
  </tr>
  <tr>
    <td>Arm</td>
    <td>.25</td>
    <td>1.5</td>
    <td>.25</td>
  </tr>
  <tr>
    <td>Torso</td>
    <td>.85</td>
    <td>1.7</td>
    <td>.7</td>
  </tr>
  <tr>
    <td>Leg</td>
    <td>.25</td>
    <td>1.4</td>
    <td>.5</td>
  </tr>
  <tr>
    <td>**Total**</td>
    <td>**1.35**</td>
    <td>**3.6**</td>
    <td>**.7**</td>
  </tr>
</tbody>
</table>





<center>Maximum (in studs)</center>

<table>
<thead>
  <tr>
    <th>Part</th>
    <th>X (width)</th>
    <th>Y (height)</th>
    <th>Z (depth)</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Head</td>
    <td>1.5</td>
    <td>1.8</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Arm</td>
    <td>2</td>
    <td>3</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Torso</td>
    <td>4</td>
    <td>3.8</td>
    <td>2</td>
  </tr>
  <tr>
    <td>Leg</td>
    <td>1.5</td>
    <td>3.5</td>
    <td>2</td>
  </tr>
  <tr>
    <td>**Total**</td>
    <td>**8**</td>
    <td>**9.1**</td>
    <td>**2**</td>
  </tr>
</tbody>
</table>


</GridContainer>

### Triangle budgets

Although character body model geometries are typically created using quads, the Roblox Engine converts imported assets into tris. Each asset of your character model must not exceed our maximum tri budget. To quickly get the number of expected tris in your third-party modeling application, you can double the number of quads in your model.



When character body models are uploaded to Studio and created into assets for the Marketplace, the body is split into 6 individual assets: **DynamicHead**, **Torso**, **LeftArm**, **RightArm**, **LeftLeg**, **RightLeg**.



<table>
<thead>
  <tr>
    <th>Asset type</th>
    <th>Included mesh objects</th>
    <th>Maximum triangles</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>DynamicHead</td>
    <td>Head</td>
    <td>4000</td>
  </tr>
  <tr>
    <td>Torso</td>
    <td>UpperTorso, LowerTorso</td>
    <td>1750</td>
  </tr>
  <tr>
    <td>LeftArm </td>
    <td>LeftUpperArm, LeftLowerArm, LeftHand</td>
    <td>1248</td>
  </tr>
  <tr>
    <td>Right Arm</td>
    <td>RightUpperArm, RightLowerArm, RightHand</td>
    <td>1248</td>
  </tr>
  <tr>
    <td>LeftLeg </td>
    <td>LeftUpperLeg, LeftLowerLeg, LeftFoot</td>
    <td>1248</td>
  </tr>
  <tr>
    <td>Right Leg</td>
    <td>RightUpperLeg, RightLowerLeg, RightFoot</td>
    <td>1248</td>
  </tr>
  <tr>
    <td>Total</td>
    <td>Head, UpperTorso, LowerTorso, LeftUpperArm, LeftLowerArm, LeftHand, RightUpperArm, RightLowerArm, RightHand, LeftUpperLeg, LeftLowerLeg, LeftFoot, RightUpperLeg, RightLowerLeg, RightFoot</td>
    <td>10,742</td>
  </tr>
</tbody>
</table>

### Body parts

See the following specifications for the individual mesh objects that make up a character body model:

- **Naming Convention** - Limbs must all be specifically named:
  - UpperTorso_Geo
  - LowerTorso_Geo
  - LeftUpperArm_Geo
  - LeftLowerArm_Geo
  - LeftHand_Geo
  - RightUpperArm_Geo
  - RightLowerArm_Geo
  - RightHand_Geo
  - LeftUpperLeg_Geo
  - LeftLowerLeg_Geo
  - LeftFoot_Geo
  - RightUpperLeg_Geo
  - RightLowerLeg_Geo
  - RightFoot_Geo
  - Head_Geo
- **Caps** - Limbs must be capped, so that they form a full watertight mesh when separated from the body. Caps can be rounded or flat depending on design.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Modeling-Requirements-Caps.png)



<AlertTitle>Interested in creating a higher-fidelity avatar?</AlertTitle>



Higher-fidelity character body models require the same 15 mesh objects and naming structure. The only difference is that the mesh objects in higher-fidelity character body models can have [additional internal joints](#advanced-r15-rigs) in their rigging armatures. When these joints are present in a character body model, their corresponding mesh objects need to be [skinned](#skinning) for accurate deformation.



### Face accessories

Face accessories, such as eyebrows and eyelashes, are unique layered accessories that you can bundle with an avatar character body upload. Eyebrows and eyelashes cannot be uploaded as standalone accessories and must be bundled either with a character body or [makeup assets](../makeup/specifications.md). For more information on face accessories, see [Layered accessory specifications - Face accessories](../layered-accessories/specifications.md#face-accessories).

### Visibility

To ensure that avatar sizes are visually consistent, you must standardize body part visibility with the following requirements:

- **Opacity** - Body parts must be fully opaque.
- **Bounding Boxes** - Body part assets must take up a significant visible portion of their bounding box in a front, side, and back view.
  - Body parts, such as Torso, Left Arm, Right Leg, must take up at least 50% of body part's bounding box.
  - The head part must take up at least 50% of the mesh's bounding box.
    <GridContainer numColumns="2">
      

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Valid-Visibility.png)
        
An acceptable head mesh example that takes up a majority of the bounding box in the front view

      

      

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Invalid-Visibility.png)
        
A non-acceptable head mesh example that does not take up the appropriate amount of bounding box space in the front view

      

    </GridContainer>

## Attachments

Attachments are points that determine the specific location where accessories and in-game equippable objects attach to the character's body. Like many [character components](index.md#character-body-components), attachment points are set up in third-party modeling software and imported as [Attachment](../../reference/engine/classes/Attachment.md) objects.

The Importer automatically recognizes and converts mesh objects as attachment points if the objects include the affix `\_Att` and follow the naming conventions below. This only applies when importing meshes with caging data, such as bodies (accessory attachment points are created using the Accessory Fitting Tool). Check out examples of this implementation in any of Roblox's [downloadable reference models](../resources.md#references).

Generally, when placing attachment points, position them so they overlap halfway with the character model's mesh part.

  <GridContainer numColumns="2">
    

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Collar-Attachment-1.png)
      
Incorrect placement of collar attachments

    

    

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Collar-Attachment-2.png)
      
Correct placement of collar attachments

    

  </GridContainer>

For accessories that attach to the head, position the attachment point so it fits on the visible surface of the head mesh. Attachment points that float away from the visible head violate [Marketplace policy](../../marketplace/marketplace-policy.md#general-creation-guidelines).

  <GridContainer numColumns="2">
    

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/character-bodies/Correct-Head-Attachment.png)
      
Correct placement of head attachments

    

    

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/character-bodies/Incorrect-Head-Attachment.png)
      
Incorrect placement of head attachments

    

  </GridContainer>

Attachments must follow a specific naming convention and positional consistency:

<table>
<thead>
  <tr>
    <th>Mesh part</th>
    <th>Attachment name</th>
    <th>Details</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td rowspan="4">Head</td>
    <td>FaceCenter_Att</td>
    <td>Anywhere within mesh bounding box</td>
  </tr>
  <tr>
    <td>FaceFront_Att</td>
    <td>Front half of mesh bounding box</td>
  </tr>
  <tr>
    <td>Hat_Att</td>
    <td>Top half of mesh bounding box, can overlap with Hair_Att</td>
  </tr>
  <tr>
    <td>Hair_Att</td>
    <td>Top half of mesh bounding box, can overlap with Hat_Att</td>
  </tr>
  <tr>
    <td rowspan="5">UpperTorso</td>
    <td>LeftCollar_Att</td>
    <td>Left top half of mesh bounding box</td>
  </tr>
  <tr>
    <td>RightCollar_Att</td>
    <td>Right top half of mesh bounding box</td>
  </tr>
  <tr>
    <td>Neck_Att</td>
    <td>Top half of mesh bounding box</td>
  </tr>
  <tr>
    <td>BodyBack_Att</td>
    <td>Back half of mesh bounding box</td>
  </tr>
  <tr>
    <td>BodyFront_Att</td>
    <td>Front half of mesh bounding box</td>
  </tr>
  <tr>
    <td rowspan="4">LowerTorso</td>
    <td>Root_Att</td>
    <td>Must set to `0`, `0`, `0` position</td>
  </tr>
  <tr>
    <td>WaistFront_Att</td>
    <td>Front half of mesh bounding box, can overlap with WaistCenter_Att</td>
  </tr>
  <tr>
    <td>WaistBack_Att</td>
    <td>Back half of mesh bounding box</td>
  </tr>
  <tr>
    <td>WaistCenter_Att</td>
    <td>Anywhere in mesh bounding box, can overlap with WaistFront_Att</td>
  </tr>
  <tr>
    <td>RightUpperArm</td>
    <td>RightShoulder_Att</td>
    <td>Top half of mesh bounding box</td>
  </tr>
  <tr>
    <td>RightHand</td>
    <td>RightGrip_Att</td>
    <td>Anywhere in mesh bounding box. 

Orient grip attachments **perpendicular** to the lower arm bone. For example, for I-Pose (arms pointing down), set the grip attachment to `90`, `0`, `0` (grip attachment pointing forward).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Grip-Attachments-Right.png)</td>
  </tr>
  <tr>
    <td>LeftUpperArm</td>
    <td>LeftShoulder_Att</td>
    <td>Top half of mesh bounding box</td>
  </tr>
  <tr>
    <td>LeftHand</td>
    <td>LeftGrip_Att</td>
    <td>Anywhere in mesh bounding box. 

Orient grip attachments **perpendicular** to the lower arm bone. For example, for I-Pose (arms pointing down), set the grip attachment to `90`, `0`, `0` (grip attachment pointing forward).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Grip-Attachments-Left.png)</td>
  </tr>
  <tr>
    <td>RightFoot</td>
    <td>RightFoot_Att</td>
    <td>Anywhere in mesh bounding box</td>
  </tr>
  <tr>
    <td>LeftFoot</td>
    <td>LeftFoot_Att</td>
    <td>Anywhere in mesh bounding box</td>
  </tr>
</tbody>
</table>

## Rigging

Unlike generic rigs, humanoid models require a specific hierarchy and naming conventions for the internal bone or joint structure.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/importing-custom-3d-rigs/Birdcaller-Imported.jpeg)
    
Humanoid rig model

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/importing-custom-3d-rigs/Rig-Hierarchy-Birdcaller-Blender-Bones.png)
    
Humanoid rig bone structure (Blender)

  

</GridContainer>

### Standard R15 rigs

The following requirements are for **standard R15** rigs.

- **Rig Hierarchy** - Humanoid rigs require a specific bone or joint hierarchy and naming convention:

  - Root
    - HumanoidRootNode
      - LowerTorso
        - UpperTorso
          - Head (representing the base of the neck)
          - LeftUpperArm
            - LeftLowerArm
              - LeftHand
          - RightUpperArm
            - RightLowerArm
              - RightHand
        - LeftUpperLeg
          - LeftLowerLeg
            - LeftFoot
        - RightUpperLeg
          - RightLowerLeg
            - RightFoot

<BaseAccordion>



Blender standard humanoid rig hierarchy with all bones






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Rig-Hierarchy-Blender.png)



</BaseAccordion>

<BaseAccordion>



Maya standard humanoid rig hierarchy with all joints






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Rig-Hierarchy-Maya.png)



</BaseAccordion>

- **LowerTorso and Root** - The LowerTorso and Root bone or joint position must be set to `0`, `0`, `0`.
- **Pose** - Export your character model in an I-Pose, A-Pose, or T-Pose for the best Studio compatibility. The LeftUpperArm and RightUpperArm bones can be exported with rotation values to meet this requirement.

### Advanced R15 rigs

**Advanced R15** rigs have the same requirements as standard rigs, but they support up to 37 additional optional bones or joints for a higher level of realism with articulated hands, shoulders, and spine movements.

You do not need to include every optional bone or joint for an advanced R15 rig, but each optional bone or joint you include must follow a specific hierarchy and naming convention for the respective body part.





### Torso



<table>
<thead>
  <tr>
    <th>Hierarchy</th>
    <th>Example Rig Setup</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><ul><li>UpperTorso<ul><li>Spine<ul><li>Chest<ul><li>Head<ul><li>HeadBase</li></ul></li><li>RightClavicle<ul><li>RightUpperArm</li></ul></li><li>LeftClavicle<ul><li>LeftUpperArm</li></ul></li></ul></li></ul></li></ul></li></ul></td>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/specifications/High-Fidelity-Torso.png)</td>
  </tr>
</tbody>
</table>





### LeftHand



<table>
<thead>
  <tr>
    <th>Hierarchy</th>
    <th>Example Rig Setup</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><ul><li>LeftHand<ul><li>LeftHandThumb1<ul><li>LeftHandThumb2<ul><li>LeftHandThumb3</li></ul></li></ul></li><li>LeftHandIndex1<ul><li>LeftHandIndex2<ul><li>LeftHandIndex3</li></ul></li></ul></li><li>LeftHandMiddle1<ul><li>LeftHandMiddle2<ul><li>LeftHandMiddle3</li></ul></li></ul></li><li>LeftHandRing1<ul><li>LeftHandRing2<ul><li>LeftHandRing3</li></ul></li></ul></li><li>LeftHandPinky1<ul><li>LeftHandPinky2<ul><li>LeftHandPinky3</li></ul></li></ul></li></ul></li></ul></td>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/specifications/High-Fidelity-LeftHand.png)</td>
  </tr>
</tbody>
</table>





### RightHand



<table>
<thead>
  <tr>
    <th>Hierarchy</th>
    <th>Example Rig Setup</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><ul><li>RightHand<ul><li>RightHandThumb1<ul><li>RightHandThumb2<ul><li>RightHandThumb3</li></ul></li></ul></li><li>RightHandIndex1<ul><li>RightHandIndex2<ul><li>RightHandIndex3</li></ul></li></ul></li><li>RightHandMiddle1<ul><li>RightHandMiddle2<ul><li>RightHandMiddle3</li></ul></li></ul></li><li>RightHandRing1<ul><li>RightHandRing2<ul><li>RightHandRing3</li></ul></li></ul></li><li>RightHandPinky1<ul><li>RightHandPinky2<ul><li>RightHandPinky3</li></ul></li></ul></li></ul></li></ul></td>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/specifications/High-Fidelity-RightHand.png)</td>
  </tr>
</tbody>
</table>





### LeftFoot



<table>
<thead>
  <tr>
    <th>Hierarchy</th>
    <th>Example Rig Setup</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><ul><li>LeftFoot<ul><li>LeftToeBase</li></ul></li></ul></td>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/specifications/High-Fidelity-LeftFoot.png)</td>
  </tr>
</tbody>
</table>





### RightFoot



<table>
<thead>
  <tr>
    <th>Hierarchy</th>
    <th>Example Rig Setup</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><ul><li>RightFoot<ul><li>RightToeBase</li></ul></li></ul></td>
    <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/specifications/High-Fidelity-RightFoot.png)</td>
  </tr>
</tbody>
</table>






<BaseAccordion>



Blender humanoid rig hierarchy with all optional bones






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/R15Plus-Rig-Hierarchy-Blender.png)



</BaseAccordion>

<BaseAccordion>



Maya humanoid rig hierarchy with all optional joints






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/R15Plus-Rig-Hierarchy-Maya.png)



</BaseAccordion>





Make sure that you skin each additional bone or joint's corresponding mesh object for accurate deformation.



After you [import an advanced R15 character rig](import.md) into Studio, you **must** insert [HumanoidRigDescription](../../reference/engine/classes/HumanoidRigDescription.md) and/or [DigitsRigDescription](../../reference/engine/classes/DigitsRigDescription.md) objects into your rig to be able to sell your character on the Marketplace, and for your animations to work properly:

- [HumanoidRigDescription](../../reference/engine/classes/HumanoidRigDescription.md) objects are necessary for animating individual body parts and adjusting behavioral characteristics of the rig, such as each bone or joint's size and range of motion.
- [DigitsRigDescription](../../reference/engine/classes/DigitsRigDescription.md) objects are necessary for hand articulation. Your character needs one for each hand with optional bone or joints.

Both of these object types detect bones or joints by their naming conventions, so it is very important to ensure every optional bone or joint is named correctly following the table above **before** you import your character rig into Studio. For a set of advanced R15 rigs that you can reference, see [Resources - Advanced R15 rigs](../resources.md#advanced-r15-rigs).

## Skinning

Roblox supports skinning for rigged meshes. For more details on implementing skinned meshes in Studio, see [Rigging and Skinning](../../art/modeling/rigging.md).

The following requirements are for skinning character bodies:

- **Max Influences** - A vertex can not be influenced by more than 4 bones or joints.
- **No Root Influences** - Do not apply influences to the Root bone or joint.
- **Symmetry** - When possible, maintain symmetry when applying influences to a rig.

## Facial animation

For information on required facial animation support, see [head specifications](../dynamic-heads/specifications.md#facs-poses).

## Textures

- Textures for Marketplace assets can't exceed 2048x2048 resolution.
- Textures created for accessories must meet Roblox's [texture specifications](../../art/modeling/texture-specifications.md). High resolution textures are automatically converted to lower-resolution textures to optimize performance.
- Avatar characters must follow Roblox's [texture specifications](../../art/modeling/texture-specifications.md). Characters created for the Marketplace can take advantage of [custom skin tones](#custom-skin-tone), which use alpha layers to allow users to select their own base color.

### Custom skin tone

When texturing an avatar character body model where the user can set their own skin tone, set the exposed skin areas as transparent so a default color or texture is not baked into the texture. When rendering, Studio applies the transparent layer on top without any layer effects. This step applies mostly to human-like characters with exposed skin that you intend users to customize.

The following are examples of skin tone shading for the face, and you can apply this process with any part of an avatar with exposed skin:

<GridContainer numColumns="2">


  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/mesh-requirements/Face-Tone-Transparent.png)




  - Use 100% opacity for areas not related to a customized skin tone, such as eyes and brows.
  - When applying shading, use black at low opacity and adjust opacity when needed.
  - For areas that are partially translucent, such as shading contours or certain cosmetic features, leave some transparency for partial visibility of the skin tone.
  - You should consistently test out how various colors layers can interact with your shading.


</GridContainer>

<GridContainer numColumns="4">
  

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/mesh-requirements/Face-Tone-Beige.png)
  
Beige

  

  

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/mesh-requirements/Face-Tone-Blue.png)
  
Blue

  

  

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/mesh-requirements/Face-Tone-Brown.png)
  
Brown

  

  

  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/mesh-requirements/Face-Tone-Pink.png)
  
Pink

  

</GridContainer>

## Outer cages

Outer cages on your character model allow your character to wear layered accessories, such as shirts and jackets that stretch and wrap around the body. Review the following list for requirements on adding outer cage meshes to your character body model:

- Use Roblox's [Avatar Setup](../../avatar-setup/index.md) or Roblox's [body cage templates](../resources.md#project-files) to ensure naming conventions and other configurations are correct.
- **Naming Conventions** - The outer cage of a body part must be named after the primary mesh object with **\_OuterCage** affixed, for example `LeftUpperArm_OuterCage`.
- **Vertices and UV Map** - Don't delete vertices or alter the UVs on outer cages as this can cause errors when importing in Studio or when equipping onto a character. Use Roblox's provided templates for cage meshes to ensure compatibility with other layered assets.
- **Symmetry and consistency** - Keep each face of your geometry consistently sized and retain symmetry wherever possible by using symmetry tools in your modeling software.
- For information on dynamic head cages and best practices when caging, see [Dynamic head specifications](../dynamic-heads/specifications.md#outer-cage).



Character bodies only require an outer cage, but layered accessories require both an inner and outer cage to deform properly. For more information, see [Layered accessory specifications - Cage meshes](../layered-accessories/specifications.md#cage-meshes).



## Marketplace requirements

Along with the other technical requirements listed, your items must meet the following additional specifications before uploading them to the Marketplace to sell:

- Ensure that your character bodies adhere to [Marketplace policies](../../marketplace/marketplace-policy.md).
- Whenever applicable, ensure that your character bodies adhere to Roblox's [custom mesh specifications](../../art/modeling/specifications.md).
- Object [Material](../../reference/engine/classes/MeshPart.md) is set to `Plastic`.
- Object [Transparency](../../reference/engine/classes/MeshPart.md) is set to `0`.
- Object [VertexColor](../../reference/engine/classes/MeshPart.md) is the default `1, 1, 1`.
- If your character's head includes separate eyelash and eyebrow assets, you must add them to your character body model as [Accessory](../../reference/engine/classes/Accessory.md) objects. For more information, see [Publish bodies with eyelashes and eyebrows](../../art/accessories/publish-eyebrows-eyelashes.md).
- Your [Model](../../reference/engine/classes/Model.md) instance doesn't contain extraneous objects, like [Script](../../reference/engine/classes/Script.md) or additional [Part](../../reference/engine/classes/Part.md) instances.

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
