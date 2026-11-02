---
title: "VkCopyAccelerationStructureModeKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkCopyAccelerationStructureModeKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkCopyAccelerationStructureModeKHR - Acceleration structure copy mode

## C Specification

Possible values of `mode` specifying additional operations to perform
during the copy, are:

```c
typedef enum VkCopyAccelerationStructureModeKHR {
    VK_COPY_ACCELERATION_STRUCTURE_MODE_CLONE_KHR = 0,
    VK_COPY_ACCELERATION_STRUCTURE_MODE_COMPACT_KHR = 1,
  // Provided by VK_KHR_acceleration_structure
    VK_COPY_ACCELERATION_STRUCTURE_MODE_SERIALIZE_KHR = 2,
  // Provided by VK_KHR_acceleration_structure
    VK_COPY_ACCELERATION_STRUCTURE_MODE_DESERIALIZE_KHR = 3,
  // Provided by VK_NV_ray_tracing
    VK_COPY_ACCELERATION_STRUCTURE_MODE_CLONE_NV = VK_COPY_ACCELERATION_STRUCTURE_MODE_CLONE_KHR,
  // Provided by VK_NV_ray_tracing
    VK_COPY_ACCELERATION_STRUCTURE_MODE_COMPACT_NV = VK_COPY_ACCELERATION_STRUCTURE_MODE_COMPACT_KHR,
} VkCopyAccelerationStructureModeKHR;
```

```c
typedef VkCopyAccelerationStructureModeKHR VkCopyAccelerationStructureModeNV;

```

## Description

  * `VK_COPY_ACCELERATION_STRUCTURE_MODE_CLONE_KHR` creates a direct
    copy of the acceleration structure specified in `src` into the one
    specified by `dst`.
    The `dst` acceleration structure must have been created with the
    same parameters as `src`
    with the exception of `size`, which must be at least as large as
    the queried `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SIZE_KHR` size
    .
    If `src` contains references to other acceleration structures,
    `dst` will reference the same acceleration structures.
  * `VK_COPY_ACCELERATION_STRUCTURE_MODE_COMPACT_KHR` creates a more
    compact version of an acceleration structure `src` into `dst`.
    The acceleration structure `dst` must have been created with a size
    at least as large as that returned by
[vkCmdWriteAccelerationStructuresPropertiesNV](vkCmdWriteAccelerationStructuresPropertiesNV.md)
,
    [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md), or
    [vkWriteAccelerationStructuresPropertiesKHR](vkWriteAccelerationStructuresPropertiesKHR.md)
    after the build of the acceleration structure specified by `src`.
    If `src` contains references to other acceleration structures,
    `dst` will reference the same acceleration structures.
  * `VK_COPY_ACCELERATION_STRUCTURE_MODE_SERIALIZE_KHR` serializes the
    acceleration structure to a semi-opaque format which can be reloaded on
    a compatible implementation.
  * `VK_COPY_ACCELERATION_STRUCTURE_MODE_DESERIALIZE_KHR` deserializes
    the semi-opaque serialization format in the buffer to the acceleration
    structure.
    After deserialization, the destination acceleration structure is treated
    as having the same acceleration structure type as the originally
    serialized acceleration structure.

## See Also

reflink:VK_KHR_acceleration_structure, reflink:VK_NV_ray_tracing, `VkCopyAccelerationStructureInfoKHR`, `VkCopyAccelerationStructureToMemoryInfoKHR`, [VkCopyMemoryToAccelerationStructureInfoKHR](VkCopyMemoryToAccelerationStructureInfoKHR.md), [vkCmdCopyAccelerationStructureNV](vkCmdCopyAccelerationStructureNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyAccelerationStructureModeKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyMemoryToAccelerationStructureInfoKHR](VkCopyMemoryToAccelerationStructureInfoKHR.md), [vkCmdCopyAccelerationStructureNV](vkCmdCopyAccelerationStructureNV.md), [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md), [vkCmdWriteAccelerationStructuresPropertiesNV](vkCmdWriteAccelerationStructuresPropertiesNV.md), [vkWriteAccelerationStructuresPropertiesKHR](vkWriteAccelerationStructuresPropertiesKHR.md).
