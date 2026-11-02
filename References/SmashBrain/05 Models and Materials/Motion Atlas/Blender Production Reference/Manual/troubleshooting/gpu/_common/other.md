---
title: "Common Problems"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: troubleshooting/gpu/_common/other.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/gpu/_common/other.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/gpu/_common/other.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

:orphan:

# Common Problems

Section anchor. ^rst-84d0483e7bb8cd8e

## Unsupported Graphics Driver Error

Section anchor. ^rst-f2bb37eb0f471d3e

This means your graphics card and driver do not have the minimum required OpenGL 3.3 version needed by Blender.

Installing the latest version of the correct driver can help upgrade the OpenGL version, though some graphics cards
are simply too old to run the latest Blender. In such cases, using Blender 2.79 or earlier is the only option.
Starting with Blender 2.8 (which added EEVEE), there is less support for older graphics hardware.

## Crash on Startup

Section anchor. ^rst-18ea5786a8ba8f7e

Try running Blender from the [command line](../../../advanced/command_line/index.md), to see if any helpful error messages
are printed.

On Windows, graphics drivers can sometimes get corrupted or incorrectly replaced by Windows Update. In this case, it
can help to uninstall all graphics drivers (there may be multiple sets installed from Intel, AMD and NVIDIA) and
perform a clean installation with drivers from the manufacturer's website.

## Poor Performance

Section anchor. ^rst-a86ebf48a1f96d56

- Update your graphics drivers (see above).
- On laptops, make sure you are using a dedicated GPU (see above).
- Try lowering quality settings in **Preferences → System → Memory & Limits**.
- Try undoing settings in your graphics drivers, if you made any changes there.

## Render Errors

Section anchor. ^rst-aaa3fd770fd1accc

See [EEVEE](../../../render/eevee/limitations/index.md) and [Cycles](../../../render/cycles/gpu_rendering.md) documentation
respectively.

## Wrong Selection in 3D Viewport

Section anchor. ^rst-7e89e672207fecbf

See [Invalid Selection, Disable Anti-Aliasing](../../3d_view.md#^rst-b665ae165f97bc38).

## Virtual Machines

Section anchor. ^rst-618cae2fd642999c

Running Blender inside a virtual machine is known to have problems when OpenGL drawing calls are forwarded to the host
operating system.

To resolve this, configure the system to use PCI passthrough.

Some VM hosts may require turning on GPU paravirtualization. Some GPU vendors restrict this function to higher-priced
cards or models.

# Information

Section anchor. ^rst-77cb9ad76eb25909

To find out which graphics card and driver Blender is using, use **Help → Save System Info** inside
Blender. The OpenGL section will have information about your graphics card, vendor and driver version.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/gpu/_common/other.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/troubleshooting/gpu/_common/other.html)
