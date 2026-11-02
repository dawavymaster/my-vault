---
title: "Pose Library"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/posing/editing/pose_library.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/pose_library.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/pose_library.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.poselib`. ^rst-967a02bd8c905a67

# Pose Library

Section anchor. ^rst-4ddf02c4347107f9

This section describes the pose library, which is based on the [Asset Browser](../../../../editors/asset_browser.md).
For an overview of the asset system, see the [Asset Libraries](../../../../files/asset_libraries/index.md) section.
The pose library is meant to be used in Pose Mode. In other words, it only works
when posing an armature, and not for general object animation.

**Note**
The pose library is implemented as an add-on. This add-on is enabled by
default; disabling it will remove the pose library from Blender's user
interface.

The "building blocks" of the pose library are actually implemented in Blender
itself. The add-on only contains the user interface and the logic that
determines what is stored in a pose asset. This was intentionally put into an
add-on, so that artists or studios who want to change the behavior can do
so with an add-on of their own.

## What is a Pose Asset?

Section anchor. ^rst-c4c38bbe193c178c

A *pose asset* is an action that has been [marked as asset](../../../../files/asset_libraries/introduction.md#^rst-feed2787b804a17f),
and that contains exactly **one frame of animation** data.
Usually these are created via the *Create Pose Asset* button (see below),
but any action that is keyed on exactly one frame can be seen as pose asset.

Each pose in the library is stored in its own action data-block.
This means that it can get its own name, its own preview image,
and can be organized in [Asset Catalogs](../../../../files/asset_libraries/catalogs.md).

Since a pose asset is just an action, it can also contain
[slots](../../../actions.md#^rst-8be9d41ca67b8fb0). That means a single pose asset
can contain a pose for more than one armature. When applying
the pose, the best matching slot for the given armature will be chosen
to read the pose from. If no good match can be found it will fall back
to the first slot. For generic pose assets, it is recommended to use single-slot actions.
That way Blender always uses the first (and only) slot, regardless of which
character the pose is applied to. If a pose is specific to two
or more characters, they can be stored in the same asset for convenience.
For info on how to create such multi-character pose assets see [Pose Creation](pose_library.md#^rst-56bba98816b31bba).

Reference anchor: `bpy.ops.poselib.create_pose_asset`. ^rst-bf7489fbb8c68275

## Creating a Pose Library

Section anchor. ^rst-06d85e7e8b55c151

A pose library is a bunch of actions that exist in blend-files of an
[Asset Library](../../../../files/asset_libraries/introduction.md#^rst-da544a4e72758b28). Such blend-files can either be
created manually, or by exporting poses to a library.
If a pose asset is created by exporting to a library, a [.asset.blend](../../../../files/asset_libraries/introduction.md#^rst-388612fbfefcfb2e)
file will be created for it which will contain just that one asset, and which cannot be opened
as a normal blend file to modify it.
Otherwise there is no restriction on how many pose assets can be contained
in a blend-file. It is also possible to link in a character, props, etc.,
which can then not only be used to create the poses,
but also for [rendering previews](pose_library.md#^rst-6db8c599fe5a8bac).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset_browser-pose_library_ellie.png).
Example pose library of the Sprite Fright character Ellie.

### Pose Creation

Section anchor. ^rst-56bba98816b31bba

To create a pose in the library from the Action Editor, **pose the character,
select the relevant bones**, and click the *Create Pose Asset* button. The same option
is available in the 3D Viewport while in Pose Mode under the *Pose* menu.
This will create the new pose action, which will contain keys for the current value of
each bone's location, rotation, scale, and Bendy Bone properties.
It doesn't matter if the character is animated or not, so you can easily create pose assets
from existing animation.
You can even create a pose asset containing bones of two or more different armatures.
To do so, put the armatures in pose mode and select the bones you want to add to the asset.
Clicking the *Create Pose Asset* button will then still create a single action,
but with separate [slots](../../../actions.md#^rst-8be9d41ca67b8fb0) for each armature.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset_browser-pose_library-create_from_action_editor.png).
To create a new pose asset, use the Create Pose Asset button in the Action editor.

If the "Current File" library is chosen, the action is created in the current blend file
and marked as an Asset. If another library is chosen, the pose is extracted
and a new [.asset.blend](../../../../files/asset_libraries/introduction.md#^rst-388612fbfefcfb2e) file is created containing the action.

In case the pose asset has been created in the current file, it can be renamed in the *Asset Browser*.
There you can also right click on the thumbnail, then choose
*Assign Action* to assign the action to the active Object (see description above).

**Note**
The **Create Pose Asset** button creates a new asset. To make sure that this
is actually visible in the user interface, so that you know that something happened,
it tries to make sure that the Asset Shelf is visible in the 3D Viewport.

Reference anchor: `bpy.ops.poselib.copy_as_asset`. ^rst-497e8a7de4b1845a

### Pose Creation by Copying from Other File

Section anchor. ^rst-b11744249c0cc5e6

As described in [asset-libraries-design-limitations](../../../../files/asset_libraries/introduction.md#^rst-8cd56ba73eb14667), Blender only writes
data to the currently open blend-file or to an [.asset.blend](../../../../files/asset_libraries/introduction.md#^rst-388612fbfefcfb2e) file.
To copy a pose from some other file into a pose library file, see the following steps:

- Pose the character and select the relevant bones.
- Click the **Copy Pose as Asset button**, which is available in the Action Editor. This will create the pose asset
(including its thumbnail) and store it in a temporary file somewhere.
- Choose an existing pose asset, and open its context menu. Click the **Open Blend File** option.
- A new Blender process will start, and automatically open the asset library
file that contains the chosen pose. By the way, this works for all assets, not just poses!
- In the Asset Browser, click the **Paste as New Asset button**. This will load that temporary file,
and load all the assets it can find in there. In our case, it will only find a single pose,
but future versions of Blender may extend this for other asset types.
This is why the button is named so generically -- it is not pose-specific.
- Give the pose a name, and click on the "refresh" button in the preview image panel
to render a new preview if you want.
- **Save the file and quit Blender**.
- The original Blender is still running in the background and notices that the new Blender has quit.
It **automatically refreshes the Asset Browser** to show the newly added pose.

Reference anchor: `poselib-preview-images`. ^rst-6db8c599fe5a8bac

### Controlling the Look of Preview Images

Section anchor. ^rst-8b360b303223f309

The pose library preview images are rendered with the active [Scene camera](../../../../scene_layout/scene/properties.md#^rst-a94d225794a0e35d).
This approach was preferred over rendering a specific 3D Viewport for two main reasons:

- There is only one scene camera active at any time, making it predictable which camera is used.
- The camera, as well as the rest of the scene, can be set up specifically for rendering the thumbnails.
Pose library files are intended for that purpose: to contain the poses and render their preview images.

The preview images are rendered using the [Workbench Engine](../../../../render/workbench/index.md).
Switch the scene to use that as render engine, and you'll see various options to influence the look.
Select a pose asset and press the Generate Preview button to re-render the preview image with the current settings.

You can also animate settings such as MatCap rendering, light positions, and intensities, etc.
Use this to your advantage!

## Modifying a Pose Asset

Section anchor. ^rst-1fc6f2fc3bc7bdfd

A pose asset can be modified after it has been created.
This is only possible for pose assets in the current file or that have been exported into
an `.asset.blend` file.
For that, an operator has been created which can be accessed by right clicking a pose asset.
That operator works on the active object, so updating the asset from selected bones
of multiple armatures won't work. It will find the best matching slot, falling back to
the first one.
There are 4 modes.

Reference anchor: `bpy.ops.poselib.modify_pose_asset`. ^rst-2dcf75b0b856d4a9

**Adjust Pose**
Update existing channels in the pose asset from the selected bones,
but don't remove or add any channels.

**Replace**
Completely replace all channels in the pose asset with the channels of the selected bones.

**Add**
Add channels of the selected bones to the pose asset. Existing channels will be updated.

**Remove**
Remove channels of the selected bones from the pose asset.

## Using the Pose Library

Section anchor. ^rst-8ade380e8424297a

The pose library can be used to pose one or more characters.
The current bone selection will be used to determine which bones are modified.
When editing multiple armatures at once, a matching [slot](../../../actions.md#^rst-8be9d41ca67b8fb0)
of the pose asset is determined for each armature.
It is possible to either fully apply a pose or blend it into
the character's current pose interactively.
How exactly these operations work depends on where you use them.
This section will explain the use from both the Asset Browser and the 3D Viewport.

### Use from the Asset Browser

Section anchor. ^rst-ae8e0b8da9c8b805

The pose library can be used directly from the Asset Browser.
The **Pose Library panels will appear** when the active object is an armature
and in Pose Mode. The [catalog system](../../../../files/asset_libraries/catalogs.md)
and the filter bar at the top can be used to search for specific poses.

The following operators can be accessed by **RMB** on a pose:

Reference anchor: `bpy.ops.poselib.apply_pose_asset`. ^rst-9ede1d9433fd3710

**Apply Pose**
Applies the pose to the character. If there are any bones selected,
the pose will be applied only to those bones. This makes it possible to
create a "finger guns" pose by applying a fist pose to the hand,
and then an "open hand" pose for only the index finger and thumb.
Double-clicking a pose will also apply it.

**Apply Pose Flipped**
Will mirror the pose from left to right and vice versa. This makes it
possible, for example, to apply a left-hand pose to the right hand, reducing
the number of poses you have to put into the library. This can of course also
be applied for asymmetrical facial expressions that depend on the camera
angle. While blending (see below), keep **Ctrl** pressed to blend the flipped pose.

Reference anchor: `bpy.ops.poselib.blend_pose_asset`. ^rst-069f14ed1826ec77

**Blend Pose**
Allows you to gradually blend a pose from the library into the character's pose.
Click the button, then move the mouse left/right to determine the desired blend.
A pose asset can be "subtracted" while blending. Drag to the right to blend as usual, drag to the left to subtract
the pose. While blending, you can use **Tab** to toggle between the original and the blended pose.
As usual in Blender, **LMB** or press **Return** to confirm; **RMB** or press **Esc** to cancel the
operator. Blending can also exaggerate a pose, by pressing **E** (for Extrapolate) and applying a pose for more
than 100%.

Reference anchor: `bpy.ops.poselib.pose_asset_select_bones`. ^rst-d9738182fe93212f

**Select/Deselect Pose Bones**
Select or deselect the bones that are used in the pose. This can be used to create a selection set,
or simply show what was part of the pose and what wasn't.

Reference anchor: `pose-library-from-viewport`. ^rst-531bed049de29398

### Use from 3D Viewport

Section anchor. ^rst-2598c4627899ff51

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/asset_browser-pose_library-use_from_viewport.png).
The pose library in use from the Asset Shelf.

**Note**
The pose library previously lived in the Sidebar within the Pose Library panel.
The panel still exists, but now contains a button to open the asset shelf.

In the 3D viewport, poses can be quickly applied from the [ui-region-asset_shelf](../../../../interface/window_system/regions.md#^rst-4ae633f2a64f9d9e).
Contrary to the Asset Browser, the shelf allows you to apply poses quicker.

**Click on a pose to apply it.** A single click is enough.
You can also select and apply a pose via the cursor keys.
This allows for fast exploration of the poses,
to directly see the result on the active character.

**Drag the pose thumbnail left to right to blend it** into the character's current pose.
Just release the mouse button to confirm.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/posing/editing/pose_library.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/posing/editing/pose_library.html)
