---
title: "Mask Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/mask.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/mask.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/mask.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Mask
Reference anchor: `bpy.types.CompositorNodeMask`. ^rst-0433dea60cc3776a

# Mask Node

Section anchor. ^rst-4925493b154be298

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeMask.webp).
> Figure option: :align: right
> Figure option: :alt: Mask Node.
The Mask node can be used to select a [Mask data-block](../../../movie_clip/masking/index.md).
This node can be used with other nodes, for example to Invert, Multiply or Mix, or used as a factor input.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Feather**
Use or ignore feather points defined for splines see [Mask Feathers](../../../movie_clip/masking/scurve.md#^rst-9715119e75f9da7b) for more details.
**Size Source**
Where to get the mask size from for aspect/size information.

**:Scene Size:**
Will give an image the size of the render resolution for the scene,
scaling along when rendering with different resolutions.
**:Fixed:**
Gives a fixed size in pixels.
**:Fixed/Scene:**
Gives a size in pixels that still scales along when changing the render resolution percentage in the scene.

### Motion Blur

Section anchor. ^rst-305a26b40012c5a4

For animated masks, creating a motion blurred mask from the surrounding frames.

**Samples**
Number of motion blur samples.
Higher values result in smoother and more accurate blur, but increase processing time.
**Shutter**
Duration of the motion blur in seconds, corresponding to the exposure time simulated for each frame.

## Properties

Section anchor. ^rst-8e4dac70df97ff64

**Masks**
The selectable mask data-block. If the label is left blank, the mask name will be set.

## Outputs

Section anchor. ^rst-43e488fb80f063ff

**Mask**
The black-and-white output of the mask.

## Example

Section anchor. ^rst-51be31fd6cb70a90

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_input_mask_example.png).
Example of the Mask node.

In the example above, the *Mask* node is used to isolate the object from the background
to preserve it from being corrected.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/mask.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/mask.html)
