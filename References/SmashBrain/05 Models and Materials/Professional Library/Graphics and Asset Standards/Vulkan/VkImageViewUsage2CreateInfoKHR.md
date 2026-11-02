---
title: "VkImageViewUsage2CreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageViewUsage2CreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageViewUsage2CreateInfoKHR - Specify the intended usage of an image view

## C Specification

The set of usages for the created image view can be restricted compared to
the parent image's `usage` flags by adding a
`VkImageViewUsage2CreateInfoKHR` structure to the `pNext` chain of
[VkImageViewCreateInfo](VkImageViewCreateInfo.md).

The `VkImageViewUsage2CreateInfoKHR` structure is defined as:

```c
typedef struct VkImageViewUsage2CreateInfoKHR {
    VkStructureType          sType;
    void*                    pNext;
    VkImageUsageFlags2KHR    usage;
} VkImageViewUsage2CreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `usage` is a bitmask of [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md) specifying
    allowed usages of the image view.

## Description

When this structure is chained to [VkImageViewCreateInfo](VkImageViewCreateInfo.md) the
`usage` field overrides the implicit `usage` parameter inherited
from image creation time and its value is used instead for the purposes of
determining the valid usage conditions of [VkImageViewCreateInfo](VkImageViewCreateInfo.md).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_VIEW_USAGE_2_CREATE_INFO_KHR`
*  `usage` must be a valid combination of [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md) values

### Structure Chaining
Extends the structure::
  * [VkImageViewCreateInfo](VkImageViewCreateInfo.md)

## See Also

reflink:VK_KHR_extended_flags, tlink:VkImageUsageFlags2KHR, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageViewUsage2CreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkStructureType](VkStructureType.md).
