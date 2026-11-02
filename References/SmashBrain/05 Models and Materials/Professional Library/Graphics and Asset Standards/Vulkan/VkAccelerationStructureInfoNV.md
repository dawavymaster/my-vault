---
title: "VkAccelerationStructureInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureInfoNV - Structure specifying the parameters of acceleration structure object

## C Specification

The `VkAccelerationStructureInfoNV` structure is defined as:

```c
typedef struct VkAccelerationStructureInfoNV {
    VkStructureType                         sType;
    const void*                             pNext;
    VkAccelerationStructureTypeNV           type;
    VkBuildAccelerationStructureFlagsKHR    flags;
    uint32_t                                instanceCount;
    uint32_t                                geometryCount;
    const VkGeometryNV*                     pGeometries;
} VkAccelerationStructureInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `type` is a `VkAccelerationStructureTypeNV` value specifying the
    type of acceleration structure that will be created.
  * `flags` is a bitmask of `VkBuildAccelerationStructureFlagBitsNV`
    specifying additional parameters of the acceleration structure.
  * `instanceCount` specifies the number of instances that will be in
    the new acceleration structure.
  * `geometryCount` specifies the number of geometries that will be in
    the new acceleration structure.
  * `pGeometries` is a pointer to an array of `geometryCount`
    [VkGeometryNV](VkGeometryNV.md) structures containing the scene data being passed
    into the acceleration structure.

## Description

`VkAccelerationStructureInfoNV` contains information that is used both
for acceleration structure creation with
[vkCreateAccelerationStructureNV](vkCreateAccelerationStructureNV.md) and in combination with the actual
geometric data to build the acceleration structure with
[vkCmdBuildAccelerationStructureNV](vkCmdBuildAccelerationStructureNV.md).

### Valid Usage
  * 
    `geometryCount` must be less than or equal to
    [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md)::`maxGeometryCount`
  * 
    `instanceCount` must be less than or equal to
    [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md)::`maxInstanceCount`
  * 
    The total number of triangles in all geometries must be less than or
    equal to
    [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md)::`maxTriangleCount`
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_NV` then
    `geometryCount` must be `0`
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_NV`
    then `instanceCount` must be `0`
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_NV`
    then the `geometryType` member of each geometry in `pGeometries`
    must be the same
  * 
    `type` must not be `VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`
  * 
    If `flags` has the
    `VK_BUILD_ACCELERATION_STRUCTURE_PREFER_FAST_TRACE_BIT_NV` bit set,
    then it must not have the
    `VK_BUILD_ACCELERATION_STRUCTURE_PREFER_FAST_BUILD_BIT_NV` bit set
  * 
    `scratch` must have been created with the
    `VK_BUFFER_USAGE_RAY_TRACING_BIT_NV` usage flag set
  * 
    If `instanceData` is not dlink:VK_NULL_HANDLE, `instanceData`
    must have been created with the
    `VK_BUFFER_USAGE_RAY_TRACING_BIT_NV` usage flag set

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_INFO_NV`
*  `pNext` must be `NULL`
*  `type` must be a valid `VkAccelerationStructureTypeNV` value
*  If `flags` is not `0`, `flags` must be a valid combination of [VkBuildAccelerationStructureFlagBitsKHR](VkBuildAccelerationStructureFlagBitsKHR.md) values
*  If `geometryCount` is not `0`, `pGeometries` must be a valid pointer to an array of `geometryCount` valid [VkGeometryNV](VkGeometryNV.md) structures

## See Also

reflink:VK_NV_ray_tracing, [VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md), [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md), tlink:VkBuildAccelerationStructureFlagsKHR, [VkGeometryNV](VkGeometryNV.md), [VkStructureType](VkStructureType.md), [vkCmdBuildAccelerationStructureNV](vkCmdBuildAccelerationStructureNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md), [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md), [VkBuildAccelerationStructureFlagBitsKHR](VkBuildAccelerationStructureFlagBitsKHR.md), [VkGeometryNV](VkGeometryNV.md), [VkPhysicalDeviceRayTracingPropertiesNV](VkPhysicalDeviceRayTracingPropertiesNV.md), [VkStructureType](VkStructureType.md), [vkCmdBuildAccelerationStructureNV](vkCmdBuildAccelerationStructureNV.md), [vkCreateAccelerationStructureNV](vkCreateAccelerationStructureNV.md).
