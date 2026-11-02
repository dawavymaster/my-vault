---
title: "3D Viewport"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: troubleshooting/3d_view.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/3d_view.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/3d_view.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# 3D Viewport

Section anchor. ^rst-46dee64675645979

## Rendering

Section anchor. ^rst-209931adba6bc4b6

Reference anchor: `troubleshooting-depth`. ^rst-45273419e5a3687d

### Depth Buffer Glitches

Section anchor. ^rst-1fef9629576b9c55

Sometimes when setting a large [clipping range](../editors/3dview/sidebar.md#^rst-00c2369efa58345b) will allow you to see both
near and far objects, but reduces the depth precision resulting in artifacts.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/troubleshooting_3d-view_graphics-z-fighting-none.png).
> Figure option: :width: 200px
Model with no clipping artifacts.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/troubleshooting_3d-view_graphics-z-fighting-example.png).
> Figure option: :width: 200px
Model with clipping artifacts.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/troubleshooting_3d-view_graphics-z-fighting-example-editmode.png).
> Figure option: :width: 200px
Mesh with artifacts in Edit Mode.

To avoid this:

- Increase the near clipping when working on large scenes.
- Decrease the far clipping when objects are not viewed at a distance.

When perspective is disabled only the far Clip End is used, very high values can still result in artifacts. This is
**not** specific to Blender, all graphics applications have these same limitations.

### Objects Invisible in Camera View

Section anchor. ^rst-026b2ee7f3f5f76a

If you have a large scene, viewing it through Camera View may not display all of the objects in the scene. One
possibility may be that the [clipping distance](../render/cameras.md#^rst-3d3048b14e943efa) of the camera is too low. The camera will only
show objects that fall within the clipping range.

## Performance

Section anchor. ^rst-2fbd21ff0b1dde27

### Slow Rendering

Section anchor. ^rst-55a7c326d024f09c

There are a couple of reasons why you may be experiencing a slow viewport.

**Old Hardware**
Sometimes your hardware, mainly your graphics card, may be too slow to keep up with your model.
**Upgrade Graphics Driver**
In some cases, slow selection is resolved by using updated drivers.

### Slow Selection

Section anchor. ^rst-5db8f5c912b3d593

Blender uses OpenGL for selection, some graphics card drivers are slow at performing this operation.

This becomes especially problematic on dense geometry.

Possible Solutions:

**GPU Depth Picking (Preferences)**
See **Preferences → Viewport → Selection**.

This option is enabled by default, disabling it may give a better performance at the cost of selection accuracy.
**Upgrade Graphics Driver**
In some cases, slow selection is resolved by using updated drivers. *It is generally good to use recent drivers
when using 3D software.*
**Select Centers (Workaround)**
In *Object Mode*, holding **Ctrl** while selecting uses the object center point. While this can be useful on its
own, it has the side effect of not relying on OpenGL selection.
**Change Display Mode (Workaround)**
Using *Wireframe* display mode can be used to more quickly select different objects.

**Note**
Obviously, the workarounds listed here are not long term solutions, but it is handy to know if you are stuck using
a system with poor OpenGL support.

Ultimately, if none of these options work out it may be worth upgrading your hardware.

Reference anchor: `troubleshooting-fps_limit`. ^rst-9027d80858c9519e

### Viewport Playback Frame Rate Limited

Section anchor. ^rst-53ce7f5b386a8099

Having the viewport playback clamped to a maximum of 60 FPS is typically caused by the VSync (vertical sync) setting
on your GPU, for higher frame rates you may have to disable VSync functionality.
This may be of limited use since frames rendered may be more than your GPU and monitor are able to display.

VSync is configured as part of your GPU driver options which vary depending on your system & GPU combination.

## Navigation

Section anchor. ^rst-317a4289edf90fa2

### Lost in Space

Section anchor. ^rst-6ae831343d711a13

When navigating your scene, you may accidentally navigate away from your scene and find yourself with a blank
viewport. There are two ways to fix this:

1. Select an object in the [Outliner](../editors/outliner/index.md), then zoom to that object with
    **View → Frame Selected** or **NumpadPeriod**.
1. Use **Home** to fit all objects into the 3D Viewport.

### Invisible Limit Zooming In

Section anchor. ^rst-7c69a727d76c294e

Sometimes, when navigating, you may be trying to zoom in but it seems that you have hit a limit to how far you can
zoom. This is because Blender uses a central point to orbit around.

In practice, this is good for modeling an object which you rotate many times to see it from all sides (like a potter
using a wheel). However, this makes it awkward to explore a scene or model an object from the 'inside', for example.

#### Solutions

Section anchor. ^rst-891578658c3396ec

- Use [View Dolly](../editors/3dview/navigate/navigation.md#^rst-14c301514bfddcef).
- Use [Walk/Fly Navigation](../editors/3dview/navigate/walk_fly.md#^rst-dfb50a324a3d29c3).
- Use [Auto Depth](../editors/preferences/navigation.md#^rst-bbba67c2c7734961) and [Zoom to Mouse Position](../editors/preferences/navigation.md#^rst-a82e966d0aec8172). These tools will make sure the distance is always the value under
the mouse cursor.
- Use [bpy.ops.view3d.zoom_border](../editors/3dview/navigate/navigation.md#^rst-ded072aa8db6802a) as it also resets the center point when zooming.
- Center the view around the mouse cursor **Alt-MMB**. This will take the position under the cursor and make it
your viewpoint center.
- Use an NDOF (N-Degrees of Freedom), also known as a 3D mouse, see [configuring peripherals](../getting_started/configuration/hardware.md#^rst-48230af4a5ebd4a6) for more information.

## Tools

Section anchor. ^rst-a1b221879b0afab4

Reference anchor: `troubleshooting-3dview-invalid-selection`. ^rst-b665ae165f97bc38

### Invalid Selection

Section anchor. ^rst-7906114fd0bfd624

There are times when selection fails under some configurations. Often, this is noticeable in mesh *Edit Mode*,
selecting vertices/edges/faces where random elements are selected.

Internally Blender uses [OpenGL](../glossary/index.md#^rst-fc0c607b65be5c2e) for selection, so the graphics card driver requires Blender to give it correct
results in the format it expects.

Possible Solutions:

**Disable [Multisampling](../glossary/index.md#^rst-c0fb75ed2c825990)**
This is by far the most common cause of selection issues.

There are known problems with some graphics cards when using multisampling.

You can disable this option by turning multisampling off in your graphics card driver options.

**Change Anti-Aliasing Sample Settings**
Depending on your OpenGL configuration, some specific sample settings may work while others fail.

Unfortunately finding a working configuration involves trial & error testing.
**Upgrade Graphics Driver**
As with any OpenGL-related issues, using recent drivers can resolve problems.

However, it should be noted that this is a fairly common problem and remains unresolved with many drivers.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/3d_view.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/troubleshooting/3d_view.html)
