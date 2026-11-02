---
title: "VkClearColorValue"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc"
license: "CC-BY-4.0"
---

# VkClearColorValue

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkClearColorValue - Structure specifying a clear color value

## C Specification

The `VkClearColorValue` structure is defined as:

```c
typedef union VkClearColorValue {
    float       float32[4];
    int32_t     int32[4];
    uint32_t    uint32[4];
} VkClearColorValue;
```

## Members

  * `float32` are the color clear values when the format of the image or
    attachment is one of the [numeric formats](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-numericformat) with
    a numeric type that is floating-point.
    Floating-point values are automatically converted to the format of the
    image, with the clear value being treated as linear if the image is
    sRGB.
  * `int32` are the color clear values when the format of the image or
    attachment has a numeric type that is signed integer (etext:SINT).
    Signed integer values are converted to the format of the image by
    casting to the smaller type (with negative 32-bit values mapping to
    negative values in the smaller type).
    If the integer clear value is not representable in the target type (e.g.
    would overflow in conversion to that type), the clear value is
    undefined:.
  * `uint32` are the color clear values when the format of the image or
    attachment has a numeric type that is unsigned integer (etext:UINT).
    Unsigned integer values are converted to the format of the image by
    casting to the integer type with fewer bits.

## Description

The four array elements of the clear color map to R, G, B, and A components
of image formats, in order.

If the image has more than one sample, the same value is written to all
samples for any pixels being cleared.

If the image or attachment format has a 64-bit component width, the first 2
array elements of each of the arrays above are reinterpreted as a single
64-bit element for the R component.
The next 2 array elements are used in the same way for the G component.
In other words, the union behaves as if it had the following additional
members:

```c
double float64[2];
int64_t int64[2];
uint64_t uint64[2];
```

## See Also

reflink:VK_VERSION_1_0, `VkClearValue`, [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md), [vkCmdClearColorImage](vkCmdClearColorImage.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkClearColorValue).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkSamplerCustomBorderColorCreateInfoEXT](VkSamplerCustomBorderColorCreateInfoEXT.md), [vkCmdClearColorImage](vkCmdClearColorImage.md).
