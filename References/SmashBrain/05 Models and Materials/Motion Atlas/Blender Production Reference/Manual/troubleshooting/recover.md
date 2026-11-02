---
title: "Recovering Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: troubleshooting/recover.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/recover.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/recover.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

# Recovering Data

Section anchor. ^rst-950c92fb5ef3623f

Computer crashes, power outages, or simply forgetting to save can result in the loss or corruption of your work. You
can use Blender's *Auto Save* feature to reduce the chance of losing files when such events occur.

There are three options to help prevent accidental data loss:

- *Save Prompt* prompts you to save unsaved changes on exit
- *Save Versions* saves additional copies of your blend file with a number appended to the extension
- *Auto Save* saves your file automatically every few minutes (by default, every 2 minutes)

**Note**
For your actions, there are options like *Undo*, *Redo* and an *Undo History*, used to roll back from mistakes
under normal operation, or return back to a specific action. See [Undo & Redo](../interface/undo_redo.md).

Reference anchor: `troubleshooting-file_recovery-save_versions`. ^rst-4660236fd7bd9ca9

## Recovering Save Versions

Section anchor. ^rst-794a031094a602bc

By default Blender keeps an additional backup when saving files.
So saving renames the previously saved file with a `.blend1` extension instead of overwriting it.

This file can be used to revert to a previous state.

See [Save Versions](../editors/preferences/save_load.md#^rst-413d2df527adf6bc) to configure the number of versions kept.

## Recovering The Last Session

Section anchor. ^rst-2cb4101c53dbad74

**UI reference**
:Menu:      **File → Recover → Last Session**
The *Recover Last Session* will open the `quit.blend` file that is saved into the [temp-dir](../advanced/blender_directory_layout.md#^rst-9b4f84683b24b892) when you quit
Blender under normal operation (see [Blender Session](../glossary/index.md#^rst-31d4c714ada05ae2)). Note that files in your temporary directory may be
deleted when you reboot your computer (depending on your system configuration) or by scheduled disk cleanup tools or
scripts.

Reference anchor: `troubleshooting-file_recovery-auto_save`. ^rst-050ed6c1adc7291f

## Recovering an Auto Save

Section anchor. ^rst-b33cb0d5543bdd79

Blender automatically saves temporary backups of your work at regular intervals.
If Blender crashes or you close it without saving, you may be able to recover your work using the autosave.

Follow these steps to recover an autosave:

1. Open Blender.
1. Go to the top-left menu bar and select: [File --> Recover --> Auto Save](../files/blend/open_save.md#^rst-368183f021d86a43).
1. In the file browser that appears, find the desired auto save.
    The files are named like: `<filename>_autosave.blend`
    Note, these files are timestamped to help identify the correct one.
1. Select the autosave file and click *Open*.
1. Once opened, immediately save the file manually using
    [Save As](../files/blend/open_save.md#^rst-9654da31086f6b86) to avoid overwriting the autosave.

**Tip**
Enable the detailed list view when browsing auto-saved files to show which is the most recent.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/troubleshooting_recover_display-file-date.png).
File Browser displaying a vertical list.

**See also**
[Auto Save Interval Preference](../editors/preferences/save_load.md#^rst-3449ac8601a4cb4f)

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/troubleshooting/recover.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/troubleshooting/recover.html)
