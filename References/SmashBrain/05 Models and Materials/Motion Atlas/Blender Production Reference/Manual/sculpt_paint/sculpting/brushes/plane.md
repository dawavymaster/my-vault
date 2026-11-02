---
title: "Plane"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/plane.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/plane.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/plane.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Plane

Section anchor. ^rst-cd60812e3f06443c

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Moves vertices toward or away from the brush plane along its normal direction.

The *Plane* brush flattens geometry to a virtual plane
or raises the surface relative to it, depending on brush settings.
The *Height* and *Depth* parameters control the range of influence above and below the plane,
allowing precise shaping of flat surfaces or plateaus.

## Brush Settings

Section anchor. ^rst-b9bb9b6eeac822c2

### General

Section anchor. ^rst-ab19860d41908540

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-739cf24925b19545

**Height**
Determines the range of influence of the brush above the brush plane.
Increasing the height affects vertices farther above the plane.

**Depth**
Determines the range of influence of the brush below the brush plane.
Increasing the depth affects vertices farther below the plane.

**Inversion Mode**
Determines the behavior of the brush when inverted.

**Invert Displacement**
When inverted, the brush displaces vertices away from the brush plane, resulting in increased contrast.
**Swap Height and Depth**
When inverted, the roles of the *Height* and *Depth* parameters are exchanged.

For example, if *Height* is set to 0.7 and *Depth* to 0.3, inverting the brush causes the roles of these
parameters to be exchanged, resulting in an effective *Height* of 0.3 and *Depth* of 0.7.

**Stabilize Normal**
Controls the stability of the brush plane's orientation. The normal of the plane is averaged over the last few
stroke steps, with the number of steps and blending factor determined by the parameter's value.

When set to 0, the brush reacts immediately to changes in the in surface orientation.

When set to 1, the plane's orientation remains constant throughout the stroke.

Intermediate values provide a gradual transition between these behaviors, resulting in a weighted moving average of
plane normals.

**Stabilize Plane**
Controls the stability of the brush plane's position. Similar to *Stabilize Normal*, it works by averaging the
position over the previous stroke steps.

Each position is calculated as the interpolated between the unstabilized position and its projection onto the plane
of the previous stroke step.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/plane.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/plane.html)
