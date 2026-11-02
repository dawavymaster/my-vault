---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/properties/vertex_groups/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_properties_vertex-groups_introduction_panel.png).
> Figure option: :align: right
The Vertex Groups panel.

Vertex groups are primarily used to tag vertices that belong to specific parts of a mesh or [Lattice](../../../../glossary/index.md#^rst-8397fcb30d8d3bf7) object.
For example, they can represent the legs of a chair, the hinges of a door, or the arms, hands, and head of a
character.

Each vertex group can store a weight value for each vertex it includes. These weights are in the range of 0 to 1 and
are used by many operators, tools, and modifiers, which is why vertex groups are sometimes also referred to as "weight
groups".

## Usage

Section anchor. ^rst-3b8468215dad701b

Vertex groups can be created manually or generated automatically. They are most commonly used for armature-based
deformation (also called *skinning*), but they are also used in many other areas of Blender, such as:

- Shape keys
- Modifiers
- Particle systems
- Physics simulations

**See also**
[Skinning Mesh Objects](../../../../animation/armatures/skinning/introduction.md)
**Note**
Vertex groups are only available for mesh and lattice objects.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/properties/vertex_groups/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/properties/vertex_groups/introduction.html)
