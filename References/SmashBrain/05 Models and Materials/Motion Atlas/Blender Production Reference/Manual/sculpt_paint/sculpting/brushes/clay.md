---
title: "Clay"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/clay.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/clay.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/clay.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Clay

Section anchor. ^rst-df0051e52924c5cb

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Similar to the [Draw](draw.md) brush,
but includes settings to adjust the [sculpt plane](../../brush/brush_settings.md#^rst-3fff632b2ffb10f9)
on which the brush acts. That's because it behaves like a combination of the
[Plane](plane.md) and *Draw* brushes.

This brush is useful for building and removing volumes and shapes like real clay,
because it flattens details as you add/subtract from the surfaces.

If used together with [Dyntopo](../tool_settings/dyntopo.md#^rst-425ea7cff6efebd9)
it's easy to continuously build shapes, even in a single stroke.

## Brush Settings

Section anchor. ^rst-62fa2299370c423f

### General

Section anchor. ^rst-b664add41aa65661

**Hardness**
Slightly higher by default. This makes the profile of the brush more noticeable.
More info at [Hardness](../../brush/shape.md#^rst-749ba45034eb2782)

**Auto-Smooth**
Enabled by default for a consistent smoothing effect.
With lower brush strength (for example with lower pen pressure) the smoothing effect will be more noticeable
and can be used to create and then blend/polish shapes in a single stroke.
Enable Pressure to modulate the use of auto-smooth even more with pen inputs.
More info at [Auto-Smooth](../../brush/brush_settings.md#^rst-f401eb954b560846)

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/clay.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/clay.html)
