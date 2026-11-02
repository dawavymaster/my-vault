---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/animation/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/animation/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/animation/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

## Animating with Grease Pencil

Section anchor. ^rst-73c4f3d321895e92

The main goal of Grease Pencil is to offer a 2D animation tool full immersed in a 3D environment.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_animation_introduction_example.png).
Sample animation showing Grease Pencil object keyframes in the Dope Sheet with onion skinning enabled.

In Blender, Grease Pencil objects can be animated in many ways:

**Moving as a whole object**
Changing their position, orientation or size in time;

**Drawing frame by frame**
Drawing one frame at a time (traditional animation).

**Deforming them**
Animating their points;

**Inherited animation**
Causing the object to move based on the movement of another object
(e.g. its parent, hook, armature, etc.). Useful for cut-out animation for example.

For a complete overview of animation in Blender please refer to
the [Animation & Rigging](../../animation/index.md) chapter.

## 2D Traditional Animation

Section anchor. ^rst-0c05b2a576506012

### Keyframes

Section anchor. ^rst-f17c18d5ad943993

Traditional animation in Grease Pencil is achieved with the use of
[keyframes](../../animation/keyframes/introduction.md)
that hold the strokes information at a particular frame or frame range.

With [Auto keyframe](../../animation/animation_editors.md#^rst-031ea3799e35cbd1) activated,
every time you create a stroke in Grease Pencil object Draw Mode
a new keyframe is added at the current frame on the active channel.
With Auto keyframe deactivated, you will have to add manually
a new keyframe or your new strokes will be added on the active keyframe.

See [Keyframe Editing](../../animation/keyframes/editing.md) for more information.

**Note**
The channels in the Dope Sheet correspond to the active 2D layer of the Grease Pencil object.

Grease Pencil has its own mode in the Dope Sheet to work with keyframes.
See Grease Pencil mode in the [Dope Sheet](../../editors/dope_sheet/modes/grease_pencil.md)
section for more information.
There are also several tools on the Stroke menu to work with keyframes and strokes.
See [Animation tools](tools.md) for more information.

### Onion Skinning

Section anchor. ^rst-e9758b4a4b677464

One key element in traditional animation is the use of onion skinning.
Grease Pencil offers a lot of flexibility and options for this tool.
See [Onion Skinning](../properties/onion_skinning.md) for more information.

## Animation Options

Section anchor. ^rst-e5fd405e215c49b6

### Draw Mode

Section anchor. ^rst-2710d98b7c382e5e

In Draw Mode there are three options related to the animation workflow that you can use.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_animation_introduction_drawing-options.png).
General drawing/animation options.

**Add Weight Data**
When enabled, new strokes weight data is added according to the current vertex group and weights.
If there is no vertex group selected, no weight data is added.

This is useful for example in cut-out animation for adding new drawing
on the same vertex group without the need to creating it afterwards.

See [Weight Paint Mode](../modes/weight_paint/introduction.md) for more information.

**Additive Drawing**
When creating new frames, the strokes from the previous/active frame are include as a basis for the new one.

**Multiframe**
If you need to add new strokes to your animation on several frames you can use multiframe drawing.

You can activate multiframe drawing with the Multiframe button next to the modes selector (faded lines icon).
See [Multiframe](../multiframe.md) for more information.

### Edit Mode

Section anchor. ^rst-b78e435a869b8c01

In Edit Mode there is an option related to the animation workflow that you can use.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_animation_introduction_edit-options.png).
Multiframe editing.

**Multiframe**
Sometimes you may need to modify several frames at the same time with edit tools,
for example to repositioning drawings in an animation.

You can activate multiframe editing with the Multiframe button next to the modes selector (faded lines icon).
See [Multiframe](../multiframe.md) for more information.

## Examples

Section anchor. ^rst-7e04caeb8f6fcc5f

### Traditional Animation

Section anchor. ^rst-2bd2a2d9807433d9

This example shows you how to animate a bouncing ball
with a traditional 2D animation technique and Grease Pencil.

First, go to menu **File → New → 2D Animation** to start with a new 2D animation template.
The template is ready to quick start your animation with a Grease Pencil object already created,
Onion Skinning activated, Auto Keyframe enabled and in camera view.

1. Set the range of the animation in the Timeline from 1 to 24.
1. In the 3D Viewport draw a ball on the upper left corner with the Draw Tool (extreme).
1. Move to frame 12 and draw a squashed ball in the bottom center (breakdown).
1. Move to frame 24 and draw a ball in the top right corner of the 3D Viewport (extreme).
1. Keep drawing all the in-between frames you want using the onion skinning ghost as a reference.

To test the animation, press **Spacebar** to play.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/animation/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/animation/introduction.html)
