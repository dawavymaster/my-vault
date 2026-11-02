---
title: "Collection Children Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/scene/collection_children.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/collection_children.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/collection_children.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Collection Children
Reference anchor: `bpy.types.GeometryNodeCollectionChildren`. ^rst-12d0538182e4485f

# Collection Children Node

Section anchor. ^rst-850dcf33696e4da2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCollectionChildren.webp).
> Figure option: :align: right
> Figure option: :alt: Collection Children node.
The *Collection Children* node returns the child collections and objects
contained within a collection.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Collection**
The collection to query.

**Recursive**
Include collections and objects contained in nested child collections.

When disabled, only the direct children of the input collection are returned.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Collections**
A list of child collections contained in the input collection.

When *Recursive* is enabled, all descendant collections are included.

**Objects**
A list of objects contained in the input collection.

When *Recursive* is enabled, objects from all descendant collections are
included.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/collection_children.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/scene/collection_children.html)
