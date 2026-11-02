---
title: "Build Modifier"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modifiers/generate/build.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/build.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/build.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

**Source index terms:** Grease Pencil Modifiers; Build Modifier
Reference anchor: `bpy.types.GreasePencilBuildModifier`. ^rst-69dfc5bc342f51b5

# Build Modifier

Section anchor. ^rst-4bfa64ea6ec27ea9

The *Build* modifier makes strokes appear or disappear in a frame range to
create the effect of animating lines being drawn or erased.

**See also**
This documentation refers to the Build Modifier specific to the Grease Pencil object.
For uses with other object types refer to the general [Build Modifier](../../../modeling/modifiers/generate/build.md).

## Options

Section anchor. ^rst-d1f53f98dfb7a676

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modifiers_generate_build_panel.png).
> Figure option: :align: right
The Build modifier.

**Mode**
Determines how many strokes are being animated at a time.

**:Sequential:**
Strokes appear/disappear one after the other, but only a single one changes at a time.
**:Concurrent:**
Multiple stroke appear/disappear at a time.
**:Additive:**
Builds only the strokes that are new compared to last keyframe.
The assumption is Additive Drawing was used so that the shared strokes are the same.

**Transition *(in Sequential and Concurrent Mode)***
Determines the animation type to build the strokes.

**:Grow:**
Shows points in the order they occur in each stroke, from first to last stroke.
(Simulating lines being drawn.)
**:Shrink:**
Hide points from the end of each stroke to the start, from last to first stroke.
(Simulating lines being erased.)
**:Vanish:**
Hide points in the order they occur in each stroke, from first to last stroke.
(Simulating ink fading or vanishing after getting drawn.)

**Timing**
The way you want to time the building of the strokes.

**:Natural Drawing Speed:**
Use the recorded speed of the stylus when the strokes were drawn.
Only available in Sequential and Additive Mode.

**Speed Factor**
The recorded speed is multiplied by this value.
**Maximum Gap**
The maximum gap between strokes in seconds.

**:Number of Frames:**
Set a fixed maximum number of frames for the build animation.
(Unless another Grease Pencil keyframe occurs before this time has elapsed.)

**Frames**
The maximum number of frames used.
**Delay**
Number of frames after each Grease Pencil keyframe before the modifier has any effects.

**:Percentage Factor:**
Manually set a percentage factor to control the amount of the strokes that are visible.

**Factor**
The factor from 0 to 1.

**:Time Alignment:**
Only available in Concurrent Mode.

**Align Start**
All stroke start at the same time (i.e. shorter strokes finish earlier).
**Align End**
All stroke end at the same time (i.e. shorter strokes start later).

**Object**
Use the distance to an object to define the order in which strokes appear.

### Custom Range

Section anchor. ^rst-6e8caca2f5337d6f

If enabled, only modify strokes during the specified frame range.

**Start, End**
Determines the start and end frame for the build effect.

### Fade

Section anchor. ^rst-65111a5280d54342

**Factor**
Defines how much the stroke is fading in/out.

**Thickness**
How much strength fading is applied to the stroke's thickness.

**Opacity**
How much strength fading applies to the stroke's opacity.

**Weight Output**
Assign a weight value to points that have started/finished the fade.

### Influence Filters

Section anchor. ^rst-b9df656be5a34531

See [grease-pencil-modifier-influence-filters](../introduction.md#^rst-97a8e21366dc8e0b).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modifiers/generate/build.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modifiers/generate/build.html)
