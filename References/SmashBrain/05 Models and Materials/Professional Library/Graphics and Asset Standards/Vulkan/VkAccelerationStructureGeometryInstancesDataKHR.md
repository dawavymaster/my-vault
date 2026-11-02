---
title: "VkAccelerationStructureGeometryInstancesDataKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureGeometryInstancesDataKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureGeometryInstancesDataKHR - Structure specifying a geometry consisting of instances of other acceleration structures

## C Specification

The `VkAccelerationStructureGeometryInstancesDataKHR` structure is
defined as:

```c
typedef struct VkAccelerationStructureGeometryInstancesDataKHR {
    VkStructureType                  sType;
    const void*                      pNext;
    VkBool32                         arrayOfPointers;
    VkDeviceOrHostAddressConstKHR    data;
} VkAccelerationStructureGeometryInstancesDataKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `arrayOfPointers` specifies whether `data` is used as an array
    of addresses or just an array.
  * `data` is either the address of an array of device or host addresses
    referencing individual [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md)
    structures
    or packed motion instance information as described in
    [motion instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#acceleration-structure-motion-instances)
    if `arrayOfPointers` is `VK_TRUE`, or the address of an array of
    [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md)
    or [VkAccelerationStructureMotionInstanceNV](VkAccelerationStructureMotionInstanceNV.md)
    structures.
    Addresses and [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md) structures are
    tightly packed.
    [VkAccelerationStructureMotionInstanceNV](VkAccelerationStructureMotionInstanceNV.md) structures have a stride
    of 160 bytes.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_GEOMETRY_INSTANCES_DATA_KHR`
*  `pNext` must be `NULL`

## See Also

reflink:VK_KHR_acceleration_structure, `VkAccelerationStructureGeometryDataKHR`, `VkBool32`, `VkDeviceOrHostAddressConstKHR`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureGeometryInstancesDataKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md), [VkAccelerationStructureMotionInstanceNV](VkAccelerationStructureMotionInstanceNV.md), [VkStructureType](VkStructureType.md).
