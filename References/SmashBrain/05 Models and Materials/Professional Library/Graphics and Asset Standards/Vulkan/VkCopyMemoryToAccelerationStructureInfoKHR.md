---
title: "VkCopyMemoryToAccelerationStructureInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkCopyMemoryToAccelerationStructureInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCopyMemoryToAccelerationStructureInfoKHR - Parameters for deserializing an acceleration structure

## C Specification

The `VkCopyMemoryToAccelerationStructureInfoKHR` structure is defined
as:

```c
typedef struct VkCopyMemoryToAccelerationStructureInfoKHR {
    VkStructureType                       sType;
    const void*                           pNext;
    VkDeviceOrHostAddressConstKHR         src;
    VkAccelerationStructureKHR            dst;
    VkCopyAccelerationStructureModeKHR    mode;
} VkCopyMemoryToAccelerationStructureInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `src` is the device or host address of memory containing the source
    data for the copy.
  * `dst` is the target acceleration structure for the copy.
  * `mode` is a [VkCopyAccelerationStructureModeKHR](VkCopyAccelerationStructureModeKHR.md) value
    specifying additional operations to perform during the copy.

## Description

If the serialized data in `src` represents a top-level acceleration
structure, `dst` must have been created with a value of
[VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`type` equal to either
`VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR` or
`VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`.

If the serialized data in `src` represents a bottom-level acceleration
structure, `dst` must have been created with a value of
[VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`type` equal to either
`VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR` or
`VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`.

### Valid Usage
  * 
    The source memory pointed to by `src` must contain data previously
    serialized using [vkCmdCopyAccelerationStructureToMemoryKHR](vkCmdCopyAccelerationStructureToMemoryKHR.md),
    potentially modified to relocate acceleration structure references as
    described in that command
  * 
    `mode` must be
    `VK_COPY_ACCELERATION_STRUCTURE_MODE_DESERIALIZE_KHR`
  * 
    The data in `src` must have a format compatible with the
    destination physical device as returned by
    `vkGetDeviceAccelerationStructureCompatibilityKHR`
  * 
    `dst` must have been created with a `size` greater than or
    equal to that used to serialize the data in `src`
  * 
    The range of `src` accessed by this command must be fully backed by
    physical memory
  * 
    The range of `dst` accessed by this command must be fully backed by
    physical memory
  * 
    If the serialized acceleration structure in `src` is bottom-level,
    each block in the header must have a type that corresponds to a valid
    value in `VkAccelerationStructureSerializedBlockTypeKHR`
  * 
    If the serialized acceleration structure in `src` is bottom-level,
    and any block in the header has a type of
    `VK_ACCELERATION_STRUCTURE_SERIALIZED_BLOCK_TYPE_OPACITY_MICROMAP_KHR`
    the
    [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
    feature must be enabled
  * 
    If the serialized acceleration structure in `src` is bottom-level,
    every device address in each block in the header with type
    `VK_ACCELERATION_STRUCTURE_SERIALIZED_BLOCK_TYPE_OPACITY_MICROMAP_KHR`
    must point to a valid `VkDeviceAddress` that was retrieved by
    `vkGetBufferDeviceAddressKHR` for the underlying buffer objects of
    [compatible micromaps](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#serialized-as-header) constructed on the
    `VkDevice` when the command is executed

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_MEMORY_TO_ACCELERATION_STRUCTURE_INFO_KHR`
*  `pNext` must be `NULL`
*  `dst` must be a valid `VkAccelerationStructureKHR` handle
*  `mode` must be a valid [VkCopyAccelerationStructureModeKHR](VkCopyAccelerationStructureModeKHR.md) value

## See Also

reflink:VK_KHR_acceleration_structure, `VkAccelerationStructureKHR`, [VkCopyAccelerationStructureModeKHR](VkCopyAccelerationStructureModeKHR.md), `VkDeviceOrHostAddressConstKHR`, [VkStructureType](VkStructureType.md), [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md), [vkCopyMemoryToAccelerationStructureKHR](vkCopyMemoryToAccelerationStructureKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyMemoryToAccelerationStructureInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkCopyAccelerationStructureModeKHR](VkCopyAccelerationStructureModeKHR.md), [VkStructureType](VkStructureType.md), [vkCmdCopyAccelerationStructureToMemoryKHR](vkCmdCopyAccelerationStructureToMemoryKHR.md), [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md), [vkCopyMemoryToAccelerationStructureKHR](vkCopyMemoryToAccelerationStructureKHR.md).
