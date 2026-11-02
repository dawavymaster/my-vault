---
title: "Mask Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/modifiers/mask.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/mask.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/mask.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Video Sequencer Modifiers; Mask Modifier
# Mask Modifier

Section anchor. ^rst-6737acdb57917669

The mask modifier is used to affect the [Alpha Channel](../../../../glossary/index.md#^rst-d714d34d3fc1b4f7) of the current strip.

Reference anchor: `bpy.types.StripModifier.input_mask_type`. ^rst-0599fbf837f4c391

**Mask Input Type**
Type of input data used for the mask.

**:Strip:**
Use the grayscale representation of another strip to affect the alpha of the current strip.
**:Mask:**
Use a mask data-block to affect the alpha of the current strip.

Reference anchor: `bpy.types.StripModifier.input_mask_id`. ^rst-79543e746d1a2f0a

Reference anchor: `bpy.types.StripModifier.input_mask_strip`. ^rst-3fb158754f122c38

**Mask**
The Strip or Mask data-block to use.

Reference anchor: `bpy.types.StripModifier.mask_time`. ^rst-8d9430ea6f9614a1

**Mask Time **Mask Input Only****
How the start frame of the mask is calculated.

- :Relative: Mask animation is offset to the start of the strip.
- :Absolute: Mask animation is in sync with the scene frame.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/modifiers/mask.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/modifiers/mask.html)
