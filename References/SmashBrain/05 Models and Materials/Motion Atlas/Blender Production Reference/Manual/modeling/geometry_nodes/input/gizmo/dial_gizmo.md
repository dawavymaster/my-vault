---
title: "Dial Gizmo"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/gizmo/dial_gizmo.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/gizmo/dial_gizmo.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/gizmo/dial_gizmo.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Dial Gizmo
Reference anchor: `bpy.types.GeometryNodeGizmoDial`. ^rst-f94ba4c2f68b3492

# Dial Gizmo

Section anchor. ^rst-4efcd59babdb7e4e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGizmoDial.png).
> Figure option: :align: right
> Figure option: :alt: Dial Gizmo Node.
The *Dial Gizmo* node is ideal for creating gizmos that control angles.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeGizmoDial_viewport.png).
> Figure option: :align: right
> Figure option: :alt: The gizmo in the viewport.
## Inputs

Section anchor. ^rst-91a080332db7fa43

**Value**
Special gizmo value socket.
Everything that linked into this socket will be modified when the gizmo is rotated.
**Position**
Position of the gizmo in the local space of the object.
**Up**
Up or normal direction of the gizmo in the viewport.
**Screen Space**
If enabled, the gizmo will always have the same size in the viewport independent of the zoom level.
This affects the meaning of the radius input.
**Radius**
In screen space mode, this is a factor on top of the default radius.
Otherwise, this is the radius of the gizmo in Blender units.

## Properties

Section anchor. ^rst-efb8cadc656083ad

**Color**
Controls which theme color is used for this gizmo.

## Outputs

Section anchor. ^rst-e4268064b94d3d13

**Transform**
Should be joined into the geometry that is controlled by this gizmo.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/gizmo/dial_gizmo.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/gizmo/dial_gizmo.html)
