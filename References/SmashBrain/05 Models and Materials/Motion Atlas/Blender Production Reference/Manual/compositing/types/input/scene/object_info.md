---
title: "Object Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/scene/object_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/scene/object_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/scene/object_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Object Info
# Object Info Node

Section anchor. ^rst-c613b758273a4a4a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeObjectInfo-compositor.webp).
> Figure option: :align: right
> Figure option: :alt: Object Info node.
The *Object Info* node outputs transformation information from an object in the scene.
This can be used to drive compositor effects using the position, rotation, or scale
of objects without manually entering values.

An *Object Info* node can be added quickly by dragging an object into the node editor.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Object**
Object to get the properties from.

## Outputs

Section anchor. ^rst-9e0305aa5a12436f

**Transform**
[Transformation Matrix](../../../../glossary/index.md#^rst-003544ab48d7fa44) containing the location, rotation and scale of the object.
**Location**
Location of the object in world space.
**Rotation**
Rotation of the object in world space.
**Scale**
Scale of the object in world space.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/scene/object_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/scene/object_info.html)
