---
title: "VkBindVideoSessionMemoryInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# VkBindVideoSessionMemoryInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBindVideoSessionMemoryInfoKHR - Structure specifying memory bindings for a video session object

## C Specification

The `VkBindVideoSessionMemoryInfoKHR` structure is defined as:

```c
typedef struct VkBindVideoSessionMemoryInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           memoryBindIndex;
    VkDeviceMemory     memory;
    VkDeviceSize       memoryOffset;
    VkDeviceSize       memorySize;
} VkBindVideoSessionMemoryInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `memoryBindIndex` is the memory binding index to bind memory to.
  * `memory` is the allocated device memory to be bound to the video
    session's memory binding with index `memoryBindIndex`.
  * `memoryOffset` is the start offset of the region of `memory`
    which is to be bound.
  * `memorySize` is the size in bytes of the region of `memory`,
    starting from `memoryOffset` bytes, to be bound.

## Description

### Valid Usage
  * 
    `memoryOffset` must be less than the size of `memory`
  * 
    `memorySize` must be less than or equal to the size of `memory`
    minus `memoryOffset`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_VIDEO_SESSION_MEMORY_INFO_KHR`
*  `pNext` must be `NULL`
*  `memory` must be a valid `VkDeviceMemory` handle

## See Also

reflink:VK_KHR_video_queue, `VkDeviceMemory`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), [vkBindVideoSessionMemoryKHR](vkBindVideoSessionMemoryKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindVideoSessionMemoryInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkBindVideoSessionMemoryKHR](vkBindVideoSessionMemoryKHR.md).
