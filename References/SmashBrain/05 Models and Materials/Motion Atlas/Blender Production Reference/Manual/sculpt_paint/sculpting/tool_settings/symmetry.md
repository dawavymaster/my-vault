---
title: "Symmetry"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/tool_settings/symmetry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/symmetry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/symmetry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Symmetry

Section anchor. ^rst-fb580c2d24594b09

**UI reference**
:Mode:      Sculpt Mode
:Tool:      **Toolbar → Tool → Symmetry**
**Mirror**
Mirror the brush strokes across the selected local axes.
Note that if you want to alter the directions the axes point in,
you must rotate the model in Edit Mode and not in Object Mode.

Reference anchor: `bpy.types.Sculpt.lock`. ^rst-4d5ecbd8a1fdbfd0

**Lock**
These three buttons allow you to block any modification/deformation
of your model along selected local axes, while you are sculpting it.

**Tiling**
Using this option allows you to seamlessly tile your strokes along the given axes.
This allows to create repeating patterns.

**Feather**
Reduces the strength of the stroke where it overlaps the planes of symmetry.

Reference anchor: `bpy.types.Mesh.radial_symmetry`. ^rst-802ec6052b2931c4

**Radial X, Y, Z**
These settings allow for radial symmetry in the desired axes.
The number determines how many times the stroke will be repeated
within 360 degrees around the central axes.

**Tile Offset X, Y, Z**
The offset allows the option to alter the tile size along all three axes.
The default tile size is set to one unit.

### Symmetrize
Reference anchor: `bpy.types.Sculpt.symmetrize_direction`. ^rst-633b680cc36a2d3a

**Direction**
Determines which direction the model will be symmetrized.

**Merge Distance**
A parameter of the *Symmetrize* operator to control
the distance within which symmetrical vertices are merged.

Reference anchor: `bpy.ops.sculpt.symmetrize`. ^rst-89321f08722ad954

**Symmetrize**
Uses direction orientation to symmetrize. Since Dyntopo adds
details dynamically it may happen that the model becomes asymmetric,
so this a good tool for that.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/tool_settings/symmetry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/tool_settings/symmetry.html)
