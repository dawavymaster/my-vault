---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Grease Pencil is a Blender object. It accepts the drawing information
from a mouse or pressure-sensitive stylus and places it in 3D space
as a collection of points, which are defined as a stroke.

The Grease Pencil object can be used to make traditional 2D animation, cut-out animation,
motion graphics, or use it as a storyboard tool, among other things.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_introduction_example.png).
An illustration in 3D space using the Grease Pencil object.

Strokes are created in [Draw Mode](modes/draw/introduction.md),
which requires a new [keyframe](../animation/keyframes/editing.md)
in the animation timeline for the Grease Pencil object.
Existing strokes can then be adjusted in [Edit Mode](modes/edit/introduction.md)
and [Sculpt Mode](modes/sculpting/introduction.md).
Finally, artists can apply materials, modifiers, lighting, and visual effects to strokes.

## Quick Start

Section anchor. ^rst-8cc703c84928ea2e

Artists can add Grease Pencil to any existing Blender scene, or start with a 2D Animation template.
The template offers some pre-configured options that are helpful for animation and storyboarding.

### Create and Use Grease Pencil

Section anchor. ^rst-2463d343c8ede137

1. From [Object Mode](../scene_layout/object/introduction.md), **Add → Grease Pencil → Blank**.
1. Create a new keyframe or turn on Auto Key. (See [Keyframe Editing](../animation/keyframes/editing.md))
1. Switch to [Draw Mode](modes/draw/introduction.md).
1. Click and drag across the viewport to add strokes to the Grease Pencil object.

### 2D Animation Template

Section anchor. ^rst-465cf6f1bfe91650

To create a new Blender file using the "2D Animation"
project template use: **File → New → 2D Animation**.

Note the following pre-configured setup for the 2D Animation template:

- 2D Animation is the default active workspace.
- **World Properties → Surface (Background) → Color** is set to white.
- Color management [bpy.types.ColorManagedViewSettings.view_transform](../render/color_management/displays_views.md#^rst-16176e3f3cc9f9a2) is set to *Standard*.
- The [drawing plane](modes/draw/drawing_planes.md) is set to Front (X-Z).
- Line and Fill layers, along with some stroke materials, are configured for Grease Pencil.
- The animation timeline will automatically create a new keyframe when Grease Pencil is used on empty frames.

**Tip**
Grease Pencil can read pressure-sensitivity information from a
[Graphics Tablet](../getting_started/configuration/hardware.md#^rst-a2c3c080c225cce7) or stylus.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/introduction.html)
