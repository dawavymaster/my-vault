---
title: "Length Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/generate/length.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/length.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/length.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Length Modifier
Reference anchor: `bpy.types.GreasePencilLengthModifier`. ^rst-43cf1f9cfb0e446b

# Length Modifier

Section anchor. ^rst-3d6ef7b2bad8dcfb

The *Length* modifier can shrink or extend strokes.

## Options

Section anchor. ^rst-aae30a6bdce6daef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_length_panel.png).
> Figure option: :align: right
The Length modifier.

**Mode**
- :Absolute: Length is in geometry space.
- :Relative: Length is in ratio to the stroke's length.

**Start**
Added length to the start of the stroke. Negative value will shrink the stroke.

**End**
Added length to the end of the stroke. Negative value will shrink the stroke.

**Used Length**
Define what portion of the stroke is used to calculate the direction of the extension.

### Curvature

Section anchor. ^rst-f4e5c08ea359e689

When enabled, the extension will follow the curvature of the stroke.

**Point Density**
Multiplied by Start/End for the total point count.

**Segment Influence**
Factor to determine how much the length of the individual segments
should influence the final computed curvature. Higher factors makes
small segments influence the overall curvature less.

**Filter Angle**
Ignore points on the stroke that deviate from their neighbors by more
than this angle when determining the extrapolation shape.

**Invert**
Invert the curvature of the stroke's extension.

### Random Offsets

Section anchor. ^rst-70d89d5226bfba91

**Random Offset Start/End**
Size of random length added to the start/end of each stroke.

**Random Noise Offset**
Smoothly offset each stroke's random value.

**Seed**
Number used to generate different noise patterns.

#### Randomize

Section anchor. ^rst-0909ef87623125df

Re-randomizes values over time.

**Step**
Number of frames before recalculate random values again.

### Influence Filters

Section anchor. ^rst-cd35fb9309b503f3

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/length.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/generate/length.html)
