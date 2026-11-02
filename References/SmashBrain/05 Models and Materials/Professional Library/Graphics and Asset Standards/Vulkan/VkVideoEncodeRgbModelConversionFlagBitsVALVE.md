---
title: "VkVideoEncodeRgbModelConversionFlagBitsVALVE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeRgbModelConversionFlagBitsVALVE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeRgbModelConversionFlagBitsVALVE - Color model conversions for encode RGB conversion

## C Specification

The range-compressed values are converted between color models, according to
the color model conversion specified in the `rgbModel` member of the
[VkVideoEncodeSessionRgbConversionCreateInfoVALVE](VkVideoEncodeSessionRgbConversionCreateInfoVALVE.md) structure.

`VkVideoEncodeRgbModelConversionFlagBitsVALVE` defines the conversion
from the [encode input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture-info)'s color model to
the encode color model.

```c
typedef enum VkVideoEncodeRgbModelConversionFlagBitsVALVE {
    VK_VIDEO_ENCODE_RGB_MODEL_CONVERSION_RGB_IDENTITY_BIT_VALVE = 0x00000001,
    VK_VIDEO_ENCODE_RGB_MODEL_CONVERSION_YCBCR_IDENTITY_BIT_VALVE = 0x00000002,
    VK_VIDEO_ENCODE_RGB_MODEL_CONVERSION_YCBCR_709_BIT_VALVE = 0x00000004,
    VK_VIDEO_ENCODE_RGB_MODEL_CONVERSION_YCBCR_601_BIT_VALVE = 0x00000008,
    VK_VIDEO_ENCODE_RGB_MODEL_CONVERSION_YCBCR_2020_BIT_VALVE = 0x00000010,
} VkVideoEncodeRgbModelConversionFlagBitsVALVE;
```

## Description

  * `VK_VIDEO_ENCODE_RGB_MODEL_CONVERSION_RGB_IDENTITY_BIT_VALVE`
    specifies the color components are not modified by the color model
    conversion since they are assumed to represent the desired color model
    for video coding; {RGBprime} range compression is applied to the
    components.
  * `VK_VIDEO_ENCODE_RGB_MODEL_CONVERSION_YCBCR_IDENTITY_BIT_VALVE`
    specifies the color components are not modified by the color model
    conversion and are assumed to be treated as though in {YCbCr} form;
    video encode {RGBprime} range compression and video encode {RGBprime}
    chroma subsampling are also ignored.
  * `VK_VIDEO_ENCODE_RGB_MODEL_CONVERSION_YCBCR_709_BIT_VALVE` specifies
    the color components are transformed from an {RGBprime} representation
    to a {YCbCr} representation as described in the "`BT.709 {YCbCr}
    conversion`" section of the [Khronos Data Format
    Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#data-format).
  * `VK_VIDEO_ENCODE_RGB_MODEL_CONVERSION_YCBCR_601_BIT_VALVE` specifies
    the color components are transformed from an {RGBprime} representation
    to a {YCbCr} representation as described in the "`BT.601 {YCbCr}
    conversion`" section of the [Khronos Data Format
    Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#data-format).
  * `VK_VIDEO_ENCODE_RGB_MODEL_CONVERSION_YCBCR_2020_BIT_VALVE`
    specifies the color components are transformed from an {RGBprime}
    representation to a {YCbCr} representation as described in the "`BT.2020
    {YCbCr} conversion`" section of the [Khronos Data Format
    Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#data-format).

**NOTE**
Video encode {RGBprime} model conversion transformations have the inverse
definition of [sampler
{YCbCr} model conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-sampler-YCbCr-conversion-modelconversion) transformations.

**NOTE**
The video encode {RGBprime} model conversion step does not apply any
transfer function, only converting from {RGBprime} to {YCbCr} using the
primaries of the specified `rgbModel` color model.

## See Also

reflink:VK_VALVE_video_encode_rgb_conversion, tlink:VkVideoEncodeRgbModelConversionFlagsVALVE, [VkVideoEncodeSessionRgbConversionCreateInfoVALVE](VkVideoEncodeSessionRgbConversionCreateInfoVALVE.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeRgbModelConversionFlagBitsVALVE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkVideoEncodeSessionRgbConversionCreateInfoVALVE](VkVideoEncodeSessionRgbConversionCreateInfoVALVE.md).
