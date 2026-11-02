---
title: "Limitations"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: compositing/limitations.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/limitations.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/limitations.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

Reference anchor: `limitations`. ^rst-d457d71a9f4665d3

# Limitations

Section anchor. ^rst-52361352f46f9961

## Hardware Limitations

Section anchor. ^rst-b544be835c1852a6

General hardware limitations apply when using the GPU compositor.
See also [Troubleshooting Graphics Hardware](../troubleshooting/gpu/index.md#^rst-56318a1d6a6985c8).

Blender uses the same GPU resources for the UI as well as for the GPU compositor.
This has a number of consequences, each of which is described in one of the following sections.

### Resolution

Section anchor. ^rst-6c8f8b8017d5bb9e

Images with resolution larger than 8k are not supported and are cropped/scaled.

### UI Freezes

Section anchor. ^rst-c121eb7127bf5a0e

Unlike rendering with Cycles, the UI might become irresponsive when using the GPU compositor for some slower GPUs.

### TDR on Windows

Section anchor. ^rst-c27223f4687e2881

Timeout Detection Recovery
([TDR ](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/timeout-detection-and-recovery))
resets the GPU driver if a GPU compositing task takes longer than the default 2 second limit.
This is especially common with older GPUs when using expensive nodes like
[Bokeh Blur](types/filter/blur/bokeh_blur.md#^rst-73cfb0e2d1fffa79) node.
To prevent unexpected resets, it is recommended to increase the TDR timeout.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/compositing/limitations.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/compositing/limitations.html)
