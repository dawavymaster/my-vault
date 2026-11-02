---
title: "bpy.types.ImageFormatSettings"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.ImageFormatSettings.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.ImageFormatSettings

[Archive index](../INDEX.md) · [Subject route](../Subjects/Materials%20Images%20and%20Textures.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [ImageFormatSettings](https://docs.blender.org/api/4.4/bpy.types.ImageFormatSettings.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `ImageFormatSettings`
- Python name exposed in `bpy.types`: `ImageFormatSettings`
- RNA display name: Image Format

Settings for image formats

## Structural relationships

RNA exposes no base for this type. This does not imply absence of Python-level `bpy_struct` behavior; that layer is outside this extractor.
Nested owner: [Scene](Scene.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_scene.cc:6236](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_scene.cc#L6236) · [preserved source](../Sources/source/blender/makesrna/intern/rna_scene.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property file_format

File format to save the rendered images as

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"PNG"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `BMP` | BMP | Output image in bitmap format | 20 |
| `IRIS` | Iris | Output image in SGI IRIS format | 1 |
| `PNG` | PNG | Output image in PNG format | 17 |
| `JPEG` | JPEG | Output image in JPEG format | 4 |
| `JPEG2000` | JPEG 2000 | Output image in JPEG 2000 format | 30 |
| `TARGA` | Targa | Output image in Targa format | 0 |
| `TARGA_RAW` | Targa Raw | Output image in uncompressed Targa format | 14 |
| `CINEON` | Cineon | Output image in Cineon format | 26 |
| `DPX` | DPX | Output image in DPX format | 27 |
| `OPEN_EXR_MULTILAYER` | OpenEXR MultiLayer | Output image in multilayer OpenEXR format | 28 |
| `OPEN_EXR` | OpenEXR | Output image in OpenEXR format | 23 |
| `HDR` | Radiance HDR | Output image in Radiance HDR format | 21 |
| `TIFF` | TIFF | Output image in TIFF format | 22 |
| `WEBP` | WebP | Output image in WebP format | 35 |
| `FFMPEG` | FFmpeg Video |  | 24 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property color_mode

Choose BW for saving grayscale images, RGB for saving red, green and blue channels, and RGBA for saving red, green, blue and alpha channels

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"BW"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `BW` | BW | Images get saved in 8-bit grayscale (only PNG, JPEG, TGA, TIF) | 8 |
| `RGB` | RGB | Images are saved with RGB (color) data | 24 |
| `RGBA` | RGBA | Images are saved with RGB and Alpha data (if supported) | 32 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property color_depth

Bit depth per channel

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"8"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `8` | 8 | 8-bit color channels | 2 |
| `10` | 10 | 10-bit color channels | 4 |
| `12` | 12 | 12-bit color channels | 8 |
| `16` | 16 | 16-bit color channels | 16 |
| `32` | 32 | 32-bit color channels | 64 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property quality

Quality for image formats that support lossy compression

- `type`: `"INT"`
- `subtype`: `"PERCENTAGE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `100`
- `soft_min`: `0`
- `soft_max`: `100`
- `step`: `1`
- `default`: `90`
- `default_array`: `[]`

### property compression

Amount of time to determine best compression: 0 = no compression with fast file output, 100 = maximum lossless compression with slow file output

- `type`: `"INT"`
- `subtype`: `"PERCENTAGE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `100`
- `soft_min`: `0`
- `soft_max`: `100`
- `step`: `1`
- `default`: `15`
- `default_array`: `[]`

### property use_preview

When rendering animations, save JPG preview images in same directory

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property exr_codec

Compression codec settings for OpenEXR

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"NONE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None | No compression | 0 |
| `ZIP` | ZIP | Lossless zip compression of 16 row image blocks | 2 |
| `PIZ` | PIZ | Lossless wavelet compression, effective for noisy/grainy images | 3 |
| `DWAA` | DWAA (lossy) | JPEG-like lossy compression on 32 row image blocks | 8 |
| `DWAB` | DWAB (lossy) | JPEG-like lossy compression on 256 row image blocks | 9 |
| `ZIPS` | ZIPS | Lossless zip compression, each image row compressed separately | 5 |
| `RLE` | RLE | Lossless run length encoding compression | 4 |
| `PXR24` | Pxr24 (lossy) | Lossy compression for 32 bit float images (stores 24 bits of each float) | 1 |
| `B44` | B44 (lossy) | Lossy compression for 16 bit float images, at fixed 2.3:1 ratio | 6 |
| `B44A` | B44A (lossy) | Lossy compression for 16 bit float images, at fixed 2.3:1 ratio | 7 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_jpeg2k_ycc

Save luminance-chrominance-chrominance channels instead of RGB colors

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_jpeg2k_cinema_preset

Use OpenJPEG Cinema Preset

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_jpeg2k_cinema_48

Use OpenJPEG Cinema Preset (48fps)

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property jpeg2k_codec

Codec settings for JPEG 2000

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"JP2"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `JP2` | JP2 |  | 0 |
| `J2K` | J2K |  | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property tiff_codec

Compression mode for TIFF

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"DEFLATE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `NONE` | None |  | 3 |
| `DEFLATE` | Deflate |  | 0 |
| `LZW` | LZW |  | 1 |
| `PACKBITS` | Pack Bits |  | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_cineon_log

Convert to logarithmic color space

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property cineon_black

Log conversion reference blackpoint

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `1024`
- `soft_min`: `0`
- `soft_max`: `1024`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property cineon_white

Log conversion reference whitepoint

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `1024`
- `soft_min`: `0`
- `soft_max`: `1024`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property cineon_gamma

Log conversion gamma

- `type`: `"FLOAT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `10.0`
- `soft_min`: `0.0`
- `soft_max`: `10.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property views_format

Format of multiview media

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"INDIVIDUAL"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `INDIVIDUAL` | Individual | Individual files for each view with the prefix as defined by the scene views | 0 |
| `STEREO_3D` | Stereo 3D | Single file with an encoded stereo pair | 1 |
| `MULTIVIEW` | Multi-View | Single file with all the views | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property stereo_3d_format

Settings for stereo 3D

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `true`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Stereo3dFormat](Stereo3dFormat.md)

### property color_management

Which color management settings to use for file saving

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `default`: `"FOLLOW_SCENE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `FOLLOW_SCENE` | Follow Scene |  | 0 |
| `OVERRIDE` | Override |  | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property view_settings

Color management settings applied on image before saving

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ColorManagedViewSettings](ColorManagedViewSettings.md)

### property display_settings

Settings of device saved image would be displayed on

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ColorManagedDisplaySettings](ColorManagedDisplaySettings.md)

### property linear_colorspace_settings

Output color space settings

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [ColorManagedInputColorspaceSettings](ColorManagedInputColorspaceSettings.md)

### property has_linear_colorspace

File format expects linear color space

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes

No inherited properties are exposed in this snapshot.
No inherited functions are exposed in this snapshot.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [BakeSettings](BakeSettings.md) — property `image_settings`.
- [CompositorNodeOutputFile](CompositorNodeOutputFile.md) — property `format`.
- [NodeOutputFileSlotFile](NodeOutputFileSlotFile.md) — property `format`.
- [RenderSettings](RenderSettings.md) — property `image_settings`.
- [UILayout](UILayout.md) — function `template_image_settings`.
- [UILayout](UILayout.md) — function `template_image_views`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of ImageFormatSettings](../../../Capability%20Library/Blender%20Members/Types/ImageFormatSettings/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->
