---
title: "Grease Pencil Primitives"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/primitives.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/primitives.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/primitives.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.ops.object.grease_pencil_add`. ^rst-7ca00a77252af483

# Grease Pencil Primitives

Section anchor. ^rst-87dfe386ab09f909

**UI reference**
:Mode:      Object Mode and Edit Mode
:Menu:      **Add → Grease Pencil**
:Shortcut:  **Shift-A**
In Object Mode, the *Add* menu provides three different Grease Pencil primitives
with preset materials and 2D layers:

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_primitives_all.png).
Grease Pencil primitives.

## Blank

Section anchor. ^rst-44828215b2ed90d2

Adds a Grease Pencil object without any stroke.

## Stroke

Section anchor. ^rst-201bb20e0e62641d

Adds a Grease Pencil object with a simple stroke as a reference.

## Monkey

Section anchor. ^rst-e5a3e3b7a2b5f8b1

It creates a 2D monkey head. The Monkey's name is "Suzanne" and is Blender's mascot.
2D Suzanne is very useful as a standard test.

## Scene Line Art

Section anchor. ^rst-efcdea8758662454

Sets up a [Line Art Modifier](modifiers/generate/line_art.md) for the active scene
by creating an "empty" Grease Pencil object with a Line Art modifier referencing each object in the scene.

## Collection Line Art

Section anchor. ^rst-e40eda641fe114de

Sets up a [Line Art Modifier](modifiers/generate/line_art.md) for the active collection
by creating an "empty" Grease Pencil object with a Line Art modifier referencing each object in the collection.

## Object Line Art

Section anchor. ^rst-5870333f5a7882ce

Sets up a [Line Art Modifier](modifiers/generate/line_art.md) for the active object
by creating an "empty" Grease Pencil object with a Line Art modifier referencing the active object.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/primitives.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/primitives.html)
