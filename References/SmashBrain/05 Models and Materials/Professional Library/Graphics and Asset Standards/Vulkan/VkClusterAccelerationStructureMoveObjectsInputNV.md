---
title: "VkClusterAccelerationStructureMoveObjectsInputNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkClusterAccelerationStructureMoveObjectsInputNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkClusterAccelerationStructureMoveObjectsInputNV - Parameters describing move information for an acceleration structure

## C Specification

The `VkClusterAccelerationStructureMoveObjectsInputNV` structure is
defined as:

```c
typedef struct VkClusterAccelerationStructureMoveObjectsInputNV {
    VkStructureType                         sType;
    void*                                   pNext;
    VkClusterAccelerationStructureTypeNV    type;
    VkBool32                                noMoveOverlap;
    VkDeviceSize                            maxMovedBytes;
} VkClusterAccelerationStructureMoveObjectsInputNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `type` is a `VkClusterAccelerationStructureTypeNV` value
    identifying the type of cluster acceleration structure.
  * `noMoveOverlap` specifies if the source and destination cluster
    acceleration structures overlap in memory for the move operation.
    If set to `VK_TRUE`, the source cluster acceleration structure
    remains valid after the move and move operation acts like a copy.
  * `maxMovedBytes` is the maximum number of bytes that may be moved in
    this operation.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_CLUSTER_ACCELERATION_STRUCTURE_MOVE_OBJECTS_INPUT_NV`
*  `pNext` must be `NULL`
*  `type` must be a valid `VkClusterAccelerationStructureTypeNV` value

## See Also

reflink:VK_NV_cluster_acceleration_structure, `VkBool32`, `VkClusterAccelerationStructureOpInputNV`, `VkClusterAccelerationStructureTypeNV`, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkClusterAccelerationStructureMoveObjectsInputNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md).
