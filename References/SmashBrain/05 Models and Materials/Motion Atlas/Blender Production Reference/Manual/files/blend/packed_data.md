---
title: "Packed Data"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/blend/packed_data.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/packed_data.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/packed_data.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `pack-unpack-data`. ^rst-7273a3e12e2cff40

# Packed Data

Section anchor. ^rst-483c84c0c7621b2e

Blender has the ability to encapsulate (incorporate)
various kinds of data within the blend-file that is normally saved outside of the blend-file.
For example, an image texture that is an external image file can be put "inside" the blend-file.
This allows sharing a full project as a single file,
instead of e.g. an archive containing the blend-file and all its dependencies.

You know that a data is packed when you see a little "gift box" icon displayed next to its path.

**Warning: Not all external files can be packed**
Some typically heavy external files, like videos from the [Sequence Editor](../../video_editing/index.md)
or [Movie Clips](../../editors/clip/introduction.md), cannot be packed in a blend-file.

## Pack Data

Section anchor. ^rst-fd1204970e367248

Reference anchor: `bpy.ops.file.pack_all`. ^rst-8f8f7f66f62b99a8

### Pack Resources

Section anchor. ^rst-a9dfa268eccec995

**UI reference**
:Panel:     **File → External Data → Pack Resources**
Mark all eligible external resource files used by the blend-file as packed.
Actual packing will happen on the next save of the blend-file.

Reference anchor: `bpy.ops.file.autopack_toggle`. ^rst-63107178d2313cd4

### Automatically Pack Resources

Section anchor. ^rst-894664cefb1a275d

**UI reference**
:Panel:     **File → External Data → Automatically Pack Resources**
When enabled, this option will ensure that all eligible external resource files, existing or added later,
are systematically marked as packed.
As with *Pack Resources*, the blend-file must be saved to the drive for this to have an effect.

Disabling that option won't unpack anything, but future external files
won't be automatically marked as packed anymore.

### Selective Packing

Section anchor. ^rst-9cbedae8e294bc2d

A single file can be packed by clicking on the little "gift box" icon to the left of its file-path UI widget.

## Unpack Data

Section anchor. ^rst-d9e6a0a487740958

Reference anchor: `bpy.ops.file.unpack_all`. ^rst-49969f230aaf91fe

### Unpack Resources

Section anchor. ^rst-7fc984b711228005

**UI reference**
:Panel:     **File → External Data → Unpack Resources**
Unpack all external resource files stored into a blend-file.

#### Options

Section anchor. ^rst-662b44ae2984b5bc

**Use files in current directory (create when necessary)**
Unpacks all files in the same directory `//` as the blend-file,
grouping them in proper folders (like ''textures'' for instance).
However, if the final file exists already, it will use that file, instead of unpacking it.
**Write files to current directory (overwrite existing files)**
As with previous option, but if the final file exists already, it will overwrite it.
**Use files in original location (create when necessary)**
Unpacks all files in their original location.
However, if the final file exists already, it will use that file, instead of unpacking it.
**Write files to original location (overwrite existing files)**
As with previous option, but if the final file exists already, it will overwrite it.
**Disable AutoPack, keep all packed files**
Only deactivates the *Automatically Pack Resources* option.

### Selective Unpacking

Section anchor. ^rst-3b4b26ccf74cc04a

A single file can be unpacked by clicking on the little "gift box" icon to the left of its file-path UI widget.

#### Options

Section anchor. ^rst-3da4067948af7c81

**Remove Pack**
Just mark the file as unpacked, without actually writing it or reloading it from the drive.
**Create <local file path>**
Unpack the file at the proposed path, which is local to the current blend-file.
**Use <original file path> (differs)|(identical)**
If the original file path still exists, mark it as unpacked.
Note that it won't be automatically reloaded from the drive.
*(differs)* or *(identical)* show difference status between the packed version
and the one on-drive.
**Overwrite <original file path>**
If the original file path still exists but differs from the packed version,
mark it as unpacked and overwrite the on-drive file with the packed version.
**Create <original file path>**
If the original file path does not exist, mark it as unpacked and write it to drive.

Reference anchor: `bpy.ops.file.pack_libraries`. ^rst-bf5391049170a0ae

## Pack Linked Libraries

Section anchor. ^rst-221635eeb9ae948f

**UI reference**
:Panel:     **File → External Data → Pack Linked Libraries**
Mark all linked library files in the current blend-file as packed.
Actual packing will happen on the next save of the blend-file.

Reference anchor: `bpy.ops.file.unpack_libraries`. ^rst-6616685df5924951

## Unpack Linked Libraries

Section anchor. ^rst-a516f58ffeec5035

**UI reference**
:Panel:     **File → External Data → Unpack Linked Libraries**
Unpack all used linked library files from this blend-file.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/blend/packed_data.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/blend/packed_data.html)
