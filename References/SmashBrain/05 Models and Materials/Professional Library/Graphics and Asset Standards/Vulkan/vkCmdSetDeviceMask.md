---
title: "vkCmdSetDeviceMask"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetDeviceMask

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdSetDeviceMask - Modify device mask of a command buffer

## C Specification

To update the current device mask of a command buffer, call:

```c
void vkCmdSetDeviceMask(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    deviceMask);
```

```c
void vkCmdSetDeviceMaskKHR(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    deviceMask);
```

## Parameters

  * `commandBuffer` is the command buffer whose current device mask is
    modified.
  * `deviceMask` is the new value of the current device mask.

## Description

`deviceMask` is used to filter out subsequent commands from executing on
all physical devices whose bit indices are not set in the mask, except
commands beginning a render pass instance, commands transitioning to the
next subpass in the render pass instance, and commands ending a render pass
instance, which always execute on the set of physical devices whose bit
indices are included in the `deviceMask` member of the
[VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md) structure passed to the command
beginning the corresponding render pass instance.

### Valid Usage
  * 
    `deviceMask` must be a valid device mask value
  * 
    `deviceMask` must not be zero
  * 
    `deviceMask` must not include any set bits that were not in the
    [VkDeviceGroupCommandBufferBeginInfo](VkDeviceGroupCommandBufferBeginInfo.md)::`deviceMask` value when
    the command buffer began recording
  * 
    If `vkCmdSetDeviceMask` is called inside a render pass instance,
    `deviceMask` must not include any set bits that were not in the
    [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md)::`deviceMask` value when the
    render pass instance began recording

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Both|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_TRANSFER_BIT|State
```

### Conditional Rendering
vkCmdSetDeviceMask is not affected by conditional rendering

## See Also

reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetDeviceMask).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkDeviceGroupCommandBufferBeginInfo](VkDeviceGroupCommandBufferBeginInfo.md), [VkDeviceGroupRenderPassBeginInfo](VkDeviceGroupRenderPassBeginInfo.md).
