---
title: "View Layer Override"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/layers/override.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/override.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/override.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# View Layer Override

Section anchor. ^rst-58f8fa5f70d00803

**UI reference**
:Panel:     **Properties → View Layer → Override**
View Layer overrides allow selectively replacing certain scene-level settings for a specific view layer.
This is useful for rendering multiple versions of a scene, for example, with different materials, lighting,
or sampling settings, without modifying the original scene data.

Overrides are applied only when rendering the specific view layer and do not affect the scene globally.

Reference anchor: `bpy.types.ViewLayer.material_override`. ^rst-898b9afa33e190b4

**Material Override**
Replaces all materials used in the view layer with a single material.
This is often used for clay renders or lighting passes where the original material data is not needed.

**Tip**
Use a neutral diffuse material for previewing lighting or form without distractions from textures or shaders.

Reference anchor: `bpy.types.ViewLayer.world_override`. ^rst-c13e38e3f6a3897e

**World Override**
Replaces the scene's world settings (such as background color or HDRI lighting) for the current view layer.

This can be used to render different lighting conditions
or to isolate objects against a flat background for compositing.

Reference anchor: `bpy.types.ViewLayer.samples`. ^rst-edc6330aa402479f

**Samples**
Allows the view layer to use a different number of samples than the main scene.
This is controlled by the [Layer Samples](../cycles/render_settings/sampling.md#^rst-5a41e6d6b17b2864)
when using the Cycles renderer. When using EEVEE, the *Samples* override is always used.

Lowering the number of samples for background or utility passes can speed up render times,
while still using higher samples for beauty passes.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/layers/override.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/layers/override.html)
