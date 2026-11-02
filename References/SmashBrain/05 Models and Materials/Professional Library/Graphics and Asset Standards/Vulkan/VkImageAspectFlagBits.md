---
title: "VkImageAspectFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageAspectFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageAspectFlagBits - Bitmask specifying which aspects of an image are included in a view

## C Specification

Bits which can be set in an aspect mask to specify aspects of an image for
purposes such as identifying a subresource, are:

```c
typedef enum VkImageAspectFlagBits {
    VK_IMAGE_ASPECT_COLOR_BIT = 0x00000001,
    VK_IMAGE_ASPECT_DEPTH_BIT = 0x00000002,
    VK_IMAGE_ASPECT_STENCIL_BIT = 0x00000004,
    VK_IMAGE_ASPECT_METADATA_BIT = 0x00000008,
  // Provided by VK_VERSION_1_1
    VK_IMAGE_ASPECT_PLANE_0_BIT = 0x00000010,
  // Provided by VK_VERSION_1_1
    VK_IMAGE_ASPECT_PLANE_1_BIT = 0x00000020,
  // Provided by VK_VERSION_1_1
    VK_IMAGE_ASPECT_PLANE_2_BIT = 0x00000040,
  // Provided by VK_VERSION_1_3
    VK_IMAGE_ASPECT_NONE = 0,
  // Provided by VK_EXT_image_drm_format_modifier
    VK_IMAGE_ASPECT_MEMORY_PLANE_0_BIT_EXT = 0x00000080,
  // Provided by VK_EXT_image_drm_format_modifier
    VK_IMAGE_ASPECT_MEMORY_PLANE_1_BIT_EXT = 0x00000100,
  // Provided by VK_EXT_image_drm_format_modifier
    VK_IMAGE_ASPECT_MEMORY_PLANE_2_BIT_EXT = 0x00000200,
  // Provided by VK_EXT_image_drm_format_modifier
    VK_IMAGE_ASPECT_MEMORY_PLANE_3_BIT_EXT = 0x00000400,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_IMAGE_ASPECT_PLANE_0_BIT_KHR = VK_IMAGE_ASPECT_PLANE_0_BIT,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_IMAGE_ASPECT_PLANE_1_BIT_KHR = VK_IMAGE_ASPECT_PLANE_1_BIT,
  // Provided by VK_KHR_sampler_ycbcr_conversion
    VK_IMAGE_ASPECT_PLANE_2_BIT_KHR = VK_IMAGE_ASPECT_PLANE_2_BIT,
  // Provided by VK_KHR_maintenance4
    VK_IMAGE_ASPECT_NONE_KHR = VK_IMAGE_ASPECT_NONE,
} VkImageAspectFlagBits;
```

## Description

  * `VK_IMAGE_ASPECT_NONE` specifies no image aspect, or the image
    aspect is not applicable.
  * `VK_IMAGE_ASPECT_COLOR_BIT` specifies the color aspect.
  * `VK_IMAGE_ASPECT_DEPTH_BIT` specifies the depth aspect.
  * `VK_IMAGE_ASPECT_STENCIL_BIT` specifies the stencil aspect.
  * `VK_IMAGE_ASPECT_METADATA_BIT` specifies the metadata aspect used
    for [sparse resource](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory) operations.
  * `VK_IMAGE_ASPECT_PLANE_0_BIT` specifies plane 0 of a _multi-planar_
    image format.
  * `VK_IMAGE_ASPECT_PLANE_1_BIT` specifies plane 1 of a _multi-planar_
    image format.
  * `VK_IMAGE_ASPECT_PLANE_2_BIT` specifies plane 2 of a _multi-planar_
    image format.
  * `VK_IMAGE_ASPECT_MEMORY_PLANE_0_BIT_EXT` specifies _memory plane_ 0.
  * `VK_IMAGE_ASPECT_MEMORY_PLANE_1_BIT_EXT` specifies _memory plane_ 1.
  * `VK_IMAGE_ASPECT_MEMORY_PLANE_2_BIT_EXT` specifies _memory plane_ 2.
  * `VK_IMAGE_ASPECT_MEMORY_PLANE_3_BIT_EXT` specifies _memory plane_ 3.

## See Also

reflink:VK_VERSION_1_0, [VkBindImagePlaneMemoryInfo](VkBindImagePlaneMemoryInfo.md), [VkDeviceImageMemoryRequirements](VkDeviceImageMemoryRequirements.md), [VkExportMetalTextureInfoEXT](VkExportMetalTextureInfoEXT.md), tlink:VkImageAspectFlags, [VkImagePlaneMemoryRequirementsInfo](VkImagePlaneMemoryRequirementsInfo.md), [VkImportMetalTextureInfoEXT](VkImportMetalTextureInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageAspectFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindImagePlaneMemoryInfo](VkBindImagePlaneMemoryInfo.md), [VkDeviceImageMemoryRequirements](VkDeviceImageMemoryRequirements.md), [VkExportMetalTextureInfoEXT](VkExportMetalTextureInfoEXT.md), [VkImagePlaneMemoryRequirementsInfo](VkImagePlaneMemoryRequirementsInfo.md), [VkImportMetalTextureInfoEXT](VkImportMetalTextureInfoEXT.md).
