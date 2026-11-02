---
title: "Editing Weight Paint"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/weight_paint/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Editing Weight Paint

Section anchor. ^rst-bf8e564e375e1e91

**UI reference**
:Mode:      Edit Mode and Weight Paint Mode
:Menu:      **Weights**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_panel.png).
> Figure option: :align: right
Weight Paint Tools.

Blender provides a set of helper tools for Weight Painting.

Reference anchor: `sculpt-paint_weight-paint_editing_subset`. ^rst-8b66b3d1b815ba43

### The Subset Option
Some of the tools also provide a Subset filter to restrict their functionality to only specific vertex groups
(in the [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel, displayed after the tool is called)
with following options:

- Active Group
- Selected Pose Bones
- Deform Pose Bones
- All Groups

All tools also work with Vertex Selection Masking and Face Selection Masking.
In these modes the tools operate only on selected vertices or faces.

Reference anchor: `bpy.ops.paint.weight_from_bones`. ^rst-ac4ecdd68d483820

## Assign from Bone Envelopes

Section anchor. ^rst-448f0e15c5cfedd5

Apply the envelope weight of the selected bone(s) to the selected vertex group.

## Assign Automatic from Bone

Section anchor. ^rst-76f22ca2402357d4

Apply from the selected bone(s) to the vertex group the same "auto-weighting" methods
as available in the Parent armature menu.

Reference anchor: `bpy.ops.object.vertex_group_normalize_all`. ^rst-782de2c14cda584d

## Normalize All

Section anchor. ^rst-e6f2137ea4aca4a5

For each vertex, this tool makes sure that the sum of the weights across
all vertex groups is equal to 1. This tool normalizes all of the vertex groups,
except for locked groups, which keep their weight values untouched.

**Lock Active**
Keep the values of the active group while normalizing all the others.

Reference anchor: `bpy.ops.object.vertex_group_normalize`. ^rst-dfd12ba94c34cdd2

## Normalize

Section anchor. ^rst-04e481e33aecacb3

This tool only works on the active vertex group. All vertices keep their relative weights,
but the entire set of weights is scaled up such that the highest weight value is 1.0.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_normalize-example.png).
Normalize example.

Reference anchor: `bpy.ops.object.vertex_group_mirror`. ^rst-6cd61998cd809987

## Mirror

Section anchor. ^rst-8c69ee37819cfc1b

The *Mirror Vertex Group* tool mirrors the weights
from one side of a perfectly symmetrical mesh to the opposite side.
Those vertices that have no corresponding vertex on the other side will not be affected.
But note, the weights are not transferred to the corresponding opposite bone weight group.

**Note**
Mirroring only works when the object's rest pose is perfectly symmetrical across the X axis.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_mirror-example.png).
Mirror example.

**Mirror Weights**
With this option checked, every selected vertex receives
the weight information of its symmetrical counterpart.
If both vertices are selected, it will be a weight information exchange;
if only one is selected, information from the unselected will overwrite the selected one.
Information on weight is passed for the active group only,
unless *All Groups* is checked, in which case it is passed for all groups.
**Flip Group Names**
Works with selected vertices that belong to vertex groups with "symmetrical names"
(with components like "L", "R", "right", "left").
All selected vertices that belong to the active group, or to the symmetrical of the active group,
will have their assignation to that group replaced by an assignation to the symmetrical one;
however, its weight will be preserved.
If *All Groups* is checked, all assignations to these kind of groups
will be replaced by the symmetrical counterpart, also keeping the old weights.
**All Groups**
Operate on all vertex groups, instead of the active one.
**Topology Mirror**
Mirror for meshes which are not fully symmetric (approximate mirror).
See [here](../../modeling/meshes/tools/tool_settings.md#^rst-7e87f9a7ee58dfcd) for more information.

**Tip: Mirror to Opposite Bone**
If you want to create a mirrored weight group for the opposite bone
(of a symmetric character), then you can do this:

1. Delete the target vertex group (where the mirrored weights will be placed).
1. Create a copy of the source bone vertex group
    (the group containing the weights which you want to copy).
1. Rename the new vertex group to the name of the target vertex group
    (the group you deleted above).
1. Select the target vertex group and call the Mirror tool
    (use only *Mirror Weights* and optionally *Topology Mirror* if your mesh is not symmetric).

Reference anchor: `bpy.ops.object.vertex_group_invert`. ^rst-c076e444501f3bf6

## Invert

Section anchor. ^rst-58c40f5f419c2bb4

Replaces each Weight of the selected weight group by × -1.0 weight.

Examples:

- Original 1.0 converts to 0.0
- Original 0.5 remains 0.5
- Original 0.0 converts to 1.0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_invert-example.png).
Invert.

