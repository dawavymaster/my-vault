---
title: "Duplicate Elements Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/duplicate_elements.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/duplicate_elements.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/duplicate_elements.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Duplicate Elements
Reference anchor: `bpy.types.GeometryNodeDuplicateElements`. ^rst-d58ac747539eac9c

# Duplicate Elements Node

Section anchor. ^rst-dbce9764b14cda4b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeDuplicateElements.webp).
> Figure option: :align: center
> Figure option: :alt: Duplicate Elements node.
The *Duplicate Elements* node creates a new geometry with the specified elements
from the input duplicated an arbitrary number of times. The positions of elements
are not changed, so all of the duplicates will be at the exact same location.

## Inputs

Section anchor. ^rst-b5966dcc54711a53

**Geometry**
Standard geometry input.

**Selection**
Boolean field that is true for parts of the geometry to be deleted.

**Amount**
Field indicating how many times each input element should be duplicated.
If the value is zero for an element, it will not be included in the output at all.

## Properties

Section anchor. ^rst-37ac7d40257a701c

**Domain**
The type of geometry element to duplicate

**:Point:**
Duplicate the points of meshes, curves, or point clouds.
Any other elements will not be included in the output.
**:Edge:**
Duplicate mesh edges. Faces will not be included in the output.
**:Faces:**
Duplicate mesh faces. Each duplicated face will be separate,
in other words they will not share edges with other faces.
**:Spline:**
Individual curves from the input curves component will be duplicated.
**:Instances:**
Input top-level instances will be duplicated.

## Output

Section anchor. ^rst-03baa6534efd2a0f

**Geometry**
Standard geometry output.

**Duplicate Index**
An attribute field with a value for every output element describing which
duplicate of the corresponding input. The value for every input element will
start at 0 and increase to `Amount - 1`.

## Examples

Section anchor. ^rst-a162bfda6b0f78fa

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_geometry_duplicate-elements_instance.png).
> Figure option: :align: center
Combined with the [Geometry to Instance Node](../geometry_to_instance.md),
this can be used to create a basic efficient "Array" operation. This should be more efficient
because the duplicates are [instances](../../instances.md).

The "Duplicate Index" is used to move each instance in the result a different amount.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/duplicate_elements.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/duplicate_elements.html)
