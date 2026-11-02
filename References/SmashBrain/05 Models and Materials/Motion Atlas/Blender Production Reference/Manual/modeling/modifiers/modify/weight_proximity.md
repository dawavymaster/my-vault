---
title: "Vertex Weight Proximity Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/modify/weight_proximity.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/weight_proximity.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/weight_proximity.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Vertex Weight Proximity Modifier
Reference anchor: `bpy.types.VertexWeightProximityModifier`. ^rst-b3ec02b3873e730e

# Vertex Weight Proximity Modifier

Section anchor. ^rst-8bf87be632ac5769

This modifier sets the weights of the given vertex group,
based on the distance between the object (or its vertices),
and another target object (or its geometry).

**Warning**
This modifier does implicit clamping of weight values in the standard (0.0 to 1.0) range.
All values below 0.0 will be set to 0.0, and all values above 1.0 will be set to 1.0.

**Note**
You can view the modified weights in Weight Paint Mode.
This also implies that you will have to disable the *Vertex Weight Proximity* modifier
if you want to see the original weights of the vertex group you are editing.

## Options

Section anchor. ^rst-37dbefecc55f34b2

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-proximity_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Vertex Weight Proximity modifier panel.

**Vertex Group**
The vertex group to affect.

**Target Object**
The object from which to compute distances.

**Proximity Mode**
Defines how distances are measured.

**:Object:**
Uses the distance between the modified object origin and the target object origin.

All affected vertices receive the same weight value.
**:Geometry:**
Uses the distance between each vertex and the target object's geometry.

**Geometry **Geometry Mode****
Defines which geometric elements of the target object are used when computing distances.

**:Vertex:**
Uses the distance to the nearest vertex of the target object.
**:Edge:**
Uses the distance to the nearest edge of the target object.
**:Face:**
Uses the distance to the nearest face of the target object.

**Note**
When multiple geometry types are enabled, the shortest distance is used.

If the target object has no geometry, such as an empty or camera,
the object origin is used instead.

**Lowest**
Distance value mapped to a weight of `0.0`.
**Highest**
Distance value mapped to a weight of `1.0`.

**Tip**
*Lowest* can be set above *Highest* to reverse the mapping.

**Normalize Weights**
Scale the weights in the vertex group to keep the relative weight
but the lowest and highest values follow the full 0 - 1 range.

### Falloff

Section anchor. ^rst-8a27f44fe726c65e

**Type**
Defines how distances are converted into weight values.

- :Linear: Uses a direct linear mapping.
- :Custom Curve: Uses a user-defined curve for the mapping.
- :Sharp: Creates a sharper transition.
- :Smooth: Creates a smoother transition.
- :Root: Biases the mapping toward higher values.
- :Sphere: Creates a rounded spherical-style falloff.
- :Random: Assigns random weights to vertices.
**:Median Step:**
Produces binary weights of either `0.0` or `1.0`,
using `0.5` as the threshold.

**[icon omitted: arrow_leftright] Invert**
Inverts the falloff.

### Influence

Section anchor. ^rst-6e621afd027e5a41

Those settings are the same for the three *Vertex Weight* modifiers,
see the [Vertex Weight Edit modifier](weight_edit.md#^rst-4e9f437879bc8a4e) page.

## Example

Section anchor. ^rst-1e144ea140badcfe

This example shows the usage of distance from a target object to dynamically control
a [Wave](../deform/wave.md) modifier with a modified vertex group:

[External video (not downloaded or viewed)](https://video.blender.org/w/579d7bd1-3f25-4441-ad7e-2d52667845c1)
[The blend-file ](https://archive.blender.org/wiki/2015/index.php/File:ManModifiersWeightVGroupEx.blend),
TEST_1 scene.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/weight_proximity.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/modify/weight_proximity.html)
