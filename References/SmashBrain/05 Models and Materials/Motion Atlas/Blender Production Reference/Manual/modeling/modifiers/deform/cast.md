---
title: "Cast Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/cast.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/cast.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/cast.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Cast Modifier
Reference anchor: `bpy.types.CastModifier`. ^rst-f9e61ea2cf995b6d

# Cast Modifier

Section anchor. ^rst-ac16ba038468b936

The *Cast* modifier shifts the shape of a mesh, curve,
surface or lattice, towards any of a few predefined shapes (sphere, cylinder, cuboid).

It is equivalent to the [To Sphere](../../meshes/editing/mesh/transform/to_sphere.md#^rst-55038e3c999f23ac) tool in Edit Mode,
and what other programs call "Spherify" or "Spherize", but, as written above,
it is not limited to casting to a sphere.

**Tip**
The [Smooth Modifier](smooth.md) is a good companion to *Cast*,
since the cast shape sometimes needs smoothing to look nicer or even to fix shading artifacts.

**Note**
For performance reasons, this modifier only works with local coordinates.
If the modified object looks wrong, you may need to apply its
[transformations](../../../scene_layout/object/editing/apply.md#^rst-ea468725f30de0fb), especially when casting to a cylinder.

## Options

Section anchor. ^rst-6e27a3991b716cf0

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_cast_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Cast modifier.

**Shape**
Menu to choose target shape of the projection: *Sphere*, *Cylinder* or *Cuboid*.

**Axis**
Toggle buttons to enable/disable the modifier in the X, Y, Z axes directions
(X and Y only for *Cylinder* cast type, since the Z axis remains unaffected).

**Factor**
The factor to control blending between original and cast vertex positions.

It is a linear interpolation: 0.0 gives original coordinates (i.e. modifier has no effect),
1.0 casts to the target shape.

Values below 0.0 or above 1.0 exaggerate the deformation, sometimes in interesting ways.

**Radius**
If nonzero, this radius defines a sphere of influence.
Vertices outside it are not affected by the modifier.

**Size**
Alternative size for the projected shape. If zero,
it is defined by the initial shape and the control object, if any.

**Size from Radius**
If activated, calculate *Size* from *Radius*, for smoother results.

**Vertex Group**
If set, restrict the effect to only the vertices in that vertex group.
This allows selective, real-time casting, by painting vertex weights.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

**Object**
The name of an object to control the effect.
The location of this object's origin defines the center of the projection.
Also, its size and rotation transform the projected vertices.

**Hint**
Animating (keyframing) this control object also animates the modified object's casting deformation.

## Example

Section anchor. ^rst-6df448eb276aa114

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_cast_example.jpg).
> Figure option: :width: 400px
Top: Suzanne without modifiers. Middle: Suzanne with each type of Cast Modifier (Sphere, Cylinder and Cuboid).
Bottom: Same as above, but now only X axis is enabled.
[Sample blend-file ](https://archive.blender.org/wiki/2015/index.php/File:263-Cast-Modifier.blend).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/cast.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/cast.html)
