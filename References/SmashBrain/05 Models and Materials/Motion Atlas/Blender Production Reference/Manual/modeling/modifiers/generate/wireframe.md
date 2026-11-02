---
title: "Wireframe Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/wireframe.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/wireframe.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/wireframe.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Wireframe Modifier
Reference anchor: `bpy.types.WireframeModifier`. ^rst-e28eaa675584111a

# Wireframe Modifier

Section anchor. ^rst-e0f9ef6145d0d54a

The *Wireframe* modifier transforms a mesh into a wireframe by iterating over its
faces, collecting all edges and turning those edges into four-sided polygons.
Be aware of the fact that your mesh needs to have faces to be wireframed.
You can define the thickness, the material and several other parameters of the generated
wireframe dynamically via the given modifier options.

## Options

Section anchor. ^rst-c49407a0e5fe10be

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_wireframe_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Wireframe modifier.

**Thickness**
The depth or size of the wireframes.

**Offset**
A value between (-1 to 1) to change whether the wireframes are
generated inside or outside of the original mesh.
Set to zero, *Offset* will center the wireframes around the original edges.

**Boundary**
Creates wireframes on mesh island boundaries.
**Replace Original**
If this option is enabled, the original mesh is replaced by the generated wireframe.
If not, the wireframe is generated on top of it.

**Thickness**
**Even**
Maintain thickness by adjusting for sharp corners.
Sometimes improves quality but also increases computation time.
**Relative**
Determines the edge thickness by the length of the edge. Longer edges will be thicker.

**Crease Edges**
This option is intended for usage with
the [Subdivision](subdivision_surface.md) modifier.
Enable this option to crease edges on their junctions and prevent large curved intersections.

**Crease Weight**
Define how much crease (0 to 1, nothing to full) the junctions should receive.

**Material Offset**
Uses the chosen material index as the material for the wireframe;
this is applied as an offset from the first material.

**Warning**
Wireframe thickness is an approximation. While *Even Thickness* should yield good results in many cases,
skinny faces can cause ugly spikes. In this case you can either reduce the extreme angles in the geometry
or disable the *Even Thickness* option.

### Vertex Group

Section anchor. ^rst-49a9a027c1037f49

The weights of the selected vertex group are multiplied onto the *Thickness*,
so vertices with lower weights will be less thick. The vertices which are not part
of the vertex group will be used as if their weight was zero.

**Invert**
Reverses the vertex group weights, so that the used weight is one minus the actual weight.
**Factor**
How much the vertex weights are taken into account.

  - On 0.0 , vertices with zero weight will have no thickness at all.
  - On 0.5 , vertices with zero weight will be half as thick as those with full weight.
  - On 1.0 , the weights are ignored and the *Thickness* value is used for every vertex.

**Note**
If the final thickness of a vertex is zero, it will still generate a wireframe.
Therefore creating duplicate geometry, which sometimes needs extra care.

## Examples

Section anchor. ^rst-b3e09856bbec3bc1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_wireframe_result.jpg).
> Figure option: :width: 420px
Wireframes on a displaced plane.

In this example, the wireframes carry a second (dark) material while the displaced plane uses its original one.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_wireframe_example-weights.png).
> Figure option: :width: 420px
Vertex group weighting.

The weights of the vertex group gradually change from 0 to 1.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_wireframe_example-crease.png).
> Figure option: :width: 420px
Wireframe and Subdivision Surface modifier.

Cube with enabled *Crease Edges* option. The *Crease Weight* is set to 0, 0.5 and 1.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/wireframe.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/wireframe.html)
