---
title: "Trace Image to Grease Pencil"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/object/trace_image.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/object/trace_image.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/object/trace_image.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.ops.grease_pencil.trace_image`. ^rst-97fa515a59ad4e1b

# Trace Image to Grease Pencil

Section anchor. ^rst-263afc34d990afd4

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Convert → Trace Image to Grease Pencil**
The *Trace Image to Grease Pencil* tool traces a black and white image and generates Grease Pencil strokes.
If the image is not black and white, it will be internally converted.
For better results, convert the images manually to black and white.
Also try to keep the resolution of the image small; high resolutions can produce very dense strokes.

## Usage

Section anchor. ^rst-fd23419497952342

1. Add an [Image Empty](../../../modeling/empties.md#^rst-5150a5e57d62cc1d) to the scene.
1. Run *Trace Image to Grease Pencil*.

## Options

Section anchor. ^rst-a9237cc17d1cd679

**Target Object**
Determines if the image empty is kept or replaced.

New Object: Creates a new Grease Pencil object and keeps the image empty
Selected Object: Replaces the image empty with the Grease Pencil object.
**Radius**
The thickness of the generated Grease Pencil strokes.
**Color Threshold**
Determine the [Luminance](../../../glossary/index.md#^rst-4cff2258f3ebd4a0) threshold above which strokes are generated.
**Turn Policy**
Determines how to resolve ambiguities during decomposition of an image into paths.

- :Black:    Prioritizes to connect black (foreground) components.
- :White:    Prioritizes to connect white (background) components.
- :Left:     Always take a left turn.
- :Right:    Always take a right turn.
- :Minority: Prioritizes to connect the color (black or white) that occurs
least frequently in the local neighborhood of the current position.
- :Majority: Prioritizes to connect the color (black or white) that occurs
most frequently in the local neighborhood of the current position.
- :Random:   Choose pseudo-randomly.
**Mode**
Determines if the image being traced is a single image or image sequence.

- :Single:   The image empty is a single image or the current frame of an image sequence.
- :Sequence: The image empty is an [Image Sequence](../../../editors/image/image_settings.md#^rst-a611eebc1a299f0f).
**Start at Current Frame**
When enabled, start the tracing process at the current image frame.
**Trace Frame**
Used to trace only one frame of the image sequence, set to zero to trace all.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/object/trace_image.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/object/trace_image.html)
