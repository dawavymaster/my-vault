---
title: "Solidify Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/solidify.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/solidify.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/solidify.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Solidify Modifier
Reference anchor: `bpy.types.SolidifyModifier`. ^rst-a7837ff3d1242c49

# Solidify Modifier

Section anchor. ^rst-90721c1281391735

The *Solidify* modifier takes the surface of any mesh and adds depth, thickness to it.

## Options

Section anchor. ^rst-aae30a6bdce6daef

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_solidify_panel-simple.png).
The Solidify modifier in simple mode.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_solidify_panel-complex.png).
The Solidify modifier in complex mode.

**Mode**
**:Simple:**
This is the default solidify algorithm, which simply extrudes the geometry.
This algorithm does not work on geometry where edges have more than two adjacent faces.

**Important**
If the normals of adjacent faces don't point into the same general direction, simple mode
will not be able to solidify the boundary between those. This happens if the normals
are not recalculated or for example on one-sided surfaces like a Möbius strip.

**:Complex:**
This is a solidify algorithm which can handle every geometric situation
to guarantee a manifold output geometry. This algorithm is able to
solidify shapes like Möbius strips, Klein bottles, architectural wall layouts
and many more which the *Simple Mode* isn't able to do.
If the special cases are not present it is recommended to choose *Simple*
because the extra logic makes this algorithm much slower.

**Note**
There are no options for crease in the Modifier tab because crease is handled in a dynamic way.
The modifier will transfer the creases of the original mesh in a smart way to the output mesh to
work with the [Subdivision Surface](subdivision_surface.md) modifier.

**Thickness Mode **Complex Mode****
Choose the kind of thickness handling (thickness solver).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_solidify_thickness-mode.png).
Different thickness options on a non-manifold mesh.

**:Fixed:**
This is similar to *Simple Mode* without *Even Thickness*.
The new vertices are always in a fixed distance to the old ones.
**:Even:**
This is similar to *Simple Mode* with *Even Thickness* and *High Quality Normals*.
It adjusts for sharp corners, but may not always work when more than three faces come together.
**:Constraints:**
This is a more advanced model to try to always get the optimal thickness everywhere.
For up to three faces it is always guaranteed to find an optimal solution.

**Boundary **Complex Mode****
Choose the kind of boundary that suits the model the most.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_solidify_boundary-shape.png).
Different boundary options with a matCap.

- :None: No boundary fix is applied. Results are stable.
- :Round: Adjusts the boundary for an opening to face inwards (like a hole in an egg).
- :Flat: Adjusts the boundary of a planar opening to be a flat (like a cut sphere).

**Thickness**
The depth to be solidified.

**Important**
The modifier thickness is calculated using local vertex coordinates.
If the object has a non-uniform scale, the thickness will vary on different sides of the object.

To fix this, either [Apply](../../../scene_layout/object/editing/apply.md#^rst-ea468725f30de0fb)
or [Clear](../../../scene_layout/object/editing/clear.md#^rst-2a570e118c2b78db) the scale.

**Offset**
A value between (-1 to 1) to locate the solidified output inside or outside the original mesh.
The inside and outside is determined by the face normals.
Set to 0.0, the solidified output will be centered on the original mesh.

**Even Thickness **Simple Mode****
Maintain thickness by adjusting for sharp corners.
Sometimes improves quality but also increases computation time.

**Merge Threshold **Complex Mode****
Distance within which degenerated geometry is merged.

**Rim -- Fill**
Creates edge loops and faces between the inner and outer surfaces on face edges (slow, disable when not needed).

**Only Rim**
  - *Simple Mode*: Only leaves the extruded surface and the generated perpendicular rim.
  - *Complex Mode*: Only leaves the generated perpendicular rim.

**Vertex Group**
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

**Flat Faces **Complex Mode****
Use the minimal vertex weight assigned to the vertices of a face to make sure that
new faces stay parallel to their original ones. This is slow, so disable it when it is not needed.

**Note**
If the final thickness of a vertex is zero, it will still be solidified.
Therefore creating duplicate geometry, which sometimes needs extra care.

### Normals

Section anchor. ^rst-65af1bcdc0d6e171

**Flip Normals**
Reverse the normals of all geometry (both the inner and outer surfaces).

**High Quality Normals **Simple Mode****
Normals are calculated to produce a more even thickness.
Sometimes improves quality but also increases computation time.

### Materials

Section anchor. ^rst-791ec7f1a369a1f3

**Material Offset**
Choose a different material slot index to use for the new geometry.
This is applied as an offset from the original material of the face from which it was solidified.

  - A value of 0 means it will use the same material.
  - A value of 1 means it will use the material immediately below the original material.
  - A value of -2 means the material two positions above the original material will be used.

These are clamped to the top-most and bottom-most material slots.

**Rim**
Similarly, you can give another material to the rim faces.

### Edge Data

Section anchor. ^rst-47ad261f1ae19b25

**Inner **Simple Mode****
Set a [crease](../../meshes/editing/mesh/transform/basic.md#^rst-13c9bfed8e7d1d3e) to the inner edges.
**Outer **Simple Mode****
Set a [crease](../../meshes/editing/mesh/transform/basic.md#^rst-13c9bfed8e7d1d3e) to the outer edges.
**Rim **Simple Mode****
Set a [crease](../../meshes/editing/mesh/transform/basic.md#^rst-13c9bfed8e7d1d3e) to the rim.
**Bevel Convex**
Edge [bevel weight](../../meshes/editing/mesh/transform/basic.md#^rst-702ab421b2691316) to be added to outside edges.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_solidify_rims.png).
> Figure option: :width: 250px
Edges which will get creases marked.

### Thickness Clamp

Section anchor. ^rst-c580311ec6f0e173

**Clamp**
A value between (0 to 2) to clamp offsets to avoid self-intersection.
The amount is determined by the length of the shortest adjacent edge.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_solidify_clamp.png).
Clamp Offset.

**Angle Clamp**
If enabled clamping will also consider angles in the geometry, not only lengths.

### Output Vertex Groups

Section anchor. ^rst-e1bc56376e1ef83b

**Shell**
Vertex group that the generated shell geometry will be weighted to.
This allows you to use other modifiers to only affect the shell geometry
by using that modifier's vertex group influence control.

**Rim**
Same as *Shell Vertex Group*, but for the generated rim geometry.

## Known Limitations

Section anchor. ^rst-4af1dc959e64577c

### Even Thickness

Section anchor. ^rst-60cd6f447808e419

Solidify thickness is an approximation.
While *Even Thickness* and *High Quality Normals* should yield good results,
the final wall thickness is not guaranteed and may vary depending on the mesh topology.
Especially for vertices with more than three adjacent faces.

In order to maintain a precise wall thickness in every case, we would need to add/remove faces on
the offset shell, something this modifier does not do since this would add a lot of complexity.
The best option to preserve wall thickness is complex mode with constraints thickness mode,
but it is also not guaranteed to work perfect in every case.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/solidify.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/solidify.html)
