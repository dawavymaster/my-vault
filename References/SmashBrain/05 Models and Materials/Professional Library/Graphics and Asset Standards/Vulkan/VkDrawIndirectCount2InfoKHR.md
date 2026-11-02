---
title: "VkDrawIndirectCount2InfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# VkDrawIndirectCount2InfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDrawIndirectCount2InfoKHR - Draw indirect count info

## C Specification

`VkDrawIndirectCount2InfoKHR` is defined as:

```c
typedef struct VkDrawIndirectCount2InfoKHR {
    VkStructureType                   sType;
    const void*                       pNext;
    VkStridedDeviceAddressRangeKHR    addressRange;
    VkAddressCommandFlagsKHR          addressFlags;
    VkDeviceAddressRangeKHR           countAddressRange;
    VkAddressCommandFlagsKHR          countAddressFlags;
    uint32_t                          maxDrawCount;
} VkDrawIndirectCount2InfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `addressRange` is the `VkStridedDeviceAddressRangeKHR`
    containing draw parameters.
  * `addressFlags` is a tlink:VkAddressCommandFlagsKHR value defining
    the flags for the address range.
  * `countAddressRange` is the `VkDeviceAddressRangeKHR` containing
    the draw count.
  * `countAddressFlags` is a tlink:VkAddressCommandFlagsKHR value
    defining the flags for the count address range.
  * `maxDrawCount` specifies the maximum number of draws that will be
    executed.
    The actual number of executed draw calls is the minimum of the count
    specified in `countAddressRange` and `maxDrawCount`.

## Description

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
    The buffer from which `addressRange` was queried must have been
    created with `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` usage flag
  * 
    If `protectedNoFault` is not supported,
    the buffer from which `addressRange` was queried must not have been
    created with `VK_BUFFER_CREATE_PROTECTED_BIT`
  * 
    `addressRange`.address must be a multiple of 4

  * 
    If the range specified by `countAddressRange` is not bound completely
    to memory when accessed, `countAddressFlags` must not include
    `VK_ADDRESS_COMMAND_FULLY_BOUND_BIT_KHR`
  * 
    If the buffer from which the range specified by `countAddressRange` was
    queried was created with `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `countAddressFlags` must include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    If the buffer from which the range specified by `countAddressRange` was
    queried was created without `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `countAddressFlags` must not include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    `countAddressFlags` must not include both
    `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `countAddressRange`, was created with
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `countAddressFlags` must
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `countAddressRange`, was created without
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `countAddressFlags` must not
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    `countAddressFlags` must not include both
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `countAddressRange`, was created with
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `countAddressFlags` must include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `countAddressRange`, was created without
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `countAddressFlags` must not include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    The buffer from which `countAddressRange` was queried must have
    been created with the `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` usage
    flag
  * 
    `countAddressRange`.address must be a multiple of `4`
  * 
    The count stored in `countAddressRange` must be less than or equal
    to [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxDrawIndirectCount`
  * 
    `countAddressRange`.size must be greater than or equal to 4

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DRAW_INDIRECT_COUNT_2_INFO_KHR`
*  `pNext` must be `NULL`
*  If `addressFlags` is not `0`, `addressFlags` must be a valid combination of [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md) values
*  If `countAddressFlags` is not `0`, `countAddressFlags` must be a valid combination of [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md) values

## See Also

reflink:VK_KHR_device_address_commands, tlink:VkAddressCommandFlagsKHR, `VkDeviceAddressRangeKHR`, `VkStridedDeviceAddressRangeKHR`, [VkStructureType](VkStructureType.md), [vkCmdDrawIndexedIndirectCount2KHR](vkCmdDrawIndexedIndirectCount2KHR.md), [vkCmdDrawIndirectCount2KHR](vkCmdDrawIndirectCount2KHR.md), [vkCmdDrawMeshTasksIndirectCount2EXT](vkCmdDrawMeshTasksIndirectCount2EXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDrawIndirectCount2InfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkStructureType](VkStructureType.md), [vkCmdDrawIndexedIndirectCount2KHR](vkCmdDrawIndexedIndirectCount2KHR.md), [vkCmdDrawIndirectCount2KHR](vkCmdDrawIndirectCount2KHR.md), [vkCmdDrawMeshTasksIndirectCount2EXT](vkCmdDrawMeshTasksIndirectCount2EXT.md).
