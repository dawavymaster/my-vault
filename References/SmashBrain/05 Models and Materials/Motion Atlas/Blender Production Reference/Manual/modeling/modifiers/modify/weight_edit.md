---
title: "Vertex Weight Edit Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/modify/weight_edit.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/weight_edit.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/weight_edit.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Vertex Weight Edit Modifier
Reference anchor: `bpy.types.VertexWeightEditModifier`. ^rst-142de83ebb66acf8

# Vertex Weight Edit Modifier

Section anchor. ^rst-2aab4463bf90f93c

This modifier is intended to edit the weights of a vertex group.

The general process is the following, for each vertex:

- (Optional) It does the mapping, either through one of the predefined functions, or a custom mapping curve.
- It applies the influence factor, and optionally the vertex group or texture mask
(0.0 means original weight, 1.0 means fully mapped weight).
- It applies back the weight to the vertex, and/or it might optionally remove the vertex
from the group if its weight is below a given threshold, or add it if it is above a given threshold.

**Important**
This modifier does implicit clamping of weight values in the standard (0.0 to 1.0) range.
All values below 0.0 will be set to 0.0, and all values above 1.0 will be set to 1.0.

**Note**
You can view the modified weights in Weight Paint Mode.
This also implies that you will have to disable the *Vertex Weight Edit* modifier
if you want to see the original weights of the vertex group you are editing.

## Options

Section anchor. ^rst-f4541c7a9ef9cf42

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-edit_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Vertex Weight Edit modifier panel.

**Vertex Group**
The vertex group to affect.

**Default Weight**
The default weight to assign to all vertices not in the given vertex group.

**Group Add**
Adds vertices with a final weight over *Add Threshold* to the vertex group.

**Group Remove**
Removes vertices with a final weight below *Remove Threshold* from the vertex group.

**Normalize Weights**
Scale the weights in the vertex group to keep the relative weight
but the lowest and highest values follow the full 0 - 1 range.

### Falloff

Section anchor. ^rst-af59a2288761c4ca

**Falloff Type**
Type of mapping.

**Linear**
No mapping.
**Custom Curve**
Allows you to manually define the mapping using a curve.
**Sharp, Smooth, Root and Sphere**
These are classical mapping functions, from spikiest to roundest.
**Random**
Uses a random value for each vertex.
**Median Step**
Creates binary weights (0.0 or 1.0), with 0.5 as cutting value.

**[icon omitted: arrow_leftright] Invert**
Inverts the falloff.

Reference anchor: `modeling-modifiers-weight-edit-influence-mask-options`. ^rst-4e9f437879bc8a4e

### Influence

Section anchor. ^rst-dc531597375985f7

Those settings are the same for the three *Vertex Weight* modifiers.

**Global Influence**
The overall influence of the modifier
(0.0 will leave the vertex group's weights untouched, 1.0 is standard influence).

**Important**
Influence only affects weights, adding/removing of vertices
to/from vertex group is not prevented by setting this value to 0.0.

In addition, a per-vertex fine control of the effect is possible using either a vertex group or a texture
(both are mutually exclusive). The per-vertex values from those will be multiplied with the *Global Influence*.

See [common masking options](../common_options.md#^rst-7dc1a4b4303f3498) for a complete reference.

## Example

Section anchor. ^rst-b75e8bfac98c6241

Here is an example of various effects achieved using *Vertex Weight Edit* modifier
(together with the [Vertex Weight Proximity](weight_proximity.md) modifier)
to generate weights used by the [Displace](../deform/displace.md) modifier.

**Table: *Curve Map* variations. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-edit_mapping-concave.jpg).
> Figure option: :width: 400px
Concave-type mapping curve.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-edit_distance-edge.jpg).
> Figure option: :width: 400px
No mapping curve (linear).

**Row 3**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-edit_mapping-convex.jpg).
> Figure option: :width: 400px
Convex-type mapping curve.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-edit_exrem-vertices.jpg).
> Figure option: :width: 400px
Vertices with a computed weight below 0.1 removed from the vertex group.

[External video (not downloaded or viewed)](https://video.blender.org/w/5c73d2a3-d624-4c66-9adf-a9345690b843)
[The blend-file ](https://archive.blender.org/wiki/2015/index.php/File:ManModifiersWeightVGroupEx.blend),
TEST_2 scene.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/weight_edit.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/modify/weight_edit.html)
