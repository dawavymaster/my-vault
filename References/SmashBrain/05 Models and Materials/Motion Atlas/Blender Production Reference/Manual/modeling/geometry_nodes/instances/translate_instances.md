---
title: "Translate Instances Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances/translate_instances.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/translate_instances.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/translate_instances.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Translate Instances
Reference anchor: `bpy.types.GeometryNodeTranslateInstances`. ^rst-3e34abfd046006f1

# Translate Instances Node

Section anchor. ^rst-08b12a858675ddff

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeTranslateInstances.webp).
> Figure option: :align: right
> Figure option: :alt: Translate Instances node.
The *Translate Instances* node moves top-level geometry instances in local or global space.

The [Instances](../instances.md) page contains more information about geometry instances.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Instances**
Standard geometry input.

**Selection**
Boolean field used to determine if an instance will be translated.

**Translation**
The vector to translate the instances by.

**Local Space**
If enabled, the instances are translated relative to their initial rotation.
Otherwise they are translated in the local space of the modifier object.

## Outputs

Section anchor. ^rst-617e68818cd89d9e

**Instances**
Standard geometry output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/translate_instances.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances/translate_instances.html)
