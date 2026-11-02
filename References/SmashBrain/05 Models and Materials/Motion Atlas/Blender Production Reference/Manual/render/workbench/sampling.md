---
title: "Sampling"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/workbench/sampling.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/sampling.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/sampling.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.SceneDisplay.render_aa`. ^rst-89abfc65ad364dfd

Reference anchor: `bpy.types.SceneDisplay.viewport_aa`. ^rst-1baa8389c48fe754

# Sampling

Section anchor. ^rst-59889e0dabbe75d5

The quality of the renders can be adjusted by changing the [Anti-Aliasing](../../glossary/index.md#^rst-405bd1c1aae40c90) method.
A different one can be selected for the 3D Viewport, viewport rendering and
for final rendering.

The setting for the 3D Viewport is a user preference to specify the anti-aliasing method
that runs best on the used system. The setting for viewport rendering
and final rendering is saved per scene.

**UI reference**
:Panel:     **Render → Sampling**
**Preferences → Viewport**

**No Anti-Aliasing**
With this option selected no anti-aliasing will be applied.

**Single Pass Anti-Aliasing**
Scene will be rendered with a post-process anti-aliasing pass.

**Multisample**
The scene will be rendered multiple times with a slight offset.
The anti-aliasing will be gathered from the multiple renders.
The number of samples are predefined so it uses the best distribution of the samples.

5, 8, 11, 16, 32

**Tip**
Multisample anti-aliasing is well suited for rendering small details like hair.

*Progressive Viewport Rendering*

For the 3D Viewport, one sample is rendered at a time. When there are no changes
to the scene or viewport the next sample will be rendered.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/workbench/sampling.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/workbench/sampling.html)
