---
title: "vkRegisterDisplayEventEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkRegisterDisplayEventEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkRegisterDisplayEventEXT - Signal a fence when a display event occurs

## C Specification

To create a fence that will be signaled when an event occurs on a
`VkDisplayKHR` object, call:

```c
VkResult vkRegisterDisplayEventEXT(
    VkDevice                                    device,
    VkDisplayKHR                                display,
    const VkDisplayEventInfoEXT*                pDisplayEventInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkFence*                                    pFence);
```

## Parameters

  * `device` is a logical device associated with `display`.
  * `display` is the display on which the event may occur.
  * `pDisplayEventInfo` is a pointer to a `VkDisplayEventInfoEXT`
    structure describing the event of interest to the application.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pFence` is a pointer to a handle in which the resulting fence
    object is returned.

## Description

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `display` must be a valid `VkDisplayKHR` handle
*  `pDisplayEventInfo` must be a valid pointer to a valid `VkDisplayEventInfoEXT` structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pFence` must be a valid pointer to a [VkFence](VkFence.md) handle
*  Both of `device`, and `display` must have been created, allocated, or retrieved from the same [VkPhysicalDevice](VkPhysicalDevice.md)

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_display_control, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, `VkDisplayEventInfoEXT`, `VkDisplayKHR`, [VkFence](VkFence.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkRegisterDisplayEventEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkFence](VkFence.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md).
