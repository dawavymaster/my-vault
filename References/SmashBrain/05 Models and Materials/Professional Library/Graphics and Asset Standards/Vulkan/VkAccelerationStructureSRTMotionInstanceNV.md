---
title: "VkAccelerationStructureSRTMotionInstanceNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureSRTMotionInstanceNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureSRTMotionInstanceNV - Structure specifying a single acceleration structure SRT motion instance for building into an acceleration structure geometry

## C Specification

An acceleration structure SRT motion instance is defined by the structure:

```c
typedef struct VkAccelerationStructureSRTMotionInstanceNV {
    VkSRTDataNV                   transformT0;
    VkSRTDataNV                   transformT1;
    uint32_t                      instanceCustomIndex:24;
    uint32_t                      mask:8;
    uint32_t                      instanceShaderBindingTableRecordOffset:24;
    VkGeometryInstanceFlagsKHR    flags:8;
    uint64_t                      accelerationStructureReference;
} VkAccelerationStructureSRTMotionInstanceNV;
```

## Members

  * `transformT0` is a [VkSRTDataNV](VkSRTDataNV.md) structure describing a
    transformation to be applied to the acceleration structure at time 0.
  * `transformT1` is a [VkSRTDataNV](VkSRTDataNV.md) structure describing a
    transformation to be applied to the acceleration structure at time 1.
  * `instanceCustomIndex` is a 24-bit application-specified index value
    accessible to ray shaders in the `InstanceCustomIndexKHR` built-in.
  * `mask` is an 8-bit visibility mask for the geometry.
    The instance may only be hit if `Cull Mask & instance.mask != 0`
  * `instanceShaderBindingTableRecordOffset` is a 24-bit offset used in
    calculating the hit shader binding table index.
  * `flags` is an 8-bit mask of [VkGeometryInstanceFlagBitsKHR](VkGeometryInstanceFlagBitsKHR.md)
    values to apply to this instance.
  * `accelerationStructureReference` is either:
    * a device address containing the value obtained from
[vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md)
or
[vkGetAccelerationStructureHandleNV](vkGetAccelerationStructureHandleNV.md)
     (used by device operations which reference acceleration structures) or,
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

The transform for an SRT motion instance at a point in time is derived from
component-wise linear interpolation of the two SRT transforms.
That is, for a `time` in [0,1] the resulting transform is

  {empty}:: $`transformT0` {times} (1 - `time`) {plus}
            `transformT1` {times} `time`$

### Valid Usage (Implicit)
*  If `flags` is not `0`, `flags` must be a valid combination of [VkGeometryInstanceFlagBitsKHR](VkGeometryInstanceFlagBitsKHR.md) values

## See Also

reflink:VK_NV_ray_tracing_motion_blur, `VkAccelerationStructureMotionInstanceDataNV`, tlink:VkGeometryInstanceFlagsKHR, [VkSRTDataNV](VkSRTDataNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureSRTMotionInstanceNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGeometryInstanceFlagBitsKHR](VkGeometryInstanceFlagBitsKHR.md), [VkSRTDataNV](VkSRTDataNV.md), [vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md), [vkGetAccelerationStructureHandleNV](vkGetAccelerationStructureHandleNV.md).
