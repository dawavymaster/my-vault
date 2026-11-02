---
title: "Surface Deform Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/surface_deform.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/surface_deform.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/surface_deform.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Surface Deform Modifier
Reference anchor: `bpy.types.SurfaceDeformModifier`. ^rst-a4e44d72842bb40a

# Surface Deform Modifier

Section anchor. ^rst-acfdbcfdc10b1900

The *Surface Deform* modifier allows an arbitrary mesh surface to
control the deformation of another, essentially transferring its motion/deformation.
One great use for this is to have a proxy mesh for cloth simulation,
which will in turn drive the motion of your final and more detailed mesh,
which would otherwise not be suitable for simulation.

## Options

Section anchor. ^rst-c49407a0e5fe10be

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_surface-deform_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Surface Deform modifier.

**Target**
The object to which to bind (this setting is unavailable after binding).

**Warning: Target Mesh Validity**
While there are no restrictions with regard to the modified mesh,
the target object's mesh has a few constraints, which if not followed, will prevent a successful binding:

- It must **not** contain edges with more than two faces.
- It must **not** contain concave faces.
- It must **not** contain overlapping vertices (doubles).
- It must **not** contain faces with collinear edges.

**Interpolation Falloff**
How much a vertex bound to one face of the target will be affected by the surrounding faces
(this setting is unavailable after binding).
This essentially controls how smooth the deformations are.

**Note**
While lower values result in smoother deformations,
they may also introduce slight artifacts.

**Strength**
The overall amount of influence the modifier has on deforming the mesh.

**Vertex Group**
Allows you to define the influence per vertex.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

**Sparse Bind**
Only record bind data for vertices that have nonzero weights in the group at the time of bind.
This is an optimization, but adding new vertices to the group will require a rebind.

**Bind**
Bind the current state of the modified mesh to the current state of the target mesh,
such that any later change in the target mesh will deform the modified mesh as well.
Note that until the bind has been executed, this modifier will have no effect at all.

**Unbind**
Once the mesh is bound, the *Bind* button changes to *Unbind*.
Executing this frees the modified mesh from the target, and resets it to its original shape.

**Note**
The meshes are bound with regard to global coordinates,
but later transformations on the objects are ignored.
This means that one can freely transform the target or modified object after binding,
without affecting the modified object.
The modified mesh will only pick up changes to the target object's mesh itself.

**Note**
The further a mesh deviates from the target mesh surface,
the more likely it is to get undesirable artifacts.
This is an inherent characteristic of surface binding in general,
so it is recommended to have reasonably well matching meshes, in order to get a good bind.

## Example

Section anchor. ^rst-1d0bfd2bdce78362

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_surface-deform_example.png).
Cloth simulation copied to an arbitrary mesh with rings as instancing faces.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/surface_deform.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/surface_deform.html)
