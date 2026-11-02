---
title: "Make Single User"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/relations/make_single_user.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/relations/make_single_user.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/relations/make_single_user.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.ops.object.make_single_user`. ^rst-6d71e661e6034ea4

# Make Single User

Section anchor. ^rst-226a03c26ee00d32

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Relations → Make Single User**
Makes the selected or all object data-blocks single users, that is, not shared
(linked) between other objects in the blend-file.

Additionally, it can also make single-user copies of its dependencies,
like meshes, curves, materials, animations...

**Type**
These actions work on the selected objects, or on all the objects of the scene.

All, Selected Objects

**Data-blocks**
Lets you, in addition to the menu predefined selection, choose the type of data-blocks individually.

- :Object: Make single user objects.
- :Object Data: Make single user object data.
- :Materials: Make materials local to each data-block.
**:Object Animation:**
Make the animation of [Object Properties](../../properties/index.md)
data local to each object.
- :Object Data Animation: Make object data (mesh, curve etc.) animation data local to each object.

**See also**
[data-system-datablock-make-single-user](../../../../files/data_blocks.md#^rst-7432b099247326f6)

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/relations/make_single_user.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/relations/make_single_user.html)
