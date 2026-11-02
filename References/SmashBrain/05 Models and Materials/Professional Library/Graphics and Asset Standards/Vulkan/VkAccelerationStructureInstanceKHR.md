---
title: "VkAccelerationStructureInstanceKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureInstanceKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkAccelerationStructureInstanceKHR - Structure specifying a single acceleration structure instance for building into an acceleration structure geometry

## C Specification

_Acceleration structure instances_ can be built into top-level acceleration
structures.
Each acceleration structure instance is a separate entry in the top-level
acceleration structure which includes all the geometry of a bottom-level
acceleration structure at a transformed location.
Multiple instances can point to the same bottom level acceleration
structure.

An acceleration structure instance is defined by the structure:

```c
typedef struct VkAccelerationStructureInstanceKHR {
    VkTransformMatrixKHR          transform;
    uint32_t                      instanceCustomIndex:24;
    uint32_t                      mask:8;
    uint32_t                      instanceShaderBindingTableRecordOffset:24;
    VkGeometryInstanceFlagsKHR    flags:8;
    uint64_t                      accelerationStructureReference;
} VkAccelerationStructureInstanceKHR;
```

```c
typedef VkAccelerationStructureInstanceKHR VkAccelerationStructureInstanceNV;

```

## Members

  * `transform` is a `VkTransformMatrixKHR` structure describing a
    transformation to be applied to the acceleration structure.
  * `instanceCustomIndex` is a 24-bit application-specified index value
    accessible to ray shaders in the `InstanceCustomIndexKHR` built-in.
  * `mask` is an 8-bit visibility mask for the geometry.
    The instance may only be hit if `Cull Mask & instance.mask != 0`
  * `instanceShaderBindingTableRecordOffset` is a 24-bit offset used in
    calculating the hit shader binding table index.
  * `flags` is an 8-bit mask of [VkGeometryInstanceFlagBitsKHR](VkGeometryInstanceFlagBitsKHR.md)
    values to apply to this instance.
  * `accelerationStructureReference` is
either
    :
    * a device address containing the value obtained from
[vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md)
or
[vkGetAccelerationStructureHandleNV](vkGetAccelerationStructureHandleNV.md)
     for a bottom level acceleration structure (used by device operations
     which reference acceleration structures)
or,
    * a device address containing a bottom level cluster acceleration
     structure built using
     [vkCmdBuildClusterAccelerationStructureIndirectNV](vkCmdBuildClusterAccelerationStructureIndirectNV.md)
    * a `VkAccelerationStructureKHR` object (used by host operations
     which reference acceleration structures).

## Description

The C language specification does not define the ordering of bit-fields, but
in practice, this structure produces the correct layout with existing
compilers.
The intended bit pattern is for the following:

  * `instanceCustomIndex` and `mask` occupy the same memory as if a
    single `uint32_t` was specified in their place
    * `instanceCustomIndex` occupies the 24 least significant bits of
     that memory
    * `mask` occupies the 8 most significant bits of that memory
  * `instanceShaderBindingTableRecordOffset` and `flags` occupy the
    same memory as if a single `uint32_t` was specified in their place
    * `instanceShaderBindingTableRecordOffset` occupies the 24 least
     significant bits of that memory
    * `flags` occupies the 8 most significant bits of that memory

If a compiler produces code that diverges from that pattern, applications
must employ another method to set values according to the correct bit
pattern.

### Valid Usage
  * 
    If `flags` includes
    `VK_GEOMETRY_INSTANCE_FORCE_OPACITY_MICROMAP_2_STATE_BIT_KHR` or
    `VK_GEOMETRY_INSTANCE_DISABLE_OPACITY_MICROMAPS_BIT_KHR`, the
    [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
    or
    [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapEXT)
    feature must be enabled
  * 
    If `flags` includes
    `VK_GEOMETRY_INSTANCE_DISABLE_OPACITY_MICROMAPS_BIT_KHR`, the
    `flags` used to build the acceleration structure referenced by
    `accelerationStructureReference` must have included
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_DISABLE_OPACITY_MICROMAPS_BIT_KHR`

### Valid Usage (Implicit)
*  If `flags` is not `0`, `flags` must be a valid combination of [VkGeometryInstanceFlagBitsKHR](VkGeometryInstanceFlagBitsKHR.md) values

## See Also

reflink:VK_KHR_acceleration_structure, reflink:VK_NV_ray_tracing, `VkAccelerationStructureMotionInstanceDataNV`, tlink:VkGeometryInstanceFlagsKHR, `VkTransformMatrixKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureInstanceKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGeometryInstanceFlagBitsKHR](VkGeometryInstanceFlagBitsKHR.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [vkCmdBuildClusterAccelerationStructureIndirectNV](vkCmdBuildClusterAccelerationStructureIndirectNV.md), [vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md), [vkGetAccelerationStructureHandleNV](vkGetAccelerationStructureHandleNV.md).
