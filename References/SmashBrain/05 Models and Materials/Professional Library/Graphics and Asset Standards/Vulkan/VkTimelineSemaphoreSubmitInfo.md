---
title: "VkTimelineSemaphoreSubmitInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkTimelineSemaphoreSubmitInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkTimelineSemaphoreSubmitInfo - Structure specifying signal and wait values for timeline semaphores

## C Specification

To specify the values to use when waiting for and signaling semaphores
created with a `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_TIMELINE`,
add a `VkTimelineSemaphoreSubmitInfo` structure to the `pNext` chain
of the [VkSubmitInfo](VkSubmitInfo.md) structure when using [vkQueueSubmit](vkQueueSubmit.md)
or the [VkBindSparseInfo](VkBindSparseInfo.md) structure when using [vkQueueBindSparse](vkQueueBindSparse.md)
.
The `VkTimelineSemaphoreSubmitInfo` structure is defined as:

```c
typedef struct VkTimelineSemaphoreSubmitInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           waitSemaphoreValueCount;
    const uint64_t*    pWaitSemaphoreValues;
    uint32_t           signalSemaphoreValueCount;
    const uint64_t*    pSignalSemaphoreValues;
} VkTimelineSemaphoreSubmitInfo;
```

```c
typedef VkTimelineSemaphoreSubmitInfo VkTimelineSemaphoreSubmitInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `waitSemaphoreValueCount` is the number of semaphore wait values
    specified in `pWaitSemaphoreValues`.
  * `pWaitSemaphoreValues` is a pointer to an array of
    `waitSemaphoreValueCount` values for the corresponding semaphores in
    [VkSubmitInfo](VkSubmitInfo.md)::`pWaitSemaphores` to wait for.
  * `signalSemaphoreValueCount` is the number of semaphore signal values
    specified in `pSignalSemaphoreValues`.
  * `pSignalSemaphoreValues` is a pointer to an array of
    `signalSemaphoreValueCount` values for the corresponding semaphores
    in [VkSubmitInfo](VkSubmitInfo.md)::`pSignalSemaphores` to set when signaled.

## Description

If the semaphore in [VkSubmitInfo](VkSubmitInfo.md)::`pWaitSemaphores` or
[VkSubmitInfo](VkSubmitInfo.md)::`pSignalSemaphores` corresponding to an entry in
`pWaitSemaphoreValues` or `pSignalSemaphoreValues` respectively was
not created with a `VkSemaphoreType` of
`VK_SEMAPHORE_TYPE_TIMELINE`, the implementation must ignore the value
in the `pWaitSemaphoreValues` or `pSignalSemaphoreValues` entry.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TIMELINE_SEMAPHORE_SUBMIT_INFO`
*  If `waitSemaphoreValueCount` is not `0`, `pWaitSemaphoreValues` must be a valid pointer to an array of `waitSemaphoreValueCount` `uint64_t` values
*  If `signalSemaphoreValueCount` is not `0`, `pSignalSemaphoreValues` must be a valid pointer to an array of `signalSemaphoreValueCount` `uint64_t` values

### Structure Chaining
Extends the structures::
  * [VkBindSparseInfo](VkBindSparseInfo.md)
  * [VkSubmitInfo](VkSubmitInfo.md)

## See Also

reflink:VK_KHR_timeline_semaphore, reflink:VK_VERSION_1_2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTimelineSemaphoreSubmitInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindSparseInfo](VkBindSparseInfo.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo](VkSubmitInfo.md), [vkQueueBindSparse](vkQueueBindSparse.md), [vkQueueSubmit](vkQueueSubmit.md).
