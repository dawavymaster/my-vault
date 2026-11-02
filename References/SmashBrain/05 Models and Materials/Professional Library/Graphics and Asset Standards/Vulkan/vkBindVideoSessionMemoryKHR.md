---
title: "vkBindVideoSessionMemoryKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc"
license: "CC-BY-4.0"
---

# vkBindVideoSessionMemoryKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/videocoding.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkBindVideoSessionMemoryKHR - Bind Video Memory

## C Specification

To attach memory to a video session object, call:

```c
VkResult vkBindVideoSessionMemoryKHR(
    VkDevice                                    device,
    VkVideoSessionKHR                           videoSession,
    uint32_t                                    bindSessionMemoryInfoCount,
    const VkBindVideoSessionMemoryInfoKHR*      pBindSessionMemoryInfos);
```

## Parameters

  * `device` is the logical device that owns the video session.
  * `videoSession` is the video session to be bound with device memory.
  * `bindSessionMemoryInfoCount` is the number of elements in
    `pBindSessionMemoryInfos`.
  * `pBindSessionMemoryInfos` is a pointer to an array of
    `bindSessionMemoryInfoCount` [VkBindVideoSessionMemoryInfoKHR](VkBindVideoSessionMemoryInfoKHR.md)
    structures specifying memory regions to be bound to specific memory
    bindings of the video session.

## Description

The valid usage statements below refer to the `VkMemoryRequirements`
structure corresponding to a specific element of
`pBindSessionMemoryInfos`, which is defined as follows:

  * If the `memoryBindIndex` member of the element of
    `pBindSessionMemoryInfos` in question matches the
    `memoryBindIndex` member of one of the elements returned in
    `pMemoryRequirements` when
    [vkGetVideoSessionMemoryRequirementsKHR](vkGetVideoSessionMemoryRequirementsKHR.md) is called with the same
    `videoSession` and with `pMemoryRequirementsCount` equal to
    `bindSessionMemoryInfoCount`, then the `memoryRequirements`
    member of that element of `pMemoryRequirements` is the
    `VkMemoryRequirements` structure corresponding to the element of
    `pBindSessionMemoryInfos` in question.
  * Otherwise the element of `pBindSessionMemoryInfos` in question is
    said to not have a corresponding `VkMemoryRequirements` structure.

### Valid Usage
  * 
    The memory binding of `videoSession` identified by the
    `memoryBindIndex` member of any element of
    `pBindSessionMemoryInfos` must not already be backed by a memory
    object
  * 
    The `memoryBindIndex` member of each element of
    `pBindSessionMemoryInfos` must be unique within
    `pBindSessionMemoryInfos`
  * 
    Each element of `pBindSessionMemoryInfos` must have a corresponding
    `VkMemoryRequirements` structure
  * 
    If an element of `pBindSessionMemoryInfos` has a corresponding
    `VkMemoryRequirements` structure, then the `memory` member of
    that element of `pBindSessionMemoryInfos` must have been allocated
    using one of the memory types allowed in the `memoryTypeBits` member
    of the corresponding `VkMemoryRequirements` structure
  * 
    If an element of `pBindSessionMemoryInfos` has a corresponding
    `VkMemoryRequirements` structure, then the `memoryOffset` member
    of that element of `pBindSessionMemoryInfos` must be an integer
    multiple of the `alignment` member of the corresponding
    `VkMemoryRequirements` structure
  * 
    If an element of `pBindSessionMemoryInfos` has a corresponding
    `VkMemoryRequirements` structure, then the `memorySize` member
    of that element of `pBindSessionMemoryInfos` must equal the
    `size` member of the corresponding `VkMemoryRequirements`
    structure

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `videoSession` must be a valid `VkVideoSessionKHR` handle
*  `pBindSessionMemoryInfos` must be a valid pointer to an array of `bindSessionMemoryInfoCount` valid [VkBindVideoSessionMemoryInfoKHR](VkBindVideoSessionMemoryInfoKHR.md) structures
*  `bindSessionMemoryInfoCount` must be greater than `0`
*  `videoSession` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `videoSession` must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_video_queue, [VkBindVideoSessionMemoryInfoKHR](VkBindVideoSessionMemoryInfoKHR.md), `VkDevice`, `VkVideoSessionKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkBindVideoSessionMemoryKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindVideoSessionMemoryInfoKHR](VkBindVideoSessionMemoryInfoKHR.md), [VkResult](VkResult.md), [vkGetVideoSessionMemoryRequirementsKHR](vkGetVideoSessionMemoryRequirementsKHR.md).
