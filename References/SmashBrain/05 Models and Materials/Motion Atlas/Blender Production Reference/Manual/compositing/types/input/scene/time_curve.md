---
title: "Time Curve Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/scene/time_curve.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/scene/time_curve.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/scene/time_curve.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Time Curve
Reference anchor: `bpy.types.CompositorNodeTime`. ^rst-0e732d5eaaa255c5

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/scene/time_curve.rst#L4).

# Time Curve Node

Section anchor. ^rst-3a71480be85ba6ab

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeTime.webp).
> Figure option: :align: right
> Figure option: :alt: Time Curve Node.
The *Time Curve node* generates a factor value (from 0.0 to 1.0)
between the scene start and end time, using a curve mapping.

## Inputs

Section anchor. ^rst-91a080332db7fa43

**Start/End Frame**
Start frame and End frame of the range of time specifying the values
the output should last. This range becomes the X axis of the graph.
The time input could be reversed by specifying a start frame greater than the end frame.

## Properties

Section anchor. ^rst-a02d65067e7aa069

**Curve**
The Y value defined by the curve is the factor output.
For the curve controls, see [Curve widget](../../../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

**Tip**
Flipping the curve around reverses the time input, but
doing so is easily overlooked in the node setup.

## Outputs

Section anchor. ^rst-e1c65d5e7fad5950

**Factor**
The Y value of the curve at the current frame.

**Hint**
The [Map Range](../../utilities/math/map_range.md)
can be used to map the output to a more appropriate value.
With some curves, it is possible that the Time Curve node
may output a number larger than one or less than zero.
To be safe, use the Min/Max clamping function of the Map Value node to limit output.

## Example

Section anchor. ^rst-170a982af139cb82

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_input_time_curve_example.png).
Time controls from left to right: no effect, slow down, freeze, accelerate, reverse.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/scene/time_curve.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/scene/time_curve.html)
