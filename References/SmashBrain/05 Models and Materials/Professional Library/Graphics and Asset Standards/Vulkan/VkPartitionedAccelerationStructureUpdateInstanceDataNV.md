---
title: "VkPartitionedAccelerationStructureUpdateInstanceDataNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkPartitionedAccelerationStructureUpdateInstanceDataNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPartitionedAccelerationStructureUpdateInstanceDataNV - Structure describing instance data to update in PTLAS

## C Specification

The `VkPartitionedAccelerationStructureUpdateInstanceDataNV` structure
is defined as:

```c
typedef struct VkPartitionedAccelerationStructureUpdateInstanceDataNV {
    uint32_t           instanceIndex;
    uint32_t           instanceContributionToHitGroupIndex;
    VkDeviceAddress    accelerationStructure;
} VkPartitionedAccelerationStructureUpdateInstanceDataNV;
```

## Members

  * `instanceIndex` is the index of the instance being updated.
  * `instanceContributionToHitGroupIndex` is a 24-bit per instance value
    added in the indexing into the shader binding table to fetch the hit
    group to use.
  * `accelerationStructure` is the device address of the bottom level
    acceleration structure or a clustered bottom level acceleration
    structure whose instance is being updated.
    The instance is disabled if the device address is `0`.

## Description

If the instance was originally disabled by specifying a `0` in
[VkPartitionedAccelerationStructureWriteInstanceDataNV](VkPartitionedAccelerationStructureWriteInstanceDataNV.md)::`accelerationStructure`,
it can not be updated to a new acceleration structure as the instance may
have been permanently disabled by the implementation.

To avoid a refit, the new acceleration structure must be within the
bounding box specified by
[VkPartitionedAccelerationStructureWriteInstanceDataNV](VkPartitionedAccelerationStructureWriteInstanceDataNV.md)::`explicitAABB`
when the instance was first created.

### Valid Usage
  * 
    The most significant 8 bits of `instanceContributionToHitGroupIndex`
    must be `0`
  * 
    The instance must have either been created with flag
    `VK_PARTITIONED_ACCELERATION_STRUCTURE_INSTANCE_FLAG_ENABLE_EXPLICIT_BOUNDING_BOX_NV`
    or did not have an acceleration structure assigned with
    [VkPartitionedAccelerationStructureWriteInstanceDataNV](VkPartitionedAccelerationStructureWriteInstanceDataNV.md)
  * 
    `instanceIndex` must be less than
    [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md)::`input`.instanceCount

### Valid Usage (Implicit)
*  `accelerationStructure` must be a valid `VkDeviceAddress` value

## See Also

reflink:VK_NV_partitioned_acceleration_structure, `VkDeviceAddress`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPartitionedAccelerationStructureUpdateInstanceDataNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md), [VkPartitionedAccelerationStructureWriteInstanceDataNV](VkPartitionedAccelerationStructureWriteInstanceDataNV.md).
