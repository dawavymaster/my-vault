---
title: "Options"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/workbench/options.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/options.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/options.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Options

Section anchor. ^rst-40abafc00f592c5a

**UI reference**
:Menu:      **Properties → Render → Options** panel.
**Backface Culling**
Use backface culling to hide backsides of faces.

**X-Ray**
Render the scene transparent. With the slider you can control how
transparent the scene should appear.

**Shadow**
Renders a sharp shadow in the scene.

**Darkness**
Defines how dark the shadow should be rendered. This slider can be adjusted
between 0 (shadow not visible) and 1 (shadow is black).

**Light Direction**
Controls the direction of the light source that casts the shadows.

**Shadow Shift**
Controls the Shadow termination angle. It can be used to limit self shadowing artifacts.

**Shadow Focus**
Controls the falloff near the edge of the shadow.

**Depth of Field**
Use the Depth of Field settings of the active camera in the viewport.
Only visible when looking through the camera.

The settings are located on **Properties → Camera → Depth of Field** panel.

**Outline**
Render the outline of objects in the viewport. The color of the outline can be adjusted.

**Specular Highlighting**
Render specular highlights.

**Note**
Only available when Lighting is set to *Studio* lighting or when a MatCap
has been selected that contains a specular pass.

**Cavity**
Highlight ridges and valleys in the scene geometry.

**Type**
How to calculate cavities.

- :World: More precise but is slower to calculate.
- :Screen: Fast but does not take the size of the ridges and valleys into account.
- :Both: Use both methods.

**Ridge**
Control the visibility of ridges.

**Valley**
Control the visibility of valleys.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/options.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/workbench/options.html)
