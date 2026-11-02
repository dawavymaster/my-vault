---
title: "Motion Capture (BVH)"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/import_export/bvh.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/bvh.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/bvh.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Motion Capture (BVH)

Section anchor. ^rst-064ac2c78d972791

**UI reference**
:Category:  Import-Export
:Menu:      **File → Import/Export → Motion Capture (.bvh)**
Imports or exports bvh-files or files with BioVision Hierarchical data
or data of a skeleton (rig) including its animation.
Useful for importing data from motion capture devices.

## Import

Section anchor. ^rst-72b4a211e9e6fe71

**Target**
The motion capture data type.

- :Armature: The bvh-file contains an animated rigged skeleton such as a walking motion capture.
- :Object: The bvh-file contains a static (not animated) mesh object such as a character model.

### Transform

Section anchor. ^rst-91bc43041ca884ce

**Scale**
Factor to increase the physical size of the BVH.
**Rotation**
Rotation order of the BVH.
**Forward / Up**
Since many applications use a different axis for pointing upwards, these are axis conversion for these settings,
Forward and up axes -- By mapping these to different axes you can convert rotations
between applications default up and forward axes.

Blender uses Y forward, Z up (since the front view looks along the +Y direction).
For example, it's common for applications to use Y as the up axis, in that case -Z forward, Y up is needed.

### Animation

Section anchor. ^rst-95f8bfb5c8b73369

**Start Frame**
The start frame, in Blender, to start playback of the BVH animation.
**Scale FPS**
Scales the frame rate from the BVH file to the scene frame rate set in Blender,
otherwise each BVH frame maps directly to a frame in Blender.
**Loop**
Cycles the animation playback.
**Update Scene FPS**
Set the scene's frame rate to match the frame rate of the BVH file.
**Update Scene Duration**
Extend the scene's duration to match the BVH's duration.

## Export

Section anchor. ^rst-2c04a4637d61b822

### Transform

Section anchor. ^rst-5ce636656bcd30bf

**Scale**
Factor to increase the physical size of the BVH.
**Rotation**
Rotation order of the BVH.
**Root Translation Only**
Only write the translation animation channels for the root bone.

### Animation

Section anchor. ^rst-a275e9718148f42a

**Start / End**
Sets the range of animation to export to the BVH file.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/import_export/bvh.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/import_export/bvh.html)
