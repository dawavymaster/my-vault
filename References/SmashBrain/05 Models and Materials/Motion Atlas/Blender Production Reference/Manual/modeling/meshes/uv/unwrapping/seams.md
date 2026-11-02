---
title: "Seams"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/uv/unwrapping/seams.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/unwrapping/seams.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/unwrapping/seams.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Seams

Section anchor. ^rst-eecbeb1cee61c86b

For many cases, using the Unwrap calculations of Cube, Cylinder, Sphere,
or the regular "Unwrap" operators will produce a good UV layout.
But for more complex meshes, especially those with lots of indentations,
you may want to define a *seam* to limit and guide the [bpy.ops.uv.unwrap](../../editing/uv.md#^rst-096a8fb178231215) operator.

Just like in sewing, a seam is where the ends of the image/cloth are sewn together.
In unwrapping, the UV map is discontinuous at the seams.
Think of this method as peeling an orange or skinning an animal.
You make a series of cuts in the skin, then peel it off. You could then flatten it out,
applying some amount of stretching. These cuts are the same as seams.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_unwrapping_seams_cylinder.png).
Simple seam on a cylinder.

When using this method, you need to be aware of how much stretching there is.
The more seams there are, the less stretching there is,
but this is often an issue for the texturing process.
It is a good idea to have as few seams as possible while having the least amount of stretching.
Try to hide seams where they will not be seen. In productions where 3D paint is used,
this becomes less of an issue, as projection painting can easily deal with seams,
as opposed to 2D texturing, where it is difficult to match the edges of different UV islands.

The workflow is the following:

1. Mark seams.
1. Unwrap.
1. Adjust seams and repeat.
1. Manually adjust UVs.

Reference anchor: `bpy.ops.uv.mark_seam`. ^rst-602e4c4d5dccb42c

## Mark Seam

Section anchor. ^rst-2938f5c325806f94

**UI reference**
:Editor:    3D Viewport
:Mode:      Edit Mode
:Tool:      **UV → Mark/Clear Seam**
:Menu:      **Edge → Mark/Clear Seam**
**UI reference**
:Editor:    UV Editor
:Mode:      View mode
:Menu:      **UV → Mark/Clear Seam**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_uv_unwrapping_seams_suzanne.png).
> Figure option: :width: 250px
Seamed Suzanne.

To add an edge to a seam, simply select the edge and press **Ctrl-E** to *Mark Seam*,
or to remove it, use **Ctrl-E** to *Clear Seam*.

In the example to the right, the back-most edge of the cylinder was selected as the seam
(to hide the seam), and the default unwrap calculation was used.
In the UV Editor, you can see that all the faces are nicely unwrapped,
just as if you cut the seam with a scissors and spread out the fabric.

When marking seams, you can use [Select Linked](../../selecting/linked.md#^rst-38c1e0ee8d9955ca)
in Face Select Mode to check your work.
This menu option selects all faces connected to the selected one, up to a seam.
If faces outside your intended seam are selected, you know that your seam is not continuous.
You do not need continuous seams, however, as long as they resolve regions that may stretch.

Just as there are many ways to skin a cat, there are many ways to go about deciding where seams should go.
In general though, you should think as if you were holding the object in one hand, and a pair of
sharp scissors in the other, and you want to cut it apart and spread it on the table with as little
tearing as possible. Note that we seamed the outside edges of her ears, to separate the front from the back.
Her eyes are disconnected sub-meshes, so they are automatically unwrapped by themselves.
A seam runs along the back of her head vertically, so that each side of her head is flattened out.

Another use for seams is to limit the faces unwrapped. For example, when texturing a head, you
do not really need to texture the scalp on the top and back of the head since it will be
covered in hair. So define a seam at the hairline. Then, when you select a frontal face,
and then select linked faces before unwrapping,
the select will only go up to the hairline seam, and the scalp will not be unwrapped.

When unwrapping anything that is bilateral, like a head or a body, seam it along the mirror axis.
For example, cleave a head or a whole body right down the middle in front view. When you unwrap,
you will be able to overlay both halves onto the same [Texture Space](../../../../glossary/index.md#^rst-432f370f7f1bb769),
so that the image pixels for the right hand will be shared with the left;
the right side of the face will match the left, etc.

**Note**
You **do not** have to come up with "one unwrapping that works perfectly for everything everywhere".
As we will discuss later, you can easily have multiple UV unwrappings,
using different approaches in different areas of your mesh.

### Seams from Islands

Section anchor. ^rst-d5598952ea5ee5f2

**UI reference**
:Mode:      View mode
:Menu:      **UV → Seams from Islands**
Adds seams at the boundaries of existing UV islands.
This is useful when modifying the UVs of already unwrapped meshes.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/unwrapping/seams.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/uv/unwrapping/seams.html)
