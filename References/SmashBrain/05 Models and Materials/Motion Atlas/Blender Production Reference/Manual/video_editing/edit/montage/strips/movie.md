---
title: "Movie Strip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/movie.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/movie.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/movie.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.MovieStrip`. ^rst-cb7f543e8872382d

# Movie Strip

Section anchor. ^rst-01309c9f035d9b99

A Movie strip displays video from a movie file in the Sequencer.
Optionally, one or more [Sound Strips](sound.md)
can also be created from the movie's audio streams.

Movie strips reference the original media file rather than embedding it in the
blend-file, allowing changes made in external editing or encoding software to
be reflected by simply reloading the file.

To add a Movie strip, choose **Add → Movie** and select one or
more movie files in the File Browser.

If a movie contains multiple video or audio streams, Blender imports each
stream as a separate strip. The strips are automatically synchronized to match
the timing stored in the movie file, including any delays between streams.

**Note: Clips can be Huge**
A three minute QuickTime `.mov` file can be 140MB.
Loading it, even over a high-speed LAN can take some time.
Do not assume your computer or Blender has locked up if nothing happens for awhile.

**Tip**
Movie strips can display thumbnails in the Sequencer overlaid on their strips
by enabling the [Thumbnails](../../../../editors/video_sequencer/sequencer/display.md#^rst-e216b34bb6b97906) overlay.

Reference anchor: `bpy.ops.sequencer.movie_strip_add`. ^rst-594c87c2e036eb0d

## Add Movie Strip

Section anchor. ^rst-31a8f9ed13222052

**UI reference**
:Menu:      **Add → Movie**
**Move Strips**
Use mouse to position strip in timeline immediately after adding. If this option is enabled, Start Frame and
Channel properties are not displayed.

**Start Frame**
The [Start Frame](strip_properties.md#^rst-8a8246911a351385) to place the left handle of the strip.

**Channel**
The [Channel](../../../../editors/video_sequencer/sequencer/channels.md) to place the strip.

**Relative Path**
Store the location of the image file relative to the blend-file.

**Replace Selection**
Replaces the currently selected strips with the new strip.

**Fit Method**
Determines how images with an aspect ratio different than the scene's
[Resolution](../../../../render/output/properties/format.md#^rst-9c357f9e1e67a23d) are scaled to fit inside the render area.

**:Scale to Fit:**
Adjusts the strips [Scale Transforms](strip_properties.md#^rst-f716458902e6993e) so the visual contents of
the strip to fit exactly within the project's [Resolution](../../../../render/output/properties/format.md#^rst-9c357f9e1e67a23d)
while maintaining the original aspect ratio.

This may mean that the transparent areas may be added
along the content's border to fit the content in the rendered area.
**:Scale to Fill:**
Adjusts the strips [Scale Transforms](strip_properties.md#^rst-f716458902e6993e)
so the visual contents of the strip to span the project's
[Resolution](../../../../render/output/properties/format.md#^rst-9c357f9e1e67a23d) while maintaining the original aspect ratio.

This may mean that portions of the original image no longer fit the content inside the rendered area.
**:Stretch to Fill:**
Adjusts the strips [Scale Transforms](strip_properties.md#^rst-f716458902e6993e) so the visual contents of
the strip to fill the project's [Resolution](../../../../render/output/properties/format.md#^rst-9c357f9e1e67a23d). Note, unlike
the other two methods described above, *Stretch to Fill* does not maintaining the original aspect ratio.

This may mean that the original image becomes distorted to fit the content inside the rendered area.

**Set View Transform**
Automatically sets an appropriate [View Transform](../../../../render/color_management/displays_views.md#^rst-16176e3f3cc9f9a2)
based on the [Color Space](../../../../glossary/index.md#^rst-cfa5ec2cb224adbe) of the imported media. In most cases, the *Standard* should be used;
using the wrong transform could result in inaccurate colors or degraded rendering performance.

**Adjust Playback Rate**
Automatically adjusts the video's speed to playback at the original speed regardless of the scene's frame rate.

**Sound**
Import the movie's audio streams as
[Sound Strips](sound.md).

When the movie contains multiple audio streams, a sound strip is created for each stream.

**Set Scene Frame Rate**
Sets the [Scene Frame Rate](../../../../render/output/properties/format.md#^rst-0f7d0b8d36df4ac8) to the frame rate encoded in the movie file.

## Example

Section anchor. ^rst-a1e7b9efe8460322

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/video-editing_sequencer_strips_movie-image_example.png).
Imported Movie strip with audio track underneath.

In the strip itself, you can see strip name, path to source file, and strip length.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/movie.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/movie.html)
