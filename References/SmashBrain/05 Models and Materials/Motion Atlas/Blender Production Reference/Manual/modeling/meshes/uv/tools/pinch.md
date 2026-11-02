---
title: "Pinch"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/uv/tools/pinch.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/tools/pinch.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/tools/pinch.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Pinch

Section anchor. ^rst-f7f53755bf9086d0

**UI reference**
:Mode:      Edit Mode
:Tool:      **Toolbar → Pinch**
The Pinch tool moves UVs toward the brush's center.
The pinch tool can be inverted by pressing **Ctrl-LMB**.

## Tool Settings

Section anchor. ^rst-c629453816c1ead8

**Size**
This option controls the radius of the brush, measured in pixels.
**F** allows you to change the brush size interactively by dragging the mouse and then **LMB**.
Typing a number then enter while using **F** allows you to enter the size numerically.

**Strength**
Controls how much each application of the brush affects the UVs.
You can change the brush strength interactively by pressing **Shift-F**
in the 3D Viewport and then moving the brush and then **LMB**.
You can enter the size numerically also while in **Shift-F** sizing.

**Falloff**
The Falloff allows you to control the *Strength* falloff of the brush.
The falloff is mapped from the center of the brush (left part of the curve)
towards its borders (right part of the curve).
Changing the shape of the curve will make the brush softer or harder.
Read more about using the [ui-curve-widget](../../../../interface/controls/templates/curve.md#^rst-ead66f21540f0584).

**Curve Preset**
**:Custom:**
You can choose how the strength of the falloff is determined from the center of the brush
to the borders by manually manipulating the control points within the curve widget.
There are also a couple of preset custom curves displayed at the bottom of the curve widget
that can be used on their own or as a starting point for tweaking.

**Table: Custom Preset types. — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_custom-smooth.png).
Smooth.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_custom-sphere.png).
Sphere.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_custom-root.png).
Root.

**Row 2**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_custom-sharp.png).
Sharp.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_custom-linear.png).
Linear.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_brush_falloff_custom-constant.png).
Constant.

**:Smooth:**
The center strength, the border strength, and the falloff transition between them are evenly distributed.
**:Smoother:**
Similar to *Smooth* but produces a wider center point of the brush before tapering off.
**:Sphere:**
The strength of the brush is predominately at its strongest point
with a steep falloff near the border of the brush.
**:Root:**
Similar to a Sphere but the center is a more concentrated point.
**:Sharp:**
The center of the brush is the strongest point
then exponentially tapers off to a lower strength, creating a fine point.
**:Linear:**
With the center being the strongest,
the strength will consistently weaken as it reaches the border of the brush.
**:Sharper:**
Similar to *Sharp* but the center point is more condensed.
**:Inverse Square:**
A hybrid between *Smooth* and *Sphere*.
**:Constant:**
The strength of the brush remains unified across the entire brush.
This will create a sharp edge at the border of the brush.

**Options**
**Lock Borders**
Locks the boundary of UV islands from being affected by the brush.
This is useful to preserve the shape of UV islands.
**Sculpt All Islands**
To edit all islands and not only the island nearest to the brush center
when the sculpt stroke was started.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/uv/tools/pinch.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/uv/tools/pinch.html)
