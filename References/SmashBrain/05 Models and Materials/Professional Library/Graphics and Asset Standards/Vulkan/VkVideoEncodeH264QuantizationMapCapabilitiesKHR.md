---
title: "VkVideoEncodeH264QuantizationMapCapabilitiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeH264QuantizationMapCapabilitiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeH264QuantizationMapCapabilitiesKHR - Structure describing H.264 encode quantization map capabilities

## C Specification

When calling [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) to query the
capabilities of an [H.264 encode profile](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-profile), the
`VkVideoEncodeH264QuantizationMapCapabilitiesKHR` structure can be
included in the `pNext` chain of the [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)
structure to retrieve additional video encode quantization map capabilities
specific to H.264 encode profiles.

The `VkVideoEncodeH264QuantizationMapCapabilitiesKHR` structure is
defined as:

```c
typedef struct VkVideoEncodeH264QuantizationMapCapabilitiesKHR {
    VkStructureType    sType;
    void*              pNext;
    int32_t            minQpDelta;
    int32_t            maxQpDelta;
} VkVideoEncodeH264QuantizationMapCapabilitiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `minQpDelta` indicates the minimum QP delta value supported for
    [H.264 QP delta maps](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-qp-delta-map).
  * `maxQpDelta` indicates the maximum QP delta value supported for
    [H.264 QP delta maps](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#encode-h264-qp-delta-map).

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_H264_QUANTIZATION_MAP_CAPABILITIES_KHR`

### Structure Chaining
Extends the structure::
  * [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md)

## See Also

reflink:VK_KHR_video_encode_h264, reflink:VK_KHR_video_encode_quantization_map, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeH264QuantizationMapCapabilitiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoCapabilitiesKHR](VkVideoCapabilitiesKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
