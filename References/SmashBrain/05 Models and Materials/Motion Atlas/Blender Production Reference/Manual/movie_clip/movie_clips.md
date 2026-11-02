---
title: "Movie Clip Data-Blocks"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: movie_clip/movie_clips.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/movie_clips.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/movie_clips.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Data-Block; Movie Clip
Reference anchor: `bpy.types.MovieClip`. ^rst-96b0ca66117d9ab1

# Movie Clip Data-Blocks

Section anchor. ^rst-70ecf14f96d66c4b

Movie Clip data-blocks store video files and image sequences used for motion tracking,
masking, and compositing.

They are primarily used in the [Movie Clip Editor](../editors/clip/index.md),
but can also be referenced by nodes and other systems that support video input.

## Creating a Movie Clip

Section anchor. ^rst-7f2bd34caff08da3

Movie Clips can be created by:

- Opening a video file or image sequence in the [Movie Clip Editor](../editors/clip/index.md).
- Adding a clip in the [Compositor](../compositing/index.md) using a
[Movie Clip node](../compositing/types/input/movie_clip.md).
- Using the data-block selector in editors that support Movie Clip references.

When a file is loaded, a Movie Clip data-block is created and stored in the current
Blend file.

## Properties

Section anchor. ^rst-9a876201842db5dd

The Movie Clip data-block provides the following main properties:

**File Path**
The path to the video file or image sequence on disk.

**Start Frame**
Defines the scene frame that corresponds to the first frame of the clip.
This allows aligning footage with the timeline.

**Frame Offset**
Offsets the clip's internal frame numbering without changing its placement
in the scene timeline. This is useful when syncing footage that does not
start at frame 1.

**Color Space**
Specifies the [Color Space](../glossary/index.md#^rst-cfa5ec2cb224adbe) that the image file was saved in.
This information is used to correctly convert the image to Blender's
internal linear color space, which is used for all color computations and rendering.

Textures and final renders are often stored in sRGB,
while OpenEXR images are stored in a linear color space.
Some images such as normal, bump or stencil maps do not strictly contain "colors"
and should never have a color conversion applied to them.
For such images, the color space should be set to *Non-Color*.

The list of color spaces depends on the active [OCIO config](../render/color_management/opencolorio.md#^rst-d00792367982dbd6).
The default supported color spaces are described in detail here:
[Default OpenColorIO Configuration](../render/color_management/color_spaces.md#^rst-d9e160ff99903b4e).

## Usage

Section anchor. ^rst-f603d2109c0dbaae

Movie Clips are most commonly used for:

- [Motion Tracking](tracking/index.md) to reconstruct camera movement
or track objects.
- [Masking](masking/index.md) for rotoscoping and compositing.
- Input in the [Compositor](../compositing/index.md) via Movie Clip nodes.

Multiple Movie Clip data-blocks can exist in a single Blend file,
allowing different footage sources to be used in the same project.

## Data-Block Management

Section anchor. ^rst-30a820fcb1590a43

Movie Clips are regular Blender data-blocks and can be managed in the
[Outliner](../editors/outliner/index.md).

They support:

- Renaming.
- Fake User (to prevent automatic removal when unused).
- Unlinking from editors or nodes.

**Note**
Removing a Movie Clip data-block from the Blend file does not delete
the original media file from disk.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/movie_clips.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/movie_clip/movie_clips.html)
