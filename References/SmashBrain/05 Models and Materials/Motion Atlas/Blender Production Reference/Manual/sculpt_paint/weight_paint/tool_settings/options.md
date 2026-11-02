---
title: "Options"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/weight_paint/tool_settings/options.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/tool_settings/options.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/tool_settings/options.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Options

Section anchor. ^rst-40abafc00f592c5a

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_tool-settings_options_panel.png).
> Figure option: :align: right
Paint options.

The weight paint options change the overall brush behavior.

Reference anchor: `bpy.types.ToolSettings.use_auto_normalize`. ^rst-9895ba9267d7ace7

**Auto Normalize**
Ensures that all deforming vertex groups add up to one while painting.
When this option is turned off, then all weights of a vertex can have any value between 0 and 1.
However, when vertex groups are used as deform groups for character animation
then Blender always interprets the weight values relative to each other.
That is, Blender always does a normalization over all deform bones.
Hence in practice it is not necessary to maintain a strict normalization and
further normalizing weights should not affect animation at all.

This option works most intuitively when used to maintain normalization while
painting on top of weights that are already normalized with another tool.

Reference anchor: `bpy.types.ToolSettings.use_lock_relative`. ^rst-f40b1e2c9677cf9b

**Lock-Relative**
Displays bone-deforming groups as if all locked deform groups were deleted,
and the remaining ones were re-normalized.
This is intended for use when balancing weights within a group of bones while all other bones are locked.
With this option you can also temporarily view non-normalized weights as if they were normalized,
without actually changing the values.

Reference anchor: `bpy.types.ToolSettings.use_multipaint`. ^rst-3e9f974f8a81c941

**Multi-Paint**
Paint on all selected vertex groups simultaneously, in a way that preserves their relative influence.
This can be useful when tweaking weights in an area that is affected by more than three bones at once,
e.g. certain areas on a character's face.

This option is only useful in the *Armature* tab, where you can select multiple vertex groups
by selecting multiple pose bones. Once at least two vertex groups are selected,
viewport colors and paint logic switch to Multi-Paint mode,
using the sum of the selected groups' weights if *Auto Normalize* is enabled,
and the average otherwise. Any paint operations aimed at this collective weight are applied to
individual vertex group weights in such way that their ratio stays the same.

Since the ratio is undefined if all weights are zero, Multi-Paint cannot operate on
vertices that do not have any weight assigned to the relevant vertex groups.
For this reason it also does not allow reducing the weight all the way to zero.
When used with *X Mirror*, it only guarantees completely a symmetrical result
if weights are initially symmetrical.

**Tip**
While Multi-Paint cannot directly paint on zero-weight vertices,
it is possible to use the *Smooth Weight* tool to copy a reasonable nonzero weight distribution
from adjacent vertices without leaving Multi-Paint mode or changing bone selection.

To do that, enable vertex selection, select target vertices, and apply one iteration of
the tool using vertex groups from *Selected Pose Bones* with low Factor.
After that simply paint on top to set the desired collective weight.

Reference anchor: `bpy.types.VertexPaint.use_group_restrict`. ^rst-dbef063f07550a6d

**Restrict**
This option limits the influence of painting to vertices (even with weight 0)
belonging to the selected vertex group.

**See also**
See the [Brush Display](../../brush/cursor.md#^rst-ea8a2cf62482fa2f) options.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/tool_settings/options.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/weight_paint/tool_settings/options.html)
