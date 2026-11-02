---
title: "VkConditionalRenderingBeginInfo2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# VkConditionalRenderingBeginInfo2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkConditionalRenderingBeginInfo2EXT - Structure specifying conditional rendering begin information

## C Specification

The `VkConditionalRenderingBeginInfo2EXT` structure is defined as:

```c
typedef struct VkConditionalRenderingBeginInfo2EXT {
    VkStructureType                   sType;
    const void*                       pNext;
    VkDeviceAddressRangeKHR           addressRange;
    VkAddressCommandFlagsKHR          addressFlags;
    VkConditionalRenderingFlagsEXT    flags;
} VkConditionalRenderingBeginInfo2EXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `addressRange` is the `VkDeviceAddressRangeKHR` containing the
    predicate for conditional rendering.
  * `addressFlags` is a tlink:VkAddressCommandFlagsKHR value defining
    the flags for the address range.
  * `flags` is a bitmask of tlink:VkConditionalRenderingFlagsEXT
    specifying the behavior of conditional rendering.

## Description

If the 32-bit value at `addressRange`.address is zero, then the
rendering commands are discarded, otherwise they are executed as normal.
If the value of the predicate in memory changes while conditional rendering
is active, the rendering commands may be discarded in an
implementation-dependent way.
Some implementations may latch the value of the predicate upon beginning
conditional rendering while others may read it before every rendering
command.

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
    The `VkBuffer` that `addressRange` was queried from must have
    been created with `VK_BUFFER_USAGE_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    `addressRange`.address must be a multiple of 4
  * 
    `addressRange`.size must be greater than or equal to 4

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_CONDITIONAL_RENDERING_BEGIN_INFO_2_EXT`
*  `pNext` must be `NULL`
*  If `addressFlags` is not `0`, `addressFlags` must be a valid combination of [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md) values
*  If `flags` is not `0`, `flags` must be a valid combination of `VkConditionalRenderingFlagBitsEXT` values

## See Also

reflink:VK_EXT_conditional_rendering, reflink:VK_KHR_device_address_commands, tlink:VkAddressCommandFlagsKHR, tlink:VkConditionalRenderingFlagsEXT, `VkDeviceAddressRangeKHR`, [VkStructureType](VkStructureType.md), `vkCmdBeginConditionalRendering2EXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkConditionalRenderingBeginInfo2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAddressCommandFlagBitsKHR](VkAddressCommandFlagBitsKHR.md), [VkStructureType](VkStructureType.md).
