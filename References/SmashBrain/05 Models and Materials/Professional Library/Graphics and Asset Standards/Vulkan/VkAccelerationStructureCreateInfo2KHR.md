---
title: "VkAccelerationStructureCreateInfo2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureCreateInfo2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureCreateInfo2KHR - Structure specifying the parameters of a newly created acceleration structure object using a device address

## C Specification

The `VkAccelerationStructureCreateInfo2KHR` structure is defined as:

```c
typedef struct VkAccelerationStructureCreateInfo2KHR {
    VkStructureType                          sType;
    const void*                              pNext;
    VkAccelerationStructureCreateFlagsKHR    createFlags;
    VkDeviceAddressRangeKHR                  addressRange;
    VkAddressCommandFlagsKHR                 addressFlags;
    VkAccelerationStructureTypeKHR           type;
} VkAccelerationStructureCreateInfo2KHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `createFlags` is a bitmask of
    `VkAccelerationStructureCreateFlagBitsKHR` specifying additional
    creation parameters of the acceleration structure.
  * `addressRange` is a `VkDeviceAddressRangeKHR` structure defining
    the size required for the acceleration structure and its starting
    address.
  * `addressFlags` is a tlink:VkAddressCommandFlagsKHR value defining
    the flags for the address range.
  * `type` is a [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md) value specifying
    the type of acceleration structure that will be created.

## Description

Applications should create an acceleration structure with a specific
[VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md) other than
`VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`.

**NOTE**
`VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR` is intended to be used by
API translation layers.
This can be used at acceleration structure creation time in cases where the
actual acceleration structure type (top or bottom) is not yet known.
The actual acceleration structure type must be specified as
`VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`,
`VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR` or
`VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR` when the build is
performed.

During replay, if `createFlags` includes
`VK_ACCELERATION_STRUCTURE_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_KHR`,
`addressRange`.address must be an address used to create an identical
acceleration structure on the same implementation.
The address must be in the range of an identically created `VkBuffer`
at the same offset.

Applications should avoid creating acceleration structures with
application-provided addresses and implementation-provided addresses in the
same process, to reduce the likelihood of
`VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS_KHR` errors.

**NOTE**
The expected usage for this is that a trace capture/replay tool will add the
`VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` flag and
`VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT` to all buffers used as
storage for an acceleration structure with
`VK_ACCELERATION_STRUCTURE_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_KHR`
included in `createFlags`.
This also means that the tool will need to add
`VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` to memory allocations to allow
the `VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT` flag to be set where the
application may not have otherwise required it.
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

If the acceleration structure will be the target of a build operation, the
required size for an acceleration structure can be queried with
[vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md).
If the acceleration structure is going to be the target of a copy,
[vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md) can be used to obtain
the size required depending on the type of copy.

If the acceleration structure will be the target of a build operation with
`VK_BUILD_ACCELERATION_STRUCTURE_MOTION_BIT_NV` it must include
`VK_ACCELERATION_STRUCTURE_CREATE_MOTION_BIT_NV` in `createFlags`
and include `VkAccelerationStructureMotionInfoNV` as an extension
structure in `pNext` with the number of instances as metadata for the
object.

### Valid Usage

  * 
    If the range specified by `addressRange` is not bound completely
    to memory when accessed, `addressFlags` must not include
    `VK_ADDRESS_COMMAND_FULLY_BOUND_BIT_KHR`
  * 
    If the buffer from which the range specified by `addressRange` was
    queried was created with `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `addressFlags` must include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    If the buffer from which the range specified by `addressRange` was
    queried was created without `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `addressFlags` must not include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    `addressFlags` must not include both
    `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `addressRange`, was created with
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `addressFlags` must
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `addressRange`, was created without
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `addressFlags` must not
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    `addressFlags` must not include both
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `addressRange`, was created with
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `addressFlags` must include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `addressRange`, was created without
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `addressFlags` must not include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`

  * 
    `addressRange`.address must be a valid `VkDeviceAddress`
  * 
    `addressRange` must specify a range within a valid address
    retrieved from `buffer` that was created with a `usage` value
    containing `VK_BUFFER_USAGE_ACCELERATION_STRUCTURE_STORAGE_BIT_KHR`
  * 
    `addressRange` must specify a range within a valid address
    retrieved from `buffer` that was not created with a `flags`
    value containing `VK_BUFFER_CREATE_SPARSE_RESIDENCY_BIT`
  * 
    `addressRange`.address must be a multiple of `256` bytes
  * 
    If the `address` member of `addressRange` was retrieved from a
    `VkBuffer` created with
    `VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`,
    `createFlags` must include
    `VK_ACCELERATION_STRUCTURE_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_KHR`
  * 
    If the `address` member of `addressRange` was retrieved from a
    `VkBuffer` not created with
    `VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT`,
    `createFlags` must not include
    `VK_ACCELERATION_STRUCTURE_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT_KHR`
  * 
    `addressRange`.size must be greater than zero
  * 
    If `type` is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`, the
    [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
    feature must be enabled
  * 
    If `type` is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`,
    `createFlags` must not include
    `VK_ACCELERATION_STRUCTURE_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`
  * 
    If `type` is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`,
    `createFlags` must not include
    `VK_ACCELERATION_STRUCTURE_CREATE_MOTION_BIT_NV`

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
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_CREATE_INFO_2_KHR`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `createFlags` is not `0`, `createFlags` must be a valid combination of `VkAccelerationStructureCreateFlagBitsKHR` values
*  If `addressFlags` is not `0`, `addressFlags` must be a valid combination of [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md) values
*  `type` must be a valid [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md) value

## See Also

reflink:VK_KHR_acceleration_structure, reflink:VK_KHR_device_address_commands, tlink:VkAccelerationStructureCreateFlagsKHR, [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md), tlink:VkAddressCommandFlagsKHR, `VkDeviceAddressRangeKHR`, [VkStructureType](VkStructureType.md), [vkCreateAccelerationStructure2KHR](vkCreateAccelerationStructure2KHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureCreateInfo2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureGeometryMotionTrianglesDataNV](VkAccelerationStructureGeometryMotionTrianglesDataNV.md), [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md), [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md), [VkOpaqueCaptureDescriptorDataCreateInfoEXT](VkOpaqueCaptureDescriptorDataCreateInfoEXT.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkStructureType](VkStructureType.md), [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md), [vkCreateAccelerationStructure2KHR](vkCreateAccelerationStructure2KHR.md), [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md).