**Subset**
Restrict the tool to a subset.
See above [The Subset Option](editing.md#^rst-8b66b3d1b815ba43) about how subsets are defined.
**Add Weights**
Add vertices that have no weight before inverting (these weights will all be set to 1.0).
**Remove Weights**
Remove vertices from the vertex group if they are 0.0 after inverting.

**Note**
Locked vertex groups are not affected.

Reference anchor: `bpy.ops.object.vertex_group_clean`. ^rst-5b8bd138d50e1f48

## Clean

Section anchor. ^rst-87a34461dd1d2d21

Clean Vertex Group Weights unassigns vertices from
[Vertex Groups](../../modeling/meshes/properties/vertex_groups/index.md)
whose weights are below the *Limit*. Removes weights below a given threshold.
This tool is useful for clearing your weight groups of very low (or zero) weights.

In the example shown, a cutoff value of 0.2 is used (see operator options below)
so all blue parts are cleaned out.

Note, the images use the *Show Zero weights* Active option
so that unreferenced Weights are shown in Black.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_clean-example.png).
Clean example.

**Subset**
Restrict the tool to a subset.
See above [The Subset Option](editing.md#^rst-8b66b3d1b815ba43) for how subsets are defined.
**Limit**
This is the minimum weight value that will be kept in the group.
Weights below this value will be removed from the group.
**Keep Single**
Ensure that the *Clean* tool will not create completely unreferenced vertices
(vertices which are not assigned to any vertex group), so each vertex will
keep at least one weight, even if it is below the limit value!

Reference anchor: `bpy.ops.object.vertex_group_quantize`. ^rst-4ffe1872845a7844

## Quantize

Section anchor. ^rst-6f59112c8a7e3425

This operator uses a process known as [Quantization ](https://en.wikipedia.org/wiki/Quantization)
which takes the input weights and clamps each weight to a number of steps between (0 - 1),
so there is no longer a smooth gradient between values.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_quantize-example.png).
Quantize example (Steps = 2).

**Steps**
The number of steps between 0 and 1 to quantize the weights into.
For example 5 would allow the following weights [inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/editing.rst).

Reference anchor: `bpy.ops.object.vertex_group_levels`. ^rst-b1ffa9296778b1f8

## Levels

Section anchor. ^rst-0c8827bf63a6961f

Adds an offset and a scale to all weights of the selected weight groups.
with this tool you can raise or lower the overall "heat" of the weight group.

**Note**
No weight will ever be set to values above 1.0 or below 0.0 regardless of the settings.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_levels-example.png).
Levels example.

