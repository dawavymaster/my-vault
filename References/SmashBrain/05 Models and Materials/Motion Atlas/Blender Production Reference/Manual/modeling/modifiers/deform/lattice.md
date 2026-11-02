---
title: "Lattice Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/deform/lattice.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/lattice.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/lattice.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Lattice Modifier
Reference anchor: `bpy.types.LatticeModifier`. ^rst-14b354838817740b

# Lattice Modifier

Section anchor. ^rst-498c3e0b3cba5aca

The *Lattice* modifier deforms the base object according to
the shape of a [Lattice](../../../animation/lattice.md) object.
Objects to be deformed can be meshes, curves,
surfaces, text, lattices and even particles.

**Tip**
A *Lattice* modifier can quickly be added to selected objects by
[parenting](../../../scene_layout/object/editing/parent.md#^rst-a17d26a430bc3fb8) them using the *Lattice Deform* option.

## Options

Section anchor. ^rst-4d27da80ca83ab36

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_deform_lattice_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Lattice modifier.

**Object**
The [Lattice](../../../animation/lattice.md) object with which to deform the base object.

**Vertex Group**
An optional vertex group name which lets you limit the modifier's effect to a part of the base mesh.

**[icon omitted: arrow_leftright] Invert**
Inverts the influence of the selected vertex group, meaning that the group
now represents vertices that will not be deformed by the modifier.

The setting reverses the weight values of the group.

**Strength**
A factor to control blending between original and deformed vertex positions.

## Hints

Section anchor. ^rst-7245be0daa36a7ba

Why would you use a lattice to deform a mesh instead of deforming the mesh itself in Edit Mode?
There are a couple of reasons for that:

- If your object has a large number of vertices, it would be difficult to edit portions of it quickly in Edit Mode.
Using a lattice will allow you to deform large portions efficiently.
- The smooth deformation you get from a *Lattice* modifier can be hard to achieve manually.
- Multiple objects can use the same lattice, thus allowing you to edit multiple objects at once.
- Like all modifiers, it is non-destructive. Meaning all changes happen on top of the original geometry,
which you can still go back to and edit without affecting the deformation.
- A lattice does not affect the texture coordinates of a mesh's surface.

**Note**
When using a lattice to deform particles, order in the [modifier stack](../introduction.md#^rst-24542c819fd65d05) matters.
You need to place the *Lattice* modifier after the *Particle System* one.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/deform/lattice.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/deform/lattice.html)
