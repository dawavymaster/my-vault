---
title: "Lattice"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/lattice.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/lattice.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/lattice.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.types.Lattice`. ^rst-0c51116670309ff2

Reference anchor: `bpy.ops.lattice`. ^rst-42161bc70e370f2a

Reference anchor: `bpy.types.LatticePoint`. ^rst-efd7b75d65be62e2

# Lattice

Section anchor. ^rst-16fc2b79e33a24d0

Lattice -- or commonly called deformation cage outside of Blender.
A lattice consists of a three-dimensional non-renderable grid of vertices.
Its main use is to apply a deformation to the object it controls with a [Lattice Modifier](../modeling/modifiers/deform/lattice.md).
If the object is parented with *Lattice Deform* a Lattice Modifier is automatically applied.

## Editing

Section anchor. ^rst-68437c38ed6b8a92

**Flip (Distortion Free)**
Mirrors the vertices displacement from their base position.

U, V, W
**Make Regular**
Resets the whole lattice to a regular grid, where the cells are scaled to one cubic unit.

## Properties

Section anchor. ^rst-d6a311b102b2073b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_lattice_panel.png).
> Figure option: :align: right
Lattice properties.

**Lattice**
A [ui-data-block](../interface/controls/templates/data_block.md#^rst-00f0f25bd9d2ab5a).

### Lattice

Section anchor. ^rst-32c3fe989d26e325

**Points**
Rate of subdivision in the axes:

U, V, W
**Interpolation Type**
Selector for each axis. See [fig-interpolation-type](shape_keys/shape_keys_panel.md#^rst-b874fd7d1e74c599).

Linear, Cardinal, Catmull-Rom, B-Spline
**Outside**
Takes only the vertices on the surface of the lattice into account.
**Vertex Group**
The strength of the influence assigned as a weight to the individual vertices in the selected vertex group.

## Usage

Section anchor. ^rst-7c4740bcbe5605d2

The lattice should be scaled and moved to fit around your object in Object Mode.
Any scaling applied to the object in Edit Mode will result in the object deforming.
This includes applying its scale with **Ctrl-A** as this will achieve the same result as
scaling the lattice in Edit Mode, and therefore the object.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_lattice_view.png).
> Figure option: :align: center
Lattice around the cube object in Object Mode.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/lattice.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/lattice.html)
