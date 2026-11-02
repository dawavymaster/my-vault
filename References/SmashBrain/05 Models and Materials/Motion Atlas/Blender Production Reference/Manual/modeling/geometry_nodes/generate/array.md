---
title: "Array Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/generate/array.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/generate/array.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/generate/array.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Array
# Array Node

Section anchor. ^rst-24051456f470b3bb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeArray.webp).
> Figure option: :align: right
> Figure option: :alt: Array node.
The *Array* node creates multiple copies of an input geometry and arranges them in
a linear, circular, or custom pattern. It offers flexible options for count, spacing,
and randomization, allowing for both precise and organic duplication of geometry.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Geometry**
The geometry to duplicate.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/generate/array.rst#L22).

**Shape**
The method used for arranging the duplicates.

- :Line: Arranges copies along a straight line.
- :Circle: Arranges copies around a circle.
- :Curve: Arranges copies along a curve input.
- :Transform: Uses a transform offset or object transform to position each copy.

**Offset Method **Line****
Determines how copies are spaced along a line.

- :Relative: Offsets each copy relative to the bounding box size of the geometry.
- :Offset: Offsets copies by a fixed world-space distance.
- :Endpoint: Distributes copies evenly between start and end points.

**Offset **Line** **Relative****
The amount to move each copy relative to its bounding box size when using *Relative* mode.

**Count Method **Circle** **Curve****
Determines how the number of duplicates is defined.

- :Count: Sets a fixed number of copies.
- :Distance: Sets copies based on distance between them.

**Count **Circle** **Curve** **Count****
The number of copies to generate.

**Angular Distance **Circle** **Distance****
The angular distance between copies when using *Circle* shape.

**Central Axis **Circle****
The axis used as the up direction for circular arrangements.

**Circle Segment **Circle****
Determines whether the copies form a full circle or just a partial arc.

- :Full: Copies are evenly spaced around a full 360° circle.
- :Arc: Copies fan out along a circular arc.

**Radius **Circle****
The radius of the circle along which the copies are distributed.

**Sweep Angle **Circle** **Arc****
The total angle (in radians or degrees) spanned by the arc when *Circle Segment* is set to *Arc*.

**Per Curve **Curve****
Specify the number of copies for each curve separately.

**Curve Object **Curve****
Reference curve object for array.

**Transform Reference **Transform****
Defines how the transform is applied for *Transform* shape.

- :Input: Uses the transform specified directly in the node inputs.
- :Object: Uses the transform of a specified object as the reference.

**Translation **Inputs** **Line** **Offset** **Endpoint****
The positional offset applied to each copy.

**Rotation **Inputs** **Line****
The rotation offset applied per copy.

**Scale **Inputs** **Line****
The scale factor applied per copy.

**Transform Object **Transform** **Object****
The object whose transform is used when *Transform Reference* is set to *Object*.

**Relative Space **Transform** **Object****
Determines whether the transform is applied in object or world space.

**Realize Instances**
Converts the generated instances into real geometry.
This must be enabled for certain operations such as merging or boolean operations.

### Align Rotation **Circle** **Curve**

Section anchor. ^rst-b39809b758018484

Automatically aligns the rotation of instances to follow the direction of the array distribution.

- For *Circle*, instances are aligned tangentially around the circle while adapting
their base orientation to the selected *Central Axis*.
- For *Curve*, instances are aligned to the curve tangent and orientation,
allowing geometry to naturally follow the shape of the curve.

When disabled, all instances keep the original rotation of the input geometry.

**Local Rotation X, Y, Z**
Additional local rotation offsets applied after automatic alignment.

This is useful for correcting the orientation of geometry when the source object
does not initially face the desired forward or up axis.

### Randomize

Section anchor. ^rst-05abf268c3209b2b

**Offset**
Maximum random translation offset for each axis, defining the variation in instance position.

**Rotation**
Maximum random rotation for each axis, defining how much each instance can be rotated.

**Scale Axes**
Determines how scaling randomization is applied.

- :Uniform: Applies a single random scale factor uniformly to all axes.
- :Axes: Applies independent random scale factors per axis.

**Scale**
Maximum random scaling factor applied to each instance.

**Flipping**
Randomly mirrors instances along one or more axes.

**Exclude First / Last**
Excludes the first (original) or last copy from randomization effects.

**Seed**
Initializes the random number generator.
Changing the seed produces a different random arrangement while preserving other settings.

### Merge

Section anchor. ^rst-1e6ea9ce759f872f

Merges overlapping points or vertices by distance.
Requires *Realize Instances* to be enabled.

**Distance**
The distance threshold within which points are merged.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/generate/array.rst#L159).

## Outputs

Section anchor. ^rst-611032604113893e

**Geometry**
The resulting geometry containing all duplicated and transformed instances.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/generate/array.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/generate/array.html)
