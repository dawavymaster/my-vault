---
title: "Texture Mapping Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/edit/texture_mapping.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/edit/texture_mapping.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/edit/texture_mapping.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Texture Mapping Modifier
Reference anchor: `bpy.types.GreasePencilTextureModifier`. ^rst-02645ee0a258e257

# Texture Mapping Modifier

Section anchor. ^rst-3a43590a3317568a

The *Texture Mapping* Modifier change the strokes texture UV position.

## Options

Section anchor. ^rst-aae30a6bdce6daef

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_texture-mapping_panel.png).
> Figure option: :align: center
Texture Mapping.

**Mode**
The texture transformation will be applied to the stroke/fill or stroke UVs.

**:Stroke:**
**Stroke Fit Method**
Selects the texture fitting method.

- :Constant Length: The texture keep a consistent length along the strokes.
- :Stroke Length: The texture is normalized to fit the stroke length.

**UV Offset**
Moves the texture along the strokes.

**Rotation**
Rotates the points of the strokes.

**Note**
The *Rotation* option is limited to a range of -90 to 90 degrees.

**Scale**
Factor for the texture scale.

**:Fill:**
**Fill Rotation**
Sets the texture angle.

**Offset**
Moves the texture origin.

X, Y

**Scale**
Factor for the texture scale.

### Influence

Section anchor. ^rst-fc8c1df718134d5c

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

## Example

Section anchor. ^rst-f1fa2e31a387e610

**Table: Opacity Factor samples. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_texture-mapping_1.png).
> Figure option: :width: 200px
Rotation: 0°.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_texture-mapping_2.png).
> Figure option: :width: 200px
Rotation: 45°.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_color_texture-mapping_3.png).
> Figure option: :width: 200px
Rotation: 90°.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/edit/texture_mapping.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/edit/texture_mapping.html)
