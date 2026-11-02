---
title: "Mirror Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/generate/mirror.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/mirror.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/mirror.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Mirror Modifier
Reference anchor: `bpy.types.GreasePencilMirrorModifier`. ^rst-6caf49f766d191d0

# Mirror Modifier

Section anchor. ^rst-4c3ac4339b46904b

The *Mirror* modifier mirrors the strokes along its local X, Y and/or Z axes, across the [Object Origin](../../../glossary/index.md#^rst-66082f6ece3280b6).
It can also use another object as the mirror center, then use that object's local axes instead of its own.

**See also**
This documentation refers to the Mirror Modifier specific to the Grease Pencil object.
For uses with other object types refer to the general [Mirror Modifier](../../../modeling/modifiers/generate/mirror.md).

## Options

Section anchor. ^rst-d1f53f98dfb7a676

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_mirror_panel.png).
> Figure option: :align: right
The Mirror modifier.

**Axis**
The X, Y, Z axis along which to mirror, i.e. the axis perpendicular to the mirror plane of symmetry.

To understand how the axis applies to the mirror direction, if you were to mirror on the X axis,
the positive X values of the original stroke would become the negative X values on the mirrored side.

You can select more than one of these axes. And will then get more mirrored copies.
With one axis you get a single mirror, with two axes four mirrors, and with all three axes eight mirrors.

**Object**
A [ui-data-id](../../../interface/controls/templates/data_block.md#^rst-eb3d55a97429e6ec) to select an object (usually an empty),
which position and rotation will be used to define mirror planes
(instead of using the ones from the modified object).

### Influence

Section anchor. ^rst-0f871465a31650f9

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/mirror.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/generate/mirror.html)
