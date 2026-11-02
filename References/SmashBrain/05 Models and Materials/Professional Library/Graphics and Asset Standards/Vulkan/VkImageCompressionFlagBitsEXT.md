---
title: "VkImageCompressionFlagBitsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageCompressionFlagBitsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageCompressionFlagBitsEXT - Bitmask specifying image compression controls

## C Specification

Possible values of [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)::`flags`,
specifying compression controls for an image, are:

```c
typedef enum VkImageCompressionFlagBitsEXT {
    VK_IMAGE_COMPRESSION_DEFAULT_EXT = 0,
    VK_IMAGE_COMPRESSION_FIXED_RATE_DEFAULT_EXT = 0x00000001,
    VK_IMAGE_COMPRESSION_FIXED_RATE_EXPLICIT_EXT = 0x00000002,
    VK_IMAGE_COMPRESSION_DISABLED_EXT = 0x00000004,
} VkImageCompressionFlagBitsEXT;
```

## Description

  * `VK_IMAGE_COMPRESSION_DEFAULT_EXT` specifies that the default image
    compression setting is used.
    Implementations must not apply fixed-rate compression.
  * `VK_IMAGE_COMPRESSION_FIXED_RATE_DEFAULT_EXT` specifies that the
    implementation may choose any supported fixed-rate compression setting
    in an implementation-defined manner based on the properties of the
    image.
  * `VK_IMAGE_COMPRESSION_FIXED_RATE_EXPLICIT_EXT` specifies that
    fixed-rate compression may be used and that the allowed compression
    rates are specified by
    [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)::`pFixedRateFlags`.
  * `VK_IMAGE_COMPRESSION_DISABLED_EXT` specifies that all lossless and
    fixed-rate compression should be disabled.

If [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)::`flags` is
`VK_IMAGE_COMPRESSION_FIXED_RATE_EXPLICIT_EXT`, then the etext:i^th^
member of the `pFixedRateFlags` array specifies the allowed compression
rates for the image's etext:i^th^ plane.

**NOTE**
If `VK_IMAGE_COMPRESSION_DISABLED_EXT` is included in
[VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)::`flags`, both lossless and
fixed-rate compression will be disabled.
This is likely to have a negative impact on performance and is only intended
to be used for debugging purposes.

## See Also

reflink:VK_EXT_image_compression_control, tlink:VkImageCompressionFlagsEXT

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageCompressionFlagBitsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md).
