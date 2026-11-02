---
title: "Set Alpha Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/color/set_alpha.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/set_alpha.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/set_alpha.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Set Alpha
Reference anchor: `bpy.types.CompositorNodeSetAlpha`. ^rst-b69a9af4b0861acb

# Set Alpha Node

Section anchor. ^rst-4a0fcf20b77b0b72

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeSetAlpha.webp).
> Figure option: :align: right
> Figure option: :alt: Set Alpha Node.
The *Set Alpha Node* adds an alpha channel to an image.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

**Image**
Standard color input.
**Alpha**
The amount of Alpha can be set for the whole image by using the input field or
per pixel by connecting to the socket.

Reference anchor: `bpy.types.CompositorNodeSetAlpha.mode`. ^rst-e3480edf43643086

**Type**
Method to mix the alpha with the input *Image*.

**:Apply Mask:**
Multiply the input images RGBA channels by the *Alpha* input value.
In this cases, the output is using [Premultiplied Alpha](../../../glossary/index.md#^rst-333aa3170f032c3f).
**:Replace Alpha:**
Replace the inputs alpha channel with the *Alpha* input value.
In this cases, the output is using [Straight Alpha](../../../glossary/index.md#^rst-4f809640d4352647).

## Outputs

Section anchor. ^rst-cbd295bca3cd25dc

**Image**
Standard color output.

**Note**
This is not, and is not intended to be,
a general-purpose solution to the problem of compositing an image that does not contain alpha information.
You might wish to use "chroma keying" or "difference keying" (as discussed elsewhere) if you can.
This node is most often used (with a suitable input being provided by means of the socket)
in those troublesome cases when you *cannot*, for some reason, use those techniques directly.

## Example

Section anchor. ^rst-ffe2761295d434c8

### Fade To Black

Section anchor. ^rst-62fb603650c440b9

To transition the audience from one scene or shot to another,
a common technique is to "fade to black". As its name implies,
the scene fades to a black screen. You can also "fade to white" or whatever color you wish,
but black is a good neutral color that is easy on the eyes and intellectually "resets" the viewer's mind.
The node tree below shows how to do this using the Set Alpha node.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_converter_set-alpha_fade-to-black.png).
Fade to black.

In the example above, the alpha channel of the swirl image is ignored.
Instead, a [Time Curve node](../input/scene/time_curve.md)
introduces a factor from 0.0 to 1.0 over 60 frames, or about 2 seconds,
to the Set Alpha node. Note that the time curve is exponentially-shaped,
so that the overall blackness will fade in slowly and then accelerate toward the end.
The Set Alpha node does not need an input image; instead, the flat (shadeless) black color is used.
The Set Alpha Node uses the input factor and color to create a black image that has an alpha
set which goes from 0.0 to 1.0 over 60 frames, or completely transparent to completely opaque.
Think of alpha as a multiplier for how vivid you can see that pixel.
These two images are combined by the Alpha Over node completely (a *Factor* of 1.0)
to produce the composite image. The Set Alpha node will thus, depending on the frame being rendered,
produce a black image that has some amount of transparency.
Setup and animate, and you have an image sequence that fades to black over a two-second period.

**Note: No Scene Information Used**
This example node tree does not use the Render Layer node.
To produce this 2-second animation, no Blender scene information was used.
This is an example of using Blender's powerful compositing abilities
separate from its modeling and animation capabilities.
(A Render Layer could be substituted for the Image layer,
and the "fade-network" effect will still produce the same effect.)

### Fade In a Title

Section anchor. ^rst-5d98d9e202f59585

To introduce your animation,
you will want to present the title of your animation over a background.
You can have the title fly in, or fade it in. To fade it in,
use the Set Alpha node with the Time Curve node as shown below.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_converter_set-alpha_fade-in-title.png).
Using Set Alpha to fade in a title.

In the above example, a Time curve provides the Alpha value to the input socket.
The current Render Layer node, which has the title in view, provides the image. As before,
the Alpha Over node mixes (using the alpha values)
the background swirl and the alpha title to produce the composite image.

### Colorizing a BW Image

Section anchor. ^rst-b547c1025e0f0c65

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_converter_set-alpha_colorizing-image.png).
Using Set Alpha to colorize an image.

In the example above, notice how the blue tinge of the render input colors the swirl.
You can use the Set Alpha node's color field with this kind of node tree to add a consistent color to a BW image.

In the example tree to the right,
use the *Alpha* value of the Set Alpha node to give a desired degree of colorization.
Thread the input image and the Set Alpha node into an Alpha Over node to colorize
any black-and-white image in this manner.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/color/set_alpha.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/color/set_alpha.html)
