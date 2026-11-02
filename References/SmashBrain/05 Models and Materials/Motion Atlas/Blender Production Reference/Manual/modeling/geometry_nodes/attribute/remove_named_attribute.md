---
title: "Remove Named Attribute Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/attribute/remove_named_attribute.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/remove_named_attribute.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/remove_named_attribute.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Remove Named Attribute
Reference anchor: `bpy.types.GeometryNodeRemoveAttribute`. ^rst-6b6a553225cfa961

# Remove Named Attribute Node

Section anchor. ^rst-465f3ad1b307f770

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeRemoveAttribute.webp).
> Figure option: :align: right
> Figure option: :alt: Remove Named Attribute node.
The *Remove Named Attribute* node deletes an attribute with a certain name from its geometry input.
Any attribute that exists on geometry data will be automatically propagated when the geometry storing it
is changed, which can be an expensive operation, so using this node can be a simple way to optimize
the performance of a geometry node tree or even to lower the memory usage of the entire scene.

Almost all named attributes can be removed. For certain [geometry-nodes_builtin-attributes](../attributes_reference.md#^rst-3a6ae89b37bafd76),
removing it will mean that a default value will be used instead. For example, removing the
[cyclic](../curve/read/is_spline_cyclic.md) attribute on curves means that
all curves will be non-cyclic.

## Inputs

Section anchor. ^rst-d289e2f817e758e0

**Geometry**
Standard geometry input.

**Pattern Mode**
How the attributes to remove are chosen.

- :Exact: Remove the one attribute with the given name.
- :Wildcard: Remove all attributes that match the pattern which is allowed to contain a single wildcard (*).

**Name**
The name of the attribute to remove.

## Outputs

Section anchor. ^rst-0a9edfd3162e9a80

**Geometry**
Standard geometry output.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attribute/remove_named_attribute.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/attribute/remove_named_attribute.html)
