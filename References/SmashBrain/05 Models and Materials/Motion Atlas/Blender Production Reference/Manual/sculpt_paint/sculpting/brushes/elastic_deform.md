---
title: "Elastic Deform"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/elastic_deform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/elastic_deform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/elastic_deform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Elastic Deform

Section anchor. ^rst-8d11c320a05d43aa

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Used to simulate realistic deformations such as grabbing or twisting of [Elastic](../../../glossary/index.md#^rst-01ad06d617b83d46) objects.
For example, this tool works great for modeling the shape of organic objects such as humans or animals.
When pressing **Ctrl**, the brush deforms vertices along the normal of the active vertex.

## Brush Settings

Section anchor. ^rst-3a6dd85358d522db

### General

Section anchor. ^rst-1b5e3286c177b338

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-c4565fb63ad414b6

Reference anchor: `bpy.types.Brush.elastic_deform_type`. ^rst-5775cb788c331678

**Deformation**
The surface alteration that is used in the brush.

- :Grab: Used to drag a group of vertices around.
**:Bi-scale Grab:**
Like *Grab* but the falloff is more localized to the center of the brush.
**:Tri-scale Grab:**
Like *Bi-scale Grab* but the falloff is more localized to the center of the brush.
- :Scale: Displaces vertices away from the active vertex.
- :Twist: Vertices are rotated around the active vertex.

Reference anchor: `bpy.types.Brush.elastic_deform_volume_preservation`. ^rst-5fa004cce80328b3

**Volume Preservation**
Higher values preserve volumes more, but also lead to more bulging.
(This value determines the poisson ratio for elastic deformation)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/elastic_deform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/elastic_deform.html)
