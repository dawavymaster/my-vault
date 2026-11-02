---
title: "VkSwapchainPresentModeInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSwapchainPresentModeInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSwapchainPresentModeInfoKHR - Presentation modes for a vkQueuePresentKHR operation

## C Specification

The `VkSwapchainPresentModeInfoKHR` structure is defined as:

```c
typedef struct VkSwapchainPresentModeInfoKHR {
    VkStructureType            sType;
    const void*                pNext;
    uint32_t                   swapchainCount;
    const VkPresentModeKHR*    pPresentModes;
} VkSwapchainPresentModeInfoKHR;
```

```c
typedef VkSwapchainPresentModeInfoKHR VkSwapchainPresentModeInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchainCount` is the number of swapchains being presented to by
    this command.
  * `pPresentModes` is a list of presentation modes with
    `swapchainCount` entries.

## Description

If the `pNext` chain of [VkPresentInfoKHR](VkPresentInfoKHR.md) includes a
`VkSwapchainPresentModeInfoKHR` structure, then that structure defines
the presentation modes used for the current and subsequent presentation
operations.

When the application changes present modes with
`VkSwapchainPresentModeInfoKHR`, images that have already been queued
for presentation will continue to be presented according to the previous
present mode.
The current image being queued for presentation and subsequent images will
be presented according to the new present mode.
The behavior during the transition between the two modes is defined as
follows.

  * Transition from `VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR` to
    `VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR`: the presentation engine
    updates the shared presentable image according to the behavior of
    `VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR`.
  * Transition from `VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR` to
    `VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR`: the presentation
    engine may update the shared presentable image or defer that to its
    regular refresh cycle, according to the behavior of
    `VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR`.
  * Transition between `VK_PRESENT_MODE_FIFO_KHR` and
    `VK_PRESENT_MODE_FIFO_RELAXED_KHR`: Images continue to be appended
    to the same FIFO queue, and the behavior with respect to waiting for
    vertical blanking period will follow the new mode for current and
    subsequent images.
  * Transition from `VK_PRESENT_MODE_IMMEDIATE_KHR` to
    `VK_PRESENT_MODE_FIFO_KHR` or `VK_PRESENT_MODE_FIFO_RELAXED_KHR`
    or `VK_PRESENT_MODE_FIFO_LATEST_READY_KHR`
    : As all prior present requests in the
    `VK_PRESENT_MODE_IMMEDIATE_KHR` mode are applied immediately, there
    are no outstanding present operations in this mode, and current and
    subsequent images are appended to the FIFO queue and presented according
    to the new mode.
  * Transition from `VK_PRESENT_MODE_MAILBOX_KHR` to
    `VK_PRESENT_MODE_FIFO_KHR` or `VK_PRESENT_MODE_FIFO_RELAXED_KHR`
    or `VK_PRESENT_MODE_FIFO_LATEST_READY_KHR`
    : Presentation in FIFO modes requires waiting for the next vertical
    blanking period, with `VK_PRESENT_MODE_MAILBOX_KHR` allowing the
    pending present operation to be replaced by a new one.
    In this case, the current present operation will replace the pending
    present operation and is applied according to the new mode.
  * Transition from `VK_PRESENT_MODE_FIFO_KHR` or
    `VK_PRESENT_MODE_FIFO_RELAXED_KHR`
    or `VK_PRESENT_MODE_FIFO_LATEST_READY_KHR`
    to `VK_PRESENT_MODE_IMMEDIATE_KHR` or
    `VK_PRESENT_MODE_MAILBOX_KHR`: If the FIFO queue is empty,
    presentation is done according to the behavior of the new mode.
    If there are present operations in the FIFO queue, once the last present
    operation is performed based on the respective vertical blanking period,
    the current and subsequent updates are applied according to the new
    mode.
  * Transition between `VK_PRESENT_MODE_FIFO_KHR` or
    `VK_PRESENT_MODE_FIFO_RELAXED_KHR`, and
    `VK_PRESENT_MODE_FIFO_LATEST_READY_KHR`: Images continue to be
    appended to the same FIFO queue, and the behavior with respect to
    waiting for vertical blanking period and dequeuing requests will follow
    the new mode for current and subsequent images.
  * The behavior during transition between any other present modes, if
    possible, is implementation-defined.

### Valid Usage
  * 
    `swapchainCount` must be equal to
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`swapchainCount`
  * 
    Each entry in `pPresentModes` must be a presentation mode specified
    in [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md)::`pPresentModes` when
    creating the entry's corresponding swapchain

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SWAPCHAIN_PRESENT_MODE_INFO_KHR`
*  `pPresentModes` must be a valid pointer to an array of `swapchainCount` valid [VkPresentModeKHR](VkPresentModeKHR.md) values
*  `swapchainCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkPresentInfoKHR](VkPresentInfoKHR.md)

## See Also

reflink:VK_EXT_swapchain_maintenance1, reflink:VK_KHR_swapchain_maintenance1, [VkPresentModeKHR](VkPresentModeKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSwapchainPresentModeInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkPresentModeKHR](VkPresentModeKHR.md), [VkStructureType](VkStructureType.md), [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).
