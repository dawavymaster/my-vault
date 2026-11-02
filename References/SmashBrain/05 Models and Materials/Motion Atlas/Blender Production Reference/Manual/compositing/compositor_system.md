---
title: "Compositor System"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/compositor_system.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `compositor-system`. ^rst-fb33fa3e78740250

# Compositor System

Section anchor. ^rst-13ee2a71c7cfcda7

## Data

Section anchor. ^rst-9290524d08bfaafd

### Dimensionality

Section anchor. ^rst-f20c3bf2dc77c796

Compositing nodes operate on data that is either an image or a dimensionless single value. For
instance, the [Levels node](types/utilities/levels.md#^rst-926b0d6cb4fa0cca) outputs a single value, while the
[Render Layers node](types/input/scene/render_layers.md#^rst-f0bc573a82c24682) outputs an image. Node inputs that
expect a single value assume a default value if an image is given and ignore the image completely,
for instance, the [Transform node](types/transform/transform.md#^rst-d5b3b1d0246b12d2) expects single values
for its inputs and will assume default values if images were given to those inputs. The default
values are those that are considered identity and thus have no effect on the output, so for the
[Transform node](types/transform/transform.md#^rst-d5b3b1d0246b12d2), the *X*, *Y*, and *Angle* inputs will
have a default value of zero, while the *Scale* input will have a default value of one. On the other
hand, if node inputs that expect an image are given a single value, the single value will be assumed
to cover the whole compositing space. For instance, the [Filter node](types/filter/filter.md#^rst-02e0aec3b0d7a219) expect its *Factor* input to be an image, but if a single value is
given, it will be assumed to be the same for all pixels.

### Type

Section anchor. ^rst-d3674dc23264d329

Three types of data exist, all of which are stored in half precision formats:

**Float**
A signed floating-point number. Integer data is also stored as floats because no integer type
exist.

**Vector**
A 4D vector. While it is 4D, it can have different interpretations depending on the node that uses
it. It can be treated as a 2D vector with the last two components ignored, for instance, the
*Vector* input of the [Displace node](types/transform/displace.md#^rst-9aa97db999451714) is treated as a 2D
vector. It can be treated as a 3D vector with the last component ignored, for instance, the
*Vector* input of the [Separate XYZ node](types/utilities/vector/separate_xyz.md) is treated as
a 3D vector. It can be treated as two consecutive 2D vectors. For instance the *Velocity Pass* as
expected by the [Vector Blur node](types/filter/blur/vector_blur.md#^rst-cc614e6a9067695f) is assumed to have the
*2D Previous Velocity* in the X and Y components of the vector and the *2D Next Velocity* in the
Z and W components of the vector.

**Color**
A 4D vector storing the Red, Green, Blue, and Alpha of the color. The color is free form and does
not conform to a specific color space or alpha storage model, instead, appropriate nodes will have
settings to control the representation of their output and nodes exist to convert between the
different representations.

#### Implicit Conversion

Section anchor. ^rst-b9f3377bff1f4048

In case a node input is given data of type other than its own type, the following implicit
conversions are performed:

> Grid table converted to Markdown; row and column order retained.

| Source | Target | Conversion |
| --- | --- | --- |
| Float | Vector | [Expression omitted; pinned source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst#L64) |
| Float | Color | [Expression omitted; pinned source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst#L66) |
| Vector | Float | [Expression omitted; pinned source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst#L68) |
| Vector | Color | [Expression omitted; pinned source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst#L70) |
| Color | Float | [Expression omitted; pinned source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst#L72) |
| Color | Vector | [Expression omitted; pinned source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst#L74) |

The following example demonstrates implicit conversion between a color type and a float type, since
the [Math Node](types/utilities/math/math.md) expects float inputs.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_realtime-compositor_compositing-space_data_type_implicit_conversion.png).
An example that demonstrates implicit conversion between a color type and a float type, since the
*Math* node expects float inputs.

## Compositing Space

Section anchor. ^rst-47b910749b63853f

### Image Domain

Section anchor. ^rst-ab54333ba738246a

The compositor is designed in such a way as to allow compositing in an infinite compositing space.
Consequently, images are not only represented by their size, but also by their transformation in
that space, much like 3D objects have transformations. An identity transformation represents an
image that is centered in space. The rectangular area occupied by an image in that space as defined
by its transformation and size is called the *Domain* of the image. The figure below demonstrates
the domains of two example images.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst#L99).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_realtime-compositor_compositing-space_image-domain_example.png).
The domains of two example images are illustrated on the compositing space. One of the images is
centered in space and the other is scaled down and translated such that it lies in the upper
right quadrant of the space. Notice that both images have similar sizes in pixels, yet their
apparent sizes are different.

Images can be transformed using nodes like the [Transform](types/transform/transform.md#^rst-d5b3b1d0246b12d2),
[Translate](types/transform/translate.md#^rst-8e15bc879f49d88e), and [Rotate](types/transform/rotate.md#^rst-5a9472852012e657) nodes.

### Operation Domain

Section anchor. ^rst-80da350031b4db15

[Compositor Nodes](types/index.md) operate on a specific rectangular area of the compositing
space called the *Operation Domain*. The nodes only consider the area of the input images that
overlap the operation domain and ignores the rest of the images. If an input image doesn't
completely overlap the operation domain, the rest of the operation domain for that input will be
assumed to be a zero value, a zero vector, or a transparent zero color depending on the type.

For instance, the figure below illustrates a case where the operation domain of a node is the large
blue area and the domain of an input image is the small red area. In that case, the input image
doesn't completely overlap the operation domain, so the rest of the blue area for that input image
is assumed to be zero.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst#L142).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_realtime-compositor_compositing-space_operation-domain_example.png).
An example case where the operation domain of a node is shown in blue and the domain of an input
image is shown in red. Since the input image doesn't completely cover the operation domain of the
node, the rest of the blue area for that input image is assumed to be zero.

The previous illustration is a representation of a real world example where one uses the [Alpha Over](types/color/alpha_over.md#^rst-a0e0c321b527f755) node to overlay a small logo on an image, as shown in the
figure below. In that case, the operation domain covers the entirety of the viewport --- as will later
be demonstrated, but the logo covers only a small area of it, so the rest of the area is assumed to
be a zero transparent color, which is convenient for the use case.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_realtime-compositor_compositing-space_operation-domain_real-example.png).
A real world example where the Alpha Over node is used to over a small logo on an image. The logo
only covers a small area of the operation domain, which is the whole viewport in this case, so
the rest of the area is assumed to be a zero transparent color.

#### Interpolation

Section anchor. ^rst-a6144db49859c8dd

If an input image to a node is not perfectly aligned with the operation domain of the node or has a
different size in pixels, the node would typically need to do a process called Interpolation, where
the input image is read at the exact positions of the pixels of the operation domain. This can be
done using different interpolation methods, including Nearest-Neighbor, Bilinear, and Bicubic
interpolations. Those interpolation methods are demonstrated in the following
[Wikipedia gallery ](https://en.wikipedia.org/wiki/Comparison_gallery_of_image_scaling_algorithms).
Transformation nodes like the [Transform](types/transform/transform.md#^rst-d5b3b1d0246b12d2) and [Rotate](types/transform/rotate.md#^rst-5a9472852012e657) nodes include an interpolation option to set how they prefer their
output image to be read and interpolated.

#### Determining Operation Domain

Section anchor. ^rst-c27761843a5e6cee

The question remains on how nodes determine their operation domain. Different node types can have
different mechanisms for determining their operation domain. But generally, three classes of nodes
exist when it comes to the mechanism of determining the operation domain, each of which is presented
in one of the following sections.

##### Input Nodes

Section anchor. ^rst-1de9c8ba007d72f5

The operation domain of input nodes like the [Image node](types/input/image.md#^rst-ba3410308e4da936) is a
domain with an identity transformation and the same size as their outputs, so for the *Image* node,
the operation domain will be the domain whose size is the size of the image and whose transformation
is an identity one.

##### Output Nodes

Section anchor. ^rst-50dc4f1ccac1ccd2

The operation domain of output nodes like the [Viewer node](types/output/viewer.md#^rst-3caeb12376c03ae8) is
a domain with an identity transformation and the same size as the final compositor output. For
[viewport compositing](../editors/3dview/display/shading.md#^rst-c5b988e7017143fb), that size would be the viewport size, and for
final render compositing, that size would be the scene render size.

##### Other Nodes

Section anchor. ^rst-eaaab2330467b80d

Unless stated otherwise in their respective documentation pages, all other nodes use the following
mechanism. One of the inputs of the nodes is designated as the *Domain Input* of the node, and the
operation domain of the node is identical to the domain of that designated input. For many nodes,
the domain input can be intuitively identified as the main input of the node, for instance, the
domain input for the [Filter node](types/filter/filter.md#^rst-02e0aec3b0d7a219) is the *Image* input. But
there are some caveats to note, which requires a deeper understanding of the mechanism.

Each input in the node has the so called *Domain Priority* property, the operation domain of the
node is the domain of the non single value input with the highest domain priority. So for instance,
the [Filter node](types/filter/filter.md#^rst-02e0aec3b0d7a219) has two inputs, the domain priority of the
*Image* input is higher than that of the *Factor* input, and there are four possible configurations:

- Both the *Image* and factor inputs are connected to images. In this case, the *Image* input is the
domain input because it has the highest priority and is connected to an image.

- The *Image* input is connected to an image, but the *Factor* input isn't. In this case, the
*Image* input is the domain input because it is the only input connected to an image regardless
of its priority.

- The *Image* input is not connected to an image but the *Factor* input is. In this case, the
*Factor* input is the domain input because it is the only input connected to an image regardless
of its priority.

- Neither the *Image* nor the *Factor* inputs are connected to images, in this case, there isn't
a domain input because the node is evaluated on single values.

#### Considerations

Section anchor. ^rst-24818d55a699832a

The aforementioned mechanism for determining the operation domain has a number of consequences that
needs to be considered as they might be undesirable, each of which is presented in one of the
following sections.

##### Clipping

Section anchor. ^rst-2800a2a610fa1bcb

The output of nodes will be intuitively clipped to the operation domain, or rather, the domain of
the domain input. For instance, if the *Foreground* input is bigger than the *Background* input in
the [Alpha Over node](types/color/alpha_over.md#^rst-a0e0c321b527f755), the output will be clipped to the
*Background* input because it is the domain input, as shown in the following figure.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_realtime-compositor_compositing-space_operation-domain_considerations_clipping.png).
The *Foreground* input is bigger than the *Background* input in the *Alpha Over* node, so the
output is intuitively clipped to the *Background* input because it is the domain input.

The [Alpha Over node](types/color/alpha_over.md#^rst-a0e0c321b527f755) currently does not support changing
the domain priority for its inputs, so as a workaround,
one can use a [Mix node](types/color/mix_color.md) to achieve the desired behavior,
noting that the first *Image* input in the *Mix* node has the highest domain priority,
as shown in the following figure.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_realtime-compositor_compositing-space_operation-domain_considerations_clipping-solution.png).
Working around the clipping behavior of the *Alpha Over* node using a Mix node, noting that the
first *Image* input in the *Mix* node has the highest domain priority

## Output

Section anchor. ^rst-fc0e71afbda3769a

The compositor only supports a single active output target. This is determined by
searching the current node tree context in the following order:

1. The active [Viewer node](types/output/viewer.md#^rst-3caeb12376c03ae8) in the
    *Active Node Tree Context*.
1. If none exists, the active [Viewer node](types/output/viewer.md#^rst-3caeb12376c03ae8)
    in the *Root Node Tree Context*.
1. If no Viewer node is found, the active
    [Group Output node](types/output/group_output.md).

The *Active Node Tree Context* is the node tree currently being edited, such as
the contents of an expanded node group. The *Root Node Tree Context* is the
top-level compositor node tree.

Consequently, a *Viewer* node is optional. When no Viewer node exists, the
active *Group Output* node is used for interactive previews in addition to
providing the compositor's final output. Adding a Viewer node allows previewing
intermediate results without affecting the final composited output.

Reference anchor: `compositor-socket-inspection`. ^rst-105086cf24c3899f

## Socket Inspection

Section anchor. ^rst-dc1d3152234663d4

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_socket-inspection.png).
> Figure option: :align: center
Socket Inspection.

Socket inspection displays information about the image contained in a socket
after the node tree has been evaluated.

Rather than displaying the image itself, the inspection panel summarizes
properties of the image, making it easier to verify intermediate results and
debug node trees.

The following information is displayed:

- **Resolution** -- Displays the image resolution. If the image has a display
window, both the data window and display window are shown instead.
- **Transform** -- Displays the image transform. If no transformation has been
applied, *Identity* is shown. Otherwise, the translation, rotation, and scale
are displayed.
- **Sampling** -- Displays the interpolation and sampling modes used by the image.
- **Precision** -- Indicates whether the image is stored using *Full* or *Half*
precision.

**Note**
Socket values are only available after the node tree has been evaluated.
Nodes that do not contribute to the final output are generally not evaluated
and therefore have no inspection data available.

**Note**
Pixel sockets are currently not supported.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/compositor_system.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/compositor_system.html)
