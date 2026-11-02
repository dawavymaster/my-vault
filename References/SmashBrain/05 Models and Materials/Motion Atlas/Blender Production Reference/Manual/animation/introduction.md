---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Introduction

Section anchor. ^rst-8c2052feef70bd4b

## Animation

Section anchor. ^rst-cf09667f24267072

Animation is making an object move or change shape over time.
Objects can be animated in many ways:

**Moving as a whole object**
Changing their position, orientation or size in time;
**Deforming them**
Animating their vertices or control points;
**Inherited animation**
Causing the object to move based on the movement of another object (e.g. its parent, hook, armature, etc.).

In this chapter, we will cover the first two,
but the basics given here are actually vital for understanding the following chapters as well.

Animation is typically achieved with the use of [keyframes](keyframes/introduction.md).

**See also: Related Sections**
- [Physical Simulation](../physics/introduction.md)
- [Motion Tracking](../movie_clip/index.md)

Reference anchor: `animation-state-colors`. ^rst-2e2e59bcc89e48ce

### State Colors

Section anchor. ^rst-23414bd367901baf

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_introduction_state-colors.png).
State colors of properties.

Properties have different colors and menu items for different states.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/introduction.rst#L40).

**Table — structured rows**
**Row 1**
**Column 1:**
Gray
**Column 2:**
Not animated
**Row 2**
**Column 1:**
Yellow
**Column 2:**
Keyframed on the current frame
**Row 3**
**Column 1:**
Green
**Column 2:**
Keyframed on a different frame
**Row 4**
**Column 1:**
Orange
**Column 2:**
Changed from the keyframed value
**Row 5**
**Column 1:**
Purple
**Column 2:**
Controlled by a driver

The changed value highlight currently doesn't work with [NLA](../editors/nla/introduction.md).

Reference anchor: `animation-rigging`. ^rst-db4d48155dc82dce

## Rigging

Section anchor. ^rst-ede4031a5d5cda64

Rigging is a general term used for adding controls to objects,
typically for the purpose of animation.

Rigging often involves using one or more of the following features:

**[Armatures](armatures/index.md#^rst-2354220550c2c9b8)**
This allows mesh objects to have flexible joints and is often used for skeletal animation.
**[Constraints](constraints/index.md#^rst-7afb81b70eedf96e)**
To control the kinds of motions that make sense and add functionality to the rig.
**[Object Modifiers](../modeling/modifiers/index.md)**
Mesh deformation can be quite involved, there are multiple modifiers that help control this.
**[Shape Keys](shape_keys/index.md#^rst-9334f796539d131a)**
To support different target shapes *(such as facial expressions)* to be controlled.
**[Drivers](drivers/index.md#^rst-d5040a140fe1389c)**
So your rig can control many different values at once,
as well as making some properties automatically update based on changes elsewhere.

Rigging can be as advanced as your project requires.
Rigs effectively define a user interface for the animator to use,
without being concerned with the underlying mechanisms

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/introduction.rst#L84).

### Examples

Section anchor. ^rst-28fff503320dc88f

- An armature is often used with a modifier to deform a mesh for character animation.
- A camera rig can be used instead of animating the camera object directly to simulate real-world camera rigs
(with a boom arm, mounted on a rotating pedestal for example, effects such as camera jitter can be added too).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/introduction.rst#L94).

**See also**
The content of this chapter is simply a reference to how rigging is accomplished in Blender.
It should be paired with additional resources such as Nathan Vegdahl's excellent introduction to
the fundamental concepts of character rigging,
[Humane Rigging ](https://www.youtube.com/playlist?list=PLE211C8C41F1AFBAB).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/introduction.html)
