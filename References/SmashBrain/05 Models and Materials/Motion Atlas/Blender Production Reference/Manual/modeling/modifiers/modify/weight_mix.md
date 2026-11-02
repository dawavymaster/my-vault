---
title: "Vertex Weight Mix Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/modify/weight_mix.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/weight_mix.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/weight_mix.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Vertex Weight Mix Modifier
Reference anchor: `bpy.types.VertexWeightMixModifier`. ^rst-5e6343f2e1ee9e31

# Vertex Weight Mix Modifier

Section anchor. ^rst-2003dc7c57266577

This modifier mixes a second vertex group (or a simple value) into the affected vertex group,
using different operations.

**Important**
This modifier does implicit clamping of weight values in the standard (0.0 to 1.0) range.
All values below 0.0 will be set to 0.0, and all values above 1.0 will be set to 1.0.

**Note**
You can view the modified weights in Weight Paint Mode.
This also implies that you will have to disable the *Vertex Weight Mix* modifier
if you want to see the original weights of the vertex group you are editing.

## Options

Section anchor. ^rst-413baf9edf874905

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-mix_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Vertex Weight Mix modifier panel.

**Vertex Group A, B**
  - **A**: The vertex group to affect.
  - **B**: The second vertex group to mix into the affected one.
Leave it empty if you only want to mix in a simple value.

**Invert Weights A/B**
Invert the influence of the vertex group.

**Default Weight A, B**
  - **A**: The default weight to assign to all vertices not in the given vertex group.
  - **B**: The default weight to assign to all vertices not in the given second vertex group.

> Source layout/condition: `container lead`. Content below is preserved without Sphinx layout/conditional evaluation.
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/weight_mix.rst#L46).

**Vertex Set**
Choose which vertices will be affected.

- :All: Affects all vertices, disregarding the vertex groups content.
- :Vertex Group A: Affects only vertices belonging to the affected vertex group.
- :Vertex Group B: Affects only vertices belonging to the second vertex group.
- :Vertex Group A or B: Affects only vertices belonging to at least one of the vertex groups.
- :Vertex Group A and B: Affects only vertices belonging to both vertex groups.

**Important**
When using *All vertices*, *Vertices from group B* or *Vertices from one group*,
vertices might be added to the affected vertex group.

**Mix Mode**
How the vertex group weights are affected by the other vertex group's weights.

- :Replace: Replaces affected weights with the second group's weights.
- :Add: Adds the values of *Group B* to *Group A*.
- :Subtract: Subtracts the values of *Group B* from *Group A*.
- :Multiply: Multiplies the values of *Group B* with *Group A*.
- :Divide: Divides the values of *Group A* by *Group B*.
- :Difference: Subtracts the smaller of the two values from the larger.
- :Average: Adds the values together, then divides by 2.
- :Minimum: Uses the smallest weight value of VGroup A's or VGroup B's weights.
- :Maximum: Uses the largest weight value of VGroup A's or VGroup B's weights.

**Normalize Weights**
Scale the weights in the vertex group to keep the relative weight
but the lowest and highest values follow the full 0 - 1 range.

### Influence

Section anchor. ^rst-446f6b0235eef85d

Those settings are the same for the three *Vertex Weight* modifiers,
see the [Vertex Weight Edit modifier](weight_edit.md#^rst-4e9f437879bc8a4e) page.

## Example

Section anchor. ^rst-2a2bc71c00e8189e

Here is an example of using a texture and the mapping curve to generate weights used by
the [Wave](../deform/wave.md) modifier.

**Table: Texture channel variations. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-mix_intensity.jpg).
> Figure option: :width: 200px
Using intensity.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-mix_red.jpg).
> Figure option: :width: 200px
Using Red.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-mix_saturation.jpg).
> Figure option: :width: 200px
Using Saturation.

Reference anchor: `fig-modifier-vertex-weight-custom`. ^rst-9d0343c3b7516117

**Table: Custom mapping curve with a Vertex Weight Edit modifier. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-mix_map-curve.png).
> Figure option: :width: 200px
A customized mapping curve.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-mix_red.jpg).
> Figure option: :width: 200px
Custom Mapping disabled.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_modify_weight-mix_red-map.jpg).
> Figure option: :width: 200px
Custom Mapping enabled.

[External video (not downloaded or viewed)](https://video.blender.org/w/40378a39-cd90-404a-89bf-64ee9a39310a)
[The blend-file ](https://archive.blender.org/wiki/2015/index.php/File:ManModifiersWeightVGroupEx.blend),
TEST_4 scene.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/modify/weight_mix.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/modify/weight_mix.html)
