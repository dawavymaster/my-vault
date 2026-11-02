---
title: "VkImageTilingControlEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageTilingControlEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageTilingControlEXT - Specifies image tiling arrangement

## C Specification

Possible values of
[VkImageTilingControlCreateInfoEXT](VkImageTilingControlCreateInfoEXT.md)::`tilingControl`, specifying
image tiling arrangement, are:

```c
typedef enum VkImageTilingControlEXT {
    VK_IMAGE_TILING_CONTROL_DEFAULT_EXT = 0,
    VK_IMAGE_TILING_CONTROL_MIN_SIZE_EXT = 1,
    VK_IMAGE_TILING_CONTROL_MAX_PERFORMANCE_EXT = 2,
} VkImageTilingControlEXT;
```

## Description

  * `VK_IMAGE_TILING_CONTROL_DEFAULT_EXT` specifies that the image
    tiling arrangement balances memory size requirements and memory access
    performance.
    It is the same selection as with the
    [VkImageTilingControlCreateInfoEXT](VkImageTilingControlCreateInfoEXT.md) structure omitted from the
    `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md).
  * `VK_IMAGE_TILING_CONTROL_MIN_SIZE_EXT` specifies that the image
    tiling arrangement minimizes memory size requirements with reduced
    consideration for memory access performance.
  * `VK_IMAGE_TILING_CONTROL_MAX_PERFORMANCE_EXT` specifies that the
    image tiling arrangement maximizes memory access performance with
    reduced consideration for increases in memory size requirements.

These enumeration values only select the preferred tiling arrangement out of
the subset that the implementation supports, which is dependent on the other
image creation parameters.

There are cases where multiple enumeration values will result in the same
tiling arrangement, especially for images with extents that are multiples of
optimal tiling block sizes.
For these cases, no tradeoff exists for the image.

The memory size requirements of the image are less than or equal when using
`VK_IMAGE_TILING_CONTROL_MIN_SIZE_EXT`.
However, there are no performance guarantees when using
`VK_IMAGE_TILING_CONTROL_MAX_PERFORMANCE_EXT` as image access times are
dependent on other variables such as the shader access pattern.

## See Also

reflink:VK_EXT_image_tiling_control, [VkImageTilingControlCreateInfoEXT](VkImageTilingControlCreateInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageTilingControlEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageTilingControlCreateInfoEXT](VkImageTilingControlCreateInfoEXT.md).
