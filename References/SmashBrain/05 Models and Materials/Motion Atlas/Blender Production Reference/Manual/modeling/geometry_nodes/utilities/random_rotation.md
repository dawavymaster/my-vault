---
title: "Random Rotation Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/random_rotation.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/random_rotation.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/random_rotation.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Random Rotation
# Random Rotation Node

Section anchor. ^rst-fd62a7c5abf82407

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeRandomRotation.webp).
> Figure option: :align: right
> Figure option: :alt: Random Rotation node.
The *Random Rotation* node generates random rotation values within a specified angular range.
It can be used to randomize the orientation of instances, particles, or elements of a geometry.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Min Zenith**
The minimum zenith (vertical) rotation angle.
Defines the lower limit of the random rotation.

**Max Zenith**
The maximum zenith (vertical) rotation angle.
Defines the upper limit of the random rotation.

**ID**
An ID to drive the random number generator seed. By default, this input uses the same value
as the [ID Node](../geometry/read/id.md), which is the `id` attribute of the context
geometry if it exists, and otherwise the [index](../geometry/read/input_index.md).

**Tip: Single Random Value**
By default, the node generates a unique random rotation for each element (based on its ID).
To generate a single random rotation for the entire geometry, connect a constant value
(such as an [Integer Node](../input/constant/integer.md)) to the *ID* input.

**Seed**
A field to [Seed](../../../glossary/index.md#^rst-02891a3c4b9eeaf5) the random number generator. This can be used to produce
a different set of random rotations even when using the same *ID* input.

## Outputs

Section anchor. ^rst-2bbeec486521dcca

**Rotation**
The output rotation as a rotation socket. This can be used directly
to orient instances or to drive other transformations in the node tree.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/random_rotation.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/random_rotation.html)