**Subset**
Restrict the tool to a subset.
See above [The Subset Option](editing.md#^rst-8b66b3d1b815ba43) for how subsets are defined.
**Offset**
A value from the range (-1.0 - 1.0) to be added to all weights in the vertex group.
**Gain**
All weights in the Subset are multiplied with the gain.

**Note**
Whichever *Gain* and *Offset* you choose,
in all cases the final value of each weight will be clamped to the range
(0.0 - 1.0). So you will never get negative weights or overheated areas
(weight > 1.0) with this tool.

Reference anchor: `bpy.ops.object.vertex_group_smooth`. ^rst-cf92696d9f202ade

## Smooth

Section anchor. ^rst-389c0b179f2989ba

The *Smooth* operator blends the weights of selected vertices based on the average of adjacent vertices,
creating smoother transitions in weight painting. This operator is useful for refining weight distributions,
improving deformation in rigging, and eliminating abrupt transitions between vertex weights.

**Note**
This operator requires vertex selection to be enabled; otherwise, it will be unavailable.

**Subset**
Restrict the tool to a subset.
See above [The Subset Option](editing.md#^rst-8b66b3d1b815ba43) about how subsets are defined.

**Factor**
Controls the amount of blending toward the average weight of **connected** vertices.

  - A *Factor* of 0.0 preserves the original weights.
  - A *Factor* of 1.0 fully adopts the calculated average weight.
  - Values between 0.0 and 1.0 blend the weights proportionally.

**Iterations**
Sets how many times the smoothing operation is repeated.
Higher values produce smoother results but may introduce unwanted artifacts in fine details.

**Expand/Contract**
Adjusts the smoothing influence by expanding or contracting the selection:

  - Positive values expand the selection to include neighboring vertices.
  - Negative values contract the selection to focus on a smaller subset of vertices.

### Examples

Section anchor. ^rst-c38631ace1d8925a

### Example: Single Selected Vertex
Consider a single selected vertex connected to four unselected vertices.
The unselected vertices have weights: 1, 0, 0, and 0.
The average weight of the unselected vertices is: $(1 + 0 + 0 + 0) / 4 = 0.25$

If the *Factor* is:

- 0.0: The selected vertex retains its original weight.
- 1.0: The selected vertex adopts the calculated average weight (0.25).
- Between 0 and 1: The vertex's weight gradually shifts toward 0.25, blending proportionally.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_smooth-example-1.webp).
Single vertex select with a *Factor* of 1.0.

### Example: Multiple Selected Vertices
When multiple vertices are selected,
the *Smooth* operator applies calculations to each vertex based on its adjacent unselected vertices.

For example:

- A vertex connected to three unselected vertices with weights $(1, 0, 0)$ averages to $0.333$.
- A vertex connected to one unselected vertex with weight 1 averages to $1.0$.
- A vertex connected only to unselected vertices with weights $(0, 0, 0)$
remains unchanged with an average weight of $0.0$.

These blended results depend on the *Factor* value.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_smooth-example-2.webp).
Three selected vertices with a *Factor* of 1.0.

### Example: Edge Loop Smoothing
In a practical use case, selecting a middle edge loop allows
the operator to blend weights between adjacent areas. For example:

- The edge loop has two unselected adjacent vertices on either side, with weights $1$ and $0$.
- The average weight is $(1 + 0) / 2 = 0.5$.
- Applying the *Smooth* operator with *Factor* set to 1.0 will turn the edge loop green,
creating a smooth blend between the "hot" (left) and "cold" (right) sides.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_editing_smooth-example-3.webp).
Center edge loop of vertices selected with a *Factor* of 1.0.

## Transfer Weights

Section anchor. ^rst-665cce22a6440b84

Copy weights from other objects to the vertex groups of the active object.

By default this tool copies only the active (selected) vertex group of the source object
to the active vertex group of target object or creates a new one if the group does not exist.
However, you can change the tool's behavior in the [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.

For example, to transfer all existing vertex groups from the source objects to the target,
change the *Source Layers Selection* option to *By Name*.

**Note**
This tool uses the generic "data transfer", but transfers from all selected objects to active one.
Please refer to the [Data Transfer](../../scene_layout/object/editing/link_transfer/transfer_mesh_data.md)
docs for options details and explanations.

### Prepare the Copy

Section anchor. ^rst-c6e0dd52c96a6293

You first select all source objects, and finally the target object
(the target object must be the active object).

It is important that the source objects and the target object are at the same location.
If they are placed side-by-side, then the weight transfer will not work. (See the *Vertex Mapping* option.)
You can place the objects on different layers,
but you have to ensure that all objects are visible when you call the tool.

Now ensure that the target object is in Weight Paint Mode.
Open the Toolbar and call the *Transfer Weights* tool in the *Weight Tools* panel.

### Adjust Last Operation Panel Confusion

Section anchor. ^rst-758cff134f44ee45

