---
title: "Sidebar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/video_sequencer/preview/sidebar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/sidebar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/sidebar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Sidebar

Section anchor. ^rst-1880f09df49a5375

The Sidebar can be toggled with the menu item **View → Sidebar**
or with the shortcut **N**.

The image below shows two Video Sequencers, one in Preview mode and one in Sequencer mode,
both with their Sidebar open.

Reference anchor: `fig-editors_vse_preview_sidebar-overview`. ^rst-59ef29a646866286

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_vse_preview_sidebar-overview.svg).
> Figure option: :alt: Sidebar overview
## Tool

Section anchor. ^rst-d7af3edde2422624

**UI reference**
:Editor:    Video Sequencer
- :View Type: Preview
- :Panel:     **Sidebar → Tool tab**

Settings for the active [tool](toolbar.md).

**Drag**
What to do when dragging **LMB** on a place other than the tool's gizmo.

**Active Tool**
Perform the same action as when dragging the gizmo.
**Tweak**
Move the image under the mouse cursor.
**Select Box**
Drag a selection rectangle and select all the images that are partially
or completely inside it.

## View

Section anchor. ^rst-f94d8a02c919a705

### View Settings

Section anchor. ^rst-ef6184503c8c7c47

**UI reference**
:Editor:    Video Sequencer
- :View Type: Preview
- :Panel:     **Sidebar → View tab → View Settings**

Reference anchor: `bpy.types.SpaceSequenceEditor.proxy_render_size`. ^rst-039b627fdc55b3be

**Proxy Render Size**
Controls the preview resolution. Lower values have worse detail but better performance.

- :No Display: Disable the preview entirely.
- :Scene Size: Preview at the full resolution without using proxies.
**:25%, 50%, 75%, 100%: Preview at a downscaled resolution, optionally using proxies (see below).**
Even selecting 100% can give a performance benefit due to the reduced image quality
and corresponding smaller file size.

Reference anchor: `bpy.types.SpaceSequenceEditor.use_proxies`. ^rst-0517d35dafaa7cfa

**Use Proxies**
Enable the use of [proxies](../sequencer/sidebar/proxy.md),
which are copies of original footage stored at a lower resolution and/or quality
for better preview performance.

Proxies can be configured in the *Proxy* tab of the Sidebar, which is however
only visible in the *Sequencer* and *Sequencer & Preview* modes.

Reference anchor: `bpy.types.SpaceSequenceEditor.display_channel`. ^rst-d1e3bf13288abafe

**Channel**
Setting this to 0 shows all [channels](../sequencer/channels.md).
Setting it to something higher will only show the channels up to and including that number.

Reference anchor: `bpy.types.SpaceSequenceEditor.show_overexposed`. ^rst-e07696de4353ee81

**Show Overexposed**
Highlight overexposed (bright white) areas using a zebra pattern.
The threshold can be adjusted with the slider.

Reference anchor: `bpy.types.SequenceEditor.show_missing_media`. ^rst-d49d529348dc94b9

**Show Missing Media**
Render missing images/movies with a solid magenta color.
When disabled, missing content will render fully transparent.

**Tip**
Strips with missing content will be displayed as red in the timeline.

Reference anchor: `editors_sequencer_preview_2d-cursor`. ^rst-d13980a2633b6a33

### 2D Cursor

Section anchor. ^rst-68ee68a548960420

**UI reference**
:Editor:    Video Sequencer
- :View Type: Preview
- :Panel:     **Sidebar → View tab → 2D Cursor**

