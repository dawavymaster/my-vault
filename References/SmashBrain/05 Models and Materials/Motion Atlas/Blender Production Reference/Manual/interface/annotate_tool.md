---
title: "Annotations"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/annotate_tool.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/annotate_tool.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/annotate_tool.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.ops.gpencil.annotate`. ^rst-f2a4d153087ad97f

# Annotations

Section anchor. ^rst-a4a0777b1b7b1bfa

The annotation tool is available in multiple editors.
It can be used to add notes to e.g. 3D objects or node setups.
The arrow in the screenshot below is an annotation.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/interface_annotate-tool_node-editor.png).
> Figure option: :align: center
Annotations tool in a node editor.

Reference anchor: `tool-annotate`. ^rst-e2ad740a3ed4f064

## Annotation Tools

Section anchor. ^rst-b096a548a68f722f

The annotation tool can be activated in the Toolbar and has the following sub-tools:

Reference anchor: `tool-annotate-freehand`. ^rst-2f717fd91341f86a

**Annotate**
Draw free-hand strokes in the main area.

Reference anchor: `tool-annotate-line`. ^rst-bd3802186903537a

**Annotate Line**
Click and drag to create a line.
Optionally, you can select the arrow style for the start and end of the line.

Reference anchor: `tool-annotate-polygon`. ^rst-2dbbee2d5e1d7a01

**Annotate Polygon**
Click multiple times to create multiple connected lines, then press **Return** or **Esc** to confirm.

Reference anchor: `tool-annotate-eraser`. ^rst-29a41536d62d255a

**Annotate Eraser**
Click and drag to remove lines.
The eraser has a *Radius* setting found in **Tool Settings**.

## Tool Settings

Section anchor. ^rst-d400d748f2472603

### Common

Section anchor. ^rst-b217c7bf887d55ad

**Color**
Adjust the color of existing and new strokes.

**Annotation Layer**
A pop-over menu, showing the name of the current layer, to access the [Annotation Layers](annotate_tool.md#^rst-4331877f6e1b623b).

Reference anchor: `bpy.types.ToolSettings.annotation_stroke_placement_view3d`. ^rst-64310b19e23988d9

Reference anchor: `bpy.types.ToolSettings.annotation_stroke_placement_view2d`. ^rst-188a5580c51570f5

**Placement**
Determines where the annotations are drawn.

**:3D Cursor:**
Only available in the 3D Viewport. The new annotations become part of the 3D scene;
they're drawn on an imaginary plane that goes through the [3D Cursor](../editors/3dview/3d_cursor.md)
and is aligned to your view.
**:Surface:**
Only available in the 3D Viewport. The new annotations become part of the 3D scene;
they're drawn onto the surface of the object under the mouse. If there is no surface,
you get the same behavior as *3D Cursor*.
**:Image:**
Only available in 2D editors such as the [Image Editor](../editors/image/introduction.md).
The annotations become part of the 2D space, meaning their position and size change as you
pan and zoom in the editor.
**:View:**
The new annotations are 2D and get stuck to the screen. They keep the same position,
rotation and size no matter how you pan, orbit or zoom in the editor.

Reference anchor: `bpy.types.ToolSettings.use_annotation_stroke_endpoints`. ^rst-fb643f2a56ef8551

**Only End Points **Surface Placement****
Only use the first and last parts of the stroke for snapping.

Reference anchor: `bpy.types.ToolSettings.use_annotation_project_only_selected`. ^rst-611f9bd403053a5c

**Project Onto Selected **Surface Placement****
Only project the strokes onto selected objects.

**Stabilize Stroke**
Helps to reduce jitter of the strokes while drawing by delaying and correcting the location of points.

**Radius**
Minimum distance from the last point before the stroke continues.
**Factor**
A smooth factor, where higher values result in smoother strokes
but the drawing sensation feels like as if you were pulling the stroke.

### Annotate Line

Section anchor. ^rst-7cdb97db8440f717

**Style Start, End**
The decoration to use at the beginning or end of the line segment.
This can be used for example to create arrows to point out specific details in a scene.

Reference anchor: `bpy.types.AnnotationLayer`. ^rst-bed1377c448dec4d

## Annotation Layers

Section anchor. ^rst-4331877f6e1b623b

When the annotation tool is enabled, the settings for managing multiple layers
can be found in the **Sidebar → View → Annotations** panel.

Reference anchor: `bpy.types.AnnotationLayer.annotation_opacity`. ^rst-4189dc83a191bcd1

**Opacity**
Adjusts the opacity of existing and new strokes.

**Thickness**
Adjusts the thickness of existing and new strokes.

Reference anchor: `bpy.types.AnnotationLayer.use_annotation_onion_skinning`. ^rst-b1dd8c688a543a40

### Onion Skin

Section anchor. ^rst-0ca89ffa54e09ed7

Shows a ghosted image of strokes made in frames before and after the current frame.
Onion skinning only works in the 3D Viewport and Sequencer.
See the Grease Pencil documentation for an explanation of
[Onion Skinning](../grease_pencil/properties/onion_skinning.md).

Reference anchor: `bpy.types.AnnotationLayer.annotation_onion_before_color`. ^rst-5d5870c09047e626

Reference anchor: `bpy.types.AnnotationLayer.annotation_onion_before_range`. ^rst-b47dd08f58171d86

Reference anchor: `bpy.types.AnnotationLayer.annotation_onion_after_color`. ^rst-a7933883f84f0593

Reference anchor: `bpy.types.AnnotationLayer.annotation_onion_after_range`. ^rst-2165aeb67acb1251

**Before/After**
Color to use before and after the current frame on ghost frames.
The number defines how many frames to show before and after the current frame.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/annotate_tool.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/annotate_tool.html)
