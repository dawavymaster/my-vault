---
title: "Troubleshooting Windows -- Intel"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: troubleshooting/gpu/windows/intel.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/gpu/windows/intel.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/gpu/windows/intel.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Troubleshooting Windows -- Intel

Section anchor. ^rst-b1390f171c27dc1b

> **Included source material:** [Drivers](../_common/introduction.md). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.
> Include option: :start-line: 1
On Windows, drivers are provided by the graphics card manufacturer (Intel). Windows Update automatically installs
graphics drivers, or your computer manufacturer may provide its own version of the graphics drivers.

However, these are not always the latest version or may have been corrupted in some way. We recommend always using
the official drivers.

[Download Latest Intel Drivers ](https://www.intel.com/content/www/us/en/support/products/80939/graphics.html)

> **Included source material:** [Laptops](../_common/laptops.md). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.
> Include option: :start-line: 1
## Compatibility

Section anchor. ^rst-427e0bea5e4d7135

In some cases, Blender may crash on startup. Running Blender in compatibility mode can help in fixing this issue. To
enable compatibility mode, **RMB** on the Blender executable and select **Properties → Compatibility** and enable **Run this program in compatibility mode**. Confirm the changes with *Apply*.

> **Included source material:** [Common Problems](../_common/other.md). Content remains in that linked source-shaped page; inclusion boundaries/options below are retained.
> Include option: :start-line: 1
## Legacy Intel HD 4000/5000

Section anchor. ^rst-1ec4c627edde7e83

When running on Intel 3rd, 4th or 5th gen iGPUs, the latest Intel driver will crash on startup. In order to start
Blender try to install a previous version of the driver. Drivers that are known to work are:

- 20.19.15.4835
- 20.19.15.4963
- 20.19.15.5063

Drivers that are known to fail are:

- 20.19.15.5126
- 20.19.15.5144
- 20.19.15.5166
- 20.19.15.5171

[Download older Intel Drivers ](https://www.intel.com/content/www/us/en/support/articles/000089377/graphics.html)

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/gpu/windows/intel.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/troubleshooting/gpu/windows/intel.html)
