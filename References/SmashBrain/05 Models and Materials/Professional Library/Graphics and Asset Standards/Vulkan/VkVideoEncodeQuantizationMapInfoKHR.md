---
title: "VkVideoEncodeQuantizationMapInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeQuantizationMapInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeQuantizationMapInfoKHR - Structure specifying quantization map information to use for video encode operations

## C Specification

The `VkVideoEncodeQuantizationMapInfoKHR` structure can be included in
the `pNext` chain of the [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md) structure passed to
the [vkCmdEncodeVideoKHR](vkCmdEncodeVideoKHR.md) command to specify the quantization map used
by the issued video encode operations.

The `VkVideoEncodeQuantizationMapInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeQuantizationMapInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkImageView        quantizationMap;
    VkExtent2D         quantizationMapExtent;
} VkVideoEncodeQuantizationMapInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `quantizationMap` specifies the image view to use as the
    quantization map.
  * `quantizationMapExtent` specifies the extent of the image subregion
    of `quantizationMap` to use as the quantization map starting at
    offset $(0,0)$.

## Description

### Valid Usage
  * 
    `quantizationMapExtent`.width must be less than or equal to the
    width of `quantizationMap`
  * 
    `quantizationMapExtent`.height must be less than or equal to the
    height of `quantizationMap`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_QUANTIZATION_MAP_INFO_KHR`
*  If `quantizationMap` is not dlink:VK_NULL_HANDLE, `quantizationMap` must be a valid `VkImageView` handle

### Structure Chaining
Extends the structure::
  * [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_quantization_map, `VkExtent2D`, `VkImageView`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeQuantizationMapInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeInfoKHR](VkVideoEncodeInfoKHR.md), [vkCmdEncodeVideoKHR](vkCmdEncodeVideoKHR.md).
