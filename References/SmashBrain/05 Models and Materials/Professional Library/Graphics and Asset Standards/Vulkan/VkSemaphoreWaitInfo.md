---
title: "VkSemaphoreWaitInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkSemaphoreWaitInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSemaphoreWaitInfo - Structure containing information about the semaphore wait condition

## C Specification

The `VkSemaphoreWaitInfo` structure is defined as:

```c
typedef struct VkSemaphoreWaitInfo {
    VkStructureType         sType;
    const void*             pNext;
    VkSemaphoreWaitFlags    flags;
    uint32_t                semaphoreCount;
    const VkSemaphore*      pSemaphores;
    const uint64_t*         pValues;
} VkSemaphoreWaitInfo;
```

```c
typedef VkSemaphoreWaitInfo VkSemaphoreWaitInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkSemaphoreWaitFlagBits` specifying
    additional parameters for the semaphore wait operation.
  * `semaphoreCount` is the number of semaphores to wait on.
  * `pSemaphores` is a pointer to an array of `semaphoreCount`
    semaphore handles to wait on.
  * `pValues` is a pointer to an array of `semaphoreCount` timeline
    semaphore values.

## Description

### Valid Usage
  * 
    All of the elements of `pSemaphores` must reference a semaphore
    that was created with a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_TIMELINE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SEMAPHORE_WAIT_INFO`
*  `pNext` must be `NULL`
*  If `flags` is not `0`, `flags` must be a valid combination of `VkSemaphoreWaitFlagBits` values
*  `pSemaphores` must be a valid pointer to an array of `semaphoreCount` valid [VkSemaphore](VkSemaphore.md) handles
*  `pValues` must be a valid pointer to an array of `semaphoreCount` `uint64_t` values
*  `semaphoreCount` must be greater than `0`

## See Also

reflink:VK_KHR_timeline_semaphore, reflink:VK_VERSION_1_2, [VkSemaphore](VkSemaphore.md), tlink:VkSemaphoreWaitFlags, [VkStructureType](VkStructureType.md), [vkWaitSemaphores](vkWaitSemaphores.md), [vkWaitSemaphores](vkWaitSemaphores.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSemaphoreWaitInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md), [vkWaitSemaphores](vkWaitSemaphores.md).
