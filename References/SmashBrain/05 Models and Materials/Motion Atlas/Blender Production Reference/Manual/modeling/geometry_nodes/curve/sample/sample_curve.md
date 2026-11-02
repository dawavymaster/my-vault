---
title: "Sample Curve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/sample/sample_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/sample/sample_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/sample/sample_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Sample Curve
Reference anchor: `bpy.types.GeometryNodeSampleCurve`. ^rst-74f6da898dc37659

# Sample Curve Node

Section anchor. ^rst-c686e5a57eb2f017

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSampleCurve.webp).
> Figure option: :align: right
> Figure option: :alt: Sample Curve node.
The *Sample Curve* calculates a point on a curve at a certain distance from the start of the curve,
specified by the length or factor inputs. It also outputs data retrieved from that position on the curve.
The sampled values are linearly interpolated from the values at the evaluated curve points
at each side of the sampled point.

**Note**
When the curve contains multiple splines, the sample position is found based on the total accumulated length,
including the lengths of all previous splines. The order of the splines is the same order as
displayed in the [Spreadsheet Editor](../../../../editors/spreadsheet.md).

## Inputs

Section anchor. ^rst-da0f922a9edd5595

**Curves**
Standard geometry input with a curve component.

**Value**
A field input to evaluate custom attributes.
The evaluation is outputted through the *Value* output.

**Factor **Factor mode****
The portion of the total length used to determine the sample position.

**Length **Length mode****
A length in distance units used to determine how far along the curve to travel before sampling.

**Curve Index**
An index to only evaluate specific splines, these indices can be specified manually
or from the [Index Node](../../geometry/read/input_index.md).
This input is ignored when the *All Curves* property is enabled.

## Properties

Section anchor. ^rst-92d55eba732acce3

**Data Type**
The [data type](../../attributes_reference.md#^rst-633b14f2afe27db7) used for the evaluated data.

**Mode**
How to find endpoint positions for the trimmed spline.
The option acts the same as it does in the [Trim Curve Node](../operations/trim_curve.md).

**:Factor:**
Find the endpoint positions using a factor of each spline's length.
The input values should be between 0 or 1.
**:Length:**
Find the endpoint positions using a length from the start of each spline.
The input values should be between 0 and the length of the splines.

**All Curves**
Sample lengths based on the total length of all curves, rather than using a length inside each selected curve.

## Outputs

Section anchor. ^rst-3e7b6292ecfd7314

**Value**
The value of the input *Value* at the sample point.

**Position**
The position at the sample along the spline.

**Tangent**
The normalized [curve tangent](../read/curve_tangent.md) at the sample.

**Tip**
This output can be combined with the [Align Rotation to Vector Node](../../utilities/rotation/align_rotation_to_vector.md)
to create a rotation that lines up with direction of the curve. Including the *Normal* output
in a second align node after can align the other rotation axis.

**Normal**
The normalized [curve normal](../../geometry/read/normal.md) at the sample.

## Examples

Section anchor. ^rst-76717f66ba512040

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_curve_sample-curve_example.png).
> Figure option: :align: center
Here, the *Count* mode of the [Resample Curve Node](../operations/resample_curve.md) is recreated,
except a mesh is used for the result instead of a curve. The Z axis of the position can be used
as the sample factor because the position is between zero and one for the entire line.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/sample/sample_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/sample/sample_curve.html)
