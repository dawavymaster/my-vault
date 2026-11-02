---
title: "Object"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/soft_body/settings/object.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/object.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/object.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Object

Section anchor. ^rst-8d0a676178525a54

Reference anchor: `bpy.types.SoftBodySettings.friction`. ^rst-71ec6e423b6480ca

**Friction**
The friction of the surrounding medium. Generally friction dampens a movement.
The larger the friction, the more viscous is the medium.
Friction always appears when a vertex moves relative to its surround medium.

Reference anchor: `bpy.types.SoftBodySettings.mass`. ^rst-da37e17fe370e8a6

**Mass**
Mass value for vertices.
Larger mass slows down acceleration, except for gravity where the motion is constant regardless of mass.
Larger mass means larger inertia, so also braking a soft body is more difficult.

Reference anchor: `bpy.types.SoftBodySettings.vertex_group_mass`. ^rst-5405d862c00a96b4

**Control Point**
You can paint weights and use a specified vertex group for mass values.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/soft_body/settings/object.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/soft_body/settings/object.html)
