---
title: "VkPhysicalDeviceExternalBufferInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceExternalBufferInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceExternalBufferInfo - Structure specifying buffer creation parameters

## C Specification

The `VkPhysicalDeviceExternalBufferInfo` structure is defined as:

```c
typedef struct VkPhysicalDeviceExternalBufferInfo {
    VkStructureType                       sType;
    const void*                           pNext;
    VkBufferCreateFlags                   flags;
    VkBufferUsageFlags                    usage;
    VkExternalMemoryHandleTypeFlagBits    handleType;
} VkPhysicalDeviceExternalBufferInfo;
```

```c
typedef VkPhysicalDeviceExternalBufferInfo VkPhysicalDeviceExternalBufferInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkBufferCreateFlagBits](VkBufferCreateFlagBits.md) describing
    additional parameters of the buffer, corresponding to
    [VkBufferCreateInfo](VkBufferCreateInfo.md)::`flags`.
  * `usage` is a bitmask of [VkBufferUsageFlagBits](VkBufferUsageFlagBits.md) describing the
    intended usage of the buffer, corresponding to
    [VkBufferCreateInfo](VkBufferCreateInfo.md)::`usage`.
  * `handleType` is a [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value
    specifying the memory handle type that will be used with the memory
    associated with the buffer.

## Description

Only usage flags representable in [VkBufferUsageFlagBits](VkBufferUsageFlagBits.md) are returned
in this structure's `usage`.
If the `pNext` chain includes a [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md)
structure, all usage flags of the buffer are returned in
[VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md)::`usage`.

### Valid Usage

  * 
    {empty}
    If the `pNext` chain does not include a
    [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md) structure,
    `usage` must be a valid combination of [VkBufferUsageFlagBits](VkBufferUsageFlagBits.md)
    values
  * 
    {empty}
    If the `pNext` chain does not include a
    [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md) structure,
    `usage` must not be 0

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_EXTERNAL_BUFFER_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkBufferCreateFlagBits](VkBufferCreateFlagBits.md) values
*  `handleType` must be a valid [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value

## See Also

reflink:VK_KHR_external_memory_capabilities, reflink:VK_VERSION_1_1, tlink:VkBufferCreateFlags, tlink:VkBufferUsageFlags, [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkStructureType](VkStructureType.md), `vkGetPhysicalDeviceExternalBufferProperties`, `vkGetPhysicalDeviceExternalBufferProperties`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceExternalBufferInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCreateFlagBits](VkBufferCreateFlagBits.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkBufferUsageFlagBits](VkBufferUsageFlagBits.md), [VkBufferUsageFlags2CreateInfo](VkBufferUsageFlags2CreateInfo.md), [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkStructureType](VkStructureType.md).
