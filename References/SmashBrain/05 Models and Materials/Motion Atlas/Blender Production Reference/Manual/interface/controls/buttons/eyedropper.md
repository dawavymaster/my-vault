---
title: "Eyedropper"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: interface/controls/buttons/eyedropper.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/eyedropper.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/eyedropper.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `ui-eyedropper`. ^rst-6e0d811aeeb7f6c1

Reference anchor: `bpy.ops.ui.eyedropper`. ^rst-6869f5f9640ca9af

# Eyedropper

Section anchor. ^rst-64d08d46c220fff9

The eyedropper (pipette icon) allows you to sample from anywhere in the Blender window.
The eyedropper can be used to select different kinds of data:

**Color**
This is the most common usage. The eyedropper is used to sample a pixel's color from anywhere within Blender.

**Note**
The [View Transform](../../../render/color_management/displays_views.md#^rst-16176e3f3cc9f9a2) of the color management
affects the color. In order to get consistent results, it should be set to *Standard*.
If it's set to any other option, the eyedropper may return an inaccurate color.

**Color Ramp**
Dragging the cursor over the window to sample a line which is converted into a color ramp.

**Objects/Object-Data**
This is used with object buttons (such as parent, constraints or modifiers) to
select an object from the 3D Viewport or Outliner, rather than having to select it from a drop-down.

**Bones**
This is used when a subtarget to an armature can be chosen. It is possible to
choose a bone from the 3D Viewport or from the outliner. Only bones that belong
to the armature that was chosen as a target can be picked.

**Note**
In the 3D Viewport, bones can only be picked if the armature is in Pose Mode or in Edit Mode.

**Camera Depth**
Number fields affecting distance can also use the eyedropper.

This is used to set the camera's depth of field so the depth chosen is in focus.

- **E** will activate the eyedropper while hovering over a button.
- **LMB** dragging will mix the colors you drag over, which can help when sampling noisy imagery.
- **Spacebar** resets and starts mixing the colors again.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/interface/controls/buttons/eyedropper.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/interface/controls/buttons/eyedropper.html)
