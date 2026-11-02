---
title: "Object Origin"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/origin.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/origin.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/origin.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Object Origin

Section anchor. ^rst-c95e45518bb93e73

Each object has an origin point. The location of this point determines where the object is located in 3D space.
When an object is selected, a small dot appears, denoting the origin point.
The location of the origin point is important when translating, rotating or scaling an object.
See [Pivot Points](../../editors/3dview/controls/pivot_point/index.md) for more.

The color of the origin changes based on the [selection](selecting.md)
state of the object.

- :Yellow: Object is active.
- :Orange: Object is selected, but not active.
- :White: Object is not linked and not selected.
- :Turquoise: Object is linked.
- :Light Turquoise: Object is selected, linked, but not active.

**Note**
Colors are themeable and might appear different.
The colors described here are from the default Dark Theme.

Reference anchor: `bpy.ops.object.origin_set`. ^rst-d71377cc5a722d12

## Set Origin

Section anchor. ^rst-d8e5b253a9819229

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Set Origin**
The object origin and geometry can be moved relative to each other and to the 3D cursor.

**Type**
**Geometry to Origin**
Moves the model to the origin and this way the origin of the object will
also be at the center of the object.
**Origin to Geometry**
Moves the origin to the center of the object.
**Origin to 3D Cursor**
Moves the origin of the model to the position of the 3D cursor.
**Origin to Center of Mass**
Moves the origin to the calculated center of mass of model
(assuming the mesh has a uniform density).
**Center**
Median Point Center, Bounding Box Center

**Tip**
To transform an object's origin directly, enable
[Affect Only Origins](tools/tool_settings.md#^rst-8ecfcea962d49085)
in the *Tool Settings Options*.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/origin.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/origin.html)
