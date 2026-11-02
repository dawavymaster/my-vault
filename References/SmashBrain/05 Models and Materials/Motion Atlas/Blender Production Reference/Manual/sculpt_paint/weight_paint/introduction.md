---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/weight_paint/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-8c2052feef70bd4b

Vertex Groups can potentially have a very large number of associated vertices
and thus a large number of weights (one weight per assigned vertex).
*Weight Painting* is a method to maintain large amounts of weight information
in a very intuitive way.

It is primarily used for rigging meshes, where the vertex groups are used to
define the relative bone influences on the mesh. But we use it also for
controlling particle emission, hair density, many modifiers, shape keys, etc.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_introduction_example.jpg).
Vertex group in Weight Paint Mode.

You can enter Weight Paint Mode from the Mode selector **Ctrl-Tab**.
The selected mesh object is displayed slightly shaded with a rainbow color spectrum.
The color visualizes the weights associated to each vertex in the active vertex group.
By default *blue* means unweighted and *red* means fully weighted.

You can assign weights to the vertices of the object by painting on it with weight brushes.
Starting to paint on a mesh automatically adds weights to the active vertex group
(a new vertex group is created if needed).

Vertex Groups can be managed in the palette pop-over in the middle of the header.

## The Weighting Color Code

Section anchor. ^rst-4383f37c57f81ee5

Weights are visualized by a gradient using a cold/hot color system,
such that areas of low value (with weights close to 0.0) are displayed as blue (cold)
and areas of high value (with weights close to 1.0) are displayed as red (hot).
And all in-between values are displayed as rainbow colors (blue, green, yellow, orange, red).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_introduction_color-code.png).
The color spectrum and their respective weights.

In addition to the above described color code, Blender has a special visual notation
(as an option) for unreferenced vertices: They are displayed as black.
Thus you can see the referenced areas (displayed as cold/hot colors) and
the unreferenced areas (in black) at the same time.
This is most useful when you look for weighting errors.
See [Viewport Overlays](../../editors/3dview/display/overlays.md#^rst-ed71177764a2a764).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_introduction_color-code-black.png).
Unreferenced vertices example.

**Note**
You can customize the colors in the weight gradient by enabling
[Custom Weight Paint Range](../../editors/preferences/editing.md#^rst-50a86fa6a7d32a4b) in the *Editing* tab
of the *Preferences*.

## Normalized Weight Workflow

Section anchor. ^rst-2edf845cc80de5dd

In order to be used for things like deformation, weights usually have to be normalized,
so that all deforming weights assigned to a single vertex add up to 1.
The *Armature* modifier in Blender does this automatically, so it is technically not necessary to
ensure that weights are normalized at the painting stage.

However, while more complicated, working with normalized weights has certain advantages,
because it allows use of certain tools designed for them, and because when weights are normalized,
understanding the final influence of the current group does not require knowing weights in
other groups on the same vertex.

These tools are provided to aid working with normalized weights:

**Normalize All**
In order to start working with normalized weights it is first necessary to normalize the existing weights.
The [Normalize All](editing.md#^rst-782de2c14cda584d) tool can be used for that.
Make sure to select the right mode and disable *Lock Active*.

**Auto Normalize**
Once the weights are initially normalized,
the [Auto Normalize](tool_settings/options.md#^rst-9895ba9267d7ace7) option
can be enabled to automatically maintain normalization as you paint.
This also tells certain tools that the weights are supposed to be already normalized.

**Vertex group locking**
Any vertex group can be locked to prevent changes to it. This can be done via
the lock icon in the vertex group list, or using bone selection and
the [locks pie menu](editing.md#^rst-0e38c6ee17db0770).

This setting prevents accidental edits to groups. However,
since it is also respected by *Auto Normalize*, in the normalized weight workflow
it has a more significant meaning of locking the current influence of chosen bones,
so that when you paint other bones, the weight is redistributed only between the unlocked groups.

In locations affected by multiple bones, this allows more precise tweaking and re-balancing of
weights by temporarily focusing on a subset of bones. This can also be aided by
the [Lock Relative](tool_settings/options.md#^rst-9895ba9267d7ace7) option, which displays unlocked groups as
though re-normalized with the locked groups deleted, thus making it appear as if the locked groups did not even
exist.

**Multi-Paint**
Finally, the [Multi-Paint](tool_settings/options.md#^rst-9895ba9267d7ace7) option allows treating
multiple selected bones as if they were one bone, so that the painting operations change
the combined weight, preserving the ratio within the group. Combined with locking,
this allows balancing between one set of bones versus the rest, excluding a third set
that has its influence not affected in any way due to locks.

Technically, this option does not require the normalized workflow, but since non-normalized
weights can add to more than 1, the weight display behaves best with *Auto Normalize* enabled.

**Tip**
For example, when dealing with a bone loop, e.g. mouth or an eye, selecting the loop with
*Multi-Paint* exposes the falloff between the loop as a whole and surrounding bones,
while locking the surrounding bones and using *Lock Relative* displays the falloff between bones
within the loop. Thus the complex two-dimensional falloff of each bone can be viewed and
edited as two independent one-dimensional gradients.

## Blend Modes

Section anchor. ^rst-d07f11b62b1b6de5

The brush [Blend Modes](../../glossary/index.md#^rst-bad9ea916d15ff43) defines in which way the weight value is
applied to the vertex group while painting.

**:Mix:**
In this Blending mode the Weight value defines the *target weight*
that will eventually be reached when you paint long enough on the same
location of the mesh. And the strength determines how many strokes
you need to place at the target weight. Note that for strength = 1.0
the target weight is painted immediately and for Weight = 0.0 the brush just does nothing.
**:Add:**
In this Blending mode the specified weight value is *added* to the vertex weights.
The strength determines which fraction of the weight gets added per stroke.
However, the brush will not paint weight values above 1.0.
**:Subtract:**
In this Blending mode the specified weight value is *subtracted* from the vertex weights.
The strength determines which fraction of the weight gets removed per stroke.
However, the brush will not paint weight values below 0.0.
**:Lighten:**
In this Blending mode the specified weight value is interpreted as the target weight.
Very similar to the Mix Blending mode, but only weights below the target weight are affected.
Weights above the target weight remain unchanged.
**:Darken:**
This Blending mode is very similar to the Lighten Blending mode.
But only weights above the target weight are affected.
Weights below the target weight remain unchanged.
**:Multiply:**
Multiplies the vertex weights with the specified weight value.
This is somewhat like subtract, but the amount of removed weight is now
dependent on the Weight value itself.
**:Blur:**
Smooths out the weighting of adjacent vertices. In this mode the Weight
Value is ignored. The strength defines how much the smoothing is applied.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/weight_paint/introduction.html)
