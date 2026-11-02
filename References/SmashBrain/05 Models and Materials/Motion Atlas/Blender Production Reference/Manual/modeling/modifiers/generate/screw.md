---
title: "Screw Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/screw.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/screw.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/screw.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Screw Modifier
Reference anchor: `bpy.types.ScrewModifier`. ^rst-d2840fd0f88aa354

# Screw Modifier

Section anchor. ^rst-adfd52c13f901a0e

The *Screw* modifier is similar to the [Screw](../../meshes/editing/edge/screw.md) tool
in the Toolbar, in that it takes a profile object, a mesh or a curve, to create a helix-like shape.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_screw_align.png).
> Figure option: :width: 540px
Properly aligning the profile object is important.

The profile should be properly aligned to the cardinal direction of the object rather than to the screw axis.

## Options

Section anchor. ^rst-4d27da80ca83ab36

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_screw_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Screw modifier.

**Angle**
Degrees for a single helix revolution.

**Screw**
The height of one helix iteration.

**Iterations**
Number of revolutions.

**Axis**
The axis along which the helix will be built.

**Axis Object**
The name of an object to define the axis direction.

**Object Screw**
Use the distance from the *Axis Object* to define the height of one helix iteration.

**Steps Viewport**
Number of steps used for a single revolution displayed in the 3D Viewport.
**Render**
As above, but used during render time. Increase to improve quality.

**Merge**
Merge vertices that lie on the axis of rotation.
Use this to close off end points with a triangle fan.

**Merge Distance**
Vertices under this distance to the axis are merged.

**Stretch UVs**
Stretch the UV coordinates from (0.0 to 1.0) when UVs are present.

### Normals

Section anchor. ^rst-dbe410a8ff272f22

**Smooth Shading**
Output faces with smooth shading rather than flat shading.
The smooth/flat shading of the input geometry is not preserved.

**Calculate Order**
Order of edges is calculated to avoid problems with normals and shading. Only needed for meshes, not curves.

**Flip**
Flip normals direction.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/screw.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/screw.html)
