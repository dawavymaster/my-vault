---
title: "Linux Windowing Environment"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: getting_started/installing/linux_windowing_environment.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux_windowing_environment.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux_windowing_environment.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

:orphan:

Reference anchor: `linux-windowing-environment`. ^rst-6e8029b4bb5ed78a

# Linux Windowing Environment

Section anchor. ^rst-488af1866b707e87

On Linux Blender supports both X11 and Wayland for official releases.

When Wayland is detected, it is the preferred system, otherwise X11 will be used.

**Hint**
The current Windowing Environment is listed in **Topbar → Blender → About Blender**.

## X11

Section anchor. ^rst-8076578685b6b67c

This is the windowing environment that has historically been used most widely on Linux & Unix systems.

There are no near-term plans to deprecate or remove X11 support.

## Wayland

Section anchor. ^rst-9e0b65f0b78aabd9

Support for Wayland is a more recent addition, so there may be configurations that have not been tested yet. Please
[report a bug](../../troubleshooting/report_bug.md) if you experience problems.

Blender has been tested with Gnome-Shell (mutter), KDE (plasma) & SWAY (wlroots) based compositors.

### Troubleshooting

Section anchor. ^rst-f6208a5b859ccfaf

Detailed Wayland output can help to track down problems. Launch Blender from the
[command-line](../../advanced/command_line/launch/linux.md) with additional arguments:

**Blender's Wayland Logging**
> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux_windowing_environment.rst#L42).

**Wayland Built-In Logging**
> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux_windowing_environment.rst#L47).

**Disable Wayland (forcing X11)**
> **Import omission — code-or-literal-block.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux_windowing_environment.rst#L52).

### Environment Variables

Section anchor. ^rst-288464688274dd13

**`XCURSOR_THEME`**
The cursor theme to use (must refer to a locally installed cursor).

**`XCURSOR_SIZE`**
The cursor size, defaults to 28, you may wish to increase the size on Hi-DPI displays.

### Known Limitations

Section anchor. ^rst-b8bab872cc1b0c65

**Gnome Shell's Fractional Scaling (before version 44)**
Versions of Gnome-Shell prior to 44 don't fully support fractional scaling.

Using fractional under older versions of Gnome-Shell may result in glitches such as a [small cursor size ](https://projects.blender.org/blender/blender/issues/105895).

**NVIDIA GPU**
Currently NVIDIA drivers don't fully support features needed for Wayland. Graphical glitches and flickering are
common problems. In some cases, there can be [crashes on startup ](https://projects.blender.org/blender/blender/issues/103999). This is not specific to Blender, so NVIDIA users
may want to use X11 until driver support improves.

----

## Feature Comparison

Section anchor. ^rst-60c3776564cfa95d

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux_windowing_environment.rst#L88).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux_windowing_environment.rst#L90).

**Table — structured rows**
Table option: :header-rows: 1
Table option: :class: valign
Table option: :widths: 30 5 5 60
**Row 1**
**Column 1:**
Feature
**Column 2:**
X11
**Column 3:**
Wayland
**Column 4:**
Notes
**Row 2**
**Column 1:**
Smooth Scroll
**Column 2:**
✗
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
| Smooth scrolling with track-pads.
**Row 3**
**Column 1:**
Multi-Touch Gestures
**Column 2:**
✗
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
| Track-pad and tablet support for
| pinch to zoom, pan and orbit.
**Row 4**
**Column 1:**
Reliable Cursor Warping
**Column 2:**
✗ <sup>*1</sup>
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
| Cursor warping is used while transforming
| and orbiting the viewport for e.g.
**Row 5**
**Column 1:**
Window Positioning
**Column 2:**
[unresolved substitution: tick; see source]
**Column 3:**
✗ <sup>*2</sup>
**Column 4:**
| Needed for dragging between windows and
| restoring window positions on file load.

Other features which both systems support such as Hi-DPI, 3D-mouse, tablet input, ... etc.
have been left out of this list.

| <sup>*1</sup> In X11 fast cursor motion may exit the window bounds while the cursor is grabbed (transforming for e.g.).
**| <sup>*2</sup> Wayland doesn't support setting the window position, as this is a design decision it's unlikely to be**
supported (see issues for [position ](https://projects.blender.org/blender/blender/issues/98928)).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/getting_started/installing/linux_windowing_environment.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/getting_started/installing/linux_windowing_environment.html)
