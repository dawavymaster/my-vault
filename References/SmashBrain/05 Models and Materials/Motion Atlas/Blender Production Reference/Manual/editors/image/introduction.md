---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/image/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Editors; Image Editor
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

The Image Editor lets you create, view, and edit images,
as well as see render results and intermediate
[Compositor](../../compositing/introduction.md) output.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_image_introduction_main.png).
Image Editor with a test grid texture.

## Toolbar

Section anchor. ^rst-fff96e8c4efdc2b0

**Sample**
Used to sample the color of one or more pixels in the image.
As long as you hold **LMB**, the footer will show the following:

  - X and Y coordinates of the mouse cursor.
  - Color in RGBA.
  - Color in RGB after [Color Management](../../render/color_management/index.md).
  - Color in HSV.
  - Luminance.

**Sample Size**
The dimensions of the square used to sample underlying pixels.
If larger than 1, the resulting sample is an average of all underlying pixels.

**Annotate**
See [Annotations](../../interface/annotate_tool.md) for more information.

## Header

Section anchor. ^rst-38b3ed5fd50b5b46

**Mode**
- :View: Displays images.
- :Paint: [Texture Paint](../../sculpt_paint/texture_paint/index.md).
- :Mask: [Masking](../../movie_clip/masking/index.md).

**View**
Tools for controlling how the content is displayed in the editor.
See [Navigating](navigating.md).

**Image**
Tools for opening and manipulating images. Shows an asterisk if the image
has unsaved changes. See [Editing Images](editing.md).

**Image**
A [data-block menu](../../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a) used for selecting images.
Once an image is selected, the [Image tab](image_settings.md)
appears in the Sidebar region.

Apart from loading existing images, you can also create new ones:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_image_image-settings_generated-new-image.png).
The pop-over that's displayed when clicking "New Image" in the header.

The *Tiled* option creates an image with support for
[UDIMs](../../modeling/meshes/uv/workflows/udims.md). For the other options, see
[Generated Images](image_settings.md#^rst-b34210d491582ac2).

In addition to images, the data-block selector includes the following items:

  - Render Result: displays renders. When this item is selected, the *Slot*,
*View Layer*, and *Render Pass* selectors become available (see below).
  - Viewer Node: displays the image that's fed into the
[Viewer Node](../../compositing/types/output/viewer.md) in the Compositor.

**Image Pin**
Prevents the Image Editor from automatically switching to the texture of
the selected object. (This switching only happens if the 3D Viewport is
in [Texture Paint](../../sculpt_paint/texture_paint/introduction.md) mode).

Reference anchor: `bpy.types.SpaceImageEditor.show_sequencer_scene`. ^rst-255671ec022fcfb3

**Show Sequencer Scene**
This toggle is only visible on the Render Result if a [Sequencer Scene](../../video_editing/sequencer_scene.md)
exists, and it differs from the active scene in the window. After rendering, its state is chosen automatically from
the render type.

**Slot**
The render slot to view (and render to). You can create new renders without
losing previous ones by selecting an empty slot before rendering. Afterwards,
you compare them by pressing **J** and **Alt-J** to cycle forwards and backwards.
Alternatively, you can use the number keys **1**, **2**, **3** etc.
to select the slot with the corresponding number.

Slots can be renamed by double clicking their name in the Image panel in the Sidebar.

**View Layer**
The [View Layer](../../render/layers/introduction.md) to display.

**Render Pass**
The [Render Pass](../../render/layers/passes.md) to display.

Reference anchor: `bpy.types.SpaceImageEditor.show_gizmo`. ^rst-fa310d273cff0dee

**Viewport Gizmos**
Lets you show/hide all gizmos using the toggle button, or specific gizmos using
the drop-down arrow.

Reference anchor: `bpy.types.SpaceImageEditor.show_gizmo_navigate`. ^rst-a163ef93b08978ab

**Navigate**
Enable/disable the gizmos used to pan or zoom the 2D viewport.
See [Navigation Gizmos](navigating.md#^rst-18b316064d99fc56) for more information.

Reference anchor: `bpy.types.SpaceImageEditor.show_gizmo_active_node`. ^rst-fe4a2953fa0da24f

**Active Node**
Display interactive gizmos for the active compositing node, allowing
supported node properties to be adjusted directly in the Image Editor.

Available only for the built-in *Viewer Node* image. See
[Node Gizmos](../../compositing/usage.md#^rst-96ce3f8e2a0783bc) for more information.

Reference anchor: `bpy.types.SpaceImageEditor.display_channels`. ^rst-009ea98053525f49

**Display Channels**
Select which color channels are displayed.

**:Color & Alpha:**
Enables transparency and shows a checkerboard behind the image.
**:Color:**
Disables transparency.
**:Alpha:**
Displays the alpha channel as a grayscale image. White areas are opaque,
black areas are transparent.
**:Z-Buffer:**
Displays the depth from the camera, from Clip Start to Clip End,
as specified in the [Camera settings](../../render/cameras.md).
**:Red, Green, Blue:**
Single color channel visualized as a grayscale image.

## Asset Shelf Region

Section anchor. ^rst-281ce49b579d7b36

Depending on the current mode, the asset shelf may be available, providing quick access to assets
for this specific mode (for example brush assets in *Paint* mode).

See [ui-region-asset_shelf](../../interface/window_system/regions.md#^rst-4ae633f2a64f9d9e) for more information.

## Main View

Section anchor. ^rst-d2dcb63274ecc758

Holding **RMB** will sample the image just like the Sample tool,
except it will always sample only one pixel.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/image/introduction.html)
