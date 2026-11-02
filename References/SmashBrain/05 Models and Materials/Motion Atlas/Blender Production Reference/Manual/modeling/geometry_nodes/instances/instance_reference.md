---
title: "Instance Reference Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances/instance_reference.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_reference.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_reference.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Instance Reference
Reference anchor: `bpy.types.GeometryNodeInputInstanceReference`. ^rst-5c286e4cbb9dc399

# Instance Reference Node

Section anchor. ^rst-081df7bca771c917

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeInputInstanceReference.webp).
> Figure option: :align: right
> Figure option: :alt: Instance Reference node.
The *Instance Reference* node outputs the `reference_index` attribute as an integer field.

Each unique instanced geometry source is assigned a reference index.
Instances that originate from the same geometry or object share the same value,
allowing them to be grouped, compared, or processed together.

This is useful for identifying instances with shared geometry sets,
creating variation per referenced asset, or selecting instances based on
their original source geometry.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

This node has no inputs.

## Outputs

Section anchor. ^rst-ed94acd5cb431203

**Reference Index**
Integer field representing the reference index of each instance source.

Instances sharing the same referenced geometry output the same value.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/instance_reference.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances/instance_reference.html)
