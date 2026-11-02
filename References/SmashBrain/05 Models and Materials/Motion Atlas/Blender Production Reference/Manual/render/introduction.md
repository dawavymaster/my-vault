---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Rendering is the process of turning a 3D scene into a 2D image.
Blender includes three render engines with different strengths:

- [EEVEE](eevee/index.md) is a physically based realtime renderer.
- [Cycles](cycles/index.md) is a physically based path tracer.
- [Workbench](workbench/index.md) is designed for layout, modeling and previews.

More renderers from third-party developers are available as
[add-ons](../editors/preferences/extensions.md).
Each renderer has its own render settings to control render quality and performance.

What the render looks like is defined by [cameras](cameras.md),
[lights](lights/index.md) and [materials](materials/index.md).
These are shared between EEVEE and Cycles, however some features are only supported in one or the other.

Renders can be split up into [layers and passes](layers/index.md), which can then
be [composited](../compositing/index.md) together for creative control, or to combine
with real footage. [Freestyle](freestyle/index.md) can be used to
add non-photorealistic line rendering.

Blender supports interactive 3D viewport rendering for all render engines, for quick iteration
on lighting and shading. Once this is done, the final quality image or animation can
be rendered and [output](output/index.md).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/introduction.html)
