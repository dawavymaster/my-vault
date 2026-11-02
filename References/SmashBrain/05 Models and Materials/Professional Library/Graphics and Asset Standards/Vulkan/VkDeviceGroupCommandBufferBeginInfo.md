---
title: "VkDeviceGroupCommandBufferBeginInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkDeviceGroupCommandBufferBeginInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkDeviceGroupCommandBufferBeginInfo - Set the initial device mask for a command buffer

## C Specification

If the `pNext` chain of [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md) includes a
`VkDeviceGroupCommandBufferBeginInfo` structure, then that structure
includes an initial device mask for the command buffer.

The `VkDeviceGroupCommandBufferBeginInfo` structure is defined as:

```c
typedef struct VkDeviceGroupCommandBufferBeginInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           deviceMask;
} VkDeviceGroupCommandBufferBeginInfo;
```

```c
typedef VkDeviceGroupCommandBufferBeginInfo VkDeviceGroupCommandBufferBeginInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `deviceMask` is the initial value of the command buffer's device
    mask.

## Description

The initial device mask also acts as an upper bound on the set of devices
that can ever be in the device mask in the command buffer.

If this structure is not present, the initial value of a command buffer's
device mask includes all physical devices in the logical device when the
command buffer begins recording.

### Valid Usage
  * 
    `deviceMask` must be a valid device mask value
  * 
    `deviceMask` must not be zero

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEVICE_GROUP_COMMAND_BUFFER_BEGIN_INFO`

### Structure Chaining
Extends the structure::
  * [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md)

## See Also

reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDeviceGroupCommandBufferBeginInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferBeginInfo](VkCommandBufferBeginInfo.md), [VkStructureType](VkStructureType.md).
