---
title: "Introduction"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/graph_editor/fcurves/introduction.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/introduction.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/introduction.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Introduction

Section anchor. ^rst-f9f3ac60d58e51b9

Blender lets you animate almost any property, going from the X coordinate of an object to the
transparency of a material. The evolution of a property's value over time is described by
a *function curve*, or F-Curve for short.

An important aspect of F-Curves is that they can interpolate. This saves you the effort of
manually configuring a value on every single frame, which would be highly impractical.
Instead, you define just a few values on key frames, and let the curve calculate the
values on all the other frames.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_f-curves-concept.png).
> Figure option: :align: right
> Figure option: :width: 200px
Example of interpolation.

The example curve on the right has two such keyframes (indicated by black dots):
one on frame 0 with value 0, and another on frame 25 with value 10.
The curve automatically calculates the values for the other frames,
such as for frame 5 where the value is 2.

## Direction of Time

Section anchor. ^rst-24bdb4d054789c5e

F-Curves are similar to [Curve objects](../../../modeling/curves/introduction.md) in that they interpolate
between a set of user-defined control points. However, because their purpose is to define a *single*
value on every frame, there's an important difference: F-curves can't be closed or otherwise made to
turn back on themselves. They always continue going further to the right.

If you try to make a curve go left by dragging one control point past another,
it switches the order of the points to prevent this.

**Table: Two control points switching: the curve cannot go back in time! — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_moving1.png).
Before moving the second keyframe.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_graph-editor_fcurves_introduction_moving2.png).
After moving the second keyframe.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/graph_editor/fcurves/introduction.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/graph_editor/fcurves/introduction.html)
