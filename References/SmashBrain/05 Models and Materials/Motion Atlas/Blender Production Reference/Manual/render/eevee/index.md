---
title: "EEVEE"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/index.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/index.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/index.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.SceneEEVEE`. ^rst-79796fabb3cf5d0e

# EEVEE

Section anchor. ^rst-803b22b86d1a7743

EEVEE is Blender's realtime render engine focused on speed and interactivity while achieving the
goal of rendering PBR (Physically Based Rendering) materials.
EEVEE can be used interactively in the 3D Viewport but also produce high quality final renders.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_eevee_introduction_viewport.png).
EEVEE in the 3D Viewport -- "Tiger" by Daniel Bystedt.

EEVEE materials are created using the same shader nodes as Cycles, making it easy to render existing
scenes. For Cycles users, this makes EEVEE work great for previewing materials in realtime.

EEVEE is based on rasterization and is not a path tracer.
Instead of computing each ray of light, rasterization determines what surface is visible from the camera.
It then estimates the way light interacts with these surfaces and materials using numerous algorithms.
While EEVEE is designed to use PBR (Physically Based Rendering) principles,
it is not perfect and Cycles will always provide more physically accurate renders.
For these reasons, EEVEE has a set of [limitations](limitations/index.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_eevee_introduction_final-render.png).
EEVEE final render -- "Temple" by Dominik Graf.

**Contents**
> Contents option: :titlesonly:
> Contents option: :maxdepth: 2
- [Render Settings](render_settings/index.md)
- [Scene Settings](scene_settings.md)
- [World Settings](world_settings.md)
- [Object Settings](object_settings/index.md)
- [Materials](material_settings.md)
- [Light Settings](light_settings.md)
- [Light Probes](light_probes/index.md)
- [Limitations](limitations/index.md)

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/index.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/index.html)
