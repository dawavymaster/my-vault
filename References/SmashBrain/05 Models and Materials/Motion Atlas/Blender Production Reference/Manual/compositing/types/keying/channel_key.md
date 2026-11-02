---
title: "Channel Key Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/keying/channel_key.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/channel_key.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/channel_key.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Channel Key
Reference anchor: `bpy.types.CompositorNodeChannelMatte`. ^rst-29887de5338e329c

# Channel Key Node

Section anchor. ^rst-1b1ca29f37cb3c0e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeChannelMatte.webp).
> Figure option: :align: right
> Figure option: :alt: Channel Key Node.
The *Channel Key* node determines background objects from foreground objects by
the difference in the selected channel's levels.

For example in the YUV [Color Model](../../../glossary/index.md#^rst-8f08fd3ea27bdb65),
this node is useful when compositing stock footage of explosions (very bright)
which are normally shot against a solid, dark background.

## Inputs

Section anchor. ^rst-5a5f0c955a473853

**Image**
Standard color input.
**Minimum**
Determines the lowest values that are considered foreground.
(Which is supposed to be -- relatively -- high values: from this value to 1.0.)
**Maximum**
Determines the highest values that are considered to be background objects.
(Which is supposed to be -- relatively -- low values: from 0.0 to this value.)

**Tip**
It is possible to have a separation between the *Minimum* and *Maximum* values to allow
for a gradient of transparency between foreground and background objects.

**Color Space**
This button selects what color model the channels will represent.

RGB, HSV, YUV, YCbCr

**Key Channel**
This button selects the channel, defined by the *Color Space*, to use to determine the matte.

**Limit Method**
Method to calculate the difference between levels.

**:Max:**
Limit by the maximum of the other two channels other than the *Key Channel*.
**:Single:**
Limit by the selected *Limit Channel*.

**Limit Channel**
The channel to use for the *Single* limit method. The options are defined by the *Color Space*.

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Image**
Image with an alpha channel adjusted for the keyed selection.
**Matte**
A black-and-white alpha mask of the key.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/keying/channel_key.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/keying/channel_key.html)
