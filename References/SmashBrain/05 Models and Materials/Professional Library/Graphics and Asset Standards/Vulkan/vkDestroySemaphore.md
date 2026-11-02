---
title: "vkDestroySemaphore"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkDestroySemaphore

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDestroySemaphore - Destroy a semaphore object

## C Specification

To destroy a semaphore, call:

```c
void vkDestroySemaphore(
    VkDevice                                    device,
    VkSemaphore                                 semaphore,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `device` is the logical device that destroys the semaphore.
  * `semaphore` is the handle of the semaphore to destroy.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.

## Description

### Valid Usage
  * 
All
    submitted batches that refer to `semaphore` must have completed
    execution
  * 
    If [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `semaphore` was
    created, a compatible set of callbacks must be provided here
  * 
    If no [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `semaphore` was
    created, `pAllocator` must be `NULL`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `semaphore` is not dlink:VK_NULL_HANDLE, `semaphore` must be a valid [VkSemaphore](VkSemaphore.md) handle
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  If `semaphore` is a valid handle, it must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `semaphore` must be externally synchronized

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkSemaphore](VkSemaphore.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDestroySemaphore).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkSemaphore](VkSemaphore.md).
