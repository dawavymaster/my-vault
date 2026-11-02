---
title: "Grease Pencil Structure"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/structure.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/structure.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/structure.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Grease Pencil Structure

Section anchor. ^rst-f3be0e75aa5af24e

A Grease Pencil object has three main basic components: *points*, *edit lines* and *strokes*.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_structure_example.png).
Example of Grease Pencil structure.

## Points

Section anchor. ^rst-28f498690b5d86f9

The main element used in editing Grease Pencil objects are points.
Points represent a single point in 3D space.

Each point stores all the properties that define the final appearance of the strokes
as its location, thickness, alpha, weight and UV rotation for textures.

**Note**
Point (Grease Pencil) and Vertex (meshes) are equivalent names.

## Edit Lines

Section anchor. ^rst-2a2bdfa4da31a67d

Points are always connected by a straight line,
which you see when you are editing in Edit Mode or when you look at a stroke in wireframe view.
They are invisible on the rendered image and are used to construct the final stroke.

## Strokes

Section anchor. ^rst-644458461b39473f

The stroke is the rendered image of the points and edit lines,
using a particular [Grease Pencil material](materials/index.md).
(Grease Pencil materials are linked at stroke level.)

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/structure.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/structure.html)
