---
title: "Inpaint Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/types/filter/inpaint.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/inpaint.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/inpaint.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Compositor Nodes; Inpaint
Reference anchor: `bpy.types.CompositorNodeInpaint`. ^rst-7585312ca23690dc

# Inpaint Node

Section anchor. ^rst-22db2f8d06854b0a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_CompositorNodeInpaint.webp).
> Figure option: :align: right
> Figure option: :alt: Inpaint Node.
The *Inpaint node* is used to extend borders of an image into transparent or masked regions.
This can be useful to solve problems like "wire removal" and holes created during chroma keying.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

**Image**
Standard color input.
**Size**
The number of times to extend the image.

## Outputs

Section anchor. ^rst-9e0305aa5a12436f

**Image**
Standard color output.

## Examples

Section anchor. ^rst-505825fbef6bdc13

The left image shows the "wire" in place and after chroma keying has been applied. You will see you are left
with a blank space -- it's shown as a black line here but it will be alpha in your Blender output.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/compositing_types_filter_inpaint_example.jpg).
Inpaint Node example.

Inpainting fills in a couple of pixels using the surrounding image and voilà... your wire is removed.

**Note**
The wider the "hole" is, the more noticeable this effect is!
If you use more than a few pixels of infill,
the effect is almost as irritating as the wire and your viewers won't be impressed.

Inpainting can also cover up a multitude of other minor sins
such as control points for motion capture: use it sparingly and it will amaze.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/types/filter/inpaint.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/types/filter/inpaint.html)
