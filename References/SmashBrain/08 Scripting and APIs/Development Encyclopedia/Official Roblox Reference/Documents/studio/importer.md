---
title: Importer — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: studio/importer.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/importer.md
license: CC-BY-4.0 prose; MIT code samples
---

# Importer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/importer.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The Importer allows you to import 3D models, images, sounds, and video files into Studio. 3D model import supports meshes with PBR textures, meshes with rigging, skinning, and animation data, and meshes designed as avatar items.








<div
className="container"
style={{ position: "relative", paddingBottom: "56.25%", height: 0, marginBottom: 12 }} >



</div>


Import general 3D custom models into Studio.













<div
className="container"
style={{ position: "relative", paddingBottom: "56.25%", height: 0, marginBottom: 12 }} >



</div>


Use the Importer to import assets with avatar item components.









To import an asset:

1. From Studio's **File** menu, select **Import**.
2. In the file browser, select the [supported file type](#supported-file-types) you intend to import.
3. Configure your import settings and verify any [warning or error messages](#warnings-and-errors).
4. Click **Import**.
5. After importing, you can **right-click** the imported asset in the importer and perform the following:
   1. **Copy asset ID** - Copies the uploaded asset ID to your clipboard. For models, this copies the asset ID of the [Model](../reference/engine/classes/Model.md).
   2. **Find in Workspace** (3D models only) - Automatically positions the camera to the location of the imported object in workspace.



To directly import assets using HTTP requests, see the [Open Cloud usage guide for assets](../cloud/guides/usage-assets.md).



## Supported file types

Before importing a 3D object, ensure that the `.fbx`, `.gltf` or `.obj` meets Studio's [mesh requirements](../avatar/character-bodies/specifications.md) to reduce errors or unexpected behavior.

<table>
  <thead>
	<tr>
	  <th>Asset&nbsp;Type</th>
		<th>Details</th>
  </tr>
	</thead>
  <tbody>
  <tr>
    <td>**Image**</td>
    <td>You can import images in `.png`, `.jpg`, `.gif`, `.tga`, or `.bmp` format for use as [textures/decals](../parts/textures-decals.md) on parts, [image&nbsp;labels](../ui/labels.md), [mesh&nbsp;textures](../parts/meshes.md#texture), textures for [custom&nbsp;materials](../parts/materials.md#custom-materials), textures for [special&nbsp;effects](../effects/index.md), and more.</td>
  </tr>
  <tr>
    <td>**Mesh**</td>
    <td>You can import meshes in the `.fbx`, `.obj`, or `.gltf` format. 

The `.fbx` and `.gltf` formats support multiple mesh objects and hierachies, basic and [PBR textures](../art/modeling/surface-appearance.md), cage mesh objects, [rigs](../art/modeling/rigging.md), [avatar components](../avatar/index.md), animation data, and [vertex colors](../art/blender.md#vertex-painting). </td>
  </tr>
  <tr>
    <td>**Audio**</td>
    <td>You can import audio assets in either `.ogg`, `.mp3`, `.flac`, or `.wav` format. See [Audio Assets](../audio/assets.md#import-audio) for details.</td>
  </tr>
	<tr>
    <td>**Video**</td>
    <td>You can import video assets in either `.mp4` or `.mov` format if all of the [requirements](../ui/video-frames.md) are met.</td>
  </tr>
  </tbody>
</table>

## Import queue

If you selected multiple files with the Importer, you can use the import queue to bulk manage your various imports.

[Upstream media: The Importer interface, showing a preview of the mesh in the top left, a list of 3D objects on the bottom left, and a list of toggle-able properties on the right side.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/3d-Import-Queue.png)



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-A.png)

  

  The **top bar** allows you to add new files, clear the queue, search and filter, and import all enabled assets.
  





  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-B.png)

  

  The **import queue** lists all added files, with quick access dropdowns to change creator, presets, and file paths.
  




### Add files to queue

To open a file browser and add additional files to the import queue, you can:

- Click the **Add file** button in the top bar of the import queue window.
- From Studio's **File** menu, select **Import**.

### Remove files from queue

To remove all files from the queue, click the **Clear queue** button with the broom icon. To remove an individual file from the queue, right-click an item in the queue and select **Delete from queue**.

### Apply preset settings

Use the **Import Preset** column to select a preset configuration to apply to your asset. For more information, see [Presets](#presets).

You can also apply the settings of one item to all items by right-clicking an item with the desired settings and selecting **Apply settings to all**.

### Access individual preview and settings

If you are importing a 3D model, click the individual **Asset** name of an unimported model to access the [import preview](#import-preview-models) for that item. Use the import preview to view and check your model, as well as set any individual [import settings](#import-settings).

### Import files

Ensure that each item you want to import has a checkbox enabled in the first column. By default, all items are selected if they are importable.

Press the **Import** button to start the import process.

## Import preview (Models)

The import preview window appears if you are importing a single model file, or if you selected an individual asset from the import queue. This preview window provides individual controls for the various objects in your model.

The preview window is divided into multiple sections:

[Upstream media: The Importer interface, showing a preview of the mesh in the top left, a list of 3D objects on the bottom left, and a list of toggle-able properties on the right side.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/3d-Importer-Panels.png)



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-A.png)

  

  The **file path** of your model file. Click **Browse** to edit.
  





  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-B.png)

  

  The **preset** applied to your import. Use the dropdown to select multiple presets, or the hamburger menu to set a new preset.
  





  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-C.png)

  

  The **3D preview** of your model. Use mouse buttons and top-right icons for various camera options and views.
  





  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-D.png)

  

  The **object hierarchy** of the imported object. Includes mesh objects and other supported components.
  





  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-E.png)

  

  The **import settings** for your import. For a complete list of settings, see [Import settings](#import-settings).
  




### Import settings

Depending on the object selected in the hierarchy panel, the inspector panel displays the following groups of settings:

- **File General**: Affects the entire imported file.
- **Rig General**: Affects the selected mesh object if rigging data is present.
- **File Transform**: Affects the transform properties of the imported file.
- **File Geometry**: Affects the geometry properties of the imported file.
- **Object General**: Affects the selected child object.
- **Object Geometry**: Affects the geometry of the selected child object.

#### File general

The Importer provides the following settings for all meshes:

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Name</td>
    <td>Sets the name of the imported asset as it will appear in your project.</td>
  </tr>
  <tr>
    <td>Import Only As Model</td>
    <td>If enabled, the Importer imports the model as a single asset even if the model contains multiple children. By default, this is **enabled**. 

If disabled, the Importer imports the model and all descendants, such as the multiple meshes, as individual assets.</td>
  </tr>
  <tr>
    <td>Upload to Roblox</td>
    <td>If enabled, the Importer adds the model to your **Toolbox** and **Asset Manager** inventory as a new asset. By default, this is **enabled**. 

If disabled, the Importer does not add the model to your inventory for later use. This is ideal when you want to test and iterate on a model's design without creating multiple copies in the Toolbox and Asset Manager.</td>
  </tr>
  <tr>
    <td>Import as Package</td>
    <td>Adds your asset to the workspace as a [package](../projects/assets/packages.md), an auto-updating, scalable, and sharable format recommended for assets that are reused or commonly redistributed. By default, this is **disabled**.</td>
  </tr>
  <tr>
    <td>Creator</td>
    <td>Sets the creator, or creator group, for the asset.</td>
  </tr>
  <tr>
    <td>Add to Workspace</td>
    <td>If enabled, the Importer inserts the model into the [Workspace](../reference/engine/classes/Workspace.md). If importing from a saved or published game, this setting also grants permission to the game to use the restricted asset. By default, this is **enabled**. 

If disabled, this setting only adds the model to your inventory and does **not** grant the game permission to use the asset.</td>
  </tr>
  <tr>
    <td>Insert Using Scene Position</td>
    <td>If enabled, the Importer uses the current scene position when inserting the model into the workspace. By default, this is **disabled**.</td>
  </tr>
  <tr>
    <td>Keep Zero Influence Bones</td>
    <td>If enabled, the importer keeps bones that do not influence the mesh. By default, this is **disabled**.

If disabled, the importer removes zero influence bones.</td>
  </tr>
  <tr>
    <td>Set Pivot to Scene Origin</td>
    <td>If enabled, the Importer sets the pivot point of the entire model to the scene origin. By default, this is **enabled**.</td>
  </tr>
  <tr>
    <td>Anchored</td>
    <td>If enabled, the Importer sets the [Anchored](../reference/engine/classes/BasePart.md) property to `true` on all the imported [MeshParts](../reference/engine/classes/MeshPart.md). This is disabled for meshes with rig data / avatars. By default, this is **disabled**.</td>
  </tr>
  <tr>
    <td>Uses Cage</td>
    <td>If enabled, the Importer finds cage meshes in the model and converts them to `WrapInstance` objects, such as [WrapLayer](../reference/engine/classes/WrapLayer.md) or [WrapTarget](../reference/engine/classes/WrapTarget.md). If disabled, the Importer treats them as regular meshes. If the Importer initially detects cage meshes in the model, this is **enabled** by default.</td>
  </tr>
</tbody>
</table>

#### Rig general

The Importer provides the following settings for meshes with rigging data, typically character bodies or clothing accessories:

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Rig Type</td>
    <td>Sets the type of rig the mesh should be associated with. The options are:
- **R15**
- **Custom**
- **No Rig**

By default, the Importer attempts to select the most appropriate setting based on the detected rigging and skinning data of the mesh. </td>
  </tr>
  <tr>
    <td>Validate UGC Body</td>
    <td>After importing, Studio opens the assets in the [Avatar Setup](../avatar-setup/index.md) tool, allowing you to quickly begin testing and uploading avatar assets to the Marketplace.</td>
  </tr>
  <tr>
    <td>Rig Scale</td>
    <td>If Rig Type is set to R15, the importer provides additional options to specify [body type scaling](../avatar/character-bodies/specifications.md#body-scale). The options are:
- **Default**
- **Rthro**
- **Rthro Narrow**</td>
  </tr>
</tbody>
</table>

#### File transform

The Importer provides the following settings for all meshes:

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>World Forward</td>
    <td>Sets the forward facing axis of the object. By default, this is set to **Front**.</td>
  </tr>
  <tr>
    <td>World Up</td>
    <td>Sets the upward facing axis of the object. By default, this is set to **Top**.</td>
  </tr>
</tbody>
</table>

#### File geometry

File geometry includes information on the file dimensions and polycount of the entire model. You can edit the following settings for all meshes:

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Scale Unit</td>
    <td>Sets what units the file was modeled in so that it's sized appropriately when imported. By default, this is set to **Studs**.</td>
  </tr>
  <tr>
    <td>Merge Meshes</td>
    <td>If enabled, merges all MeshParts in the model into a single MeshPart and creates one MeshPart rather than a Model. By default, this is **disabled**.</td>
  </tr>
  <tr>
    <td>Invert Negative Faces</td>
    <td>Inverts the orientation of negative faces in the mesh. By default, this is **disabled**.</td>
  </tr>
</tbody>
</table>

#### Object general

When selecting a specific child object of your mesh, the Importer populates Object General settings. You can edit the following settings for the selected child objects:

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Name</td>
    <td>Sets the name of the selected child object within the model.</td>
  </tr>
  <tr>
    <td>Anchored</td>
    <td>If enabled, sets the [Anchored](../reference/engine/classes/BasePart.md) property to `true` on the selected child object. By default, this is **disabled**.</td>
  </tr>
  <tr>
    <td>Use Imported Pivot</td>
    <td>If enabled, imports the object using the pivot point set within the child object. By default, this is **enabled**.</td>
  </tr>
</tbody>
</table>

#### Object geometry

Object Geometry includes information on the dimensions and polycount of the selected child object of the model. You can edit the following settings for the selected child objects:

<table>
<thead>
  <tr>
    <th>Setting</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Make Double Sided</td>
    <td>If disabled, sets the vertices as one-sided. One-sided vertices means that you can see through them from one side. 

If enabled, sets the vertices as double-sided. Vertices that are double sided visually render on both sides. Double-sided is more performance intensive.

By default, this is **disabled**. </td>
  </tr>
  <tr>
    <td>Ignore Vertex Colors</td>
    <td>If enabled, ignores the vertex color data in the child object. By default, this is **disabled**. </td>
  </tr>
</tbody>
</table>

## Presets

You can save presets of various import settings to quickly apply later within the [import preview](#import-preview-models) or [import queue](#import-queue).

By default, you can select between two presets:

- **Studio Default**: The default import behavior.
- **Last Imported**: Uses the settings applied to the most recent import.

You can use the **&ctdot;** menu next to the Presets dropdown for additional options:

- **Reset all**: Removes any changes to the current configuration, putting settings back in the default state for the current preset.
- **Save selection**: Allows you to save any new changes to the importer settings into the currently selected preset.
- **Save as new**: Sets the current settings as a new preset. A dialogue box displays allowing you to set a name.
- **Set as default**: Sets the current preset as the default for all imports moving forward.
- **Rename**: Renames the current preset.
- **Delete**: Deletes the current preset. Resets to `Studio Default` preset.

## Warnings and errors





If Studio detects any issues with your model, a small indicator displays in the hierarchy panel or the settings panel.

If you see a warning icon in the hierarchy, expand the hierarchy until you reach the specific child object to see more information about the issue. Warning and error messages display in the settings panel or as a tooltip.

<GridContainer numColumns="2">
  

    [Upstream media: A warning message in orange stating an error about cages mismatching.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Warning-Settings-Panel.png)
    
Warning and error messages display in the appropriate section in the inspector panel.

  

  

    [Upstream media: An error message in red with a pop-up message about missing textures.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Warning-Mouse-Over.png)
    
Some errors display a tooltip when hovering over the error icon.

  

</GridContainer>

Related: [Subject index](../../Indexes/studio.md) · [Reference home](../../INDEX.md)
