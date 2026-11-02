---
title: "VkDeviceMemoryCopyKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkDeviceMemoryCopyKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDeviceMemoryCopyKHR - Structure specifying a memory range copy operation

## C Specification

The `VkDeviceMemoryCopyKHR` structure is defined as:

```c
typedef struct VkDeviceMemoryCopyKHR {
    VkStructureType             sType;
    const void*                 pNext;
    VkDeviceAddressRangeKHR     srcRange;
    VkAddressCommandFlagsKHR    srcFlags;
    VkDeviceAddressRangeKHR     dstRange;
    VkAddressCommandFlagsKHR    dstFlags;
} VkDeviceMemoryCopyKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcRange` is a `VkDeviceAddressRangeKHR` structure defining the
    source memory to copy from.
  * `srcFlags` is a tlink:VkAddressCommandFlagsKHR value defining the
    copy flags for the source address range.
  * `dstRange` is a `VkDeviceAddressRangeKHR` structure defining the
    destination memory to copy to.
  * `dstFlags` is a tlink:VkAddressCommandFlagsKHR value defining the
    copy flags for the destination address range.

## Description

This structure defines a copy operation where `srcRange`.size bytes will
be copied from `srcRange`.address to `dstRange`.address.

### Valid Usage

  * 
    If the range specified by `srcRange` is not bound completely
    to memory when accessed, `srcFlags` must not include
    `VK_ADDRESS_COMMAND_FULLY_BOUND_BIT_KHR`
  * 
    If the buffer from which the range specified by `srcRange` was
    queried was created with `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `srcFlags` must include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    If the buffer from which the range specified by `srcRange` was
    queried was created without `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `srcFlags` must not include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    `srcFlags` must not include both
    `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `srcRange`, was created with
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `srcFlags` must
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `srcRange`, was created without
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `srcFlags` must not
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    `srcFlags` must not include both
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `srcRange`, was created with
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `srcFlags` must include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `srcRange`, was created without
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `srcFlags` must not include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`

  * 
    If the range specified by `dstRange` is not bound completely
    to memory when accessed, `dstFlags` must not include
    `VK_ADDRESS_COMMAND_FULLY_BOUND_BIT_KHR`
  * 
    If the buffer from which the range specified by `dstRange` was
    queried was created with `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `dstFlags` must include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    If the buffer from which the range specified by `dstRange` was
    queried was created without `VK_BUFFER_CREATE_PROTECTED_BIT`, and
    `protectedNoFault` is not supported,
    `dstFlags` must not include
    `VK_ADDRESS_COMMAND_PROTECTED_BIT_KHR`
  * 
    `dstFlags` must not include both
    `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `dstRange`, was created with
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `dstFlags` must
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `dstRange`, was created without
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT`, `dstFlags` must not
    include `VK_ADDRESS_COMMAND_STORAGE_BUFFER_USAGE_BIT_KHR`
  * 
    `dstFlags` must not include both
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` and
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `dstRange`, was created with
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `dstFlags` must include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR` or
    `VK_ADDRESS_COMMAND_UNKNOWN_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    If any buffer, which is bound to a range of `VkDeviceMemory` that
    overlaps the range backing `dstRange`, was created without
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`,
    `dstFlags` must not include
    `VK_ADDRESS_COMMAND_TRANSFORM_FEEDBACK_BUFFER_USAGE_BIT_KHR`
  * 
    The `size` member of `dstRange` must be greater than or equal
    to the `size` member of `srcRange`
  * 
    The buffer from which `srcRange` was queried must have been created
    with `VK_BUFFER_USAGE_TRANSFER_SRC_BIT`
  * 
    The buffer from which `dstRange` was queried must have been created
    with `VK_BUFFER_USAGE_TRANSFER_DST_BIT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_MEMORY_COPY_KHR`
*  `pNext` must be `NULL`
*  If `srcFlags` is not `0`, `srcFlags` must be a valid combination of [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md) values
*  If `dstFlags` is not `0`, `dstFlags` must be a valid combination of [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md) values

## See Also

reflink:VK_KHR_device_address_commands, tlink:VkAddressCommandFlagsKHR, `VkCopyDeviceMemoryInfoKHR`, `VkDeviceAddressRangeKHR`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceMemoryCopyKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md), [VkStructureType](VkStructureType.md).
