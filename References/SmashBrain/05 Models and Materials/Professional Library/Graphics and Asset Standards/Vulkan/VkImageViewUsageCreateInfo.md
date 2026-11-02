---
title: "VkImageViewUsageCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageViewUsageCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkImageViewUsageCreateInfo - Specify the intended usage of an image view

## C Specification

The set of usages for the created image view can be restricted compared to
the parent image's `usage` flags by adding a
`VkImageViewUsageCreateInfo` structure to the `pNext` chain of
[VkImageViewCreateInfo](VkImageViewCreateInfo.md).

The `VkImageViewUsageCreateInfo` structure is defined as:

```c
typedef struct VkImageViewUsageCreateInfo {
    VkStructureType      sType;
    const void*          pNext;
    VkImageUsageFlags    usage;
} VkImageViewUsageCreateInfo;
```

```c
typedef VkImageViewUsageCreateInfo VkImageViewUsageCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `usage` is a bitmask of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) specifying
    allowed usages of the image view.

## Description

When this structure is chained to [VkImageViewCreateInfo](VkImageViewCreateInfo.md) the
`usage` field overrides the implicit `usage` parameter inherited
from image creation time and its value is used instead for the purposes of
determining the valid usage conditions of [VkImageViewCreateInfo](VkImageViewCreateInfo.md).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_VIEW_USAGE_CREATE_INFO`
*  `usage` must be a valid combination of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) values

### Structure Chaining
Extends the structure::
  * [VkImageViewCreateInfo](VkImageViewCreateInfo.md)

## See Also

reflink:VK_KHR_maintenance2, reflink:VK_VERSION_1_1, tlink:VkImageUsageFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageViewUsageCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [VkStructureType](VkStructureType.md).
