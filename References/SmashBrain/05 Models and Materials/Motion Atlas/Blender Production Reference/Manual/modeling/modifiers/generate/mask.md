---
title: "Mask Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/mask.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/mask.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/mask.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Mask Modifier
Reference anchor: `bpy.types.MaskModifier`. ^rst-fca34ccce0534444

# Mask Modifier

Section anchor. ^rst-d4e1eab8342b6366

The *Mask* modifier allows vertices of an object to be hidden dynamically based on vertex groups.

## Options

Section anchor. ^rst-aae30a6bdce6daef

**Mode**
The Mask Modifier can hide parts of a mesh based on two different modes, selectable from this select menu.

**Vertex Group**
Hides all vertices not included in the chosen vertex group.

**Table: The Mask modifier in Vertex Group mode. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_mask_vertex-group.png).
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_mask_panel-vertex-group.png).
**Armature**
When in Pose Mode,
vertices belonging to the vertex group associated with the active bone (same names) will be visible.
Vertices not in that group will be hidden.

**Table: The Mask modifier in Armature mode. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_mask_armature.png).
**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_mask_panel-armature.png).
**Smooth**
When using Vertex Group *Mode*, use weights to cut faces at the weight contour.
This option will result in a mask that has smoother removing the sharp edges along the mask edges.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_mask_vertex-group_smooth.png).
**Invert**
Normally, vertices belonging to the selected vertex group (or group associated with the active pose bone)
will be shown. The *Invert* toggle allows you to reverse this behavior, instead only showing vertices
which do not belong to the vertex group.

**Threshold**
Hides vertices with weights less than or equal to this value.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/mask.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/mask.html)
