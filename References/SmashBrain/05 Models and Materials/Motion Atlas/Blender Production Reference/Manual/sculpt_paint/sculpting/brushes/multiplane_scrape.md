---
title: "Scrape Multiplane"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/brushes/multiplane_scrape.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/multiplane_scrape.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/multiplane_scrape.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# Scrape Multiplane

Section anchor. ^rst-7fc87a7935c06eba

**UI reference**
:Mode:      Sculpt Mode
:Brush:     **Sidebar → Tool → Brush Settings → Advanced → Brush Type**
Scrapes the mesh with two angled planes at the same time, creating a sharp edge between them.
This is useful for creating & polishing hard surface objects.

## Brush Settings

Section anchor. ^rst-8726fe7f9869b27c

### General

Section anchor. ^rst-8def3bf43034fd91

**Note**
More info at [sculpt-tool-settings-brush-settings-general](../../brush/brush_settings.md#^rst-f0f8d6600579aa33) brush settings
and on [sculpt-tool-settings-brush-settings-advanced](../../brush/brush_settings.md#^rst-31bebe4473bf7f9f) brush settings.

### Unique

Section anchor. ^rst-c4565fb63ad414b6

Reference anchor: `bpy.types.Brush.multiplane_scrape_angle`. ^rst-0ed4c583a5a1c60d

**Plane Angle**
The angle between the two planes of the brush, pressing **Ctrl** inverts the angle.

Reference anchor: `bpy.types.Brush.use_multiplane_scrape_dynamic`. ^rst-32c39a17c7935912

**Dynamic Mode**
When enabled, the angle is dynamically updated based on the surface under the brush.
The *Plane Angle* then controls how much the angle will increase when applying pen pressure.
When pressing **Ctrl**, it locks the plane angle to 0 degrees.

Reference anchor: `bpy.types.Brush.show_multiplane_scrape_planes_preview`. ^rst-21a133d8f0444f05

**Show Cursor Preview**
Displays a preview of the two planes
and the angle they form during the stroke.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/brushes/multiplane_scrape.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/brushes/multiplane_scrape.html)
