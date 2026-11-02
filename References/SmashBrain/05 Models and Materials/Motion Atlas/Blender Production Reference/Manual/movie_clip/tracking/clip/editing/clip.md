---
title: "Clip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/tracking/clip/editing/clip.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/clip.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/clip.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Clip

Section anchor. ^rst-4fe8bb0b07760ff6

Reference anchor: `bpy.ops.clip.open`. ^rst-b83a4a4c74121232

## Open Clip

Section anchor. ^rst-74202f374ba8452f

**UI reference**
:Mode:      All modes
:Menu:      **Clip → Open Clip**
:Shortcut:  **Alt-O**
**Todo: Add this information.**
Reference anchor: `bpy.ops.clip.set_scene_frames`. ^rst-683d0b35b389ec81

## Set Scene Frames

Section anchor. ^rst-41b75634e2486255

**UI reference**
:Mode:      Tracking
:Menu:      **Clip → Set Scene Frames**
Sets end scene frame to match current clip duration.

Reference anchor: `bpy.ops.clip.prefetch`. ^rst-8fea6aaae2755623

## Prefetch

Section anchor. ^rst-0e0d3baca7abd8fd

**UI reference**
:Mode:      All modes
:Menu:      **Clip → Prefetch**
:Shortcut:  **P**
Fills cache with frames. As many frames as fits into cache are loaded from the drive.
This allows to fill in the cache as fast as possible when you really need to track something,
but this keeps CPU and drive bandwidth idle if you've got a Clip editor opened but not actually interacting with it.

Reference anchor: `bpy.ops.clip.reload`. ^rst-e66666ba4d32ff2b

## Reload Clip

Section anchor. ^rst-7f4cf6187f1d3ffb

**UI reference**
:Mode:      All modes
:Menu:      **Clip → Open Clip**
Force reload the currently loaded movie clip. Is mainly useful when the clip gets edited outside of Blender.

## Proxy

Section anchor. ^rst-c09467eaafc80af0

**Todo: Add this information.**
Reference anchor: `bpy.ops.clip.set_viewport_background`. ^rst-7f1793b1554f8d23

## Set as Background

Section anchor. ^rst-7087baaa671c94df

**UI reference**
:Mode:      Tracking
:Menu:      **Clip → Set as Background**
Sets the clip currently being edited as the camera background for all visible 3D Viewports.
If there is no visible 3D Viewports or the Clip Editor is open in full screen, nothing will happen.

Reference anchor: `bpy.ops.clip.setup_tracking_scene`. ^rst-230e4fd633beecb2

## Setup Tracking Scene

Section anchor. ^rst-8168cf506416b33a

**UI reference**
:Mode:      Tracking
:Menu:      **Clip → Setup Tracking Scene**
Automatically performs the common steps needed to prepare a scene for match moving and compositing.

This operator sets up a basic VFX workflow by:

- Creating reference objects for the floor and a test object (a cube) to verify the track.
- Creating and configuring a camera object that matches the tracked motion.
- Setting up a compositor node tree that combines the rendered 3D scene with the background footage.

The resulting setup provides a starting point for integrating 3D objects into real footage.

**Tip**
- Use the generated floor reference to align 3D objects to the ground plane of the footage.
- The test cube can be replaced or used to check that tracked motion matches correctly.
- The compositor setup can be customized further to include masks, color grading, or additional effects.

**Note**
This operator is intended as a convenience feature.
More complex VFX work may require building a custom compositor node setup or manually adjusting the scene.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/clip/editing/clip.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/tracking/clip/editing/clip.html)
