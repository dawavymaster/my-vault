---
title: "VkAccelerationStructureTypeKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureTypeKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkAccelerationStructureTypeKHR - Type of acceleration structure

## C Specification

Values which can be set in
[VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`type`
or
[VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md)::`type`
specifying the type of acceleration structure, are:

```c
typedef enum VkAccelerationStructureTypeKHR {
    VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR = 0,
    VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR = 1,
    VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR = 2,
  // Provided by VK_KHR_opacity_micromap
    VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR = 1000623000,
  // Provided by VK_NV_ray_tracing
    VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_NV = VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR,
  // Provided by VK_NV_ray_tracing
    VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_NV = VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR,
} VkAccelerationStructureTypeKHR;
```

```c
typedef VkAccelerationStructureTypeKHR VkAccelerationStructureTypeNV;

```

## Description

  * `VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR` is a top-level
    acceleration structure containing instance data referring to
    bottom-level acceleration structures.
  * `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR` is a bottom-level
    acceleration structure containing the AABBs or geometry to be
    intersected.
  * `VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR` is an acceleration
    structure whose type is determined at build time used for special
    circumstances.
    In these cases, the acceleration structure type is not known at creation
    time, but must be specified at build time as
micromap,
    top, or bottom.
  * `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR` is a micromap
    containing opacity information, which can be referenced by geometry in
    bottom-level acceleration structures.

## See Also

reflink:VK_KHR_acceleration_structure, reflink:VK_NV_ray_tracing, [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md), [VkAccelerationStructureCreateInfo2KHR](VkAccelerationStructureCreateInfo2KHR.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureTypeKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md), [VkAccelerationStructureCreateInfo2KHR](VkAccelerationStructureCreateInfo2KHR.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md).
