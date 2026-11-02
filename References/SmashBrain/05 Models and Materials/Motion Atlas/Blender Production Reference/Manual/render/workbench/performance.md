---
title: "Performance"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/workbench/performance.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/performance.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/performance.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Performance

Section anchor. ^rst-c45989dab8473193

**UI reference**
:Panel:     **Properties → Render → Performance**
**High Quality Normals**
Uses higher precision normals and tangents which can improve
visual quality for dense meshes with high frequency textures at the cost of memory.

**Anisotropic Filtering**
Quality of anisotropic filtering used when sampling textures at oblique viewing angles.

Higher values improve the sharpness of textures viewed at a grazing angle,
such as floors, roads, and other surfaces that extend into the distance.
Increasing the setting may have a small impact on performance.

- :Off: Turn off anisotropic filtering.
:2×: Use 2 samples for anisotropic filtering.
:4×: Use 4 samples for anisotropic filtering.
:8×: Use 8 samples for anisotropic filtering.
:16×: Use 16 samples for anisotropic filtering.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/performance.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/workbench/performance.html)
