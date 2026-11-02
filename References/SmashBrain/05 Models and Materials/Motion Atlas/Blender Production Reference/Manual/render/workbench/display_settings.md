---
title: "Viewport Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/workbench/display_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/display_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/display_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Viewport Display

Section anchor. ^rst-5788e2aea623418d

The Workbench engine does not work with shader trees. In various tabs of the Properties
are Viewport Display panels where settings can be adjusted that the Workbench engine uses.

Reference anchor: `properties-object-viewport-display`. ^rst-6b4201eff5020ebe

## Object

Section anchor. ^rst-165db5c553dfe60d

The Viewport Display panel in the Object Properties has several settings that
are used by the Workbench Engine.

**UI reference**
:Panel:     **Properties → Object → Viewport Display**
**Shadow**
When the *Shadow* in the [Options](options.md) is enabled
this object will cast a shadow.
**In Front**
When checked the object will be rendered in front of the other objects in the scene.
**Color**
The color to render the object in when object color needs to be rendered.
The alpha channel can be used to render the object transparent.

Reference anchor: `properties-material-viewport-display`. ^rst-cd2ca352c885390e

## Material

Section anchor. ^rst-ba9cd9ae6f46726d

The Viewport Display panel in the Material Properties has several settings that
are used by the Workbench Engine.

**UI reference**
:Panel:     **Properties → Material → Viewport Display**
**Color**
The color when rendering the material.
The alpha channel can be used to render the object transparent.
**Metallic**
Changes the amount of specular lighting. This is only available when
*Specular Lighting* in the [Options](options.md) is enabled.
**Roughness**
Changes the amount of roughness for specular lighting. This is only available when
*Specular Lighting* in the [Options](options.md) is enabled.

Reference anchor: `properties-world-viewport-display`. ^rst-ed7556c7a1c1cd8b

## World

Section anchor. ^rst-fe96b3234f638283

The Viewport Display panel in the World Properties has several settings that
are used by the Workbench Engine.

**UI reference**
:Panel:     **Properties → World → Viewport Display**
**Color**
The color of the world background. This color will be rendered
in the background of the scene.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/display_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/workbench/display_settings.html)
