---
title: "Image/Sequence Strip"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: video_editing/edit/montage/strips/image.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/image.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/image.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `bpy.types.ImageStrip`. ^rst-29b8dd262b6b2c4e

# Image/Sequence Strip

Section anchor. ^rst-21bc3406d3a2f439

Image strips are used to add still images or numbered image sequences
to the Video Sequencer. They are commonly used for slides, graphic overlays,
background plates, rendered image sequences, or frame-by-frame animation.

A single image strip displays one still image for a specified duration,
while an image sequence strip plays a series of images over time, with each image
representing a single frame. Both strip types support transforms, effects,
color management, and compositing with other strips in the timeline.

**Tip**
Image strips can display thumbnails in the Sequencer overlaid on their strips
by enabling the [Thumbnails](../../../../editors/video_sequencer/sequencer/display.md#^rst-e216b34bb6b97906) overlay.

## Single Image

Section anchor. ^rst-05af058785d6ed56

When you add a single still image (`*.jpg`, `*.png`, etc.),
by default, Blender will create a 25 frame long strip which renders
the image throughout the strip's range in the timeline.
This length can be adjusted by adding images through the
"Add Image Strip" operator and changing the property in the sidebar.

## Image Sequence

Section anchor. ^rst-6512b31f532ae589

In the case of (numbered) image sequences
(e.g. `*-0001.jpg`, `*-0002.jpg`, `*-0003.jpg`, etc, of any image format), you have a choice:

**Range**
Navigate into the directory and **LMB** click and drag over a range of names to highlight multiple files.
You can page down and continue **Shift-LMB** click-dragging to add more to the selection.
**Batch**
**Shift-LMB** click selected non-related stills for batch processing; each image will be one frame,
in sort order, and can be a mix of file types (`jpg`, `png`, `exr`, etc.).
**All**
Press **A** to select/deselect all files in the directory.

**Tip: Dealing with Different Sizes**
Dealing with different sized images and different sized outputs is tricky.
If you have a mismatch between the size of the input image and the render output size,
the Video Sequencer will try to auto-scale the image to fit it entirely in the output.
This may result in clipping. If you do not want that, use *Crop* and/or *Offset* in the Input
panel to move and select a region of the image within the output. When you use *Crop* or *Offset*,
the auto-scaling will be disabled and you can manually re-scale by adding the Transform effect.

Reference anchor: `bpy.ops.sequencer.image_strip_add`. ^rst-69834883e56b9e30

## Add Image Strip

Section anchor. ^rst-e7aaad6300e974aa

**UI reference**
:Menu:      **Add → Image/Sequence**
**Move Strips**
Use the mouse to position the strip in the timeline immediately after adding it. If this option is enabled,
Start Frame and Channel properties are not displayed since they are determined interactively.

**Start Frame**
The [Start Frame](strip_properties.md#^rst-8a8246911a351385) to place the left handle of the strip.

**Channel**
The [Channel](../../../../editors/video_sequencer/sequencer/channels.md) to place the strip.

**Replace Selection**
Previously selected strips will be deselected. Only added strips will be selected.

**Relative Path**
Store the location of the image file relative to the blend-file.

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

**Import As**
Determines the method for importing images.

**:Auto Detect:**
Filenames that are numbered consecutively (see [image-formats-open-sequence](../../../../files/media/image_formats.md#^rst-933d45f23aad8bf4))
will be imported as a single image sequence with length equal to the number of images.
Otherwise, files are imported as separate image strips with the given length.
**:Image Sequence:**
All images are imported as a single image sequence, no matter their extension or filename.
Note that since these files do not have to be numbered, placeholders are not supported for this mode.
**:Individual Images:**
Each image is imported as a separate image strip with the given length, placed one after the other.

**Use Placeholders**
Image sequences can use placeholder files.
This works by enabling *Use Placeholders* checkbox when adding an image strip.
The option detects the frame range of opened images using Blender's frame naming scheme
(`filename + frame number + .extension`) and makes an image sequence
with all files in between even if they are missing.
This allows you to render an image sequence with a few frames missing, while ensuring that the image sequence strip
maintains the correct length. Placeholder frames are rendered in pink in the VSE preview.

When the missing frames are rendered out or placed into the folder with the rest of the image sequence,
you can [refresh](../../../../editors/video_sequencer/sequencer/navigating.md#^rst-92d2d93a70d0ad12)
the Sequencer and the placeholder frames will be filled in.
The option is also available when using the *Change Data/File* operator and
allows you to add more images to the range.

**Length**
Length of added strip. This value is not used when importing image sequences,
since their length in frames is determined by the number of images in the sequence.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/video_editing/edit/montage/strips/image.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/video_editing/edit/montage/strips/image.html)
