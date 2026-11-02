---
title: "Lighting"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/workbench/lighting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/lighting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/lighting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Lighting

Section anchor. ^rst-1d6fbd4c1cfe74f8

The Workbench engine does not use the lights of the scene.
The lighting conditions that will be used can be set in the Lighting panel.

**UI reference**
:Panel:     **Properties → Render → Lighting**
Reference anchor: `bpy.types.View3DShading.light`. ^rst-0d670ef24001b787

**:Flat:**
Objects are "shaded" in a flat color, without any highlights or shadows.

**:Studio:**
Use a predefined studio lighting setup, such as a key light
shining from the front and a rim light shining from the back.
Click the sphere to choose a different setup.

The studio lights can be configured in the [Preferences](../../editors/preferences/lights.md#^rst-527ae6725d497113).
By default, they follow the viewport camera around, but this can be changed:

**World Space Lighting**
Keep the lights fixed in place rather than following the viewport camera.
**Rotation**
The rotation of the lights on the Z axis.

Reference anchor: `render-workbench-matcap`. ^rst-c1c0dbfb780fe140

**:MatCap:**
Use a Material Capture, which is an image with texturing, lighting
and even reflections baked into it. Objects are shaded by
simply picking colors from this image based on the direction of
the normal in relation to the camera.

Click the sphere to choose a different MatCap,
or the double arrow button to flip it horizontally.

Custom MatCaps can be loaded in the [Preferences](../../editors/preferences/lights.md#^rst-47075c84850709f3).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/lighting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/workbench/lighting.html)
