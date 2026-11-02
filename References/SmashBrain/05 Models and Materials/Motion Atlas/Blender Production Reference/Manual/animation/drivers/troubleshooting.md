---
title: "Troubleshooting"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: animation/drivers/troubleshooting.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/troubleshooting.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/troubleshooting.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Troubleshooting

Section anchor. ^rst-98494ee778964079

Some common problems people may run into when using drivers.

## Scripted Expression

Section anchor. ^rst-32679af6e24f6e42

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_troubleshooting_autorun-graph-editor.png).
A security warning in the Drivers panel.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/advanced_scripting_security_autorun-scripts-dialog.png).
An Auto-run warning in the Info editor's header.

By default Blender will restrict execution of Python scripts.

If using a *Scripted Expression* Driver Type that doesn't follow
the [Simple Expressions](drivers_panel.md#^rst-a87b717ce93e51a6)
subset, you will have to open the file as *Trusted Source*,
or set *Auto Run Python Scripts* in **Preferences → Save & Load → Blender Files**.

**Table — structured rows**
Table option: :widths: 40 60
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_troubleshooting_autorun-file-browser.png).
The Trusted Source checkbox in the File Browser.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/animation_drivers_troubleshooting_autorun-user-preference.png).
The Auto Run Python Scripts checkbox in the Preferences.

## Rotational Properties are Radians

Section anchor. ^rst-886f037b4d22a11b

Parts of the User Interface may use different units of measurements for angles, rotation.
In the Graph Editor, while working with Drivers, all angles are Radians.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/animation/drivers/troubleshooting.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/animation/drivers/troubleshooting.html)
