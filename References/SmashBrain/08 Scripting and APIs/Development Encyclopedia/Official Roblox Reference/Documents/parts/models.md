---
title: Models — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: parts/models.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/models.md
license: CC-BY-4.0 prose; MIT code samples
---

# Models

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/parts/models.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

**Models** are containers for physical objects that you can use to organize your workspace and group your assets, such as parts, welds, or joints. While models often contain connected parts known as an [assembly](../physics/assemblies.md), they can also contain any number of individual parts or objects, such as scripts, attachments, or other models.

To demonstrate, avatar characters are a single [Model](../reference/engine/classes/Model.md) containing the appropriate humanoid parts, joints, and scripts necessary for runtime behavior:

<GridContainer numColumns="2">
	

		[Upstream media: An example character model of a humanoid monster girl in a dark purple dress.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/model-objects/Model-Example-3D.jpg)
		
A model named Octavia

	

	

    	[Upstream media: The groupings which comprise the Octavia model in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/model-objects/Model-Example-Hierarchy.png)
    	
The groupings that comprise the model

    

</GridContainer>

## Create models



You can create models using any open use or restricted asset, but any restricted assets that you don't have [explicit permission](../projects/assets/privacy.md#view-permissions) to use are **not** visible or audible at runtime unless the game itself has permission to use those assets.



There are two ways to create models:

- Group objects together to automatically form a [Model](../reference/engine/classes/Model.md) object.
- Insert an empty [Model](../reference/engine/classes/Model.md) object into the Workspace, then manually add child objects to the model.

To create a model using the grouping method:

1. In the **Explorer** window or 3D viewport, select every object that you want to group into a model.
1. Right-click on one of the objects and select **Group**, or press <kbd>Ctrl</kbd><kbd>G</kbd> on Windows or <kbd>⌘</kbd><kbd>G</kbd> on Mac. A new [Model](../reference/engine/classes/Model.md) object displays with all of the objects that make up the model nested underneath.

   [Upstream media: A close up view of the Explorer window. A Model object is highlighted with three nested children.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/model-objects/Model-Group-Simple.png)



To completely ungroup a model back to its original objects, right-click it and select **Ungroup**, or press <kbd>Ctrl</kbd><kbd>U</kbd> on Windows or <kbd>⌘</kbd><kbd>U</kbd> on Mac.



### Set a primary part

If you have a model with parts that are joined together through physical joints like [WeldConstraints](../reference/engine/classes/WeldConstraint.md) or [Motor6Ds](../reference/engine/classes/Motor6D.md), you should specify a [BasePart](../reference/engine/classes/BasePart.md) within the model to become a [PrimaryPart](../reference/engine/classes/Model.md). A model's [PrimaryPart](../reference/engine/classes/Model.md) is the physical reference that specifies which [BasePart](../reference/engine/classes/BasePart.md) the pivot point and bounding box should move with when the model changes position or orientation.

To set a primary part:

1. In the **Explorer** window, select a model.
1. In the **Properties** window, select the **PrimaryPart** property. Your cursor changes.
1. Back in the **Explorer** window, select the part that you want to become your primary part.

## Select models

As you hover over models in the viewport, they are outlined to indicate their potential selection. You can select an outlined model by clicking it, or you can select multiple models by holding <kbd>Shift</kbd>, <kbd>Ctrl</kbd>, or <kbd>⌘</kbd> as you hover over and click them.

[Upstream media: A warehouse view in the 3D viewport. Multiple models are selected and highlighted with a light blue outline.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Editor-Window-Object-Selection.jpg)

