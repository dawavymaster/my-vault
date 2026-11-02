---
title: "VkAccelerationStructureCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureCreateInfoKHR - Structure specifying the parameters of a newly created acceleration structure object

## C Specification

The `VkAccelerationStructureCreateInfoKHR` structure is defined as:

WARNING: This functionality is superseded by VkAccelerationStructureCreateInfo2KHR. See Legacy Functionality for more information.

```c
typedef struct VkAccelerationStructureCreateInfoKHR {
    VkStructureType                          sType;
    const void*                              pNext;
    VkAccelerationStructureCreateFlagsKHR    createFlags;
    VkBuffer                                 buffer;
    VkDeviceSize                             offset;
    VkDeviceSize                             size;
    VkAccelerationStructureTypeKHR           type;
    VkDeviceAddress                          deviceAddress;
} VkAccelerationStructureCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `createFlags` is a bitmask of
    `VkAccelerationStructureCreateFlagBitsKHR` specifying additional
    creation parameters of the acceleration structure.
  * `buffer` is the buffer on which the acceleration structure will be
    stored.
  * `offset` is an offset in bytes from the base address of the buffer
    at which the acceleration structure will be stored, and must be a
    multiple of `256`.
  * `size` is the size required for the acceleration structure.
  * `type` is a [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md) value specifying
    the type of acceleration structure that will be created.
  * `deviceAddress` is the device address requested for the acceleration
    structure, obtained from
    [vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md), if the
    [`accelerationStructureCaptureReplay`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructureCaptureReplay) feature is being used.
    If `deviceAddress` is zero, no specific address is requested.

## Description

Applications should avoid creating acceleration structures with
application-provided addresses and implementation-provided addresses in the
same process, to reduce the likelihood of
`VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS_KHR` errors.

**NOTE**
The expected usage for this is that a trace capture/replay tool will add the
`VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` flag to all buffers
that use `VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT`, and will add
`VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT` to all buffers used as
storage for an acceleration structure where `deviceAddress` is not zero.
This also means that the tool will need to add
`VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` to memory allocations to allow
the flag to be set where the application may not have otherwise required it.
During capture the tool will save the queried opaque device addresses in the
trace.
During replay, the buffers will be created specifying the original address
so any address values stored in the trace data will remain valid.

Implementations are expected to separate such buffers in the GPU address
space so normal allocations will avoid using these addresses.
Applications and tools should avoid mixing application-provided and
implementation-provided addresses for buffers created with
`VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`, to avoid address
space allocation conflicts.

Applications should create an acceleration structure with a specific
[VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md) other than
`VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`.

**NOTE**
`VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR` is intended to be used by
API translation layers.
This can be used at acceleration structure creation time in cases where the
actual acceleration structure type (top or bottom) is not yet known.
The actual acceleration structure type is determined when the acceleration
structure is constructed as
`VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR` or
`VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR`.
For acceleration structures constructed by build commands, this type is
specified by the build parameters.
For acceleration structures constructed by acceleration structure copy
commands, this type is determined by the source acceleration structure or
serialized data, depending on the copy command.

If the acceleration structure will be the target of a build operation, the
required size for an acceleration structure can be queried with
[vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md).
If the acceleration structure is going to be the target of a compacting
copy, [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md) or
[vkWriteAccelerationStructuresPropertiesKHR](vkWriteAccelerationStructuresPropertiesKHR.md) can be used to obtain the
compacted size required.

If the acceleration structure will be the target of a build operation with
`VK_BUILD_ACCELERATION_STRUCTURE_MOTION_BIT_NV` it must include
`VK_ACCELERATION_STRUCTURE_CREATE_MOTION_BIT_NV` in `createFlags`
and include `VkAccelerationStructureMotionInfoNV` as an extension
structure in `pNext` with the number of instances as metadata for the
object.

### Valid Usage
  * 
    If `deviceAddress` is not zero, `createFlags` must include
    `VK_ACCELERATION_STRUCTURE_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_KHR`
  * 
    If `deviceAddress` is not zero, it must have been retrieved from an
    identically created acceleration structure, except for `buffer` and
    `deviceAddress`
  * 
    If `deviceAddress` is not zero, `buffer` must have been created
    identically to the `buffer` used to create the acceleration
    structure from which `deviceAddress` was retrieved, except for
    [VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md)::`opaqueCaptureAddress`
  * 
    If `deviceAddress` is not zero, `buffer` must have been created
    with a
    [VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md)::`opaqueCaptureAddress`
    that was retrieved from [vkGetBufferOpaqueCaptureAddress](vkGetBufferOpaqueCaptureAddress.md) for the
    `buffer` that was used to create the acceleration structure from
    which `deviceAddress` was retrieved
  * 
    `buffer` must have been created with the
    `VK_BUFFER_USAGE_ACCELERATION_STRUCTURE_STORAGE_BIT_KHR` usage flag
    set
  * 
    `buffer` must not have been created with
    `VK_BUFFER_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    The sum of `offset` and `size` must be less than or equal to
    the size of `buffer`
  * 
    `offset` must be a multiple of `256` bytes
  * 
    `type` must not equal
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`

  * 
    If `createFlags` includes
    `VK_ACCELERATION_STRUCTURE_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_KHR`,
    [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`accelerationStructureCaptureReplay`
    must be `VK_TRUE`
  * 
    If `createFlags` includes
    `VK_ACCELERATION_STRUCTURE_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_KHR`
    and `device` was created with multiple physical devices, the
    `bufferDeviceAddressMultiDevice` feature must be enabled
  * 
    If `VK_ACCELERATION_STRUCTURE_CREATE_MOTION_BIT_NV` is set in
    `createFlags` and `type` is
    `VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR`, one member of the
    `pNext` chain must be a pointer to a valid instance of
    `VkAccelerationStructureMotionInfoNV`
  * 
    If any geometry includes
    [VkAccelerationStructureGeometryMotionTrianglesDataNV](VkAccelerationStructureGeometryMotionTrianglesDataNV.md) then
    `createFlags` must contain
    `VK_ACCELERATION_STRUCTURE_CREATE_MOTION_BIT_NV`
  * 
    If `createFlags` includes
    `VK_ACCELERATION_STRUCTURE_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`,
    the `descriptorBufferCaptureReplay` feature must be enabled
  * 
    If the `pNext` chain includes a
    [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md) structure,
    `createFlags` must contain
    `VK_ACCELERATION_STRUCTURE_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_CREATE_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkAccelerationStructureMotionInfoNV` or [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `createFlags` is not `0`, `createFlags` must be a valid combination of `VkAccelerationStructureCreateFlagBitsKHR` values
*  `buffer` must be a valid `VkBuffer` handle
*  `type` must be a valid [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md) value
*  If `deviceAddress` is not `0`, `deviceAddress` must be a valid `VkDeviceAddress` value

## See Also

reflink:VK_KHR_acceleration_structure, tlink:VkAccelerationStructureCreateFlagsKHR, [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md), `VkBuffer`, `VkDeviceAddress`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureCreateInfo2KHR](VkAccelerationStructureCreateInfo2KHR.md), [VkAccelerationStructureGeometryMotionTrianglesDataNV](VkAccelerationStructureGeometryMotionTrianglesDataNV.md), [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md), [VkBufferOpaqueCaptureAddressCreateInfo](VkBufferOpaqueCaptureAddressCreateInfo.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkStructureType](VkStructureType.md), [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md), [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md), [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md), [vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md), [vkGetBufferOpaqueCaptureAddress](vkGetBufferOpaqueCaptureAddress.md), [vkWriteAccelerationStructuresPropertiesKHR](vkWriteAccelerationStructuresPropertiesKHR.md).
