---
title: "Render Settings"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/cycles/render_settings/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.CyclesRenderSettings`. ^rst-0ef9f8c109969279

# Render Settings

Section anchor. ^rst-87ef251a703cb844

**UI reference**
:Panel:     **Render**
Reference anchor: `bpy.types.CyclesRenderSettings.device`. ^rst-05e3cf2553c7e607

**Device**
Specifies the compute device used for rendering in Cycles.
The choice of device can significantly affect render performance, *GPU Compute* is often faster .

**:CPU:**
Render using the system's central processing unit. This mode is compatible with all Cycles features.
The number of CPU threads used can be changed in the
[Performance Properties](performance.md).
**:GPU Compute:**
Render using one or more graphics processing units (GPUs) through the compute backend
and devices selected in the [editors_preferences_cycles](../../../editors/preferences/system.md#^rst-a4c158734a712df0).
Depending on the backend, it may be possible to use both CPU and GPU devices simultaneously.

For more details, including setup instructions, device compatibility, and known limitations,
see [GPU Rendering](../gpu_rendering.md).

**Note**
GPU rendering may have limitations compared to CPU rendering, depending on the backend.

**See also**
[Denoising](sampling.md#^rst-246e178a27e4e4c2)
and [Compositing](../../eevee/render_settings/performance.md#^rst-bff77a8339578d2e) have their own device selection.

Reference anchor: `bpy.types.CyclesRenderSettings.shading_system`. ^rst-6d4c9a106bd6dd2f

**Open Shading Language**
Enables the use of [Open Shading Language](../osl/index.md) which allows custom shading using shader scripts.
When OSL is enabled, you can:

  - Use OSL shader nodes in materials using the [Script Node](../../shader_nodes/utilities/script.md).
  - Write custom shading logic that is not possible with built-in Cycles nodes.

Limitations:

  - OSL is supported only when rendering with the *CPU* or with the
[OptiX](../gpu_rendering.md#^rst-99d90c148f0ce7af) GPU Compute backend.
  - Rendering performance is typically slower than with built-in nodes due to shader compilation and interpretation.
  - Some features, such as baking and certain volume shaders, may not work with OSL.

**Contents**
> Contents option: :maxdepth: 2
- [Sampling](sampling.md)
- [Light Paths](light_paths.md)
- [Volumes](volumes.md)
- [Subdivision](subdivision.md)
- [Curves](hair.md)
- [Simplify](simplify.md)
- [Motion Blur](motion_blur.md)
- [Film](film.md)
- [Performance](performance.md)
- [Grease Pencil](grease_pencil.md)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/cycles/render_settings/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/cycles/render_settings/index.html)
