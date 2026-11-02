---
title: "VkVideoEncodeQualityLevelInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc"
license: "CC-BY-4.0"
---

# VkVideoEncodeQualityLevelInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/video/encode.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoEncodeQualityLevelInfoKHR - Structure specifying used video encode quality level

## C Specification

The `VkVideoEncodeQualityLevelInfoKHR` structure is defined as:

```c
typedef struct VkVideoEncodeQualityLevelInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           qualityLevel;
} VkVideoEncodeQualityLevelInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `qualityLevel` is the used video encode quality level.

## Description

This structure can be specified in the following places:

  * In the `pNext` chain of [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md)
    to specify the video encode quality level to use for a video session
    parameters object created for a video encode session.
    If no instance of this structure is included in the `pNext` chain of
    [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md), then the video session
    parameters object is created with a video encode quality level of zero.
  * In the `pNext` chain of `VkVideoCodingControlInfoKHR` to change
    the video encode quality level state of the bound video session.

### Valid Usage
  * 
    `qualityLevel` must be less than
    [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md)::`maxQualityLevels`, as returned
    by [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md) for the used video
    profile

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_ENCODE_QUALITY_LEVEL_INFO_KHR`

### Structure Chaining
Extends the structures::
  * `VkVideoCodingControlInfoKHR`
  * [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md)

## See Also

reflink:VK_KHR_video_encode_queue, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoEncodeQualityLevelInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkVideoEncodeCapabilitiesKHR](VkVideoEncodeCapabilitiesKHR.md), [VkVideoSessionParametersCreateInfoKHR](VkVideoSessionParametersCreateInfoKHR.md), [vkGetPhysicalDeviceVideoCapabilitiesKHR](vkGetPhysicalDeviceVideoCapabilitiesKHR.md).
