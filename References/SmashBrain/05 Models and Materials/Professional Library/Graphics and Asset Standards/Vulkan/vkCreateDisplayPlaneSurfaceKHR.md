---
title: "vkCreateDisplayPlaneSurfaceKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkCreateDisplayPlaneSurfaceKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateDisplayPlaneSurfaceKHR - Create a `VkSurfaceKHR` structure representing a display plane and mode

## C Specification

A complete display configuration includes a mode, one or more display planes
and any parameters describing their behavior, and parameters describing some
aspects of the images associated with those planes.
Display surfaces describe the configuration of a single plane within a
complete display configuration.
To create a `VkSurfaceKHR` object for a display plane, call:

```c
VkResult vkCreateDisplayPlaneSurfaceKHR(
    VkInstance                                  instance,
    const VkDisplaySurfaceCreateInfoKHR*        pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkSurfaceKHR*                               pSurface);
```

## Parameters

  * `instance` is the instance corresponding to the physical device the
    targeted display is on.
  * `pCreateInfo` is a pointer to a [VkDisplaySurfaceCreateInfoKHR](VkDisplaySurfaceCreateInfoKHR.md)
    structure specifying which mode, plane, and other parameters to use, as
    described below.
  * `pAllocator` is the allocator used for host memory allocated for the
    surface object when there is no more specific allocator available (see
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation)).
  * `pSurface` is a pointer to a `VkSurfaceKHR` handle in which the
    created surface is returned.

## Description

### Valid Usage (Implicit)
*  `instance` must be a valid `VkInstance` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkDisplaySurfaceCreateInfoKHR](VkDisplaySurfaceCreateInfoKHR.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pSurface` must be a valid pointer to a `VkSurfaceKHR` handle

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_display, [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkDisplaySurfaceCreateInfoKHR](VkDisplaySurfaceCreateInfoKHR.md), `VkInstance`, `VkSurfaceKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateDisplayPlaneSurfaceKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkDisplaySurfaceCreateInfoKHR](VkDisplaySurfaceCreateInfoKHR.md), [VkResult](VkResult.md).
