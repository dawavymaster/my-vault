---
title: "VkPresentTimingSurfaceCapabilitiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentTimingSurfaceCapabilitiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentTimingSurfaceCapabilitiesEXT - Structure describing present timing capabilities of a surface

## C Specification

The `VkPresentTimingSurfaceCapabilitiesEXT` structure is defined as:

```c
typedef struct VkPresentTimingSurfaceCapabilitiesEXT {
    VkStructureType           sType;
    void*                     pNext;
    VkBool32                  presentTimingSupported;
    VkBool32                  presentAtAbsoluteTimeSupported;
    VkBool32                  presentAtRelativeTimeSupported;
    VkPresentStageFlagsEXT    presentStageQueries;
} VkPresentTimingSurfaceCapabilitiesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `presentTimingSupported` indicates whether querying presentation
    timestamps is supported for a swapchain created from
    [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md)::`surface`.
  * `presentAtAbsoluteTimeSupported` indicates whether a swapchain
    created from [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md)::`surface`
    supports presenting images with absolute times.
  * `presentAtRelativeTimeSupported` indicates whether a swapchain
    created from [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md)::`surface`
    supports presenting images with relative times.
  * `presentStageQueries` is a bitmask of
    [VkPresentStageFlagBitsEXT](VkPresentStageFlagBitsEXT.md) indicating which present stages a
    swapchain created from
    [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md)::`surface` is able to provide
    timing information for.

## Description

If `presentTimingSupported` is `VK_TRUE`, the implementation must
also advertise support for at least the
`VK_PRESENT_STAGE_QUEUE_OPERATIONS_END_BIT_EXT` present stage in
`presentStageQueries`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PRESENT_TIMING_SURFACE_CAPABILITIES_EXT`

### Structure Chaining
Extends the structure::
  * [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md)

## See Also

reflink:VK_EXT_present_timing, `VkBool32`, tlink:VkPresentStageFlagsEXT, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentTimingSurfaceCapabilitiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkPresentStageFlagBitsEXT](VkPresentStageFlagBitsEXT.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md).
