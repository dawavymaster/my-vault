---
title: "Curves"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/render_settings/hair.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/hair.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/hair.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Curves

Section anchor. ^rst-340e3629430df479

**UI reference**
:Panel:     **Render → Curves**
These are global settings that apply to all instances of particle hair systems.
The resolution of the strands is controlled by the step values in particle settings.
Each hair system uses the material identified in the particle settings.

Reference anchor: `bpy.types.CyclesCurveRenderSettings.shape`. ^rst-c4ed750b65e887f1

**Shape**
Controls how curves (such as hair strands) are represented during rendering.
Different methods balance speed and accuracy,
depending on whether the curves are viewed up close or in the distance.

**:Rounded Ribbons:**
Render curves as flat ribbon with rounded normals, for fast rendering.
Curves are subdivided with a fixed number of specified subdivisions.

Reference anchor: `bpy.types.CyclesCurveRenderSettings.subdivisions`. ^rst-80d5bf2571d1f743

**Curve Subdivisions**
Number of subdivisions used in cardinal curve intersection (power of 2).

**:3D Curves:**
Render curves as circular 3D geometry, for accurate results when viewing curves close up.
Curves are automatically subdivided until the curve is smooth.

**:Linear 3D Curves:**
Render curves as 3D circular geometry with linear interpolation between control points.
This is faster than full 3D curves but less smooth, and may show visible corners at low resolutions.

This is an optimization to take advantage of hardware accelerated curve intersection on GPUs.
Results will not look exactly the same on different CPU and GPU devices, so this is not
suitable for multi device rendering or render farms with mixed hardware.

## Viewport Display

Section anchor. ^rst-42368b2ff4f3b8d3

These settings control the curve rendering settings used when the 3D viewport is set to
[Material Preview](../../../editors/3dview/display/shading.md#^rst-ea7f49a96520f10d)

> **Included source material:** [Curves](../../eevee/render_settings/curves.md). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.
> Include option: :start-after: .. --- copy below this line ---

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/hair.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/render_settings/hair.html)
