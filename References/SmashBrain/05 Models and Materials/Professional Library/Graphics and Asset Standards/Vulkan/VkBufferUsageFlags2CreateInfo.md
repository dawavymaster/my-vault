---
title: "VkBufferUsageFlags2CreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBufferUsageFlags2CreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBufferUsageFlags2CreateInfo - Extended buffer usage flags

## C Specification

The `VkBufferUsageFlags2CreateInfo` structure is defined as:

```c
typedef struct VkBufferUsageFlags2CreateInfo {
    VkStructureType        sType;
    const void*            pNext;
    VkBufferUsageFlags2    usage;
} VkBufferUsageFlags2CreateInfo;
```

```c
typedef VkBufferUsageFlags2CreateInfo VkBufferUsageFlags2CreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `usage` is a bitmask of [VkBufferUsageFlagBits2](VkBufferUsageFlagBits2.md) specifying
    allowed usages of the buffer.

## Description

If this structure is included in the `pNext` chain of a buffer creation
structure, `usage` is used instead of the corresponding `usage`
value passed in that creation structure, allowing additional usage flags to
be specified.

If this structure is included in the `pNext` chain of a query structure
including tlink:VkBufferUsageFlags, the usage flags of the buffer are
returned in `flags` of this structure, allowing additional usage flags
to be queried.
The flags representable in tlink:VkBufferUsageFlags are still returned in
the query structure in this case.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_USAGE_FLAGS_2_CREATE_INFO`
*  `usage` must be a valid combination of [VkBufferUsageFlagBits2](VkBufferUsageFlagBits2.md) values

### Structure Chaining
Extends the structures::
  * [VkBufferCreateInfo](VkBufferCreateInfo.md)
  * [VkBufferViewCreateInfo](VkBufferViewCreateInfo.md)
  * [VkDescriptorBufferBindingInfoEXT](VkDescriptorBufferBindingInfoEXT.md)
  * [VkPhysicalDeviceExternalBufferInfo](VkPhysicalDeviceExternalBufferInfo.md)

## See Also

reflink:VK_KHR_extended_flags, reflink:VK_KHR_maintenance5, reflink:VK_VERSION_1_4, tlink:VkBufferUsageFlags2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferUsageFlags2CreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkBufferUsageFlagBits2](VkBufferUsageFlagBits2.md), [VkBufferViewCreateInfo](VkBufferViewCreateInfo.md), [VkDescriptorBufferBindingInfoEXT](VkDescriptorBufferBindingInfoEXT.md), [VkPhysicalDeviceExternalBufferInfo](VkPhysicalDeviceExternalBufferInfo.md), [VkStructureType](VkStructureType.md).