The 2D Cursor is the white-red circle with a crosshair that is shown in the preview region
(provided that the [2D Cursor overlay](display/overlays.md#^rst-24540ee10b0ab353)
is enabled). It can be used as a [Pivot Point](controls/pivot_point.md#^rst-11ea87b871c13317)
for rotating and scaling images.

Reference anchor: `bpy.types.SpaceSequenceEditor.cursor_location`. ^rst-14616a6bd16e047d

**Location X, Y**
The location of the 2D Cursor relative to the center of the video.
The edges are 0.5 away, so (0.5, 0.5) is the top right corner.

The 2D Cursor's location can also be set with the
[Cursor tool](toolbar.md)
or by dragging with **Shift-RMB**.

Reference anchor: `bpy.types.SequenceEditor.show_overlay`. ^rst-9cc704775bbf3575

### Frame Overlay

Section anchor. ^rst-d156594f9e048083

**UI reference**
:Editor:    Video Sequencer
- :View Type: Preview
- :Panel:     **Sidebar → View tab → Frame Overlay**

The Frame Overlay lets you display a reference frame for comparing to the current frame.

Reference anchor: `bpy.ops.sequencer.view_ghost_border`. ^rst-408e6f37df1d7cec

**Set Overlay Region**
Lets you drag a rectangle to define the bounds of the overlay.
Instead of clicking this button, you can also press **O** while hovering over the preview.

Reference anchor: `bpy.types.SequenceEditor.overlay_frame`. ^rst-d40230e577c09b99

**Frame Offset**
The time offset between the reference frame and the current frame, in frames.

Reference anchor: `bpy.types.SpaceSequenceEditor.overlay_frame_type`. ^rst-fe0627d5a23ccf52

**Overlay Type**
How the reference frame should be displayed.

- :Rectangle: Display part of the reference frame (defined by the *Overlay Region*) on top of the current frame.
- :Reference: Display only the reference frame.
- :Current: Display only the current frame.

**Tip**
Each Video Sequencer editor can have its own *Overlay Type*.
This means you can open two of them for showing the current frame and the reference frame next to each other.

Reference anchor: `bpy.types.SequenceEditor.use_overlay_frame_lock`. ^rst-4e5da243a6c299c6

**Overlay Lock**
Keep displaying the same reference frame, even when moving to a different time point.
This works by automatically adjusting the *Frame Offset*.

### Safe Areas

Section anchor. ^rst-3adbd189e93a4f2f

**UI reference**
:Editor:    Video Sequencer
- :View Type: Preview
- :Panel:     **Sidebar → View tab → Safe Areas**

Shows guides indicating the video area where content can be seen across all screens.

**See also**
[Camera Safe Areas](../../../render/cameras.md#^rst-7df71d0630542d27).
Reference anchor: `sequencer-preview-compositions_guides`. ^rst-01b7e967e68ee1a9

### Composition Guides

Section anchor. ^rst-87911a731730472f

*Composition Guides* enable overlays onto the preview display that can help when framing a shot.

**Thirds**
Adds lines dividing the frame in thirds vertically and horizontally.

**Center -- Center**
Adds lines dividing the frame in half vertically and horizontally.
**Center -- Diagonal**
Adds lines connecting opposite corners.

**Golden -- Ratio**
Divides the width and height into golden proportions (about 0.618 of the size from all sides of the frame).
**Golden -- Triangle A**
Displays a diagonal line from the lower left to upper right corners,
then adds perpendicular lines that pass through the top left and bottom right corners.
**Golden -- Triangle B**
Same as A, but with the opposite corners.

**Harmony -- Triangle A**
Displays a diagonal line from the lower left to upper right corners,
then lines from the top left and bottom right corners to 0.618 the lengths of the opposite side.
**Harmony -- Triangle B**
Same as A, but with the opposite corners.

**Color**
Sets the display color and opacity (alpha) used for all composition guide overlays.
Useful for adjusting visibility depending on the brightness or contrast of the underlying shot.

### Scene Strip Display

Section anchor. ^rst-989c2b5e728edb4b

**UI reference**
:Editor:    Video Sequencer
- :View Type: Preview
- :Panel:     **Sidebar → View tab → Scene Strip Display**

Controls how [Scene Strips](../../../video_editing/edit/montage/strips/scene.md)
are displayed in the preview.

Reference anchor: `bpy.types.RenderSettings.sequencer_gl_preview`. ^rst-ba28dfb9550d62b4

**Shading**
The [shading mode](../../3dview/display/shading.md#^rst-1f1f186e9792d271) to use.

Reference anchor: `bpy.types.RenderSettings.use_sequencer_override_scene_strip`. ^rst-6041159c1a623c5a

**Override Scene Settings**
Use the [Workbench render settings](../../../render/workbench/index.md) from the
current scene rather than the scenes referenced by the strips.
Only available for the *Wireframe* and *Solid* shading modes.

### Annotations

Section anchor. ^rst-7d9af01a2d9e2be9

**UI reference**
:Editor:    Video Sequencer
- :View Type: Preview
- :Panel:     **Sidebar → View tab → Annotations**

For managing the [Annotations](../../../interface/annotate_tool.md) in the Sequencer.

Reference anchor: `editors_vse_preview_sidebar-metadata`. ^rst-705aec4594fd42df

## Metadata

Section anchor. ^rst-f9ac259b94115e99

**UI reference**
:Editor:    Video Sequencer
- :View Type: Preview
- :Panel:     **Sidebar → Metadata tab**

Lists information that has been encoded in the currently visible movie or image file
(*not* the file referenced by the selected strip). This can include the filename,
the creation date, the camera model etc. This also works for images produced by Blender;
see [Render Output](../../../render/output/properties/metadata.md) for the metadata
that can be included in this case.

Other graphics programs may also store metadata,
but only the text in the header field "Comments" can be read.

Some of this metadata can also be made visible in the preview with the
[Metadata overlay](display/overlays.md#^rst-49b985b036cc5a34).

**Tip**
The metadata can't be edited from Blender. Instead, you can use an external program such as exiftool.
For example, the command to change the "Comments" field is:

[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/sidebar.rst)

**Note**
Metadata is only displayed for images/movies that don't have an effect applied.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/video_sequencer/preview/sidebar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/video_sequencer/preview/sidebar.html)
