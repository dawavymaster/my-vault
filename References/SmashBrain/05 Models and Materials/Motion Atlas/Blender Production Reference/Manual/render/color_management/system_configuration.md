---
title: "System Configuration"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/color_management/system_configuration.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/system_configuration.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/system_configuration.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# System Configuration

Section anchor. ^rst-43ce7b32ad4111fc

## Blender Settings

Section anchor. ^rst-5c3dbb3515a77a07

By default, Blender integrates with automatic color management in operating
systems and saves images and videos with color space metadata. This means
that usually, images viewed and saved in Blender look the same when opened in
video players and browsers on the same computer.

Traditionally, VFX software has relied on more manual configuration for
color management. This gives more control, but is also less likely to do the
right thing by default. To use more traditional manual configuration Blender,
turn off display emulation.

Reference anchor: `bpy.types.ColorManagedDisplaySettings.emulation`. ^rst-98c46b717b636d40

### Display Emulation

Section anchor. ^rst-7d8e97c631e95678

**:Automatic:**
Display images consistent with most other applications, to preview images and video
for export.

The choice of display in Blender specifies the target display color space for
rendered images and video files, or game assets to export. Colors will be clipped
to the gamut and HDR range of the chosen target display.

For example, if you have a P3 HDR monitor, you can preview what the image will
look like when saved as sRGB, Display P3 or HDR by switching the display.

**:Off:**
Directly output image as produced by OpenColorIO. For accurate results, this requires
the choice of display in Blender to match the system configuration and actual display
device. A mismatch will give inaccurate results.

Emulation is not supported with older [OpenColorIO configurations](opencolorio.md#^rst-d00792367982dbd6).

Reference anchor: `color-management-system-configuration`. ^rst-ac10c088b1d80458

## Enabling Wide Gamut and HDR

Section anchor. ^rst-f3f37600db86febb

For viewing wide gamut and HDR colors, a monitor with those capabilities is
required.

* macOS: Available on any Apple Silicon device.
* Linux: Use Wayland, and set the Vulkan backend in the Blender system preferences.
* Windows:

* For wide gamut, enable "Automatically manage color for apps" in the Windows
display settings.
* For HDR, enable "Use HDR" in the Windows display settings.
* Set the Vulkan backend in the Blender system preferences.

## Wide Gamut

Section anchor. ^rst-1191c759f1d018c8

On Windows and Linux, monitors are not always calibrated for accuracy by default.
For example, sRGB colors may be mapped to the P3 gamut of the monitor, which
makes all colors more vibrant at the cost of accuracy.

Enabling "Automatically manage color for apps" on Windows or using a good display
profile can correct for this. On macOS, the default configuration is already set
up for accurate color gamut.

## HDR & Tone Mapping

Section anchor. ^rst-5055235b76f82dcd

HLG and PQ standards support up to 1000 nits and 10000 nits respectively, but
physical monitors only have a limited range. When HDR colors in the video exceed
the limits of the display, video players apply tone mapping to bring the video
into the available range. Blender does not currently perform automatic HDR tone
mapping, and simply clips the colors.

HLG and PQ standards are defined in absolute nits. This makes sense in a controlled
cinema environment. On a computer monitor or TV, brightness can be adjusted.

In this context, the more important metric is the headroom above reference white.
This is how much brighter a color can be compared to an SDR white color.
In Blender, 100 nits is reference white. That means that an HDR view transform with
1000 nits requires 10x headroom to be displayed fully, before tone mapping or
clipping kicks in.

The available headroom changes with the display brightness. Increasing the brightness
decreases the amount of headroom. Lowering the brightness increases the headroom.

For accurate viewing conditions, HDR monitors can be calibrated to absolute nits.
On macOS, the "HDR Video" display preset locks display brightness to match the PQ
standard.

## Gamma Discrepancies

Section anchor. ^rst-e23e350ad6e4f546

Transfer functions exist to efficiently store and display colors with few bits.
Common transfer functions are sRGB, Gamma 2.2 and Gamma 2.4.

Ideally, encoding and decoding of images would always use matching transfer
functions. And this is how it works in many cases.

However, on computers there is a peculiar convention where images are
encoded as sRGB, while usually monitors decode with gamma 2.2. This depends
on the specific hardware, operating system and configuration, and it is not
true in general. But many images, games and websites have been created to be
viewed under these conditions.

As long as SDR content is both created and viewed on such computers, there is
no problem. However, when creating content for TV or cinema, or when creating
HDR content, what you see on your computer may not match your target.

Differences may be subtle unless you know what to look for. But if you need
accurate calibration, here are some hints to help you set things up.

### Manual Color Management

Section anchor. ^rst-e9d6b5ea8b41573f

Traditionally, for accurately viewing content for TV or cinema on a computer
there are a few solutions.

* Calibrate the monitor for sRGB, and keep using the default sRGB display in Blender.
* Keep the monitor at Gamma 2.2, and use a Gamma 2.2 display in Blender with a custom OpenColorIO configuration.
* Change both the monitor calibration and Blender display to Gamma 2.4.

All involve carefully matching the Blender color management display to the
monitor transfer function, so they cancel out exactly. This requires turning
off Display Emulation so the transfer function is used as-is.

### Automatic Color Management

Section anchor. ^rst-56a6c645609f7e02

Modern color management on operating systems does not simply pass on colors
directly from the application to the monitor. Rather both the application and
the monitor are matched to an absolute reference, and the operating system
performs the appropriate conversions.

Blender display emulation is designed to work with automatic color management.
To control the accuracy, it is then the operating system and monitor that must
be configured once with the appropriate transfer function.

### HDR

Section anchor. ^rst-80ffd4b8e056ac1c

HDR display requires automatic color management to be used. But enabling HDR
in the operating system settings often affects gamma for all applications.

* On Windows, enabling "Use HDR" makes the transfer functions cancel out. This
means HDR content is displayed accurately, and may also be helpful for viewing
SDR content for TV or cinema. But it changes the appearance of all applications
and images compared to many SDR monitors.
* On macOS, the default "XDR" display preset can display both SDR and HDR content.
However, for accurately viewing HDR content there is a "HDR Video" display preset.
Like HDR mode on Windows, this cancels out the transfer functions and changes the
appearance of all applications and images.
* On Linux, Wayland color management supports displaying both SDR and HDR content
similar to macOS. Because Wayland does not have a distinct HDR mode, Blender
automatically switches between sRGB and gamma 2.2 image encoding depending on
whether an SDR or HDR display was chosen. This way both can be accurate with the
same system configuration.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/color_management/system_configuration.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/color_management/system_configuration.html)
