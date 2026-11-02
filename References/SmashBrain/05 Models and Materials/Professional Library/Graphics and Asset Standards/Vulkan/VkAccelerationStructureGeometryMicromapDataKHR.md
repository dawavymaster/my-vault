---
title: "VkAccelerationStructureGeometryMicromapDataKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureGeometryMicromapDataKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_opacity_micromap/micromaps.adoc). Copyright 2020-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureGeometryMicromapDataKHR - Structure specifying the data used to build a micromap

## C Specification

When building micromaps with [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md), a
`VkAccelerationStructureGeometryMicromapDataKHR` structure can be added
to the `pNext` chain of [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) to
specify the data used to build the micromap.

The `VkAccelerationStructureGeometryMicromapDataKHR` structure is
defined as:

```c
typedef struct VkAccelerationStructureGeometryMicromapDataKHR {
    VkStructureType                     sType;
    const void*                         pNext;
    uint32_t                            usageCountsCount;
    const VkMicromapUsageKHR*           pUsageCounts;
    const VkMicromapUsageKHR* const*    ppUsageCounts;
    VkDeviceAddress                     data;
    VkDeviceAddress                     triangleArray;
    VkDeviceSize                        triangleArrayStride;
} VkAccelerationStructureGeometryMicromapDataKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `usageCountsCount` specifies the number of usage counts structures
    that will be used to determine the size of this micromap.
  * `pUsageCounts` is a pointer to an array of `VkMicromapUsageKHR`
    structures.
  * `ppUsageCounts` is a pointer to an array of pointers to
    `VkMicromapUsageKHR` structures.
  * `data` is the device address to memory which contains the data for
    the micromap.
  * `triangleArray` is the device address to memory containing the
    `VkMicromapTriangleKHR` data.
  * `triangleArrayStride` is the stride in bytes between each element of
    `triangleArray`.

## Description

Only one of `pUsageCounts` or `ppUsageCounts` can be a valid
pointer, the other must be `NULL`.
The elements of the non-`NULL` array describe the total counts used to build
each micromap.
Each element contains a `count` which is the number of micromap
triangles of that `format` and `subdivisionLevel` contained in the
micromap.
Multiple elements with the same `format` and `subdivisionLevel` are
allowed and the total count for that `format` and `subdivisionLevel`
is the sum of the `count` for each element.

Each micromap triangle refers to one element in `triangleArray` which
contains the `format` and `subdivisionLevel` for that particular
triangle as well as a `dataOffset` in bytes which is the location
relative to `data` where that triangle's micromap data begins.
The data at `triangleArray` is laid out as a 4 byte unsigned integer for
the `dataOffset` followed by a 2 byte unsigned integer for the
subdivision level then a 2 byte unsigned integer for the format.
In practice, compilers compile `VkMicromapTriangleKHR` to match this
pattern.

For opacity micromaps, the data at `data` is packed as either one bit
per element for `VK_OPACITY_MICROMAP_FORMAT_2_STATE_KHR` or two bits per
element for `VK_OPACITY_MICROMAP_FORMAT_4_STATE_KHR` and is packed from
LSB to MSB in each byte.
The data at each index in those bytes is interpreted as discussed in
[Ray Opacity Micromap](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ray-opacity-micromap).

### Valid Usage
  * 
    Only one of `pUsageCounts` or `ppUsageCounts` can be a valid
    pointer, the other must be `NULL`
  * 
    The total sum of `count` from all elements of `pUsageCounts` and
    `ppUsageCounts` must be less than or equal to
    [`maxMicromapTriangles`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxMicromapTriangles)
  * 
    For each member of `pUsageCounts` or `ppUsageCounts`, if
    `format` is `VK_OPACITY_MICROMAP_FORMAT_2_STATE_KHR`,
    `subdivisionLevel` must be less than or equal to
    [`maxOpacity2StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacity2StateSubdivisionLevel)
  * 
    `triangleArrayStride` must be greater than or equal to `8` bytes
  * 
    `triangleArrayStride` must be a multiple of `4` bytes
### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_GEOMETRY_MICROMAP_DATA_KHR`
*  If `usageCountsCount` is not `0`, and `pUsageCounts` is not `NULL`, `pUsageCounts` must be a valid pointer to an array of `usageCountsCount` valid `VkMicromapUsageKHR` structures
*  If `usageCountsCount` is not `0`, and `ppUsageCounts` is not `NULL`, `ppUsageCounts` must be a valid pointer to an array of `usageCountsCount` valid pointers to valid `VkMicromapUsageKHR` structures

### Structure Chaining
Extends the structure::
  * [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md)

## See Also

reflink:VK_KHR_opacity_micromap, `VkDeviceAddress`, `VkDeviceSize`, `VkMicromapUsageKHR`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureGeometryMicromapDataKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md), [VkStructureType](VkStructureType.md), [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md).
