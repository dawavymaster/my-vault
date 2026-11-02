---
title: "Link Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/link_transfer/link_data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/link_transfer/link_data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/link_transfer/link_data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.make_links_data`. ^rst-7eba0e1af80074f2

# Link Data

Section anchor. ^rst-a14448e90b93a844

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Link/Transfer Data**
:Shortcut:  **Ctrl-L**
Performs various assignments: adding an object to a scene, giving an object the same
data or modifiers as another, and so on.

When you link two objects to the same data, changes made to one will also appear in the other.
Should you no longer want this, you can use [data-system-datablock-make-single-user](../../../../files/data_blocks.md#^rst-7432b099247326f6)
to once again give each object its own data.

Reference anchor: `bpy.ops.object.make_links_scene`. ^rst-7b8b94c39f7ee3aa

**Link Objects to Scene**
Adds the selected objects to the specified scene. Objects can exist in multiple scenes
at once and have the same position/animation in all of them.

----

**Link Object Data**
Replaces the [object data](../../introduction.md) of the
selected objects by that of the [active object](../../selecting.md#^rst-962a2335bc64a6e2).
**Link Materials**
Replaces the [materials](../../../../render/materials/introduction.md) of the selected
objects by those of the active object.
**Link Animation Data**
Replaces the [actions](../../../../animation/actions.md) and [tracks](../../../../editors/nla/tracks.md)
of the selected objects by those of the active object.
**Link Collections**
Moves the selected objects into the same
[collections](../../../collections/introduction.md) as the active object.
**Link Instance Collection**
Replaces the [instance collection](../../properties/instancing/collection.md)
of the selected objects by that of the active object.
**Link Fonts to Text**
Replaces the font of the selected [text objects](../../../../modeling/texts/introduction.md) by that
of the active text object.

----

**Copy Modifiers**
Replaces the [modifiers](../../../../modeling/modifiers/introduction.md) of the selected objects
by those of the active object.
**Copy Constraints**
Replaces the [constraints](../../../../animation/constraints/introduction.md) of the selected objects
by those of the active object.
**Copy Grease Pencil Effects**
Replaces the [visual effects](../../../../grease_pencil/visual_effects/introduction.md) of the selected
Grease Pencil objects by those of the active object.
**Copy Light Linking**
Replaces the assigned [Light Linking](../../../../render/lights/light_linking.md#^rst-ab43820c4f791bde)
collection of the selected objects with that of the active object.
**Copy Shadow Linking**
Replaces the assigned [Shadow Linking](../../../../render/lights/light_linking.md#^rst-ab43820c4f791bde)
collection of the selected objects with that of the active object.

Reference anchor: `bpy.ops.object.join_uvs`. ^rst-14e3872039711397

**Copy UV Maps**
Replaces the active [UV map](../../../../editors/uv/introduction.md) of each selected mesh object
by the active UV map of the active object. If a selected object doesn't have any UV maps,
one is created.

All objects must have matching geometry and face order. You can ensure the latter using
[Sort Elements](../../../../modeling/meshes/editing/mesh/sort_elements.md), but even then, this operator is really
only useful if the destination is a deformed copy of the source. Use
[Transfer Mesh Data](transfer_mesh_data.md) for other cases.

----

**Transfer Mesh Data**
See [Transfer Mesh Data](transfer_mesh_data.md).
**Transfer Mesh Data Layout**
See [Transfer Mesh Data Layout](transfer_mesh_data_layout.md).

----

Reference anchor: `bpy.ops.object.light_linking_receivers_link`. ^rst-c571a8e42d74afb7

**Link Receivers to Emitter**
Adds the selected objects to the [Light Linking](../../../../render/lights/light_linking.md)
collection of the active light object.

Reference anchor: `bpy.ops.object.light_linking_blockers_link`. ^rst-af92a1f190b2274e

**Link Blockers to Emitter**
Adds the selected objects to the [Shadow Linking](../../../../render/lights/light_linking.md)
collection of the active light object.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/link_transfer/link_data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/link_transfer/link_data.html)
