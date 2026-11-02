---
title: "Viewport Display"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: physics/particles/hair/display.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/display.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/display.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Viewport Display

Section anchor. ^rst-5788e2aea623418d

**UI reference**
:Panel:     **Particle System → Display**
**Rendered**
Display hair as curves.
**Path**
Display just the end points of the hairs.

**Steps**
The number of segments (control points minus 1) of the hair strand.
In between the control points the segments are interpolated. The number of control points is important:

  - For the soft body animation, because the control points are animated like vertices,
so more control points mean longer calculation times.
  - For the interactive editing, because you can only move the control points
(but you may recalculate the number of control points in *Particle Edit Mode*).

**Hint: Segments**
Ten Segments should be sufficient even for very long hair,
five Segments are enough for shorter hair, and two or three segments should be enough for short fur.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/physics/particles/hair/display.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/physics/particles/hair/display.html)
