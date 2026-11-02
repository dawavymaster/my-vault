---
title: "Offset Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/deform/offset.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/offset.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/offset.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Offset Modifier
Reference anchor: `bpy.types.GreasePencilOffsetModifier`. ^rst-6495b4e3a206f0d1

# Offset Modifier

Section anchor. ^rst-a632bd6141c1ce89

The *Offset* Modifier changes the strokes location, rotation or scale
starting from the object origin.

## Options

Section anchor. ^rst-616c905428bb9eb8

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_deform_offset_panel.png).
> Figure option: :align: right
Offset Modifier.

### General

Section anchor. ^rst-4ca8419d5dcce407

**Location X, Y, Z**
Sets strokes location offset from its object origin.

**Rotation X, Y, Z**
Sets strokes rotation.

**Scale X, Y, Z**
Sets strokes scale.

### Advanced

Section anchor. ^rst-5f822a046d4add76

**Mode**
- :Random: Add random values to the individual strokes offset.
- :Layer: Offset by layers.
- :Stroke: Offset by strokes (based on the stroke draw order).
- :Material: Offset by Materials.

**Offset X, Y, Z**
Sets individual element location offset.

**Rotation X, Y, Z**
Sets individual element rotation.

**Scale X, Y, Z**
Sets individual element scale.

**Uniform Scale (Random mode)**
Use the same random *Seed* for each scale axis in the strokes for a uniform scale.

**Seed (Random mode)**
[Seed](../../../glossary/index.md#^rst-02891a3c4b9eeaf5) used by the pseudo-random number generator.

**Layer/Stroke/Material Step (For Layer, Stroke and Material mode)**
The number of elements to be grouped and offset together.

**Offset (For Layer, Stroke and Material mode)**
Offset the element starting point.

### Influence

Section anchor. ^rst-388ad34b98bfdd9b

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/offset.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/deform/offset.html)
