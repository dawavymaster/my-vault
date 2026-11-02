---
title: "VkVideoFormatAV1QuantizationMapPropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoFormatAV1QuantizationMapPropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoFormatAV1QuantizationMapPropertiesKHR - Structure describing AV1 quantization map properties

## C Specification

When calling [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md), the
`VkVideoFormatAV1QuantizationMapPropertiesKHR` structure can be
included in the `pNext` chain of the [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)
structure to retrieve video format properties specific to video encode
quantization maps used with an [AV1 encode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-av1-profile).

The `VkVideoFormatAV1QuantizationMapPropertiesKHR` structure is defined
as:

```c
typedef struct VkVideoFormatAV1QuantizationMapPropertiesKHR {
    VkStructureType                           sType;
    void*                                     pNext;
    VkVideoEncodeAV1SuperblockSizeFlagsKHR    compatibleSuperblockSizes;
} VkVideoFormatAV1QuantizationMapPropertiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `compatibleSuperblockSizes` is a bitmask of
    `VkVideoEncodeAV1SuperblockSizeFlagBitsKHR` indicating the AV1
    superblock sizes that quantization maps using this video format are
    compatible with.
**NOTE**
The value of `compatibleSuperblockSizes` does not limit the use of the
specific quantization map format, but does limit the implementation in being
able to encode pictures with superblock sizes not included in
`compatibleSuperblockSizes` but otherwise supported by the used video
profile, as indicated by
[VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md)::`superblockSizes`.
In particular, using smaller
[quantization map texel sizes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-quantization-map-texel-size) may
prevent implementations from encoding with larger superblock sizes which may
have a negative impact on the efficiency of the encoder.

## Description

The values returned in this structure are only defined if the allowed image
usage flags returned in
[VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)::`imageUsageFlags` for this video
format include
`VK_IMAGE_USAGE_VIDEO_ENCODE_QUANTIZATION_DELTA_MAP_BIT_KHR` or
`VK_IMAGE_USAGE_VIDEO_ENCODE_EMPHASIS_MAP_BIT_KHR`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_FORMAT_AV1_QUANTIZATION_MAP_PROPERTIES_KHR`

### Structure Chaining
Extends the structure::
  * [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)

## See Also

reflink:VK_KHR_video_encode_av1, reflink:VK_KHR_video_encode_quantization_map, [VkStructureType](VkStructureType.md), tlink:VkVideoEncodeAV1SuperblockSizeFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoFormatAV1QuantizationMapPropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeAV1CapabilitiesKHR](VkVideoEncodeAV1CapabilitiesKHR.md), [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md), [vkGetPhysicalDeviceVideoFormatPropertiesKHR](vkGetPhysicalDeviceVideoFormatPropertiesKHR.md).