You may notice that the [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel stays available
after the weight transfer is done. The panel only disappears
when you call another Operator that has its own [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel.
This can lead to confusion when you use Transfer weights repeatedly after you changed your vertex groups.
If you then use the still-visible [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel,
then Blender will reset your work to its state right before you initially called the *Transfer Weights* tool.

So when you want to call the *Transfer Weights* tool again after you made some changes to your
vertex groups, then **always** use the *Transfer Weights* button,
even if the [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel is still available.
Unless you really want to reset your changes to the initial call of the tool.

Reference anchor: `bpy.ops.object.vertex_group_limit_total`. ^rst-5ac30e4c6f8e2ddc

## Limit Total

Section anchor. ^rst-9a65ff091739bbec

Reduce the number of weight groups per vertex to the specified Limit.
The tool removes lowest weights first until the limit is reached.

**Hint**
The tool can only work reasonably when more than one weight group is selected.

**Subset**
Restrict the tool to a subset.
See above [The Subset Option](editing.md#^rst-8b66b3d1b815ba43) for how subsets are defined.
**Limit**
Maximum number of weights allowed on each vertex.

Reference anchor: `bpy.ops.paint.weight_set`. ^rst-723b09e41b0bfa7f

## Set Weight

Section anchor. ^rst-09ab2934b8df6300

**UI reference**
:Mode:      Weight Paint Mode
:Menu:      **Weight → Set Weight**
:Shortcut:  **Ctrl-X**
Fill the active vertex group with the current paint weight.

## Sample Weight

Section anchor. ^rst-7b89f576044d338f

**UI reference**
:Mode:      Weight Paint Mode
:Menu:      **Weight → Sample Weight**
:Shortcut:  **Shift-X**
Adjust the Weight of the [Draw](tools.md)
tool to the weight of the vertex under the mouse cursor.

Reference anchor: `bpy.ops.paint.weight_sample_group`. ^rst-197acc865f3065d5

## Sample Group

Section anchor. ^rst-c42cb79f5ec99429

**UI reference**
:Mode:      Weight Paint Mode
:Menu:      **Weight → Sample Group**
:Shortcut:  **Shift-Ctrl-X**
Select one of the vertex groups available under current mouse position.

Reference anchor: `bpy.ops.paint.weight_gradient`. ^rst-15b7765ca9659470

## Gradient (Linear)

Section anchor. ^rst-4f6958eaf69fe76e

**UI reference**
:Mode:      Weight Paint Mode
:Menu:      **Weights → Gradient (Linear)**
:Shortcut:  **Shift-A**
Applies a linear weight gradient;
this is useful at times when painting gradual changes in weight becomes difficult.
Blends the weights of selected vertices with unselected vertices.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_weight-paint_tools_gradient.png).
Example of the Gradient tool being used with selected vertices.

**Weight**
The gradient starts at the current selected weight value, blending out to nothing.
**Strength**
Lower values can be used so the gradient mixes in with the existing weights (just like with the brush).
**Type**
The shape of the gradient.

- :Linear: Create gradient that forms a straight line.
- :Radial: Create gradient that forms a circle.

## Gradient (Radial)

Section anchor. ^rst-077e10033d61719d

**UI reference**
:Mode:      Weight Paint Mode
:Menu:      **Weights → Gradient (Radial)**
:Shortcut:  **Shift-Alt-A**
Applies a radial weight gradient;
this is useful at times when painting gradual changes in weight becomes difficult.
Blends the weights of selected vertices with unselected vertices.

**Weight**
The gradient starts at the current selected weight value, blending out to nothing.
**Strength**
Lower values can be used so the gradient mixes in with the existing weights (just like with the brush).
**Type**
The shape of the gradient.

- :Linear: Create gradient that forms a straight line.
- :Radial: Create gradient that forms a circle.

Reference anchor: `bpy.ops.object.vertex_group_lock`. ^rst-0e38c6ee17db0770

## Locks

Section anchor. ^rst-4c54f6254f98828f

**UI reference**
:Mode:      Edit Mode and Weight Paint Mode
:Menu:      **Weights → Locks**
:Shortcut:  **K**
Vertex groups can be locked to prevent undesired edits to a particular vertex group.

**Tip**
Bones that belong to a locked vertex group are displayed in red the 3D Viewport.

**Lock All**
Locks all vertex groups.
**Lock Selected**
Locks selected vertex groups.
**Lock Unselected**
Locks unselected vertex groups.
**Lock Only Selected**
Lock selected and unlock selected vertex groups.
**Lock Only Unselected**
Unlock selected and lock unselected vertex groups.

**Unlock All**
Unlocks all vertex groups.
**Unlock Selected**
Unlocks selected vertex groups.
**Unlock Unselected**
Unlocks Unselected vertex groups.

**Invert Locks**
Inverts the locks on all vertex groups.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/weight_paint/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/weight_paint/editing.html)
