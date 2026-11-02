---
title: "VkSubmitInfo2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkSubmitInfo2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSubmitInfo2 - Structure specifying a queue submit operation

## C Specification

The `VkSubmitInfo2` structure is defined as:

```c
typedef struct VkSubmitInfo2 {
    VkStructureType                     sType;
    const void*                         pNext;
    VkSubmitFlags                       flags;
    uint32_t                            waitSemaphoreInfoCount;
    const VkSemaphoreSubmitInfo*        pWaitSemaphoreInfos;
    uint32_t                            commandBufferInfoCount;
    const VkCommandBufferSubmitInfo*    pCommandBufferInfos;
    uint32_t                            signalSemaphoreInfoCount;
    const VkSemaphoreSubmitInfo*        pSignalSemaphoreInfos;
} VkSubmitInfo2;
```

```c
typedef VkSubmitInfo2 VkSubmitInfo2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkSubmitFlagBits`.
  * `waitSemaphoreInfoCount` is the number of elements in
    `pWaitSemaphoreInfos`.
  * `pWaitSemaphoreInfos` is a pointer to an array of
    [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md) structures defining
    [semaphore wait operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-waiting).
  * `commandBufferInfoCount` is the number of elements in
    `pCommandBufferInfos` and the number of command buffers to execute
    in the batch.
  * `pCommandBufferInfos` is a pointer to an array of
    [VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md) structures describing command buffers to
    execute in the batch.
  * `signalSemaphoreInfoCount` is the number of elements in
    `pSignalSemaphoreInfos`.
  * `pSignalSemaphoreInfos` is a pointer to an array of
    [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md) describing
    [semaphore signal operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling).

## Description

### Valid Usage
  * 
    If the same semaphore is used as the `semaphore` member of both an
    element of `pSignalSemaphoreInfos` and `pWaitSemaphoreInfos`,
    and that semaphore is a timeline semaphore, the `value` member of
    the `pSignalSemaphoreInfos` element must be greater than the
    `value` member of the `pWaitSemaphoreInfos` element
  * 
    If the `semaphore` member of any element of
    `pSignalSemaphoreInfos` is a timeline semaphore, the `value`
    member of that element must have a value greater than the current value
    of the semaphore when the [semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling) is executed
  * 
    If the `semaphore` member of any element of
    `pSignalSemaphoreInfos` is a timeline semaphore, the `value`
    member of that element must have a value which does not differ from the
    current value of the semaphore or the value of any outstanding semaphore
    wait or signal operation on that semaphore by more than
    [`maxTimelineSemaphoreValueDifference`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxTimelineSemaphoreValueDifference)
  * 
    If the `semaphore` member of any element of
    `pWaitSemaphoreInfos` is a timeline semaphore, the `value`
    member of that element must have a value which does not differ from the
    current value of the semaphore or the value of any outstanding semaphore
    wait or signal operation on that semaphore by more than
    [`maxTimelineSemaphoreValueDifference`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxTimelineSemaphoreValueDifference)
  * 
    If `flags` includes `VK_SUBMIT_PROTECTED_BIT`, all elements of
    `pCommandBuffers` must be protected command buffers
  * 
    If `flags` does not include `VK_SUBMIT_PROTECTED_BIT`, each
    element of `pCommandBuffers` must not be a protected command buffer
  * 
    If any `commandBuffer` member of an element of
    `pCommandBufferInfos` contains any [resumed
    render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), they must be suspended by a render pass
    instance earlier in submission order within `pCommandBufferInfos`
  * 
    If any `commandBuffer` member of an element of
    `pCommandBufferInfos` contains any [suspended
    render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), they must be resumed by a render pass instance
    later in submission order within `pCommandBufferInfos`
  * 
    If any `commandBuffer` member of an element of
    `pCommandBufferInfos` contains any [suspended
    render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), there must be no action or synchronization
    commands between that render pass instance and the render pass instance
    that resumes it
  * 
    If any `commandBuffer` member of an element of
    `pCommandBufferInfos` contains any [suspended
    render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), there must be no render pass instances between
    that render pass instance and the render pass instance that resumes it
  * 
    If the [`variableSampleLocations`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-variableSampleLocations)
    limit is not supported, and any `commandBuffer` member of an element
    of `pCommandBufferInfos` contains any [suspended render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), where a graphics pipeline has been
    bound, any pipelines bound in the render pass instance that resumes it,
    or any subsequent render pass instances that resume from that one and so
    on, must use the same sample locations
  * 
    If the `pNext` chain of this structure includes a
    `VkFrameBoundaryTensorsARM` structure then it must also include a
    [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md) structure
  * 
    If at least one [VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md) structure in
    `pCommandBufferInfos` references a `commandBuffer` allocated
    from a pool that was created with a
    `VkDataGraphProcessingEngineCreateInfoARM` structure in the
    `pNext` chain of [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md) that included a
    foreign data graph processing engine in its `pProcessingEngines`
    member, then `pWaitSemaphoreInfos` and `pSignalSemaphoreInfos`
    must only reference `semaphore` objects that were created from
    external handle types reported as supported in a
    `VkQueueFamilyDataGraphProcessingEnginePropertiesARM`::`foreignSemaphoreHandleTypes`
    structure via
    [vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM.md)
    with a `queueFamilyIndex` matching the one the command pool was
    created for, for all the foreign data graph processing engines that were
    part of the `VkDataGraphProcessingEngineCreateInfoARM` used to
    create the command pool

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SUBMIT_INFO_2`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md), `VkFrameBoundaryTensorsARM`, [VkLatencySubmissionPresentIdNV](VkLatencySubmissionPresentIdNV.md), `VkPerformanceQuerySubmitInfoKHR`, [VkWin32KeyedMutexAcquireReleaseInfoKHR](VkWin32KeyedMutexAcquireReleaseInfoKHR.md), or [VkWin32KeyedMutexAcquireReleaseInfoNV](VkWin32KeyedMutexAcquireReleaseInfoNV.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkSubmitFlagBits` values
*  If `waitSemaphoreInfoCount` is not `0`, `pWaitSemaphoreInfos` must be a valid pointer to an array of `waitSemaphoreInfoCount` valid [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md) structures
*  If `commandBufferInfoCount` is not `0`, `pCommandBufferInfos` must be a valid pointer to an array of `commandBufferInfoCount` valid [VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md) structures
*  If `signalSemaphoreInfoCount` is not `0`, `pSignalSemaphoreInfos` must be a valid pointer to an array of `signalSemaphoreInfoCount` valid [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md) structures

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, [VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md), [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md), [VkStructureType](VkStructureType.md), tlink:VkSubmitFlags, [vkQueueSubmit2](vkQueueSubmit2.md), [vkQueueSubmit2](vkQueueSubmit2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubmitInfo2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md), [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md), [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md), [VkLatencySubmissionPresentIdNV](VkLatencySubmissionPresentIdNV.md), [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md), [VkStructureType](VkStructureType.md), [VkWin32KeyedMutexAcquireReleaseInfoKHR](VkWin32KeyedMutexAcquireReleaseInfoKHR.md), [VkWin32KeyedMutexAcquireReleaseInfoNV](VkWin32KeyedMutexAcquireReleaseInfoNV.md), [vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM.md), [vkQueueSubmit2](vkQueueSubmit2.md).
