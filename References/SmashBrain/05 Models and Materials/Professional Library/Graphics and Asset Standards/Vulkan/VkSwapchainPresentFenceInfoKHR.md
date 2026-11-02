---
title: "VkSwapchainPresentFenceInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSwapchainPresentFenceInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSwapchainPresentFenceInfoKHR - Fences associated with a vkQueuePresentKHR operation

## C Specification

The `VkSwapchainPresentFenceInfoKHR` structure is defined as:

```c
typedef struct VkSwapchainPresentFenceInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           swapchainCount;
    const VkFence*     pFences;
} VkSwapchainPresentFenceInfoKHR;
```

```c
typedef VkSwapchainPresentFenceInfoKHR VkSwapchainPresentFenceInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchainCount` is the number of swapchains being presented to by
    this command.
  * `pFences` is a list of fences with `swapchainCount` entries.
    Each entry must be dlink:VK_NULL_HANDLE or the handle of a fence to
    signal when the relevant operations on the associated swapchain have
    completed.

## Description

The set of _queue operations_ defined by queuing an image for presentation,
as well as operations performed by the presentation engine, access the
payloads of objects associated with the presentation operation.
The associated objects include:

  * The swapchain image, its implicitly bound memory, and any other
    resources bound to that memory.
  * The wait semaphores specified when queuing the image for presentation.

The application can provide a fence that the implementation
will signal after all such queue operations have completed, and after the
presentation engine has taken a reference to the payloads of all objects
provided in [VkPresentInfoKHR](VkPresentInfoKHR.md)
that the presentation engine accesses as part of the present operation.
The fence may not wait for the present operation to complete.
For all
binary
wait semaphores imported by the presentation engine using the equivalent of
reference transference, as described in
Importing Semaphore Payloads, this
fence must not signal until all such semaphore payloads have been reset by
the presentation engine.

The application can destroy the wait semaphores associated with a given
presentation operation when at least one of the associated fences is
signaled, and can destroy the swapchain when the fences associated with all
past presentation requests referring to that swapchain have signaled.

Fences associated with presentations to the same swapchain on the same
`VkQueue` must be signaled in the same order as the present operations.

To specify a fence for each swapchain in a present operation, include the
`VkSwapchainPresentFenceInfoKHR` structure in the `pNext` chain of
the [VkPresentInfoKHR](VkPresentInfoKHR.md) structure.

### Valid Usage
  * 
    `swapchainCount` must be equal to
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`swapchainCount`
  * 
    Each element of `pFences` that is not dlink:VK_NULL_HANDLE must be
    unsignaled
  * 
    Each element of `pFences` that is not dlink:VK_NULL_HANDLE must not
    be associated with any other queue command that has not yet completed
    execution on that queue

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SWAPCHAIN_PRESENT_FENCE_INFO_KHR`
*  `pFences` must be a valid pointer to an array of `swapchainCount` valid or dlink:VK_NULL_HANDLE [VkFence](VkFence.md) handles
*  `swapchainCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkPresentInfoKHR](VkPresentInfoKHR.md)

## See Also

reflink:VK_EXT_swapchain_maintenance1, reflink:VK_KHR_swapchain_maintenance1, [VkFence](VkFence.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSwapchainPresentFenceInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFence](VkFence.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkStructureType](VkStructureType.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).
