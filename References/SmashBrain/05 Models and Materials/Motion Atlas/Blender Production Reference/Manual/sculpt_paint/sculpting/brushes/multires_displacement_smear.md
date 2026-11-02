---
title: "Smear Multires Displacement"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/multires_displacement_smear.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/multires_displacement_smear.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/multires_displacement_smear.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Smear Multires Displacement

Section anchor. ^rst-f7757a32b73c19c7

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
This tool deforms displacement information of
the [Multires Modifier](../../../modeling/modifiers/generate/multiresolution.md),
moving the displaced vertices without affecting the base mesh.

Smearing effect can be used multiple times
over the same area without generating any artifacts in the topology.

**Tip**
This brush works best after using [Apply Base](../../../modeling/modifiers/generate/multiresolution.md#^rst-a98a76aa8e64c583).

## Brush Settings

Section anchor. ^rst-62fa2299370c423f

### General

Section anchor. ^rst-b664add41aa65661

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-6cfe6dfd176a5449

Reference anchor: `bpy.types.Brush.smear_deform_type`. ^rst-308bb5ec115a8d8e

**Deformation**
Deformation type that is used by the brush.

- :Drag: Pulls the displacement values in the direction of the brush.
- :Pinch: Pulls the displacement values towards the center of the brush,
creating hard surface effects without pinching the topology.
- :Expand: Pushes the displacement values away from the brush center, smoothing the displacement.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/multires_displacement_smear.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/multires_displacement_smear.html)
