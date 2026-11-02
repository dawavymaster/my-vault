---
title: "Relations"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/properties/relations.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/relations.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/relations.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Relations

Section anchor. ^rst-e6ee3a718033f274

**UI reference**
:Mode:      Object Mode
:Panel:     **Properties → Object Properties → Relations**
**Parent**
The object to which the selected object is parented to.

Reference anchor: `bpy.types.Object.parent_type`. ^rst-f43e40d88aec8d7b

**Parent Type**
The type of parenting used. See [parenting](../editing/parent.md)
for information on the different types.

Reference anchor: `bpy.types.Object.use_parent_final_indices`. ^rst-6ba6714e8a6300c0

**Use Final Indices **Vertex** **3 Vertices****
Use the final evaluated indices rather than the original mesh indices.

Reference anchor: `bpy.types.Object.use_camera_lock_parent`. ^rst-048b645f810612b3

**Camera Parent Lock**
When the camera is locked to the view, the root parent is transformed rather than the camera.
This is useful for camera rigs where you don't want to animate the camera directly.

Reference anchor: `bpy.types.Object.parent_vertices`. ^rst-52a4f14115f1cea3

**Parent Vertex/Vertices**
Indices of vertices in case of a vertex parenting relation.

Reference anchor: `bpy.types.Object.track_axis`. ^rst-f6f29346a034b7ee

**Tracking Axis**
Axis that points in the "forward" direction.
Applies to *Instance Vertices* when *Align to Vertex Normal* is enabled.

Reference anchor: `bpy.types.Object.up_axis`. ^rst-af2c94d8abcf2313

**Up Axis**
Axis that points in the "upward" direction.
Applies to *Instance Vertices* when *Align to Vertex Normal* is enabled.

Reference anchor: `bpy.types.Object.pass_index`. ^rst-b6598d333d67f885

**Pass Index**
Defines the index the object will have in the Object Index render pass. See [passes](../../../render/layers/passes.md)
and [ID mask](../../../compositing/types/mask/id_mask.md) for more information.

**Note**
[Volume Objects](../../../modeling/volumes/introduction.md) are not supported.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/relations.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/properties/relations.html)
