---
title: "Texture Data"
tags: ["graphics-reference", "gltf", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc"
license: "CC-BY-4.0"
---

# Texture Data

> **Applicability:** Asset-interchange reference; exporter/importer support must be verified in the current tools.

Source: [pinned upstream entry](https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc). Copyright 2013–2026 The Khronos Group Inc. and glTF contributors. Source-markup adaptation under CC-BY-4.0; not an official ratified publication.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

### Overview

glTF 2.0 separates texture access into three distinct types of objects: Textures, Images, and Samplers.

### Textures

glTF 2.0 supports only static 2D textures.

Textures are stored in the asset's `textures` array. A texture is defined by the `source` and `sampler` properties that define the texture's image and sampler, respectively.

The image provides texture's data, and the sampler defines wrapping and filtering modes for the texture.

**NOTE**
### Example
```json
{
    "textures": [
        {
            "sampler": 0,
            "source": 2
        }
    ]
}
```

When the `source` property of a texture is undefined, the texture's image **SHOULD** be provided by an extension or application-specific means, otherwise the texture's image is undefined and using the texture could result in undefined rendering results.

**NOTE**
### Implementation Note
Client implementations could render such textures with a predefined placeholder image or being filled with an error color (e.g., magenta).

When the `sampler` property of a texture is undefined, a sampler with repeat wrapping in both directions and implementation-dependent default texture filtering is used.

**NOTE**
### Implementation Note
This behavior matches the default state of a sampler object with all its properties omitted.

The origin of the texture coordinates (0, 0) corresponds to the upper left corner of a texture image. This is illustrated in the following figure, where the respective coordinates are shown for all four corners of a normalized texture space:

### Normalized Texture Coordinates
[Source figure: pdfwidth=3in,align=left] — see the pinned upstream document.

### Images

#### Overview

Image objects are stored in the asset's `images` array.

An image object represents a reference to an image resource. The glTF 2.0 specification supports only image resources stored in PNG and JPEG image formats (further defined below). Support for other image formats **MAY** be added by extensions or future Specification versions.

The image reference is given either by the `bufferView` or `uri` properties; exactly one of these two properties **MUST** be defined.

If the `uri` property is defined, it either provides a URI (or IRI) to the external image file, or embeds the image in the URI using the Data URI scheme. When the Data URI scheme is used for image storage, the `mediatype` field of the URI **MUST** be set to the media type of the embedded image data. If the URI cannot be resolved, the image's content is undefined and handling of such image objects is implementation-dependent.

If the `bufferView` property is defined, the image data is sourced from the referenced buffer view. The buffer view **MUST NOT** have its `byteStride` or `target` properties defined.

**NOTE**
### Implementation Note
The entire buffer view is used as the image data source, i.e., there is no way to specify start or end byte offsets.

If the `mimeType` property is defined, it explicitly specifies the media type of the image object and the format of the image data **MUST** match the value of that property. The `mimeType` property **MUST** be defined if the image is sourced from a buffer view.

**NOTE**
### Example
This example shows an image pointing to an external PNG image file and another image referencing a buffer view with JPEG data.

```json
{
    "images": [
        {
            "uri": "duck.png"
        },
        {
            "bufferView": 14,
            "mimeType": "image/jpeg"
        }
    ]
}
```

Client implementations **MAY** need to manually determine image media types. In such a case, the following table **SHOULD** be used to derive the media type based in the values of the first few bytes of the resource.

```text
| Media Type   | Pattern Length | Pattern Bytes
| `image/png`  | 8              | `0x89 0x50 0x4E 0x47 0x0D 0x0A 0x1A 0x0A`
| `image/jpeg` | 3              | `0xFF 0xD8 0xFF`
```

Any colorspace information (such as ICC profiles, intents, gamma values, etc.) found in images **MUST** be ignored. The effective transfer function (encoding) is defined by a glTF object that refers to the image (in most cases it's a texture that is used by a material). The effective color gamut for all images that are used as color textures is ITU-R BT.709.

**NOTE**
### Web Implementation Note
To ignore embedded colorspace information when using WebGL API, set `UNPACK_COLORSPACE_CONVERSION_WEBGL` flag to `NONE`.

To ignore embedded colorspace information when using ImageBitmap API, set `colorSpaceConversion` option to `none`.

Regardless of the storage format, images always have four color channels: red, green, blue, and alpha. Format-specific sections below define how these four channels correspond to the stored image channels.

#### PNG Support

PNG images **MUST** use the `image/png` Media Type. PNG images **SHOULD** use the `.png` file extension when stored as separate files.

If a PNG image does not have an explicit alpha channel but includes a `tRNS` chunk, the image's alpha channel is controlled by the content of that chunk as defined in the PNG specification.

If a PNG image has neither an explicit alpha channel, nor a `tRNS` chunk, the image is fully opaque, i.e., its alpha channel has a uniform value of $1.0$.

If a PNG image uses a "`Greyscale`" or "`Greyscale with alpha`" color types, the values of the red, green, and blue channels of the image are equal to the "`Grey`" samples.

The following PNG features **SHOULD NOT** be present and **SHOULD** be ignored by client implementations if encountered:

- colorspace and/or display information (`cHRM`, `gAMA`, `iCCP`, `sBIT`, `sRGB`, `cICP`, `mDCV`, and/or `cLLI` chunks);
- non-square pixel aspect ratio (`pHYs` chunk);
- Exchangeable Image File Profile (`eXIf` chunk or embedded in `tEXt`, `iTXt`, or `zTXt` chunks);
- animations (`acTL`, `fcTL`, `fdAT` chunks).

**NOTE**
### Rationale
These features are not universally implemented, can conflict with glTF definitions, and thus they may severely impact an asset's portability, especially, Exif's "`Orientation`".

**NOTE**
### Implementation Note
Chunk presence does not always mean that the corresponding feature is used, see the PNG specification for more information on how PNG chunks are interpreted.

#### JPEG Support

JPEG images **MUST** use the `image/jpeg` Media Type. JPEG images **SHOULD** use the `.jpg` or `.jpeg` file extensions when stored as separate files.

JPEG images **MUST** conform to the JPEG File Interchange Format, namely:

- JPEG images **MUST** have an APP~0~ marker containing the null-terminated string `JFIF` immediately after the SOI marker;
- JPEG images **MUST** have one or three image components with 8 bits per component;
- JPEG images that have three image components **MUST** use the _YC~B~C~R~_ color model and ordered such that _Y_ is the first component, _C~B~_ is the second component, and _C~R~_ is the third component.
**NOTE**
### Implementation Note
The _YC~B~C~R~_ color model is implicitly converted to RGB as defined in JFIF when the image is decoded.

If a JPEG image has only one image component (called _Y_ in JFIF), the values of the red, green, and blue channels of the image are equal to the _Y_ component.

A JPEG image is always fully opaque, its alpha channel has a uniform value of $1.0$.

Additionally, for glTF compatibility the following restrictions apply.

- JPEG images **MUST NOT** contain any start-of-frame markers other than SOF~0~, SOF~1~, or SOF~2~.
**NOTE**
### Rationale
This restriction implies that JPEG images cannot use arithmetic coding, lossless process, or hierarchical mode of operation. These features are not widely supported and images that rely on them would not be portable.
- JPEG images **MUST NOT** contain DNL markers.
**NOTE**
### Rationale
This restriction ensures that the image's height is equal to the number of lines set in the start-of-frame marker. DNL markers are not widely supported and images that rely on them would not be portable.
- JPEG images **SHOULD NOT** contain embedded ICC profiles. If present, they **MUST** be ignored by client implementations.
- JPEG images **SHOULD NOT** contain Exchangeable image file format (Exif) data. If present, it  **SHOULD** be ignored by client implementations.
**NOTE**
### Rationale
JFIF and Exif formats are mutually exclusive. Some of Exif features, e.g., "`Orientation`", may severely impact an asset's portability, .

### Samplers

#### Overview
Samplers are stored in the `samplers` array of the asset. Each sampler specifies filtering and wrapping modes.

The sampler properties use integer enums defined in the Properties Reference.

Client implementations **SHOULD** follow specified filtering modes. When the latter are undefined, client implementations **MAY** set their own default texture filtering settings.

Client implementations **MUST** follow specified wrapping modes.

#### Filtering

Filtering modes control texture's magnification and minification.

Magnification modes include:

* _Nearest_. For each requested texel coordinate, the sampler selects a texel with the nearest coordinates. This process is sometimes called "`nearest neighbor`".

* _Linear_. For each requested texel coordinate, the sampler computes a weighted sum of several adjacent texels. This process is sometimes called "`bilinear interpolation`".

Minification modes include:

* _Nearest_. For each requested texel coordinate, the sampler selects a texel with the nearest (in Manhattan distance) coordinates from the original image. This process is sometimes called "`nearest neighbor`".

* _Linear_. For each requested texel coordinate, the sampler computes a weighted sum of several adjacent texels from the original image. This process is sometimes called "`bilinear interpolation`".

* _Nearest-mipmap-nearest_. For each requested texel coordinate, the sampler first selects one of pre-minified versions of the original image, and then selects a texel with the nearest (in Manhattan distance) coordinates from it.

* _Linear-mipmap-nearest_. For each requested texel coordinate, the sampler first selects one of pre-minified versions of the original image, and then computes a weighted sum of several adjacent texels from it.

* _Nearest-mipmap-linear_. For each requested texel coordinate, the sampler first selects two pre-minified versions of the original image, selects a texel with the nearest (in Manhattan distance) coordinates from each of them, and performs final linear interpolation between these two intermediate results.

* _Linear-mipmap-linear_. For each requested texel coordinate, the sampler first selects two pre-minified versions of the original image, computes a weighted sum of several adjacent texels from each of them, and performs final linear interpolation between these two intermediate results. This process is sometimes called "`trilinear interpolation`".

To properly support mipmap modes, client implementations **SHOULD** generate mipmaps at runtime. When runtime mipmap generation is not possible, client implementations **SHOULD** override the minification filtering mode as follows:

```text
| Mipmap minification mode   | Fallback mode
| _Nearest-mipmap-nearest_ +
  _Nearest-mipmap-linear_    | _Nearest_
| _Linear-mipmap-nearest_ +
  _Linear-mipmap-linear_     | _Linear_
```

#### Wrapping

Per-vertex texture coordinates, which are provided via `TEXCOORD_n` attribute values, are normalized for the image size (not to confuse with the `normalized` accessor property, the latter refers only to data encoding). That is, the texture coordinate value of `(0.0, 0.0)` points to the beginning of the first (upper-left) image pixel, while the texture coordinate value of `(1.0, 1.0)` points to the end of the last (lower-right) image pixel.

Sampler's wrapping modes define how to handle texture coordinates that are negative or greater than or equal to `1.0`, independently for both directions. Supported modes include:

* _Repeat_. Only the fractional part of texture coordinates is used.
**NOTE**
### Example
`2.2` maps to `0.2`; `-0.4` maps to `0.6`.

* _Mirrored Repeat_. This mode works as _repeat_ but flips the direction when the integer part (truncated towards −∞) is odd.
**NOTE**
### Example
`2.2` maps to `0.2`; `-0.4` is treated as `0.4`.

* _Clamp to edge_. Texture coordinates with values outside the image are clamped to the closest existing image texel at the edge.

#### Example

The following example defines a sampler with _linear_ magnification filtering, _linear-mipmap-linear_ minification filtering, and _repeat_ wrapping in both directions.

```json
{
    "samplers": [
        {
            "magFilter": 9729,
            "minFilter": 9987,
            "wrapS": 10497,
            "wrapT": 10497
        }
    ]
}
```

#### Non-power-of-two Textures

Client implementations **SHOULD** resize non-power-of-two textures (so that their horizontal and vertical sizes are powers of two) when running on platforms that have limited support for such texture dimensions.

**NOTE**
### Implementation Note
Specifically, if the `sampler` the texture references:

* has a wrapping mode (either `wrapS` or `wrapT`) equal to _repeat_ or _mirrored repeat_, or

* has a minification filter (`minFilter`) that uses mipmapping.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
