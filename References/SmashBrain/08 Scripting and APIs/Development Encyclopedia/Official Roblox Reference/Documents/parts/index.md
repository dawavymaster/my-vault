---
title: Parts — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: parts/index.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/index.md
license: CC-BY-4.0 prose; MIT code samples
---

# Parts

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/index.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

[Parts](../reference/engine/classes/Part.md) are descendants of the [BasePart](../reference/engine/classes/BasePart.md) class and are Roblox's
primitive building blocks with properties like position, size, orientation, and
color. You can use basic parts as is, or you can apply [solid
modeling](/parts/solid-modeling) operations to combine parts into more complex
shapes.

For advanced and intricate 3D models, you can also import third-party model
files as [MeshParts](../reference/engine/classes/MeshPart.md) as outlined in [Meshes](meshes.md).

<GridContainer numColumns="3">
  

    [Upstream media: A single gray sphere part](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Sphere.png)
    
Basic sphere part

  

  

    [Upstream media: A bright blue hollow bowl that was made with solid modeling operations.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Part-Example-CSG.jpg)
    
Bowl created with solid modeling

  

	

    [Upstream media: A high-quality treasure chest mesh with a texture.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Mesh-Example.jpg)
    
Mesh with texture

  

</GridContainer>

By default, parts are rigid bodies that follow real-world physical mechanics,
including gravity, collision, and momentum. You can connect related parts
together as a single [assembly](../physics/assemblies.md) using a
[WeldConstraint](../reference/engine/classes/WeldConstraint.md), or a joint like [Motor6D](../reference/engine/classes/Motor6D.md) or [Bone](../reference/engine/classes/Bone.md). As an
assembly, the connected parts act as a single rigid entity, referencing a common
position, orientation, and scale.

You can use a [Model](../reference/engine/classes/Model.md) container to group related parts together and access
the group as a single assembly in the [Explorer](../studio/explorer.md). See
[Models](models.md) for more information.

## Basic part types

[Part](../reference/engine/classes/Part.md) objects can take the shape of blocks, spheres, cylinders, wedges, or corner wedges. In addition, [TrussPart](../reference/engine/classes/TrussPart.md) acts as a truss beam that characters can climb like a ladder.





	

	[Upstream media: A single Block part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Block.png)
	
<center>Block</center>

	





	

	[Upstream media: A single Sphere part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Sphere.png)
	
<center>Sphere</center>

	





	

	[Upstream media: A single Cylinder part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Cylinder.png)
	
<center>Cylinder</center>

	





	

	[Upstream media: A single Wedge part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Wedge.png)
	
<center>Wedge</center>

	





	

	[Upstream media: A single Corner Wedge part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Basic-Part-Corner-Wedge.png)
	
<center>Corner Wedge</center>

	






## Part properties

Each part has a variety of properties that you can customize through the [Properties](../studio/properties.md) window.

[Upstream media: A close up view of the Properties window with the Appearance and Transform properties highlighted.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Sections-Example.png)

The following are commonly utilized properties:

