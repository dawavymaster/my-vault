---
title: "vkCmdBindIndexBuffer3KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindIndexBuffer3KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/drawing.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2023 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindIndexBuffer3KHR - Bind an address range as an index buffer to a command buffer

## C Specification

To bind an address range as an index buffer to a command buffer, call:

```c
void vkCmdBindIndexBuffer3KHR(
    VkCommandBuffer                             commandBuffer,
    const VkBindIndexBuffer3InfoKHR*            pInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `pInfo` is a pointer to a `VkBindIndexBuffer3InfoKHR` structure
    defining parameters of this command.

## Description

The [bound index buffer range](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#index-buffer-range) is set to the range of
memory indicated by `pInfo`->addressRange.

If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is enabled,
`pInfo`->addressRange.size and `pInfo`->addressRange.address can be 0.
When the size and address are 0, every index read from this binding will
return a value of zero.

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pInfo` must be a valid pointer to a valid `VkBindIndexBuffer3InfoKHR` structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdBindIndexBuffer3KHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_device_address_commands, `VkBindIndexBuffer3InfoKHR`, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindIndexBuffer3KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md).
