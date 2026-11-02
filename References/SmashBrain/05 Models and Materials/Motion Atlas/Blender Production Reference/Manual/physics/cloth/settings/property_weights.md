---
title: "Property Weights"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/cloth/settings/property_weights.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/property_weights.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/property_weights.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Property Weights

Section anchor. ^rst-7250eda96daed76d

**UI reference**
:Panel:     **Physics → Cloth → Property Weights**
This panel is used to constrain certain cloth properties to a certain vertex group.
The properties that they control can be found in a combination of the *Physical Properties* and *Shape* panels.

Reference anchor: `bpy.types.ClothSettings.vertex_group_structural_stiffness`. ^rst-b0213fdc9e35b9db

**Structural Group**
Defines a vertex group to control over structural stiffness.

Reference anchor: `bpy.types.ClothSettings.tension_stiffness_max`. ^rst-c5b72e4cdb1f1228

**Max Tension**
Maximum tension stiffness value.

Reference anchor: `bpy.types.ClothSettings.compression_stiffness_max`. ^rst-73a7a9ff0493205d

**Max Compression**
Maximum Compression stiffness value.

Reference anchor: `bpy.types.ClothSettings.vertex_group_shear_stiffness`. ^rst-619a2c37b9a11b95

**Shear Group**
Vertex group for fine control over shear stiffness.

Reference anchor: `bpy.types.ClothSettings.shear_stiffness_max`. ^rst-dad3e01187a66a11

**Max Shearing**
Maximum shear scaling value.

Reference anchor: `bpy.types.ClothSettings.vertex_group_bending`. ^rst-948dd6e5642b19ce

**Bending Group**
Vertex group for fine control over bending stiffness.

Reference anchor: `bpy.types.ClothSettings.bending_stiffness_max`. ^rst-022bdb98d2a23151

**Max Bending**
Maximum bending stiffness value.

Reference anchor: `bpy.types.ClothSettings.vertex_group_shrink`. ^rst-658394224f7e3b92

**Shrinking Group**
Vertex group for shrinking cloth.

Reference anchor: `bpy.types.ClothSettings.shrink_max`. ^rst-20b622cb43977630

**Max Shrinking**
Max amount to shrink cloth by, specifying a negative value controls the max amount for the cloth to grow.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/cloth/settings/property_weights.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/cloth/settings/property_weights.html)
