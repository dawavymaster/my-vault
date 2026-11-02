---
title: "vkGetClusterAccelerationStructureBuildSizesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkGetClusterAccelerationStructureBuildSizesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetClusterAccelerationStructureBuildSizesNV - Retrieve the buffer allocation requirements for cluster geometry command

## C Specification

These cluster acceleration structures can be built or moved by a single
versatile multi-indirect function
[vkCmdBuildClusterAccelerationStructureIndirectNV](vkCmdBuildClusterAccelerationStructureIndirectNV.md).
To determine the memory requirements for executing this function, call:

```c
void vkGetClusterAccelerationStructureBuildSizesNV(
    VkDevice                                    device,
    const VkClusterAccelerationStructureInputInfoNV* pInfo,
    VkAccelerationStructureBuildSizesInfoKHR*   pSizeInfo);
```

## Parameters

  * `device` is the logical device that owns the acceleration structure.
  * `pInfo` is a pointer to a
    [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md) structure containing
    parameters required for the memory requirements query.
  * `pSizeInfo` is a pointer to a
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure which returns
    the size required for an acceleration structure and scratch buffer,
    given the build parameters.
    The size requirements for a scratch buffer may be zero.

## Description

If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
`VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_IMPLICIT_DESTINATIONS_NV`,
acceleration structure and scratch memory sizes are returned for all
[VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`maxAccelerationStructureCount`
acceleration structures.
If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
`VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_EXPLICIT_DESTINATIONS_NV`,
scratch memory size for all
[VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`maxAccelerationStructureCount`
acceleration structures and the acceleration structure memory size for a
single acceleration structure is returned.
If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
`VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_COMPUTE_SIZES_NV`, only
scratch memory size is returned for the requested acceleration structures.

### Valid Usage
  * 
    The [`VkPhysicalDeviceClusterAccelerationStructureFeaturesNV`::`clusterAccelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-clusterAccelerationStructure)
    feature must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md) structure
*  `pSizeInfo` must be a valid pointer to a [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure

## See Also

reflink:VK_NV_cluster_acceleration_structure, [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md), [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetClusterAccelerationStructureBuildSizesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md), [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md), [vkCmdBuildClusterAccelerationStructureIndirectNV](vkCmdBuildClusterAccelerationStructureIndirectNV.md).
