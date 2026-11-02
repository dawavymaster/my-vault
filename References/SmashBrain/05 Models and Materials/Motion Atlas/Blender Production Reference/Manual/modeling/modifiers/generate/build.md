---
title: "Build Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/modifiers/generate/build.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/build.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/build.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Modeling Modifiers; Build Modifier
Reference anchor: `bpy.types.BuildModifier`. ^rst-1f6fd97d0933ffb6

# Build Modifier

Section anchor. ^rst-4bfa64ea6ec27ea9

The *Build* modifier causes the faces of the mesh object to appear or disappear one after the other over time.

By default, faces appear in the order in which they are stored in memory (by default, the order of creation).
The face/vertex order can be altered in Edit Mode by using [Sort Mesh Elements](../../meshes/editing/mesh/sort_elements.md#^rst-51f089b1048e8bef).

## Options

Section anchor. ^rst-3704ad8064961456

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_modifiers_generate_build_panel.png).
> Figure option: :align: right
> Figure option: :width: 300px
The Build modifier.

**Start Frame**
The start frame of the building process.

**Length**
The number of frames over which to rebuild the object.

**Reversed**
The modifier will operate in reverse, essentially allowing it to be used as a "deconstruction" effect.
This is useful for making a set of instancing objects gradually disappear.

### Randomize

Section anchor. ^rst-1ef74e2b4e2282ab

Randomizes the order in which the faces are built.

**Seed**
The random seed.
Changing this value gives a different "random" order when *Randomize* is checked.
This order is always the same for a given seed/mesh set.

## Example

Section anchor. ^rst-50dd798809b1fa7e

The Build modifier can be used to make a large number of items to progressively appear,
without resorting to animating the visibility of each one by one. Examples of this include
a mesh containing vertices only, which is used as
an [Instancing Vertex emitter](../../../scene_layout/object/properties/instancing/verts.md),
and has the Build modifier on it. Such a setup is a workaround/technique for being able to art-direct
a semi-random layout of a collection of objects (e.g. leaves/balls forming a carpet).
This can be preferable to particles e.g. due to undesirable distribution of items leaving random gaps
and overlapping in other places.

[External video (not downloaded or viewed)](https://video.blender.org/w/2b0eadea-17ac-4c08-90ec-fc603d7effa4)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/modifiers/generate/build.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/modifiers/generate/build.html)
