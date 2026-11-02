---
title: "VkVideoProfileListInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkVideoProfileListInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkVideoProfileListInfoKHR - Structure specifying one or more video profiles used in conjunction

## C Specification

The `VkVideoProfileListInfoKHR` structure is defined as:

```c
typedef struct VkVideoProfileListInfoKHR {
    VkStructureType                 sType;
    const void*                     pNext;
    uint32_t                        profileCount;
    const VkVideoProfileInfoKHR*    pProfiles;
} VkVideoProfileListInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `profileCount` is the number of elements in the `pProfiles`
    array.
  * `pProfiles` is a pointer to an array of [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)
    structures.

## Description

**NOTE**
Video transcoding is an example of a use case that necessitates the
specification of multiple profiles in various contexts.

When the application provides a video decode profile and one or more video
encode profiles in the profile list, the implementation ensures that any
capabilities returned or resources created are suitable for the video
transcoding use cases without the need for manual data transformations.

### Valid Usage
  * 
    `pProfiles` must not contain more than one element whose
    `videoCodecOperation` member specifies a decode operation

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_VIDEO_PROFILE_LIST_INFO_KHR`
*  If `profileCount` is not `0`, `pProfiles` must be a valid pointer to an array of `profileCount` valid [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md) structures

### Structure Chaining
Extends the structures::
  * [VkBufferCreateInfo](VkBufferCreateInfo.md)
  * [VkImageCreateInfo](VkImageCreateInfo.md)
  * [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)
  * `VkPhysicalDeviceVideoFormatInfoKHR`

## See Also

reflink:VK_KHR_video_queue, [VkStructureType](VkStructureType.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkVideoProfileListInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkStructureType](VkStructureType.md), [VkVideoProfileInfoKHR](VkVideoProfileInfoKHR.md).
