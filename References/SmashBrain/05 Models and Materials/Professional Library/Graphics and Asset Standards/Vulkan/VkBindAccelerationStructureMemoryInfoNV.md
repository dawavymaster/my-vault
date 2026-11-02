---
title: "VkBindAccelerationStructureMemoryInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBindAccelerationStructureMemoryInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBindAccelerationStructureMemoryInfoNV - Structure specifying acceleration structure memory binding

## C Specification

The `VkBindAccelerationStructureMemoryInfoNV` structure is defined as:

```c
typedef struct VkBindAccelerationStructureMemoryInfoNV {
    VkStructureType              sType;
    const void*                  pNext;
    VkAccelerationStructureNV    accelerationStructure;
    VkDeviceMemory               memory;
    VkDeviceSize                 memoryOffset;
    uint32_t                     deviceIndexCount;
    const uint32_t*              pDeviceIndices;
} VkBindAccelerationStructureMemoryInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `accelerationStructure` is the acceleration structure to be attached
    to memory.
  * `memory` is a `VkDeviceMemory` object describing the device
    memory to attach.
  * `memoryOffset` is the start offset of the region of memory that is
    to be bound to the acceleration structure.
    The number of bytes returned in the
    `VkMemoryRequirements`::`size` member in `memory`, starting
    from `memoryOffset` bytes, will be bound to the specified
    acceleration structure.
  * `deviceIndexCount` is the number of elements in
    `pDeviceIndices`.
  * `pDeviceIndices` is a pointer to an array of device indices.

## Description

### Valid Usage
  * 
    `accelerationStructure` must not already be backed by a memory
    object
  * 
    `memoryOffset` must be less than the size of `memory`
  * 
    `memory` must have been allocated using one of the memory types
    allowed in the `memoryTypeBits` member of the
    `VkMemoryRequirements` structure returned from a call to
    [vkGetAccelerationStructureMemoryRequirementsNV](vkGetAccelerationStructureMemoryRequirementsNV.md) with
    `accelerationStructure` and `type` of
    `VK_ACCELERATION_STRUCTURE_MEMORY_REQUIREMENTS_TYPE_OBJECT_NV`
  * 
    `memoryOffset` must be an integer multiple of the `alignment`
    member of the `VkMemoryRequirements` structure returned from a call
    to [vkGetAccelerationStructureMemoryRequirementsNV](vkGetAccelerationStructureMemoryRequirementsNV.md) with
    `accelerationStructure` and `type` of
    `VK_ACCELERATION_STRUCTURE_MEMORY_REQUIREMENTS_TYPE_OBJECT_NV`
  * 
    The `size` member of the `VkMemoryRequirements` structure
    returned from a call to
    [vkGetAccelerationStructureMemoryRequirementsNV](vkGetAccelerationStructureMemoryRequirementsNV.md) with
    `accelerationStructure` and `type` of
    `VK_ACCELERATION_STRUCTURE_MEMORY_REQUIREMENTS_TYPE_OBJECT_NV` must
    be less than or equal to the size of `memory` minus
    `memoryOffset`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_ACCELERATION_STRUCTURE_MEMORY_INFO_NV`
*  `pNext` must be `NULL`
*  `accelerationStructure` must be a valid `VkAccelerationStructureNV` handle
*  `memory` must be a valid `VkDeviceMemory` handle
*  If `deviceIndexCount` is not `0`, `pDeviceIndices` must be a valid pointer to an array of `deviceIndexCount` `uint32_t` values
*  Both of `accelerationStructure`, and `memory` must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_NV_ray_tracing, `VkAccelerationStructureNV`, `VkDeviceMemory`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), `vkBindAccelerationStructureMemoryNV`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindAccelerationStructureMemoryInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkGetAccelerationStructureMemoryRequirementsNV](vkGetAccelerationStructureMemoryRequirementsNV.md).
