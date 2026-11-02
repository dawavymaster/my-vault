---
title: "Editing Images"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/image/editing.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/editing.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/editing.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Editing Images

Section anchor. ^rst-049803d7a9c59f30

Reference anchor: `bpy.ops.image.new`. ^rst-6fce272a12fe9a08

## New

Section anchor. ^rst-c349d5056daced3f

**UI reference**
:Mode:      All Modes
:Menu:      **Image → New**
:Shortcut:  **Alt-N**
Create a new [image-generated](image_settings.md#^rst-b34210d491582ac2) Image.

Reference anchor: `bpy.ops.image.open`. ^rst-c1b8529917dee6b4

## Open

Section anchor. ^rst-a7875c496d05be65

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Open**
:Shortcut:  **Alt-O**
Opens a file browser to select an image for loading into the editor.
Images can also be opened by dragging and dropping them directly into the editor.

When opening an image, the following options are available:

**Relative Path**
Sets the file path to be relative to the currently opened blend-file.

See [files-blend-relative_paths](../../files/blend/open_save.md#^rst-8b56efee114c5ecc).
**Detect Sequences**
Automatically looks for image sequences in the selected images (based on the file name).
Disable this when you do want to get single images that are part of a sequence.
See [image-formats-open-sequence](../../files/media/image_formats.md#^rst-933d45f23aad8bf4) for more information.
**Detect UDIMs**
Automatically looks for [UDIM](../../modeling/meshes/uv/workflows/udims.md)
tiles in the directory of the selected image; if matches are found they are loaded into Blender as UDIMs.
This works by detecting if the filename has a `.xxxx` (four digit number) before the file extension.

Reference anchor: `bpy.ops.image.read_viewlayers`. ^rst-f00366baa2794b68

## Open Cached Render

Section anchor. ^rst-8b949669a79111c9

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Open Cached Render**
:Shortcut:  **Ctrl-R**
Find the render cache file for the current scene and load it into the
Render Result. This way, you can restore the last render from a previous
Blender session and continue working in the Compositor without having to
render the scene again.

Note that Blender doesn't create these cache files by default. You
have to enable [Cache Result](../../render/output/properties/output.md#^rst-5a41250e8b8cdddf)
in the scene's Output options and then render it at least once.

Reference anchor: `bpy.ops.image.replace`. ^rst-ec705a50fd099ef9

## Replace

Section anchor. ^rst-b0c8ba45d86f2bc0

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Replace**
Replace the current image by another.

Reference anchor: `bpy.ops.image.reload`. ^rst-f45c0643e3735822

## Reload

Section anchor. ^rst-bd5b6917203b9f7e

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Reload**
:Shortcut:  **Alt-R**
Reload the image from the file on drive.

Reference anchor: `bpy.ops.image.external_edit`. ^rst-44de6e913adf6c97

## Edit Externally

Section anchor. ^rst-ae4733c043a44a9c

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Edit Externally**
Open the image in the *Image Editor* program specified in the
[File Paths Preferences](../preferences/file_paths.md).

Reference anchor: `bpy.ops.image.clipboard`. ^rst-0f3b40404a466afe

## Copy/Paste

Section anchor. ^rst-8d7d237db281b655

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Copy/Paste**
Allows copying and pasting images between Blender and the operating system's clipboard.

Note, only PNG files are supported for direct clipboard copying and pasting.

Platform specific behavior:

- Windows: Supports pasting images by copying the image's file path. This method allows all supported image formats.
- Linux: Requires Wayland for clipboard image support.

Reference anchor: `bpy.ops.image.save`. ^rst-bf1a58cdcad44673

## Save

Section anchor. ^rst-cdd9970ead4f112c

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Save**
:Shortcut:  **Alt-S**
Save the image to its current path.

**Important**
While animation renders are automatically saved, still renders are not.
These have to be saved manually.

Reference anchor: `bpy.ops.image.save_as`. ^rst-b587e08908230d3c

## Save As

Section anchor. ^rst-14b53831cae0920e

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Save As**
:Shortcut:  **Shift-Alt-S**
Save the image to a separate file of any type.
The image output settings can be configured and are the same as the
[Render Output Properties](../../render/output/properties/output.md).

## Save a Copy

Section anchor. ^rst-0461fcd132cc5aff

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Save a Copy**
Save the file under a specified name,
but keep the old one open in the Image editor.

Reference anchor: `bpy.ops.image.save_all_modified`. ^rst-aa616a671173e9ee

## Save All Images

Section anchor. ^rst-50bd542267cba2f9

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Save All Images**
Save all modified images. Packed images will be repacked.

Reference anchor: `bpy.ops.image.invert`. ^rst-1e1a844a0bcf5a75

## Invert

Section anchor. ^rst-660ceb4432be7492

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Invert**
**Invert Image Colors**
Invert the colors of an image.
**Invert Red/Green/Blue/Alpha Channel**
Invert a single color channel.

Reference anchor: `bpy.ops.image.resize`. ^rst-b69bb4868b6e9c1c

## Resize

Section anchor. ^rst-68064e0aaed117e9

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Resize**
Adjusts the image dimensions by scaling its pixel resolution. This is useful for various tasks, such as:

- Reducing texture resolution to optimize performance and memory usage.
- Increasing image resolution for more detailed painting or editing.

**Size X, Y**
Defines the new width and height of the image in pixels.

**All UDIM Tiles**
Applies the resizing operation to all UDIM tiles in the image.

## Transform

Section anchor. ^rst-4b821a55a575fb65

Reference anchor: `bpy.ops.image.flip`. ^rst-2df25807cd7c5c91

**Flip Horizontally**
Mirrors the image so the left side becomes the right side.
**Flip Vertically**
Mirrors the image so the top becomes the bottom.

Reference anchor: `bpy.ops.image.rotate_orthogonal`. ^rst-5edf6f560cedd364

**Rotate 90° Clockwise**
Rotates the image clockwise 90°.
**Rotate 90° Counter-Clockwise**
Rotates the image counter-clockwise 90°.
**Rotate 180°**
Rotates the image 180°.

Reference anchor: `bpy.ops.image.pack`. ^rst-b4fa37f0175c72fd

## Pack

Section anchor. ^rst-9faee8d601f1c826

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Pack**
Pack the image into the blend-file.
See [pack-unpack-data](../../files/blend/packed_data.md#^rst-7273a3e12e2cff40).

Reference anchor: `bpy.ops.image.unpack`. ^rst-a5fa58913e89105b

## Unpack

Section anchor. ^rst-ffdd373c13e9ef9d

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Unpack**
Unpack the image to a drive.

Reference anchor: `bpy.ops.palette.extract_from_image`. ^rst-09969b74682bf429

## Extract Palette

Section anchor. ^rst-4b1e4403d9d7cf73

**UI reference**
:Mode:      All Modes
:Menu:      **Image → Extract Palette**
Extract a [Color Palette](../../interface/controls/templates/color_palette.md#^rst-c15a915e7e1d4381) from the image for use by painting tools.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/image/editing.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/image/editing.html)
