---
title: "VkSharedPresentSurfaceCapabilities2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSharedPresentSurfaceCapabilities2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSharedPresentSurfaceCapabilities2KHR - Structure describing capabilities of a surface for shared presentation

## C Specification

The `VkSharedPresentSurfaceCapabilities2KHR` structure is defined as:

```c
typedef struct VkSharedPresentSurfaceCapabilities2KHR {
    VkStructureType          sType;
    void*                    pNext;
    VkImageUsageFlags2KHR    sharedPresentSupportedUsageFlags;
} VkSharedPresentSurfaceCapabilities2KHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `sharedPresentSupportedUsageFlags` is a bitmask of
    [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md) representing the ways the application
    can use the shared presentable image from a swapchain created with
    [VkPresentModeKHR](VkPresentModeKHR.md) set to
    `VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR` or
    `VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR` for the surface on
    the specified device.
    `VK_IMAGE_USAGE_2_COLOR_ATTACHMENT_BIT_KHR` must be included in the
    set but implementations may support additional usages.

## Description

This structure can be included in the `pNext` chain of
[VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md) to determine supported usage when using
`VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR` or
`VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR` presentation mode.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SHARED_PRESENT_SURFACE_CAPABILITIES_2_KHR`

### Structure Chaining
Extends the structure::
  * [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md)

## See Also

reflink:VK_KHR_extended_flags, reflink:VK_KHR_shared_presentable_image, tlink:VkImageUsageFlags2KHR, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSharedPresentSurfaceCapabilities2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md), [VkPresentModeKHR](VkPresentModeKHR.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md).
