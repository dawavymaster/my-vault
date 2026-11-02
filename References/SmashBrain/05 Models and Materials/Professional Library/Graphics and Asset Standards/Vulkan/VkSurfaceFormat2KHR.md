---
title: "VkSurfaceFormat2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSurfaceFormat2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSurfaceFormat2KHR - Structure describing a supported swapchain format tuple

## C Specification

The `VkSurfaceFormat2KHR` structure is defined as:

```c
typedef struct VkSurfaceFormat2KHR {
    VkStructureType       sType;
    void*                 pNext;
    VkSurfaceFormatKHR    surfaceFormat;
} VkSurfaceFormat2KHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `surfaceFormat` is a `VkSurfaceFormatKHR` structure describing a
    format-color space pair that is compatible with the specified surface.

## Description

If the [`imageCompressionControlSwapchain`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-imageCompressionControlSwapchain) feature is supported and a
[VkImageCompressionPropertiesEXT](VkImageCompressionPropertiesEXT.md) structure is included in the
`pNext` chain of this structure, then it will be filled with the
compression properties that are supported for the `surfaceFormat`.

### Valid Usage
  * 
    If the ``VK_EXT_image_compression_control_swapchain`` extension is
    not supported, the
    `pNext` chain must not include an
    [VkImageCompressionPropertiesEXT](VkImageCompressionPropertiesEXT.md) structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SURFACE_FORMAT_2_KHR`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkImageCompressionPropertiesEXT](VkImageCompressionPropertiesEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_KHR_get_surface_capabilities2, [VkStructureType](VkStructureType.md), `VkSurfaceFormatKHR`, [vkGetPhysicalDeviceSurfaceFormats2KHR](vkGetPhysicalDeviceSurfaceFormats2KHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSurfaceFormat2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCompressionPropertiesEXT](VkImageCompressionPropertiesEXT.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceSurfaceFormats2KHR](vkGetPhysicalDeviceSurfaceFormats2KHR.md).
