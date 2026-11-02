---
title: "Image Texture Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/texture/image.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/texture/image.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/texture/image.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Image Texture
Reference anchor: `bpy.types.GeometryNodeImageTexture`. ^rst-ea4e6380eb1bf290

# Image Texture Node

Section anchor. ^rst-dfd9da062ff2dfbe

**Note**
Unlike the other texture nodes, this node operates differently
in geometry nodes compared to the equivalent shader node.
When not connected the Vector input has an implicit `position` attribute value.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeImageTexture.webp).
> Figure option: :align: right
> Figure option: :alt: Image Texture node.
The *Image Texture* node is used to add an image file as a texture.
The image data is sampled with the input Vector and outputs a Color and Alpha value.

## Inputs

Section anchor. ^rst-45e3479462aab11c

**Image**
The image socket can be used to connect to the Group Input node.
If this is not connected the image can be opened or selected from the node.

**Vector**
Texture coordinate for texture look-up. If this socket is left unconnected,
the Position attribute is used.

**Frame**
If the Image supports animation, the frame can be set here.
This can be keyframed so that the image changes between frames.

## Properties

Section anchor. ^rst-4f8c51e4ce379cd4

**Interpolation**
Method to scale images up or down for sampling.

- :Linear: Regular quality interpolation.
- :Cubic: Smoother, better quality interpolation. For bump maps this should be used to get best results.
- :Closest: No interpolation, use only closest pixel for rendering pixel art.

**Extension**
Extension defines how the image is extrapolated past the original bounds:

- :Repeat: Will repeat the image horizontally and vertically giving tiled-looking result.
- :Extend: Will extend the image by repeating pixels on its edges.
- :Clip: Clip to the original image size and set all the exterior pixels values to transparent black.
- :Mirror: Repeatedly flip the image horizontally and vertically.

## Outputs

Section anchor. ^rst-7bb5cd4d1df8b1e3

**Color**
RGBA color from the image.
**Alpha**
Alpha channel from image.

## Examples

Section anchor. ^rst-ec1e3ef72bbd84bf

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_texture-nodes_image_texture_node_example.jpg).
Image Texture displacing a plane.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/texture/image.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/texture/image.html)
