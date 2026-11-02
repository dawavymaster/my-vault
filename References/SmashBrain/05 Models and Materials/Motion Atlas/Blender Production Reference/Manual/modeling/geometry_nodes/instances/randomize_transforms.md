---
title: "Randomize Transforms Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/instances/randomize_transforms.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/randomize_transforms.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/randomize_transforms.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Randomize Transforms
# Randomize Transforms Node

Section anchor. ^rst-66ad9cf0abf18fbc

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeRandomizeTransforms.webp).
> Figure option: :align: right
> Figure option: :alt: Randomize Transforms node.
The *Randomize Transforms* node applies random translation, rotation, and scale to instances.
It is commonly used to create natural variation among duplicated objects, such as scattered
rocks, trees, or other elements in a scene.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Instances**
The input geometry containing the instances to be randomized.

**Selection**
Controls which instances are affected by the randomization.
Only selected instances will receive random transformations.

**Local Space**
  - When enabled, transformations are applied in each instance's local coordinate space.
  - When disabled, randomization is performed in the global coordinate space.

**Offset**
The maximum translation offset for each axis. Defines the random range for instance movement.

**Rotation**
The maximum rotation for each axis. Defines how much each instance can be rotated.

**Scale Axes**
Determines how scaling is applied.

**:Uniform:**
Applies a single random scale factor uniformly to all axes.
**:Axes:**
Applies an independent random scale factor to each axis.

**Scale**
The maximum scaling factor applied to each instance.

**Flipping**
Randomly flips instances along one or more axes, effectively mirroring them.

**Seed**
An integer value that initializes the random number generator.
Changing the seed produces a different random arrangement while keeping the same parameters.

## Outputs

Section anchor. ^rst-b3ebc2cd1c4bb34a

**Instances**
The resulting geometry with randomized instance transforms applied.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/instances/randomize_transforms.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/instances/randomize_transforms.html)
