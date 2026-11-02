---
title: "Grease Pencil Materials"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/materials/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/materials/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/materials/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.MaterialGPencilStyle`. ^rst-5f5845b7a03e803f

# Grease Pencil Materials

Section anchor. ^rst-b33b4d07a3b92204

Grease Pencil objects are composed of strokes.
Each stroke can have a stroke (outline) component, a fill component, or both.
The appearance of these components is controlled by Grease Pencil materials.

Each stroke references a single material data-block.
Within that material, the *Stroke* and *Fill* components are defined separately.
This means that a stroke and its fill can share the same material,
but their visual properties are configured independently inside that material.

Materials define the base color, texture, and shading of both the stroke outline
and the filled area.

There is always only one active material in the list (the selected one).
When you draw, new strokes are created using the active material.

You can override the base material color using tools in
[Vertex Mode](../modes/vertex_paint/introduction.md)
or the Draw and Tint tool in Draw Mode.

The material remains linked to the strokes.
Any change made to a material will immediately affect all strokes using it.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_materials_introduction_sample.png).
Same stroke linked to different materials.

## Material Shader

Section anchor. ^rst-bdeff9d7e82e0bd6

Grease Pencil materials use a dedicated
[shader](properties.md)
to define the appearance of stroke outlines and fills.

The material contains two independent sections:

**Stroke**
Controls the appearance of the stroke (outline).
This affects line color, thickness shading behavior, and stroke textures.

**Fill**
Controls the appearance of enclosed areas.
Fill only affects regions defined by closed strokes
(where the start and end points connect).

Both components can be enabled or disabled independently
using the checkbox in each panel header.

**Note**
The Grease Pencil shader is not a standard BSDF shader.
It is configured in the Material Properties panel
and does not use the Shader Editor node system.

## Setting Up Materials

Section anchor. ^rst-b2fe11b1cc878083

**UI reference**
:Mode:      Drawing Mode
:Panel:     **Material → Material Slots**
:Shortcut:  **U**
Grease Pencil materials are created and managed in the
[Material properties](../../editors/properties_editor.md)
like other Blender materials.
See [Material assignment](../../render/materials/assignment.md) for general material usage.

The 3D Viewport can be set to Material Preview or Rendered shading
to preview materials interactively.

Grease Pencil materials are data-blocks that can be
[assigned](../../render/materials/assignment.md)
to one or more objects.
Different strokes within the same object can use different materials.

In Grease Pencil, the [brush](../modes/draw/brushes/index.md)
settings together with the selected material determine
the final visual appearance of strokes.

[Material slots](properties.md#^rst-0e60d8c5ef8028fc) provide additional controls
for managing and switching materials while drawing or editing strokes.

## [Properties](properties.md)

Section anchor. ^rst-f07d0ee16aafa364

**Contents**
> Contents option: :maxdepth: 2
> Contents option: :hidden:
- [Properties](properties.md)
### [Material Slots](properties.md#^rst-0e60d8c5ef8028fc)

Section anchor. ^rst-e3ed1c811b97e2b0

### [Surface](properties.md#^rst-4c5b00b0206049c2)

Section anchor. ^rst-c2daa6766bdcb13e

### [Settings](properties.md#^rst-42c0ef6ffc9b7df2)

Section anchor. ^rst-a8f372ea4859c53c

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/materials/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/materials/index.html)
