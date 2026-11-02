---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Nodes; Compositing Nodes
# Introduction

Section anchor. ^rst-c6786ff71aeb56f1

Compositing Nodes allow you to assemble and enhance an image (or movie). Using composition nodes,
you can glue two pieces of footage together and colorize the whole sequence all at once.
You can enhance the colors of a single image or an entire movie clip in a static manner or
in a dynamic way that changes over time (as the clip progresses). In this way,
you use composition nodes to both assemble video clips together and enhance them.

**Note: Term: Image**
The term *Image* may refer to a single picture, a picture in
a numbered sequence of images, or a frame of a movie clip.
The Compositor processes one image at a time, no matter what kind of input you provide.

To process your image, you use nodes to import the image into Blender, change it,
optionally merge it with other images, and finally, save it.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_distort_map-uv_example-2.png).
An example of a composition.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_color_hue-saturation_example.jpg).
An example of color correction.

## Getting Started

Section anchor. ^rst-3bc40a4382fab9b2

To begin compositing, open the *Compositor* and create a new node tree
by clicking the [New](../editors/compositor.md#^rst-104d23d6013177b1) button in the header.
This adds a compositing node tree data block to the scene, which can then be reused
across different scenes or linked/appended from other blend-files.

**Important**
To make the render engine actually use the compositing node tree (or disable compositing),
the [Compositing Pipeline](../render/output/properties/post_processing.md#^rst-1666512db7e26e68)
option must be enabled in the output's *Post Processing* properties.

Once a node tree is created, you will see your first basic setup.
From here you can add and connect many types of
[Compositing Nodes](index.md) in a node graph layout
to build effects ranging from simple color corrections to complex composites.

**Note**
General concepts and controls for working with nodes are described in
the [Nodes](../interface/controls/nodes/index.md) reference.

## Node Flow

Section anchor. ^rst-175c32e9b3597e61

A compositing node tree processes image data by passing it from one node to the next.
The flow begins at the [Group Input](../interface/controls/nodes/groups.md) node,
continues through any number of processing nodes, and ends at the
[Group Output](../interface/controls/nodes/groups.md) node.

The sockets on the *Group Input* node provide the inputs to the compositor.
By default, the *Image* socket contains the rendered image, equivalent to the
*Combined* render pass. Additional input sockets can be added to expose custom
inputs to the node tree.

Each node receives data through its input sockets, performs an operation, and
passes the result through its output sockets to the next connected node. Multiple
branches can process the same input independently before being combined later in
the node tree.

The sockets on the *Group Output* node define the compositor's outputs. By
default, the *Image* output is used as the final composited image for rendering.

When no [Viewer](types/output/viewer.md) node exists in the
active node tree, the *Group Output* node is also used for interactive previews,
such as the Viewport Compositor.

Node groups follow the same evaluation model. Data enters through a *Group Input*
node, flows through the internal node network, and leaves through a *Group Output*
node. The sockets exposed on these nodes become the inputs and outputs of the
node group.

A compositor node tree is evaluated from the outputs backwards to determine
which nodes contribute to the final result. Nodes that are not connected to a
*Group Output* are ignored during evaluation.

## Examples

Section anchor. ^rst-1289b9fe6cd2e258

You can do just about anything with images using nodes.

Raw footage from a foreground actor in front of a blue screen,
or a rendered object doing something, can be layered on top of a background.
Composite both together, and you have composited footage.

You can change the mood of an image:

- To make an image 'feel' colder, a blue tinge is added.
- To convey a flashback or memory, the image may be softened.
- To convey hatred and frustration, add a red tinge or enhance the red.
- A startling event may be sharpened and contrast-enhanced.
- To convey a happy feeling add yellow (equal parts red and green, no blue).
- Dust and airborne dirt are often added as a cloud texture over the image to give a little more realism.

## Saving your Composite Image

Section anchor. ^rst-644b3fce55348209

The *Render* button renders a single frame or image.
Save your image using [Save Image](../editors/image/editing.md#^rst-bf1a58cdcad44673).
The image will be saved using the image format settings on the Render panel.

To save a sequence of images, for example,
if you input a movie clip or used a Time node with each frame in its own file,
use the *Animation* button and its settings. If you might want to later overlay them,
be sure to use an image format that supports an Alpha channel (such as `PNG`).
If you might want to later arrange them front to back or create a depth of field effect,
use a format that supports a Z-depth channel (such as `EXR`).

To save a composition as a movie clip (all frames in a single file),
use an `AVI` or `QuickTime` format, and use the *Animation* button and its settings.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/introduction.html)
