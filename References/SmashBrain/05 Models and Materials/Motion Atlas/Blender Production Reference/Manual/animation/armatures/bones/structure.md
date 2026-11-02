---
title: "Bone Structure"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/armatures/bones/structure.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/structure.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/structure.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Bone Structure

Section anchor. ^rst-39f6f0281209f2fe

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_structure_bones-elements.png).
> Figure option: :align: right
The elements of a bone.

They have three elements:

1. The "start joint" named *root* or *head*.
1. The "body" itself.
1. And the "end joint" named *tip* or *tail*.

With the default armature in Edit Mode,
you can select the root and the tip, and move them as you do with mesh vertices.

Both root and tip (the "joints") define the bone by their respective position.

They also have a radius property, only useful for the envelope deformation method (see below).

## Roll

Section anchor. ^rst-21429c4aed7a5e8e

Activating the [Axes](../properties/display.md#^rst-02a7604e653b27bb)
checkbox will show local axes for each bone's tip. The Y axis is always aligned along the bone,
oriented from root to tip, this is the "roll" axis of the bones.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/structure.rst#L32).

Reference anchor: `armature-bone-influence`. ^rst-d94716dc21701877

## Bones Influence

Section anchor. ^rst-04897417bf8a40cb

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_structure_envelope-edit-mode.png).
> Figure option: :figwidth: 180px
> Figure option: :align: right
A bone in Envelope visualization, in Edit Mode.

Basically, a bone controls a geometry when vertices "follow" the bone. This is like how
the muscles and skin of your finger follow your finger-bone when you move a finger.

To do this, you have to define the strength of *influences* a bone has on a certain vertex.

The simplest way is to have each bone affecting those parts of the geometry that are within
a given range from it. This is called the *envelope technique*,
because each bone can control only the geometry "enveloped" by its own influence area.

If a bone is visualized as *Envelope*, in *Edit Mode* and in *Pose Mode*
you can see the area of influence, which depends on:

- The *distance* property and
- the root's radius and the tip's radius.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_armatures_bones_structure_envelope-pose-mode.png).
> Figure option: :width: 300px
Our armature in Envelope visualization, in Pose Mode.

All these influence parameters are further detailed
in the [skinning pages](../skinning/index.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/armatures/bones/structure.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/armatures/bones/structure.html)
