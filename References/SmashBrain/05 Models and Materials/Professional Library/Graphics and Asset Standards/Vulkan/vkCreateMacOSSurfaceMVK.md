---
title: "vkCreateMacOSSurfaceMVK"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkCreateMacOSSurfaceMVK

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateMacOSSurfaceMVK - Create a VkSurfaceKHR object for a macOS NSView

## C Specification

To create a `VkSurfaceKHR` object for a macOS `NSView` or
`CAMetalLayer`, call:

```c
VkResult vkCreateMacOSSurfaceMVK(
    VkInstance                                  instance,
    const VkMacOSSurfaceCreateInfoMVK*          pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkSurfaceKHR*                               pSurface);
```

## Parameters

  * `instance` is the instance with which to associate the surface.
  * `pCreateInfo` is a pointer to a `VkMacOSSurfaceCreateInfoMVK`
    structure containing parameters affecting the creation of the surface
    object.
  * `pAllocator` is the allocator used for host memory allocated for the
    surface object when there is no more specific allocator available (see
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation)).
  * `pSurface` is a pointer to a `VkSurfaceKHR` handle in which the
    created surface object is returned.

## Description

**NOTE**
The `vkCreateMacOSSurfaceMVK` function is considered legacy and has been
superseded by [vkCreateMetalSurfaceEXT](vkCreateMetalSurfaceEXT.md) from the
``VK_EXT_metal_surface`` extension.

### Valid Usage (Implicit)
*  `instance` must be a valid `VkInstance` handle
*  `pCreateInfo` must be a valid pointer to a valid `VkMacOSSurfaceCreateInfoMVK` structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pSurface` must be a valid pointer to a `VkSurfaceKHR` handle

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_NATIVE_WINDOW_IN_USE_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_MVK_macos_surface, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkInstance`, `VkMacOSSurfaceCreateInfoMVK`, `VkSurfaceKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateMacOSSurfaceMVK).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkResult](VkResult.md), [vkCreateMetalSurfaceEXT](vkCreateMetalSurfaceEXT.md).