- [Anchored](../reference/engine/classes/BasePart.md) controls if physics affects the position of the part. When this property is set to true, the part never changes position due to gravity or any other force. You should anchor most parts in your game or gravity and physics will affect your parts as soon as the game runs.

  

  To view lighted outlines around the base of anchored parts in order to visualize which parts cannot move under gravity or physics, toggle on **Anchored&nbsp;parts** from the [Visualization&nbsp;Options](../studio/ui-overview.md#visualization-options) widget in the upper‑right corner of the 3D viewport.
  


- [CanCollide](../reference/engine/classes/BasePart.md) controls whether or not a part can collide with other parts. When this property is set to true, the part is impenetrable and the physics engine accounts for it within your game. Conversely, when this property is set to false, the part can pass through anything, and the physics engine does **not** account for it.
- [Transparency](../reference/engine/classes/BasePart.md) sets a part's visibility to any value between the default value of 0 (fully visible) and 1 (fully transparent). If you have many partially transparent parts, they can slow down performance. To alleviate this, merge them using [solid modeling](solid-modeling.md).

## Insert parts

The **Part** insertion button, accessible from the **Home** and **Model** tab toolbars, inserts a new part into the workspace. Click‑holding over the small corner arrow on the button lets you select either **Block**, **Sphere**, **Wedge**, **Corner&nbsp;Wedge**, or **Cylinder**.

[Upstream media: Part tool and its part type picker menu.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Insert-Part-Widget.png)



To insert a [TrussPart](../reference/engine/classes/TrussPart.md) (not available on the insertion menu), use the [Explorer](../studio/explorer.md) as outlined [here](../studio/explorer.md#insert-and-parent).



## Select parts

As you hover over parts in the 3D viewport, they are outlined to indicate their potential selection. You can select an outlined part by clicking it, or you can select multiple parts by holding <kbd>Shift</kbd>, <kbd>Ctrl</kbd>, or <kbd>⌘</kbd> as you hover over and click them. See [here](../studio/ui-overview.md#object-selection) for advanced methods of selecting parts in the viewport.

[Upstream media: Multiple models selected in 3D viewport](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Editor-Window-Object-Selection.jpg)

## Transform parts

You can move, scale, and rotate selected parts either through modeling tools or by setting a new position, size, or orientation in the [Properties](#part-properties) window.

[Upstream media: Transform tools indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Transform-Tools.png)

<GridContainer numColumns="3">
  

    [Upstream media: Move draggers shown on part in 3D viewport.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Move-SM.png)
    
Move

  

  

    [Upstream media: Scale draggers shown on part in 3D viewport.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Scale-SM.png)
    
Scale

  

  

    [Upstream media: Rotate draggers shown on part in 3D viewport.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Rotate-SM.png)
    
Rotate

  

</GridContainer>

When using the tools, you can move, scale, or rotate parts in either **world** orientation or **local** orientation by pressing <kbd>Ctrl</kbd><kbd>L</kbd> on Windows or <kbd>⌘</kbd><kbd>L</kbd> on Mac. When you enable local orientation,
the arrow axis indicators change to a part's local orientation, and an **L** indicator displays.



  

### World


    [Upstream media: An angled block part with draggers in World orientation mode.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Move-World-Orientation.png)
  

  

### Local


    [Upstream media: An angled block part with draggers in Local orientation mode.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Move-Local-Orientation.png)
  





Tool transform **snapping** increments are based on **studs** for moving/scaling or **degrees** for rotating, each adjustable in the toolbar. While transforming, you can temporarily toggle snapping by holding the <kbd>Shift</kbd> key.

[Upstream media: Transform snapping tools indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Transform-Snapping.png)



To quickly jump to the **move/scale** increment input, press <kbd>Shift</kbd><kbd>2</kbd>. To quickly jump to the **rotate** increment input, press <kbd>Alt</kbd><kbd>R</kbd> (Windows) or <kbd>⌥</kbd><kbd>R</kbd> (Mac).



### Move

You can move a selected part to a new position using the **Move** tool (default shortcut <kbd>2</kbd>) or by **cursor&nbsp;dragging**. While moving a part, you can temporarily toggle snapping by holding <kbd>Shift</kbd>.





### Move Tool



To move a part by an axis dragger along the **X**, **Y**, or **Z** axis, click/drag an arrow pointing along the desired axis of movement.

[Upstream media: A block part with the Move tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Move.png)

After releasing the drag, the numerical **distance indicator** remains visible. If desired, fine‑tune the distance that was moved by clicking inside the indicator and entering any number.

[Upstream media: A moved part showing the distance moved in an indicator/input field](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Move-Indicator.png)

If you drag a part by its [pivot](../studio/pivot-tools.md) point while the **Move** tool is selected, the pivot will "soft&nbsp;snap" to surfaces and edges of nearby parts.

[Upstream media: A block part with an offset pivot soft-snapping to the surface of a nearby part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Move-Pivot-Snap.png)





### Cursor Drag


To move a part by cursor dragging, click anywhere on the part to grab it. If snapping is **enabled**, a ruler will appear as you hover, showing what point you'll grab the part by. As you drag the part around, another ruler will appear on the surface/edge of nearby parts, indicating alignment of the grab point.

[Upstream media: A block part showing the grab point and snapping ruler on a neighboring part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Move-Ruler-Snap.png)

If snapping is **disabled**, the part will "soft&nbsp;snap" to surfaces and edges of nearby parts.

[Upstream media: A block part soft-snapping to the corner edges of a neighboring part.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Move-Cursor-Drag-Snap.png)

While cursor dragging, <kbd>T</kbd> and <kbd>R</kbd> can be used to quickly rotate the part in 90&deg; increments around the point you picked it up by. <kbd>T</kbd> tilts the part 90&deg; towards the camera, while <kbd>R</kbd> rotates the part 90&deg; around the normal of the hovered surface.

[Upstream media: Diagram showing how parts can be tilted and rotated with the T and R keys respectively.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Move-Cursor-Drag-T-R.png)





### Scale

To scale (resize) a selected part along the **X**, **Y**, or **Z** axis, use the **Scale** tool (default shortcut <kbd>3</kbd>) and click/drag a handle. While dragging, you can temporarily toggle snapping by holding <kbd>Shift</kbd>.

[Upstream media: A block part with the Scale tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Scale.png)

### Rotate

To rotate a selected part around the **X**, **Y**, or **Z** axis, use the **Rotate** tool (default shortcut <kbd>4</kbd>) and click/drag a rotation ring. While dragging, you can temporarily toggle snapping by holding <kbd>Shift</kbd>.

[Upstream media: A block part with the Rotate tool](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Transform-Rotate.png)



In addition to using the **Rotate** tool, you can quickly rotate selected objects 90&deg; about their **X** axis by pressing <kbd>Ctrl</kbd><kbd>T</kbd> (<kbd>⌘</kbd><kbd>T</kbd>) or 90&deg; about their **Y** axis by pressing <kbd>Ctrl</kbd><kbd>R</kbd> (<kbd>⌘</kbd><kbd>R</kbd>).



## Other actions

### Group

You can group objects into a [model](models.md) by selecting them and clicking the **Group** button. This action has a default shortcut of <kbd>Ctrl</kbd><kbd>G</kbd> (Windows) or <kbd>⌘</kbd><kbd>G</kbd> (Mac).

Alternatively, you can group objects into a [folder](../studio/explorer.md#organizing-by-folders) by click‑holding over the small corner arrow on the button and selecting **Group&nbsp;as&nbsp;Folder** (default shortcut of <kbd>Alt</kbd><kbd>Ctrl</kbd><kbd>G</kbd> or <kbd>⌥</kbd><kbd>⌘</kbd><kbd>G</kbd>).

[Upstream media: Group tool indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Group.png)

To **ungroup** an existing model or folder, select **Ungroup** from the **Edit** menu (default shortcut of <kbd>Ctrl</kbd><kbd>U</kbd> or <kbd>⌘</kbd><kbd>U</kbd>).

### Anchor

The **Anchor** toggle controls whether the part will be **immovable** by physics. When [Anchored](../reference/engine/classes/BasePart.md), a part will never change position due to gravity, other parts collisions, overlapping other parts, or any other physics-related causes. This action has a default shortcut of <kbd>Alt</kbd><kbd>A</kbd> (Windows) or <kbd>⌥</kbd><kbd>A</kbd> (Mac).

[Upstream media: Anchor toggle indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Anchor.png)



If you prefer a click-to-toggle workflow in the 3D viewport, click‑hold over the small corner arrow on the **Anchor** button and enable **Click&nbsp;object&nbsp;to&nbsp;anchor**. Once enabled, the tool operates as a "key" for both states&nbsp;&mdash; clicking on an unanchored object in the viewport anchors it, while clicking on an anchored object unanchors it.



### Color

While a part is gray by default, you can change it to any color through the following methods.





### Color Button


Clicking the **Color** button applies the selected color to all selected parts. You can choose a color by click‑holding over the small corner arrow on the **Color** button to reveal a hexagonal picker.

[Upstream media: Color widget](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Color-Picker.png)



If you prefer a fill/paint workflow in the 3D viewport, enable **Click&nbsp;object&nbsp;to&nbsp;apply&nbsp;color** at the bottom of the hexagonal picker popup and then click parts in the viewport to apply the chosen color.






### Color Popup


The **Color** popup allows you to set a color through your operating system's color picker widget. To access it, navigate to the [Properties](../studio/properties.md) window and click the small box to the left of the [Color](../reference/engine/classes/BasePart.md) property.

[Upstream media: A close up view of the Properties window with the Color property](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Color-Picker.png)




### RGB Value


To define a specific RGB color value for a part, enter an RGB value into the
[Color](../reference/engine/classes/BasePart.md) property field.

[Upstream media: A close up view of the Properties window with the Color property](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Color-RGB-Entry.png)





### Material

Similar to [color](#color), you can customize a part's [material](materials.md) to simulate real‑world materials such as wood, glass, or fabric. Click‑holding over the small corner arrow on the **Material** button reveals the [material](materials.md) picker.

[Upstream media: Material widget](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Material-Picker.png)

When selecting a material, consider the following:

- **Material affects the physical traits of a part, not just its appearance**. For example, the [Concrete](../reference/engine/enums/Material.md) material is heavier than the [Plastic](../reference/engine/enums/Material.md) material, so a concrete brick will have higher density than a plastic brick and sink in water faster.

- Some materials have special physical effects. For example, parts will appear to glow if they are set to the [Neon](../reference/engine/enums/Material.md) material.

  <GridContainer numColumns="3">
    

      [Upstream media: An angled red block part with a smooth plastic material.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Material-SmoothPlastic.png)
      
SmoothPlastic

    

    

      [Upstream media: An angled red block part with a glowing neon material.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/parts/Material-Neon.png)
      
Neon

    

  </GridContainer>

See [Materials](materials.md) for more information on how to apply both
default and custom materials to parts.

### Lock

The **Lock** toggle controls whether the part can be selected from the 3D viewport. This action has a default shortcut of <kbd>Alt</kbd><kbd>L</kbd> (Windows) or <kbd>⌥</kbd><kbd>L</kbd> (Mac).

[Upstream media: Lock tool indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Lock.png)



If you prefer a click-to-toggle workflow in the 3D viewport, click‑hold over the small corner arrow on the **Lock** button and enable **Click&nbsp;object&nbsp;to&nbsp;lock**. Once enabled, the tool operates as a "key" for both states&nbsp;&mdash; clicking on an unlocked object in the viewport locks it, while clicking on a locked object unlocks it.



To unlock all objects, select **Unlock All** from the **Edit** menu.

Related: [Subject index](../../Indexes/parts.md) · [Reference home](../../INDEX.md)
