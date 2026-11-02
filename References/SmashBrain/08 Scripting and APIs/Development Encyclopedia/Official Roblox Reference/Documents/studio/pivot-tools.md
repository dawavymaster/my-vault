---
title: Pivot tools — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: studio/pivot-tools.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/pivot-tools.md
license: CC-BY-4.0 prose; MIT code samples
---

# Pivot tools

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/pivot-tools.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The **pivot** tools and related properties give you full control over the points around which objects rotate and translate.

## Interactive Studio tools

The interactive Studio tools are located in the **Model** tab toolbar.

[Upstream media: Pivot tool highlighted in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Pivot.png)

When **Pivot** is toggled on, you can move or rotate the pivot point of a [part](../parts/index.md) or [model](../parts/models.md). Once set, rotation and scaling occur around the pivot point. For more information, see [setting a primary part](../parts/models.md#set-a-primary-part).

The following diagrams show example pivot locations in relation to object bounds.





### Center


[Upstream media: A blue cube with its pivot point set in the center of the cube. A green circle represents the object](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/Edit-Pivot-Center-A.jpg)




### Corner


[Upstream media: A blue cube with its pivot point set on a corner of the cube. A green circle represents the object](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/Edit-Pivot-Corner-A.jpg)




### Outside Object Bounds


[Upstream media: A blue cube with its pivot point set on outside of the cube](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/Edit-Pivot-Outside-A.jpg)





When you rotate the pivot of a [model](../parts/models.md), the bounding box of the model also rotates.





### Orientation = (0, 90, 0)


[Upstream media: A model of a purple, blue, and red block with its pivot point set on a the edge of the model](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/Edit-Pivot-Model-A.jpg)




### Orientation = (0, 135, 0)


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/Edit-Pivot-Model-B.jpg)




### Orientation = (0, 180, 0)


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/Edit-Pivot-Model-C.jpg)





You can specify a [PrimaryPart](../reference/engine/classes/Model.md) for models, which is a [BasePart](../reference/engine/classes/BasePart.md) within the model that you can use as a positional basis. In terms of pivot points:

<ol type="A">
<li>When you assign a [PrimaryPart](../reference/engine/classes/Model.md) to a model, the existing pivot changes to the pivot point of the [PrimaryPart](../reference/engine/classes/Model.md). If you later unassign/clear the [PrimaryPart](../reference/engine/classes/Model.md), the pivot point resets to the **center** of the model's bounding box.</li>
<li>If you **delete** the [PrimaryPart](../reference/engine/classes/Model.md) from a model, the pivot point remains in the same location and does **not** revert to its previous position. This prevents a sudden "jump" if you delete any parts from the model.</li>
</ol>





### Initial Pivot Point


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/PrimaryPart-1.jpg)




### A. PrimaryPart Assigned


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/PrimaryPart-2.jpg)




### B. PrimaryPart Deleted


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/PrimaryPart-3.jpg)





### Snap

The **Snap** checkbox, available by click‑holding the small corner arrow on the **Pivot** button, toggles whether the pivot point snaps to **hotspots** such as corners, edges, or centers when you move it with the **Edit&nbsp;Pivot** tool. When snapping is enabled, hotspots display as small magenta points.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/Hotspots-Part.jpg)
    
Hotspots on a part

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/pivot-tools/Hotspots-Model.jpg)
    
Hotspots on a model

  

</GridContainer>

### Reset

The **Reset** button moves the pivot point to the **center** of an object or model's bounding box. This operation is useful after you've changed the composition of a model and wish to place its pivot point at the center of its new bounding box.

[Upstream media: Pivot Reset tool highlighted in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Pivot-Reset.png)

## Pivot properties

In addition to the interactive tools, pivot values can be directly set in the [Properties](properties.md) window.

<table>
<thead>
  <tr>
    <th>Property</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>**Origin Position**</td>
    <td>Current world location of the object based on its pivot point rather than its bounding box. Useful for setting the precise location of a [Model](../reference/engine/classes/Model.md).</td>
  </tr>
  <tr>
    <td>**Origin Orientation**</td>
    <td>Current orientation of the object based around its pivot point rather than its bounding box.</td>
  </tr>
  <tr>
    <td>**Pivot Offset Position**</td>
    <td>Precise location of the pivot relative to the object.&sup1;</td>
  </tr>
  <tr>
    <td>**Pivot Offset Orientation**</td>
    <td>Precise pivot orientation.&sup1;</td>
  </tr>
    <tr>
    <td>**World Pivot Position**</td>
    <td>The precise world location of the pivot for [Models](../reference/engine/classes/Model.md) without a [PrimaryPart](../reference/engine/classes/Model.md). If a [PrimaryPart](../reference/engine/classes/Model.md) is set, the model will use **Pivot&nbsp;Offset&nbsp;Position** since the pivot becomes relative to that part.&sup1;</td>
  </tr>
    <tr>
    <td>**World Pivot Orientation**</td>
    <td>The precise world orientation for [Models](../reference/engine/classes/Model.md) without a [PrimaryPart](../reference/engine/classes/Model.md). If a [PrimaryPart](../reference/engine/classes/Model.md) is set, the model will use **Pivot&nbsp;Offset&nbsp;Orientation** since the pivot becomes relative to that part.&sup1;</td>
  </tr>
</tbody>
</table>


<sup>1</sup> Changing this property will not move or rotate the object.


## Manipulate pivots in scripts

Beyond the Studio tools, pivot points can be accessed and manipulated in scripts.

<table>
<thead>
  <tr>
    <th>Function or Property</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[GetPivot()](../reference/engine/classes/PVInstance.md)</td>
    <td>Queries the current world location of an object's pivot as a [CFrame](../reference/engine/datatypes/CFrame.md). This returns an object's position in 3D space regardless of whether it's an individual part or a [Model](../reference/engine/classes/Model.md).</td>
  </tr>
  <tr>
    <td>[PivotTo()](../reference/engine/classes/PVInstance.md)</td>
    <td>Moves the object such that its pivot will be located at the specified [CFrame](../reference/engine/datatypes/CFrame.md). This allows for uniform object movement of both individual parts and models.</td>
  </tr>
  <tr>
    <td>[BasePart.PivotOffset](../reference/engine/classes/BasePart.md)</td>
    <td>The [CFrame](../reference/engine/datatypes/CFrame.md) which specifies the pivot offset; effectively the offset of the pivot from the [CFrame](../reference/engine/datatypes/CFrame.md) of the [BasePart](../reference/engine/classes/BasePart.md).&sup2;</td>
  </tr>
  <tr>
    <td>[Model.WorldPivot](../reference/engine/classes/BasePart.md)</td>
    <td>For [Models](../reference/engine/classes/Model.md) without a [PrimaryPart](../reference/engine/classes/Model.md), the [CFrame](../reference/engine/datatypes/CFrame.md) which specifies the model's pivot in world space. If a [PrimaryPart](../reference/engine/classes/Model.md) is set, the model will use [BasePart.PivotOffset](../reference/engine/classes/BasePart.md) since the pivot becomes relative to that part.&sup2;</td>
  </tr>
</tbody>
</table>


<sup>2</sup> Changing this property will not move or rotate the object.

Related: [Subject index](../../Indexes/studio.md) · [Reference home](../../INDEX.md)
