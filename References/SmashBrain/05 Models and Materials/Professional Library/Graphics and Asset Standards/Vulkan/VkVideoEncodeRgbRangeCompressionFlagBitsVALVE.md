---
title: "VkVideoEncodeRgbRangeCompressionFlagBitsVALVE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeRgbRangeCompressionFlagBitsVALVE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeRgbRangeCompressionFlagBitsVALVE - Range compression operation to perform for encode rgb conversion

## C Specification

The video encode {RGBprime} range compression to be applied to color
component values of the [encode input picture](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-input-picture) before
video coding is defined by the `rgbRange` member of the
[VkVideoEncodeSessionRgbConversionCreateInfoVALVE](VkVideoEncodeSessionRgbConversionCreateInfoVALVE.md) structure.

The `VkVideoEncodeRgbRangeCompressionFlagBitsVALVE` enum describes
whether color components are encoded using the full range of numerical
values or whether values are reserved for headroom and foot room:

```c
typedef enum VkVideoEncodeRgbRangeCompressionFlagBitsVALVE {
    VK_VIDEO_ENCODE_RGB_RANGE_COMPRESSION_FULL_RANGE_BIT_VALVE = 0x00000001,
    VK_VIDEO_ENCODE_RGB_RANGE_COMPRESSION_NARROW_RANGE_BIT_VALVE = 0x00000002,
} VkVideoEncodeRgbRangeCompressionFlagBitsVALVE;
```

## Description

  * `VK_VIDEO_ENCODE_RGB_RANGE_COMPRESSION_FULL_RANGE_BIT_VALVE`
    specifies the following transformations are applied:
\begin{aligned}
Y' &= C'_{rgba}[G] \\
C_B &= C'_{rgba}[B] - {{2^{(n-1)}}\over{(2^n) - 1}} \\
C_R &= C'_{rgba}[R] - {{2^{(n-1)}}\over{(2^n) - 1}}
\end{aligned}
**NOTE**
These formulae correspond to the "`full range`" encoding in the
"`Quantization schemes`" chapter of the [Khronos Data Format
Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#data-format).

Should any future amendments be made to the ITU specifications from which
these equations are derived, the formulae used by Vulkan may also be
updated to maintain parity.
  * `VK_VIDEO_ENCODE_RGB_RANGE_COMPRESSION_NARROW_RANGE_BIT_VALVE`
    specifies the following transformations are applied:
\begin{aligned}
Y' &= {{C'_{rgba}[G] \times (2^n-1) - 16\times 2^{n-8}}\over{219\times 2^{n-8}}} \\
C_B &= {{C'_{rgba}[B] \times \left(2^n-1\right) - 128\times 2^{n-8}}\over{224\times 2^{n-8}}} \\
C_R &= {{C'_{rgba}[R] \times \left(2^n-1\right) - 128\times 2^{n-8}}\over{224\times 2^{n-8}}}
\end{aligned}
**NOTE**
These formulae correspond to the "`narrow range`" encoding in the
"`Quantization schemes`" chapter of the [Khronos Data Format
Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#data-format).

Unlike [sampler {YCbCr}
range expansion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-sampler-YCbCr-conversion-rangeexpand), no precision guarantees are made for video encode
{RGBprime} range compression.
  * _n_ is the bit-depth of the components in the bound video session's
    `pictureFormat`.

**NOTE**
Video encode {RGBprime} range compression transformations have the inverse
definition of the [sampler
{YCbCr} range expansion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-sampler-YCbCr-conversion-rangeexpand) transformations.

## See Also

reflink:VK_VALVE_video_encode_rgb_conversion, tlink:VkVideoEncodeRgbRangeCompressionFlagsVALVE, [VkVideoEncodeSessionRgbConversionCreateInfoVALVE](VkVideoEncodeSessionRgbConversionCreateInfoVALVE.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeRgbRangeCompressionFlagBitsVALVE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkVideoEncodeSessionRgbConversionCreateInfoVALVE](VkVideoEncodeSessionRgbConversionCreateInfoVALVE.md).
