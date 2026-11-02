---
title: "Mask"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/mask.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/mask.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/mask.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Mask

Section anchor. ^rst-7cfcd02db0f2b11d

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Paint a selection on parts of the mesh to be unaffected by other brushes & tools.
The mask values are shown as a gray-scale overlay.

**Note**
More information in the
[Masking Introduction](../introduction/visibility_masking_face_sets.md).

## Brush Settings

Section anchor. ^rst-8b4a3fd4b301dace

### General

Section anchor. ^rst-d66009ea9c0053fb

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-f7446a140498a23d

Reference anchor: `bpy.types.Brush.mask_tool`. ^rst-cd0d5f3c0721aeb0

**Mask Tool**
The mask brush has two modes:

- :Draw: Mask drawing.
- :Smooth: Holding **Shift** will instead smooth existing masks.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/mask.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/mask.html)
