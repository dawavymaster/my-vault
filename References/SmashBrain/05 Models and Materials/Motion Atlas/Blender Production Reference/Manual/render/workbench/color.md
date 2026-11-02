---
title: "Object Color"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/workbench/color.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/color.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/color.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.View3DShading.color_type`. ^rst-f5f75be6d34b3147

# Object Color

Section anchor. ^rst-f292c6bf874a67fa

The colors that the Workbench uses to render objects can be changed.

**UI reference**
:Panel:     **Render → Object Color**
**:Material:**
Use the color that can be set per material
in the Viewport Display [properties-material-viewport-display](display_settings.md#^rst-cd2ca352c885390e) panel.
**:Object:**
Use the color that can be set per object
in the Viewport Display [properties-object-viewport-display](display_settings.md#^rst-6b4201eff5020ebe) panel.
**:Random:**
A random color will be selected for every object in the scene.
**:Attribute:**
Display the active [Color Attribute](../../modeling/meshes/properties/object_data.md#^rst-904ff75ba84da61f)
of an object. When an object has no active Color Attribute it will be rendered in the color set
in the Viewport Display [properties-object-viewport-display](display_settings.md#^rst-6b4201eff5020ebe) panel.
**:Texture:**
Show the texture from the active [Image Texture Node](../shader_nodes/textures/image.md)
using the active UV map. If there is no active texture, the object will be
rendered with the settings in the [properties-material-viewport-display](display_settings.md#^rst-cd2ca352c885390e)'s
Viewport Display panel.
**:Custom:**
Render the whole scene using a single color. The color can be chosen.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/color.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/workbench/color.html)
