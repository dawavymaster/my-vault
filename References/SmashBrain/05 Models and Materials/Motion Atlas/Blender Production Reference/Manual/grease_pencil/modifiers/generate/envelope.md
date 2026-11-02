---
title: "Envelope Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/generate/envelope.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/envelope.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/envelope.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Envelope Modifier
Reference anchor: `bpy.types.GreasePencilEnvelopeModifier`. ^rst-464042951935085f

# Envelope Modifier

Section anchor. ^rst-ea6ee310287d0e8d

The *Envelope* modifier creates a shape known as envelope over the existing strokes
connecting all the points that have n points between them.

## Options

Section anchor. ^rst-616c905428bb9eb8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_envelope_panel.png).
> Figure option: :align: right
The Envelope modifier.

**Mode**
- :Deform: Replaces the original stroke with the envelope shape.
- :Segments: Add segments to create the envelope shape keeping the original stroke.
- :Fill: Add segments to create the envelope without the original stroke.

**Spread Length**
The number of points to skip when creating the straight segments that define the envelope.

**Thickness**
The thickness of the generated stroke segments.

**Strength**
The Opacity of the generated stroke segments.

**Material Index**
Defines the material to use on the generated stroke segments.

**Skip Segments**
The Number of generated stroke segments to skip to reduce complexity.

### Influence Filters

Section anchor. ^rst-895d27d02b7fbd92

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/envelope.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/generate/envelope.html)
