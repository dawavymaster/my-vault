---
title: "Onion Skinning"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/properties/onion_skinning.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/onion_skinning.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/onion_skinning.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Onion Skinning

Section anchor. ^rst-4741c81e28587c30

Onion Skinning shows ghosts of the keyframes before and after the current frame allowing animators
to make decisions in the animation sequence.

The main switch to show/hide Onion Skinning is in the [Viewport Overlays](../../editors/3dview/display/overlays.md#^rst-f8d5785b7cabf5f1),
but Grease Pencil Onion Skinning is per-layer and the visibility can be toggle in the layer list.
See [2D Layers](layers.md) for more information.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_onion-skinning_panel.png).
> Figure option: :align: right
Onion Skinning panel.

## Options

Section anchor. ^rst-4d27da80ca83ab36

Reference anchor: `bpy.types.GreasePencil.onion_mode`. ^rst-4bc1b05a101b13e0

**Mode**
- :Keyframes: Shows Keyframes in the range determined by the *Before*/*After* settings.
- :Frames: Shows Frames in the range determined by the *Before*/*After* settings.
- :Selected: Shows only on the manually selected keyframes in the Dope Sheet.

Reference anchor: `bpy.types.GreasePencil.onion_factor`. ^rst-cb76c477eb500d3a

**Opacity**
Control the opacity of the ghost frames.

Reference anchor: `bpy.types.GreasePencil.onion_keyframe_type`. ^rst-d449d91c86daa28f

**Filter by Type**
Filters what type of frames to show in the Onion Skinning range.

Reference anchor: `bpy.types.GreasePencil.ghost_before_range`. ^rst-60eb76ffb30d9dea

Reference anchor: `bpy.types.GreasePencil.ghost_after_range`. ^rst-4546ae72a7ec80b7

**Keyframes Before/After**
Sets how many frames or keyframes, depending on the *Mode*, to show before and after the current frame.

## Custom Colors

Section anchor. ^rst-292474c81ac744f7

Reference anchor: `bpy.types.GreasePencil.before_color`. ^rst-9e1d8538205f04a8

Reference anchor: `bpy.types.GreasePencil.after_color`. ^rst-29bd1734c26af8cb

**Before/After**
Color to use before and after the current frame on ghost frames.

## Display

Section anchor. ^rst-eb9b98be301cb0dc

Reference anchor: `bpy.types.GreasePencil.use_onion_fade`. ^rst-f48d478aafa49cae

**Fade**
Opacity of the ghosts frames decrease the further away from the current frame.

Reference anchor: `bpy.types.GreasePencil.use_onion_loop`. ^rst-9222588d8c312860

**Show Start Frame**
Help working on loop animations showing the first keyframe/frame
as ghost when you are on the last frame of your animation.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_properties_onion-skinning_example.png).
An example of Onion Skinning activated.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/properties/onion_skinning.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/properties/onion_skinning.html)
