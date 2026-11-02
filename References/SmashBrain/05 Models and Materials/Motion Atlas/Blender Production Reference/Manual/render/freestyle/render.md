---
title: "Render Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/render.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/render.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/render.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Render Properties

Section anchor. ^rst-5a71548b7f50c016

**UI reference**
:Panel:     **Properties → Render → Freestyle**
Freestyle can be activated with the checkbox in the header of the Freestyle panel in the *Render* tab.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_render_freestyle-panel.png).
> Figure option: :align: center
> Figure option: :width: 50%
Freestyle Render Properties.

Reference anchor: `bpy.types.RenderSettings.line_thickness_mode`. ^rst-a6a3a18b314f81ea

**Line Thickness Mode**
There are two different modes for defining the base line thickness:

**:Absolute:**
The line thickness is given by a user-specified number of pixels.
**:Relative:**
The unit line thickness is scaled by the proportion of the present vertical image resolution to 480 pixels.
For instance, the "unit line thickness" is 1.0 when the image height set to 480px, 1.5 with 720px
and 2.0 with 960px.

Reference anchor: `bpy.types.RenderSettings.line_thickness`. ^rst-5325e585ae13d70a

**Line Thickness**
Line thickness to use for rendering (only for *Absolute* line thickness).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/render.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/render.html)
