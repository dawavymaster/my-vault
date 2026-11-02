---
title: "Supported Image Formats"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: files/media/image_formats.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/media/image_formats.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/media/image_formats.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

Reference anchor: `bpy.types.Image`. ^rst-5bad7ffcfbb38268

Reference anchor: `bpy.ops.image`. ^rst-2229aef150012bc9

Reference anchor: `files-media-image_formats`. ^rst-3102f878eec45247

# Supported Image Formats

Section anchor. ^rst-963f7b4c8a44fdd8

This is the list of image file formats supported internally by Blender:

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/media/image_formats.rst#L11).

**Table — structured rows**
Table option: :header-rows: 1
Table option: :class: valign
Table option: :widths: 25 25 10 10 10 20
**Row 1**
**Column 1:**
Format
**Column 2:**
Channel Depth
**Column 3:**
Alpha
**Column 4:**
[Metadata](../../render/output/properties/metadata.md)
**Column 5:**
[DPI](../../glossary/index.md#^rst-01476b5f1dbd2771)
**Column 6:**
Extensions
**Row 2**
**Column 1:**
JPEG
**Column 2:**
8bit
**Column 3:**
✗
**Column 4:**
[unresolved substitution: tick; see source]
**Column 5:**
[unresolved substitution: tick; see source]
**Column 6:**
`.jpg` `.jpeg`
**Row 3**
**Column 1:**
[OpenEXR](image_formats.md#^rst-710c74a0a117b8bd)
**Column 2:**
float 16, 32bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
[unresolved substitution: tick; see source]
**Column 5:**
[unresolved substitution: tick; see source]
**Column 6:**
`.exr`
**Row 4**
**Column 1:**
PNG
**Column 2:**
8, 16bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
[unresolved substitution: tick; see source]
**Column 5:**
[unresolved substitution: tick; see source]
**Column 6:**
`.png`
**Row 5**
**Column 1:**
WebP
**Column 2:**
8bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
[unresolved substitution: tick; see source]
**Column 5:**
✗
**Column 6:**
`.webp`
**Row 6**
**Column 1:**
AVIF
**Column 2:**
8, 10, 12bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
✗
**Column 5:**
✗
**Column 6:**
`.avif`
**Row 7**
**Column 1:**
BMP
**Column 2:**
8bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
✗
**Column 5:**
[unresolved substitution: tick; see source]
**Column 6:**
`.bmp`
**Row 8**
**Column 1:**
[Cineon](image_formats.md#^rst-e35a89e40a57c78a)
**Column 2:**
8, 10, 12, 16bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
✗
**Column 5:**
✗
**Column 6:**
`.cin`
**Row 9**
**Column 1:**
[DPX](image_formats.md#^rst-e35a89e40a57c78a)
**Column 2:**
8, 10, 12, 16bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
✗
**Column 5:**
✗
**Column 6:**
`.dpx`
**Row 10**
**Column 1:**
Iris
**Column 2:**
8, 16bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
✗
**Column 5:**
✗
**Column 6:**
`.sgi` `.rgb` `.bw`
**Row 11**
**Column 1:**
JPEG 2000
**Column 2:**
8, 12, 16bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
✗
**Column 5:**
✗
**Column 6:**
`.jp2` `.jp2` `.j2c`
**Row 12**
**Column 1:**
[Radiance HDR](image_formats.md#^rst-dfabef924b4977ae)
**Column 2:**
float
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
✗
**Column 5:**
✗
**Column 6:**
`.hdr`
**Row 13**
**Column 1:**
Targa
**Column 2:**
8bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
✗
**Column 5:**
✗
**Column 6:**
`.tga`
**Row 14**
**Column 1:**
Targa Raw
**Column 2:**
8bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
✗
**Column 5:**
✗
**Column 6:**
`.tga`
**Row 15**
**Column 1:**
TIFF
**Column 2:**
8, 16bit
**Column 3:**
[unresolved substitution: tick; see source]
**Column 4:**
✗
**Column 5:**
[unresolved substitution: tick; see source]
**Column 6:**
`.tif` `.tiff`

**Hint**
If you are not interested in technical details,
a good rule of thumb for selecting output formats for your project is:

**Use OpenEXR**
if you intend to do compositing or color grading on these images.
**Use PNG**
if you intend on-screen output or encoding into multiple video formats.
**Use JPEG**
for on-screen output where file size is a concern and quality loss is acceptable.

*All these formats support compression which can be important when rendering out animations.*

**Hint**
Bit depths for image formats represent the following numbers of tonal levels per channel:

:8: 256 levels
:10: 1024 levels
:12: 4096 levels
:16: 65536 levels

## Opening Images

Section anchor. ^rst-983349521af07e13

**Relative Path**
Sets the file path to be relative to the currently opened blend-file.

See [files-blend-relative_paths](../blend/open_save.md#^rst-8b56efee114c5ecc).
**Detect Sequences**
Automatically looks for image sequences in the selected images (based on the file name).
Disable this when you do want to get single images that are part of a sequence.
See [image-formats-open-sequence](image_formats.md#^rst-933d45f23aad8bf4) for more information.
**Detect UDIMs**
Automatically looks for [UDIM](../../modeling/meshes/uv/workflows/udims.md)
tiles in the directory of the selected image; if matches are found they are loaded into Blender as UDIMs.
This works by detecting if the filename has a `.xxxx` (four digit number) before the file extension.

Reference anchor: `image-formats-open-sequence`. ^rst-933d45f23aad8bf4

### Opening an Image Sequence

Section anchor. ^rst-e3fe4cd8546b7966

To load image sequence in any of the supported image file formats,
the filename of the images must contain a digit to indicate the frame order
(e.g. `*-0001.jpg`, `*-0002.jpg`, `*-0003.jpg`, etc, of any image format), indicating the frame.

The sequence could be opened by the selection of the images with any of the following methods
by the confirmation with the *Open Image* button or **Return**.

**Range**
Navigate into the directory and **LMB** click and drag over a range of names to highlight multiple files.
You can page down and continue **Shift-LMB** click-dragging to add more to the selection.
**Batch**
**Shift-LMB** click selected non-related stills for batch processing; each image will be one frame,
in sort order, and can be a mix of file types (`jpg`, `png`, `exr`, etc.).
**All**
Press **A** to select/deselect all files in the directory.

Reference anchor: `files-images-saving-modified`. ^rst-270af0d814b1288d

## Saving Modified Images

Section anchor. ^rst-bd65fe8ff1c78982

Images edited within Blender, such as painted textures, generated images,
or compositor results, are stored separately from the blend-file itself.

When closing Blender or saving a blend-file, modified images may need to be
saved manually depending on the configured behavior in
[Save Modified Images](../../editors/preferences/save_load.md#^rst-bedd474226d93316).

Unsaved images are marked with an asterisk (`*`) in the Image Editor and
other interface elements.

### Saving Blend-Files

Section anchor. ^rst-80222e12a13343d5

When saving a blend-file, Blender can:

- Ask whether modified images should be saved.
- Automatically save modified images.
- Ignore modified images.

This behavior is controlled by the
[Save Modified Images](../../editors/preferences/save_load.md#^rst-bedd474226d93316)
preference.

### Closing Blender

Section anchor. ^rst-77512b88bde0a69e

When closing Blender, modified images that have not been saved may trigger
a confirmation dialog.

If modified images are discarded without saving, all unsaved image changes
will be permanently lost.

**Tip**
To manually save images use:

- [bpy.ops.image.save](../../editors/image/editing.md#^rst-bf1a58cdcad44673)
- [bpy.ops.image.save_as](../../editors/image/editing.md#^rst-b587e08908230d3c)
- [bpy.ops.image.save_all_modified](../../editors/image/editing.md#^rst-aa616a671173e9ee)

**Warning**
Render Result images and Compositor Viewer node results are temporary and
are not automatically saved to disk when saving the blend-file or closing Blender.

These results must be manually saved if they should be preserved.

Failing to save these images before rendering again, loading a new file,
or closing Blender will cause the image data to be lost.

Reference anchor: `bpy.types.ImageFormatSettings`. ^rst-12daaae9eacef16c

## Images Settings

Section anchor. ^rst-894274989a6b52e8

**File Format**
Choose the image file format to save to. Based on which format is used,
other options such as channels, bit depth and compression level are available.

**Color**
The color format to save the image or video to.
This setting is used by some formats to optimize how much data is written to the file.
Note, *RGBA* is not available for all image formats, check the list above for details.

- :BW: Saves the image using grayscale colors.
- :RGB: Saves red, green and blue channels
- :RGBA: Saves red, green, blue and alpha channels.

Reference anchor: `bpy.types.ImageFormatSettings.color_depth`. ^rst-348f39f372b0ac2a

**Color Depth**
Defines the bit depth per color channel, determining how many color values can be represented.

Higher bit depths reduce color banding and improve precision but also increase file size and memory usage.
Note, not all file formats support all color depths.

**:8:**
Most common for on-screen graphics, web, and standard video. Suitable for general-purpose use.
**:10, 12, 16:**
Used by formats focused on photography and digital cinema (e.g., DPX, JPEG 2000).
Provides more tonal range and color detail than 8-bit.
**:32:**
32-bit floating point per channel. Provides the highest precision and dynamic range.
Highest possible color depth, primarily used with OpenEXR for visual effects and compositing workflows.
**:Float (Half):**
16-bit floating point per channel. Offers high dynamic range with lower memory and storage usage.
Only supported for OpenEXR files.
**:Float (Full):**
32-bit floating point per channel. Provides the highest precision and dynamic range.
Only supported for OpenEXR files.

**Note**
Internally, Blender only operates in either 8-bit or 32-bit.

Images with higher than 8-bit precision (e.g., 10-bit, 12-bit, 16-bit)
are converted to 32-bit float when loaded into Blender.

**Compression**
Used to reduce the size of the image file.
How this is done may vary depending on the file format and settings used.

Reference anchor: `bpy.types.ImageFormatSettings.quality`. ^rst-8b60f9cbba3b3fea

**Quality**
Controls the level of lossy compression applied to the image, expressed as a percentage.
Lossy compression reduces file size by discarding some image data, which may result in a loss of detail.

  - **0%**: Maximum compression, producing the smallest file size but the most noticeable quality loss.
  - **100%**: No compression, preserving full image quality at the cost of a larger file size.
**Save As Render**
Save image with render [color management](../../render/color_management/index.md).
For display image formats like PNG, apply view and display transform.
For intermediate image formats like OpenEXR, use the default render output color space.
**Copy**
Defines if the data-block will reference the newly created file
or the reference will be unchanged, maintaining it with the original one.

**Color Space**
To specify the color space of the source file.

The list of color spaces depends on the active [OCIO config](../../render/color_management/opencolorio.md#^rst-d00792367982dbd6).
The default supported color spaces are described in detail here:
[Default OpenColorIO Configuration](../../render/color_management/color_spaces.md#^rst-d9e160ff99903b4e)

**Note**
Note, *Cineon*, *DPX*, *OpenEXR*, and *Radiance HDR*
image types default to being saved in a linear color space.

## Format Details

Section anchor. ^rst-4442d75ccd6ba670

Reference anchor: `file-media-cineon_dpx`. ^rst-e35a89e40a57c78a

### Cineon & DPX

Section anchor. ^rst-b8bf4e32c36c58ad

Cineon is Kodak's standard for film scanning, 10 bits per channel and logarithmic.
DPX has been derived from Cineon as the ANSI/SMPTE industry standard.
DPX supports 16-bit colors/channels, linear as well as logarithmic.
DPX is currently a widely adopted standard used in the film hardware/software industry.

DPX as well as Cineon only stores and converts the "visible" color range of values between 0.0
and 1.0 (as a result of rendering or composite).

Reference anchor: `files-images-openexr`. ^rst-50069bb45b96c66d

### OpenEXR

Section anchor. ^rst-710c74a0a117b8bd

[ILM's OpenEXR ](https://www.openexr.com/) has become a software industry standard
for HDR image files, especially because of its flexible and expandable structure.

An OpenEXR file can store multiple layers and passes.
This means OpenEXR images can be loaded into a Compositor keeping render layers and passes intact.

**Note**
When opening OpenEXR images, Blender will automatically set the
[Color Space](../../render/color_management/color_spaces.md#^rst-d9e160ff99903b4e) if it is detected as *Linear CIE-XYZ E* or *ACES2065-1*.

#### Output Options

Section anchor. ^rst-6ff8fe5904903e43

Available options for OpenEXR render output are:

**Color Depth**
The exponent value (with base two) for how many colors can be represented within a single color channel.
A higher bit depth will allow more possible colors, reducing banding, and increasing precision.
Yet a higher bit depth will increase memory usage exponentially.

**:Float (Half):**
Saves images in a custom 16 bits per channel in a floating-point format.
This reduces the actual "bit depth" to 10-bit, with a 5-bit power value and 1-bit sign.
**:Float (Full):**
Saves images using 32 bits per channel in a floating-point format.

Reference anchor: `bpy.types.ImageFormatSettings.exr_codec`. ^rst-79365b4639c5a7f6

**Codec**
The type of compression to encode the EXR-file with.

- :None: Disables all compression for fastest encoding times but creates larger file sizes.
**:ZIP:**
Lossless compression using Zlib on 16 row image blocks.
**:PIZ:**
Lossless wavelet compression, effective for noisy/grainy images.
**:DWAA (lossy):**
JPEG-like lossy compression on 32 row image blocks.
**:DWAB (lossy):**
JPEG-like lossy compression on 256 row image blocks.
**:HTJ2K:**
Lossless compression based on high throughput JPEG 2000 encoding. It produces smaller
files, but it is new and not widely supported by other software yet.
**:ZIPS:**
Lossless compression using Zlib, each image row compressed separately
**:RLE:**
Lossless run length encoding compression, works well when image rows have the same values.
**:Pxr24 (lossy):**
Converts 32-bit floats to 24 bits then uses deflate compression.
Pxr24 is lossless for half and 32-bit integer data and slightly lossy for 32-bit float data.
**:B44 (lossy):**
Lossy compression for 16 bit float images, at fixed 2.3:1 ratio.
B44 compresses uniformly regardless of image content.
**:B44A (lossy):**
Lossy compression for 16 bit float images, at fixed 2.3:1 ratio
with further compression on areas of flat color are further compressed, such as alpha channels.

**Quality **DWAA (lossy)** **DWAB (lossy)****
Controls the level of lossy compression applied to the image, expressed as a percentage.
Lossy compression reduces file size by discarding some image data, which may result in a loss of detail.

  - **0%**: Maximum compression, producing the smallest file size but the most noticeable quality loss.
  - **100%**: No compression, preserving full image quality at the cost of a larger file size.

Reference anchor: `bpy.types.ImageFormatSettings.use_exr_interleave`. ^rst-473e6816309ab0ac

**Interleave**
Use legacy interleaved storage of views, layers and passes for compatibility with
applications that do not support more efficient multi-part OpenEXR files.

Reference anchor: `bpy.types.ImageFormatSettings.use_preview`. ^rst-e17e143bb3daf2dc

**Preview**
When rendering animations (or single frames via command line),
save a JPEG copy of the image, for a quick preview.

### Radiance HDR

Section anchor. ^rst-dfabef924b4977ae

Radiance is a suite of tools for lighting simulation.
Since Radiance had the first (and for a long time the only) HDR image format,
this format is supported by many other software packages.

Radiance `.hdr` files store colors still in 8 bits per component,
but with an additional (shared) 8-bit exponent value, making it 32 bits per pixel.

Reference anchor: `files-image-metadata`. ^rst-a611d62e62735321

## Metadata

Section anchor. ^rst-c7f815bb6ed4f784

Metadata is additional information stored inside an image file
that describes how the image was created or how it should be interpreted.

Blender can write metadata into supported image formats
when enabled in the [Output Properties](../../render/output/properties/metadata.md).

### Limitations

Section anchor. ^rst-7947b25798720d52

Not all formats support metadata,
and some may only support a limited subset of fields.

When using formats that do not support metadata,
render information is not preserved in the saved file.

#### Orientation Metadata

Section anchor. ^rst-ac1dc578afa9d1ba

EXIF orientation metadata (commonly found in JPEG images)
is ignored when loading images into Blender.
Images are displayed using their stored pixel data without automatic rotation.

If an image appears incorrectly rotated,
it can be adjusted manually using [bpy.ops.image.rotate_orthogonal](../../editors/image/editing.md#^rst-5edf6f560cedd364).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/files/media/image_formats.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/files/media/image_formats.html)