As models typically contain multiple child [parts](index.md) or [meshes](meshes.md), some children may be hidden from view. To select a specific child without moving the camera around or locating the child in the [Explorer](../studio/explorer.md) hierarchy, click while holding <kbd>Alt</kbd> on Windows or <kbd>⌥</kbd> on Mac to perform [selection cycling](../studio/ui-overview.md#selection-cycling).



  [Upstream media: Video showing selection cycling through a model](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Selection-Cycling.mp4)

  
Selection cycling




## Transform models

You can move, scale, or rotate a model using the Studio [transform](index.md#transform-parts) tools. Unless you've set a [primary part](#set-a-primary-part), a model transforms based on the center of its bounding box.

Additionally, within a [Script](../reference/engine/classes/Script.md) or [LocalScript](../reference/engine/classes/LocalScript.md), you can move or rotate a model through the following methods:

<table>
<thead>
  <tr>
    <th>Method</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>[MoveTo()](../reference/engine/classes/Model.md)</td>
	<td>Moves the model's [PrimaryPart](../reference/engine/classes/Model.md) to the given position. If a primary part has not been specified, the root part of the model will be used.</td>
  </tr>
  <tr>
    <td>[PivotTo()](../reference/engine/classes/PVInstance.md)</td>
	<td>Transforms the model along with all of its descendant [PVInstances](../reference/engine/classes/PVInstance.md) such that the pivot is located at the specified [CFrame](../reference/engine/datatypes/CFrame.md).</td>
  </tr>
  <tr>
    <td>[TranslateBy()](../reference/engine/classes/Model.md)</td>
	<td>Shifts a model by the given [Vector3](../reference/engine/datatypes/Vector3.md) offset, preserving the model's orientation.</td>
  </tr>
</tbody>
</table>

## Model behaviors

While models act similarly to [Folder](../reference/engine/classes/Folder.md) objects for most purposes in your game, they also exhibit some unique behaviors.

### Character models

When a [Humanoid](../reference/engine/classes/Humanoid.md) is present inside a model that contains a [Part](../reference/engine/classes/Part.md) named **Head**, Roblox displays a name and/or health bar above that part. For more information, see [Character Name/Health Display](../characters/name-health-display.md).

[Upstream media: Character display information above an in-game avatar.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/avatar/name-health-display/Display-Indicated.jpg)

### Destroy height

To prevent parts that have fallen off of a game's map from continuing to fall forever, Studio automatically destroys parts that fall below the [Workspace.FallenPartsDestroyHeight](../reference/engine/classes/Workspace.md) value. If a part destroyed due to this behavior is the last part in a model, then that model will also be destroyed.

## Model streaming

Instance [streaming](../workspace/streaming/index.md) dynamically loads and unloads [Models](../reference/engine/classes/Model.md) on a player's device as their character explores the 3D world. With streaming enabled, you can specify the way each model should be treated under streaming behavior. For example, a model set to [Persistent](../workspace/streaming/index.md#persistent) will never stream out, or a model set to [Atomic](../workspace/streaming/index.md#atomic) will stream in and out as a single unit with all of its descendants. For more information, see [per-model streaming controls](../workspace/streaming/index.md#per-model-streaming-controls).

Because the 3D content that exists on the client changes dynamically in a streaming-enabled game, models might suddenly disappear, which can be visually jarring for the player. To avoid this situation, you can set specific models to render as optimized "SLIM" meshes or as lower resolution "imposter" meshes when streamed out. See [model level of detail](../workspace/streaming/techniques.md#model-level-of-detail).

## Upload models

When you upload or import a `.gltf`, `.fbx` and `.obj` model file to the cloud using the [Importer](../art/accessories/creating-rigid/importing.md), Roblox represents it as a cloud-based asset with a unique corresponding ID. This cloud-based asset system allows you to store models through Roblox and reuse them across the platform in various contexts without maintaining local copies as part of each saved Studio game.

To upload a model you made in Studio:

1. In the **Explorer** window, right-click your model. A contextual menu displays.
2. Select **Save to Roblox**. The **Asset Configuration** window displays.
3. In the **Asset Configuration** window,

   1. Set **Content Type** to **Development Item**.
   1. Set **Asset Category** to **Model**.
   1. Complete the following fields:

      - **Title** - The name of your model.
      - **Description** - A short description of your model.
      - **Creator** - Use the dropdown to select if you'd like to publish this asset as an individual or as part of an associated group.
      - **Genre** - The genre of your model.

   1. Click the **Save** button. After a moment, the **Asset Configuration** window displays your model's asset ID that you can use in your projects or share with other creators, groups, or games. For more information on granting permission to collaborators and games so that they can use your models, see [Asset privacy](../projects/assets/privacy.md)

## Distribute and sell models

You can publicly distribute and sell your own models on the Creator Store for United States Dollars (USD), as long as the models have less than 15,000 dependencies. Each of these dependencies must be an:

- Open use asset or a restricted asset that you created, excluding audio and video.
- Audio or video asset that you acquired from the Creator Store.

This monetization method lets you earn 100% of net proceeds on transactions, bypassing platform fees and DevEx rates. For more information on asset and seller requirements, including how to set up a seller account to set prices and receive payouts, see [Creator Store - Distribute and sell assets](../production/creator-store.md#distribute-and-sell-assets).



If you want to distribute a model with a child audio asset that you created, you must distribute the audio asset on the Creator Store **_before_** making it a child of the model in order for the audio to be audible at runtime.



When creating models for the Creator Store, ensure:

- The model and its dependencies adhere to the [Community Rules](https://en.help.roblox.com/hc/articles/203313410), [Terms of Use](https://en.help.roblox.com/hc/articles/115004647846), [Intellectual Property guidelines](../production/publishing/ip-guidelines.md), and Creator Store requirements.
- The model is set to a reasonable scale and orientation so that it's usable out of the box when inserted from the Creator Store.
- All of the model's dependencies import into Studio without any warnings.
- Each mesh dependency contains no more than 20,000 triangles.
- Each texture dependency meets Roblox's [texture specifications](../art/modeling/texture-specifications.md).

Related: [Subject index](../../Indexes/parts.md) · [Reference home](../../INDEX.md)
