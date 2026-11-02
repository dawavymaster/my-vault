---
title: "Collection"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/properties/instancing/collection.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/instancing/collection.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/instancing/collection.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Collection

Section anchor. ^rst-d6153403b85b3933

**UI reference**
:Mode:      Object Mode
:Panel:     **Properties → Object Properties → Instancing → Collection**
*Instance Collections* allows you to create an instance of a collection for each instance of another object.
Collections may contain animations, objects with physics simulations and even other nested collections.

## Basic Usage

Section anchor. ^rst-50c009bd34c52c92

**Create a Collection:**
  - Create a new collection (this can be done via the Outliner).
  - Link the objects that need to be instanced as part of the newly created collection.
**Create a new Collection Instance:**
  - **Add → Collection Instance**

At this point, an instance of the collection and an [empty object](../../../../modeling/empties.md) will appear.
You can duplicate the empty, and the *Instance Collections* settings will be preserved for each empty.
This way, you can get multiple copies of linked data very easily.

## Collections and Dynamic Linking

Section anchor. ^rst-278d71e5611a4888

See [Appending and Linking](../../../../files/linked_libraries/index.md)
to understand how to dynamically link data from another blend-file into the current file.
You can dynamically link collections from one blend-file to another.
When you do so, the linked collection does not appear anywhere in your scene
until you create an object controlling where the collection instance appears.

## Making an Instanced Collection Real

Section anchor. ^rst-66ee9896cd7e9503

If you want to make further edits on an instanced collection select the *Instance Collection*.
Then call [bpy.ops.object.duplicates_make_real](../../editing/apply.md#^rst-55e536f5631b870a) to convert
the collection into regular objects that can be transformed and animated normally.

**Note**
Note that if the instanced collection was linked from an external file, the Object Data
(mesh, materials, textures, transforms) will also still be linked from the original collection.
However, the various object's parent-child relationships do not carry over.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/properties/instancing/collection.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/properties/instancing/collection.html)
