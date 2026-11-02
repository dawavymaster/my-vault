---
title: "Troubleshooting Linux -- NVIDIA"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: troubleshooting/gpu/linux/nvidia.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/gpu/linux/nvidia.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/gpu/linux/nvidia.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Troubleshooting Linux -- NVIDIA

Section anchor. ^rst-581e71b4fdac8a80

> **Included source material:** [Drivers](../_common/introduction.md). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.
> Include option: :start-line: 1
On Linux, graphics drivers are usually installed as a package by your Linux distribution. Installing the latest
drivers is typically done by upgrading packages or the distribution as a whole. Some distributions provide multiple
packages for multiple drivers versions, giving you the choice to install newer versions.

For NVIDIA, there are open source (Nouveau) and closed source (by NVIDIA) graphics drivers. Blender functions best
with the closed source drivers as they are more optimized and complete. Linux graphics drivers can be downloaded from
NVIDIA's website, however in most cases the ones from your Linux distribution are fine and make things easier.
Manually downloading drivers is mostly useful to get the very latest version, for example for a GPU that was only
recently released.

Note, drivers before 550 do not support Vulkan!

[NVIDIA Website ](https://www.nvidia.com/en-us/drivers/)

> **Included source material:** [Laptops](../_common/laptops.md). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.
> Include option: :start-line: 1
> **Included source material:** [Common Problems](../_common/other.md). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.
> Include option: :start-line: 1

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/gpu/linux/nvidia.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/troubleshooting/gpu/linux/nvidia.html)
