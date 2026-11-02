---
title: "VkBindBufferMemoryDeviceGroupInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBindBufferMemoryDeviceGroupInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBindBufferMemoryDeviceGroupInfo - Structure specifying device within a group to bind to

## C Specification

The `VkBindBufferMemoryDeviceGroupInfo` structure is defined as:

```c
typedef struct VkBindBufferMemoryDeviceGroupInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           deviceIndexCount;
    const uint32_t*    pDeviceIndices;
} VkBindBufferMemoryDeviceGroupInfo;
```

```c
typedef VkBindBufferMemoryDeviceGroupInfo VkBindBufferMemoryDeviceGroupInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `deviceIndexCount` is the number of elements in
    `pDeviceIndices`.
  * `pDeviceIndices` is a pointer to an array of device indices.

## Description

If the `pNext` chain of [VkBindBufferMemoryInfo](VkBindBufferMemoryInfo.md) includes a
`VkBindBufferMemoryDeviceGroupInfo` structure, then that structure
determines how memory is bound to buffers across multiple devices in a
device group.

If `deviceIndexCount` is greater than zero, then on device index $i$
the buffer is attached to the instance of `memory` on the physical
device with device index $`pDeviceIndices`[i]$.

If `deviceIndexCount` is zero and `memory` comes from a memory heap
with the `VK_MEMORY_HEAP_MULTI_INSTANCE_BIT` bit set, then it is as if
`pDeviceIndices` contains consecutive indices from zero to the number of
physical devices in the logical device, minus one.
In other words, by default each physical device attaches to its own instance
of `memory`.

If `deviceIndexCount` is zero and `memory` comes from a memory heap
without the `VK_MEMORY_HEAP_MULTI_INSTANCE_BIT` bit set, then it is as
if `pDeviceIndices` contains an array of zeros.
In other words, by default each physical device attaches to instance zero.

### Valid Usage
  * 
    `deviceIndexCount` must either be zero or equal to the number of
    physical devices in the logical device
  * 
    All elements of `pDeviceIndices` must be valid device indices

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_BUFFER_MEMORY_DEVICE_GROUP_INFO`
*  If `deviceIndexCount` is not `0`, `pDeviceIndices` must be a valid pointer to an array of `deviceIndexCount` `uint32_t` values

### Structure Chaining
Extends the structure::
  * [VkBindBufferMemoryInfo](VkBindBufferMemoryInfo.md)

## See Also

reflink:VK_KHR_bind_memory2, reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindBufferMemoryDeviceGroupInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindBufferMemoryInfo](VkBindBufferMemoryInfo.md), [VkStructureType](VkStructureType.md).
