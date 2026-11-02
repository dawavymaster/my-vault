---
title: "Boolean Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/booleans.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/booleans.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/booleans.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Boolean Modifier
Reference anchor: `bpy.types.BooleanModifier`. ^rst-32cf4cc27495e195

# Boolean Modifier

Section anchor. ^rst-dbb2e394bc379e54

The *Boolean* modifier combines multiple meshes using a Boolean operation.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_booleans_union-intersect-difference-examples.png).
Applying the modifier to a sphere and creating the Intersection, Union, and Difference
with a cube. The cube is hidden for a better view.

**Warning**
Only [Manifold](../../../glossary/index.md#^rst-5d2b8ff9ecb7bb92) meshes are guaranteed to give proper results.
[Non-manifold](../../../glossary/index.md#^rst-7e4ad345ea173bd9) ones (especially meshes with holes) will usually work well,
but might give odd glitches and artifacts.
However, the **Manifold Solver** will not work at all on non-manifold meshes.

**Tip**
If you have marked your objects to show the edges
(in **Properties → Object → Viewport Display**, enable *Wireframe*),
you will see the edge creation process while you are moving your objects around.
You can also enable [X-Ray](../../../editors/3dview/display/shading.md#^rst-57500da9323c6f80) to see inside the objects.

**See also**
[Intersect (Boolean)](../../meshes/editing/face/intersect_boolean.md) for performing one-off
Boolean operations inside a mesh in Edit Mode.

## Options

Section anchor. ^rst-e5dd09cc551209c1

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_booleans_panel.png).
> Figure option: :align: center
The Boolean modifier.

**Operation**
**:Intersect:**
Only keep the volume that's inside the modified mesh and all of the source meshes.
**:Union:**
Add the source meshes to the modified mesh while removing any interior faces.
**:Difference:**
Cut the source meshes out of the modified mesh.

**Operand Type**
**:Object:**
The source is a single mesh object.

**:Collection:**
The source is a collection of any number of mesh objects.
If the *Solver* is *Float*, the *Intersect* operation is not allowed.

**Object**
The source mesh object.

**Collection**
The source collection. May be empty if *Solver* is *Exact*,
in which case the modifier simply removes the modified mesh's
interior (self-intersecting) geometry.

**Solver**
Algorithm used to perform the Boolean operation.

**:Float:**
Uses a simple solver which offers good performance but lacks support for overlapping geometry.
**:Exact:**
Uses a complex solver which offers the best results and has full
support for overlapping geometry, but is much slower.
**:Manifold:**
Uses a solver that is usually fastest but only works on [Manifold](../../../glossary/index.md#^rst-5d2b8ff9ecb7bb92) meshes
(plus the special case of Difference with a plane).

### Solver Options

Section anchor. ^rst-dbcc7ca3826ad9a8

**Materials **Exact Solver****
Method for setting materials on the new faces.

**:Index Based:**
Map the [first material](../../../render/materials/assignment.md#^rst-4e7d3faf2c55032c) of the source mesh to the first material
of the modified mesh, the second to the second, and so on. If a source face has a higher
material index than the number of material slots on the modified mesh, the modified mesh's
first material is used.
**:Transfer:**
Use the same materials as on the source mesh, adding new material slots to the modified mesh
as necessary. For empty slots, fall back to using the same material index as the source mesh.

**Self Intersection **Exact Solver****
Correctly handle self-intersection in the participating meshes, at the cost of performance.

**Hole Tolerant **Exact Solver****
Optimizes the Boolean output for [Non-manifold](../../../glossary/index.md#^rst-7e4ad345ea173bd9) geometry
at the cost of increased computational time.
Because of the performance impact, this option should only be enabled
when the *Exact* solver demonstrates errors with non-manifold geometry.

**Overlap Threshold **Float Solver****
Maximum distance between two faces to consider them as overlapping.
This helps solve the limitation of this solver.
If the result is still not as expected, try using the *Exact* solver.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/booleans.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/booleans.html)
