---
title: "Render Engines"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/render_engines.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/render_engines.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/render_engines.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `bpy.types.RenderSettings.engine`. ^rst-118ea6a0bc188ba9

# Render Engines

Section anchor. ^rst-74dcb2871dab1d93

Blender includes multiple render engines, each designed for different workflows
and levels of visual fidelity.

Choosing the appropriate engine depends on the project requirements,
such as realism, performance, and interactivity.

## Overview

Section anchor. ^rst-af7ebc611cc41fdb

Blender provides the following render engines:

**Contents**
> Contents option: :maxdepth: 1
> Contents option: :class: toc-list
- [EEVEE](eevee/index.md)
- [Cycles](cycles/index.md)
- [Workbench](workbench/index.md)
Each engine uses a different rendering approach and is optimized for specific tasks.

More renderers from third-party developers are available as
[add-ons](../editors/preferences/extensions.md).
Each renderer has its own render settings to control render quality and performance.

## Choosing a Render Engine

Section anchor. ^rst-baf2322acf225add

The active render engine can be selected in the [Render Properties](render_engines.md#^rst-118ea6a0bc188ba9).

Consider the following when choosing an engine:

- **Realism vs Performance**:
Cycles provides physically accurate rendering, while Eevee prioritizes real-time performance.

- **Viewport Interactivity**:
Eevee and Workbench are faster for interactive workflows.

- **Final Output vs Preview**:
Cycles is typically used for final renders, while Eevee or Workbench may be used during setup.

## Engine Comparison

Section anchor. ^rst-b6dcb720584f1892

**Table — structured rows**
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Engine
**Column 2:**
Type
**Column 3:**
Strengths
**Column 4:**
Typical Use Cases

**Row 2**
**Column 1:**
Eevee
**Column 2:**
Real-time rasterization
**Column 3:**
Fast, interactive, supports many modern effects
**Column 4:**
Animation, previews, stylized rendering, real-time workflows

**Row 3**
**Column 1:**
Cycles
**Column 2:**
Path tracing
**Column 3:**
Physically accurate lighting, realistic materials and shadows
**Column 4:**
Final renders, photorealism, VFX

**Row 4**
**Column 1:**
Workbench
**Column 2:**
Basic rasterization
**Column 3:**
Very fast, simple shading options
**Column 4:**
Modeling, layout, technical previews

## Switching Engines

Section anchor. ^rst-144f056b5ef24734

Switching render engines may change available settings, materials,
and rendering behavior.

- Some features are engine-specific.
- Materials may appear differently between engines.
- Certain nodes or effects may only be supported in specific engines.

It is recommended to choose a render engine early in production
to avoid workflow inconsistencies.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/render_engines.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/render_engines.html)
