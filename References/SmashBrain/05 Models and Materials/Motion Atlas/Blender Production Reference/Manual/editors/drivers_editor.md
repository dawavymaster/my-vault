---
title: "Drivers Editor"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/drivers_editor.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/drivers_editor.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/drivers_editor.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; Drivers Editor
# Drivers Editor

Section anchor. ^rst-a973a026b57f2f14

This editor lets you set up [Drivers](../animation/drivers/index.md), which calculate the value for a property
based on other properties. In other words, they make a set of source properties "drive" the target property,
and can thus serve as an alternative to animating the property by hand.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_drivers_introduction_example.png).
The Drivers Editor, showing how you might drive a cube's rotation based on its position.

The user interface is largely the same as that of the [Graph Editor](graph_editor/introduction.md),
with two important differences:

- The Sidebar has an additional [Drivers tab](../animation/drivers/drivers_panel.md). This is where
the source properties are brought together to calculate an intermediate value for the target property.
- The curve doesn't represent the property's value over time, but a mapping from the above intermediate
value (X axis) to the final value (Y axis).

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/drivers_editor.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/drivers_editor.html)
