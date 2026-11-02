---
title: "Sidebar"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/masking/sidebar.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/masking/sidebar.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/masking/sidebar.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Sidebar

Section anchor. ^rst-1880f09df49a5375

## Mask Settings

Section anchor. ^rst-e7e4b0123570407f

Reference anchor: `bpy.types.Mask.frame_start`. ^rst-7370831d00751b1e

Reference anchor: `bpy.types.Mask.frame_end`. ^rst-b3c16569c3c3efd1

**Start Frame, End Frame**
Set the frame range of the mask for *Sequencer*.

Reference anchor: `bpy.types.MaskLayer`. ^rst-e1d7912cf9cd0f4f

## Mask Layers

Section anchor. ^rst-33b6887fcc295b11

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_masking_sidebar_mask-layer-panel.png).
> Figure option: :align: right
Mask Layer panel.

Mask layers consist of one or several splines and used to "grouped" operation on splines.
Layers can be used to create complex shapes and to define how the splines interact with each other.
Splines belonging to the same layer can be animated together, for example by an item
from motion tracker footage.
Example of such tools might be parenting the whole set of splines to single motion tracking data or
simple to transform all of them together.

**Opacity**
Used to set the opacity of the mask layer.
**[icon omitted: image_alpha] Invert**
Inverts the values (colors) in the mask layer.
**Blend**
The layer blending operation to perform. See [Color Blend Modes](../../glossary/index.md#^rst-7db04645b0aabb8d).

Modes *Merge Add* and *Merge Subtract*
give better results when using a *Feather* on overlapping masks
than straightforward mathematical addition and subtraction.
**Falloff**
Type of the *Feather* falloff, controls the shape of the transition between black and white.
**Overlap**
Fills the self-intersecting areas.
**Holes**
Overlapping splines from the same layer will generate holes in the mask.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_masking_sidebar_example-overlap.png).
> Figure option: :width: 320px
The Overlap option example.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_masking_sidebar_example-holes.png).
> Figure option: :width: 320px
The Holes option example.

Reference anchor: `bpy.ops.mask.move_to_layer`. ^rst-c78ae652e3ce0608

### Move to Layer

Section anchor. ^rst-2fcf8a13cbdbcc80

**UI reference**
:Shortcut:        **M**
Moves the active spline to a different layer or creates a new layer.

### Example

Section anchor. ^rst-30905574a61ae0f9

The purpose of mask layers can be explained with an example.
Suppose there are two unwanted people in the footage, and one of them goes from left to right, and
the other in the opposite direction. Two mask layers can then be used to mask them separately by
using a single mask data-block. At the point of intersection of these shapes they will be added together rather than
creating a hole, as would happen if they were on the same layer. If the motion is simple enough,
a single motion tracked point can be used to drive the location of the entire mask layer.

Reference anchor: `bpy.types.MaskSpline`. ^rst-409183e7f06b7a54

## Active Spline

Section anchor. ^rst-f72dde63dd51e4d7

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_masking_sidebar_active-spline-panel.png).
> Figure option: :align: right
Active Spline panel.

**Feather Offset**
The method used for calculating the offset of the mask spline feather.

**:Even:**
Preserves the thickness of the feather, but can give undesirable loops of the feather curve.
**:Smooth:**
Gives a nicer and smoother shape,
but can also give an undesirable sharp feather when a curve segment forms an S-shape.

**Weight Interpolation**
The type of weight (thickness of feather) interpolation between points.
*Linear* or *Ease* (i.e. changes occur slowly at the beginning and at the end).

**Cyclic**
If the spline is closed or not.
**Fill**
Creates splines with filled areas.
If disabled, Blender will create curves with a thickness to mask out thin objects such as wires or hair.
**Self Intersection Check**
Prevent the feather (not the curve itself) from intersecting with itself.

## Active Point

Section anchor. ^rst-41e86abd08238e8b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/movie-clip_masking_sidebar_active-point-panel.png).
> Figure option: :align: right
Active Point panel.

This panel is shown when both a tracking marker and mask is selected.

Reference anchor: `bpy.types.MaskParent`. ^rst-52de616d25548912

### Parent

Section anchor. ^rst-c84def4820a19938

In the *Movie Clip Editor* it is possible to link the whole mask or its points to motion tracks.
This way the mask or points will follow the tracks.

**Parent**
[Data ID](../../interface/controls/templates/data_block.md#^rst-eb3d55a97429e6ec) to which the mask or spline is parented to
in case of parenting to movie tracking data set to Movie Clip data-block.
**Parent Type**
Point Track, Plane Track
**Object**
[Object](../tracking/clip/sidebar/track/objects.md#^rst-38a041efd1565a1f) to parent to.
**Track**
Name of individual tracks.

Reference anchor: `mask-properties-animation`. ^rst-ed535b21eb903263

### Animation

Section anchor. ^rst-d83ce91d8609aa9e

Controls animation data for mask properties, including active [Actions](../../animation/actions.md)
and their assigned [Slot](../../animation/actions.md#^rst-8be9d41ca67b8fb0).

See [animation-actions-slots-manual-assign](../../animation/actions.md#^rst-ee6cfb3601c9bdd7) for more information.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/masking/sidebar.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/masking/sidebar.html)
