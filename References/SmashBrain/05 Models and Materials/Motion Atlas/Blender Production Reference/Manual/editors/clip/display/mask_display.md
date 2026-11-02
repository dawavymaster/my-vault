---
title: "Mask Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/clip/display/mask_display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/display/mask_display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/display/mask_display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Mask Display

Section anchor. ^rst-4ea47eb854a11ae8

This popover controls how masks are displayed in Mask mode.

Reference anchor: `bpy.types.SpaceClipEditor.show_mask_spline`. ^rst-25758d8eeb7bca88

**Spline**
Toggles the display of the mask splines. Note that if they're hidden,
you won't be able to edit them.

Reference anchor: `bpy.types.SpaceClipEditor.mask_display_type`. ^rst-cb74960056277469

**Edge Display Type**
Line style of the splines.

Reference anchor: `bpy.types.SpaceClipEditor.show_mask_overlay`. ^rst-d355e9a5523aab41

**Overlay**
Visualizes masks by shading the whole clip.

Reference anchor: `bpy.types.SpaceClipEditor.mask_overlay_mode`. ^rst-3136e0be8ce74c22

**Overlay Mode**
**:Alpha Channel:**
Displays just the masks as a grayscale image. Excluded areas are black,
while included areas are white.
**:Combined:**
Displays the clip with excluded areas darkened.

Reference anchor: `bpy.types.SpaceClipEditor.blend_factor`. ^rst-abfdec238adadf61

**Blending Factor**
How much excluded areas are darkened when using the "Combined" *Overlay Mode*.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/clip/display/mask_display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/clip/display/mask_display.html)
