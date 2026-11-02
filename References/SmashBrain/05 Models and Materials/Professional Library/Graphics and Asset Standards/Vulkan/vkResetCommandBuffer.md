---
title: "vkResetCommandBuffer"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# vkResetCommandBuffer

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkResetCommandBuffer - Reset a command buffer to the initial state

## C Specification

To reset a command buffer, call:

```c
VkResult vkResetCommandBuffer(
    VkCommandBuffer                             commandBuffer,
    VkCommandBufferResetFlags                   flags);
```

## Parameters

  * `commandBuffer` is the command buffer to reset.
    The command buffer can be in any state other than
    [pending](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle), and is moved into the
    [initial state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).
  * `flags` is a bitmask of `VkCommandBufferResetFlagBits`
    controlling the reset operation.

## Description

Any primary command buffer that is in the [recording or executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle) and has `commandBuffer` recorded into
it, becomes [invalid](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).

After a command buffer is reset, any objects or memory specified by commands
recorded into the command buffer must no longer be accessed when the
command buffer is accessed by the implementation.

### Valid Usage
  * 
    `commandBuffer` must not be in the [pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    `commandBuffer` must have been allocated from a pool that was
    created with the `VK_COMMAND_POOL_CREATE_RESET_COMMAND_BUFFER_BIT`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `flags` is not `0`, `flags` must be a valid combination of `VkCommandBufferResetFlagBits` values

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), tlink:VkCommandBufferResetFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkResetCommandBuffer).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkResult](VkResult.md).
