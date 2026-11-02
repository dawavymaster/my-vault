---
title: "Cycles and EEVEE Differences"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/utilities/repeat.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/repeat.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/repeat.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

> **Included source material:** [Repeat Zone](../../../modeling/geometry_nodes/utilities/repeat_zone.md). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.
> Include option: :start-after: .. --- copy below this line ---
> Include option: :end-before: .. --- copy until this line ---
# Cycles and EEVEE Differences

Section anchor. ^rst-70ee406138da251b

The number of iterations in *Cycles* must evaluate to a constant value. This means the number of iterations can't be
driven by [Input Nodes](../input/index.md) or [Texture Nodes](../textures/index.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/repeat-zone-dynamic-iterations-not-supported.png).
Error shown when *Cycles* is selected as the active *Render Engine*.

*EEVEE* doesn't have this limitation, so the number of iterations can be driven by any type of node.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/utilities/repeat.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/utilities/repeat.html)
