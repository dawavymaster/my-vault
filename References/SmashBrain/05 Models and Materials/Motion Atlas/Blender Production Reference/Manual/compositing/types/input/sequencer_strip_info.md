---
title: "Sequencer Strip Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/input/sequencer_strip_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/sequencer_strip_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/sequencer_strip_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Sequencer Strip Info
Reference anchor: `bpy.types.CompositorNodeSequencerStripInfo`. ^rst-a6d9c1e3c8792e45

# Sequencer Strip Info Node

Section anchor. ^rst-d7da7a4a9137be5e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeSequencerStripInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Sequencer Strip Info node.
Returns information about the Video Sequencer strip to which the
[Compositor modifier](../../../video_editing/edit/montage/modifiers/compositor.md#^rst-21cc0de912cf2fb1)
is applied. This includes timing and transform data such as frame range, position,
rotation, and scale.

**Note**
This node is only supported when the Compositor is evaluated in the context of the
Video Sequencer (for example, when using a *Compositor* modifier on a strip).
When evaluated outside of the Sequencer context, the node outputs default values.

## Inputs

Section anchor. ^rst-e74ada6439f09ea8

This node has no input sockets.

## Outputs

Section anchor. ^rst-e06a9937a4631baf

**Start Frame**
The start frame of the strip in the Sequencer timeline.

**End Frame**
The end frame of the strip in the Sequencer timeline.

**Location**
The strip's 2D position offset in the Sequencer, corresponding to its transform location.

**Rotation**
The rotation of the strip, as defined by the strip's transform settings.

**Scale**
The scale of the strip in the X and Y directions, as defined by the strip's transform settings.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/input/sequencer_strip_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/input/sequencer_strip_info.html)
