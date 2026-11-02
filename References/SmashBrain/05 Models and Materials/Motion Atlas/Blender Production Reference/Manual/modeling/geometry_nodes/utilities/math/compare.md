---
title: "Compare Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/utilities/math/compare.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/compare.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/compare.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Compare
Reference anchor: `bpy.types.FunctionNodeCompare`. ^rst-1361712a332235db

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/compare.rst#L3).

# Compare Node

Section anchor. ^rst-03d259fe3bab1bf9

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_FunctionNodeCompare.webp).
> Figure option: :align: center
> Figure option: :alt: Compare Node.
The *Compare* node compares two values and outputs whether they satisfy a selected comparison operation.

The node supports all generic data types, including data-blocks. For vector inputs, additional comparison
modes are available that can perform more complex comparisons while reducing the number of required nodes
and improving node tree readability.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**A, B**
Standard value inputs of the selected type.
**C**
Compared against the dot product of two input vectors in when the *Mode* property is set to *Dot Product*.
**Epsilon**
This value is used as a threshold for still considering the two inputs as equal
for the Equal and Not Equal operations.

## Properties

Section anchor. ^rst-53407c235084421a

**Type**
The data type to compare.

**Mode**
Method used to compare vector inputs.

**:Element-Wise:**
Compare each axis of the input vectors separately, and output true only when the result is true
for each axis.
**:Length:**
Compare the length of the two input vectors.
**:Average:**
Compare the average of the elements of the input vectors. This is the same as the implicit
conversion used when setting the node's data type to *Float*.
**:Dot Product:**
Compare the dot product of the two vectors with the separate *C* input, using the selected operation.
The dot product outputs a single value that says how much the two vectors "agree".
**:Direction:**
Compare the angle between the two vectors with the separate *Angle* input, using the selected operation.
The vectors are normalized, so their length does not matter.

**Operation**
The comparison operation to perform.
Available operations depend on the selected data type.

**:Less Than:**
True when the first input is smaller than second input.
**:Less Than or Equal:**
True when the first input is smaller than the second input or equal.
**:Greater Than:**
True when the first input is greater than the second input.
**:Greater Than or Equal:**
True when the first input is greater than the second input or equal.
**:Equal:**
True when both the difference between the two inputs is smaller than the *Epsilon* input.
**:Not Equal:**
True when both the difference between the two inputs is larger than the *Epsilon* input.
**:Brighter:**
True when the first color input is brighter than the second.
**:Darker:**
True when the first color input is darker than the second.

## Output

Section anchor. ^rst-5325fabbb83cd7b0

**Result**
Standard Boolean output.

## Examples

Section anchor. ^rst-34a3bed7dd71d8e2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_utilities_compare_direction.png).
> Figure option: :align: center
Here, the compare node is used with the *Direction* mode to compare the direction of the
sphere's [face normals](../../geometry/read/normal.md) to the "direction"
of the cube object's location. Anywhere that the directions are less than 32.9 degrees apart,
the faces will be selected, and deleted.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/utilities/math/compare.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/utilities/math/compare.html)
