---
title: "Lattice Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/deform/lattice.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/lattice.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/lattice.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Lattice Modifier
Reference anchor: `bpy.types.GreasePencilLatticeModifier`. ^rst-1c9bbc2e71421c64

# Lattice Modifier

Section anchor. ^rst-498c3e0b3cba5aca

The Lattice modifier deforms the base object according to
the shape of a [Lattice](../../../animation/lattice.md) object.

**Tip**
A Lattice Modifier can quickly be added to selected objects by selecting them all,
then selecting the lattice object last and pressing **Ctrl-P** and choosing *Lattice Deform*.
This will both add Lattice Modifiers to the selected objects and parent them to the lattice.

**See also**
This documentation refers to the Lattice Modifier specific to the Grease Pencil object.
For uses with other object types refer to the general [Lattice Modifier](../../../modeling/modifiers/deform/lattice.md).

## Options

Section anchor. ^rst-413baf9edf874905

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_deform_lattice_panel.png).
> Figure option: :align: right
Lattice Modifier.

**Object**
The [Lattice](../../../animation/lattice.md) object with which to deform the base object.

**Strength**
A factor to control blending between original and deformed points positions.

### Influence

Section anchor. ^rst-9d4d97699575bca1

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

## Example

Section anchor. ^rst-a37ba6ac016c5cef

**Table: Lattice modifier example. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_deform_lattice_original.png).
> Figure option: :width: 320px
Original model.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_deform_lattice_edit.png).
> Figure option: :width: 320px
After lattice editing.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/deform/lattice.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/deform/lattice.html)
