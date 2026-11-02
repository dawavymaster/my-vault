---
title: "vkCmdFillBuffer"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc"
license: "CC-BY-4.0"
---

# vkCmdFillBuffer

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdFillBuffer - Fill a region of a buffer with a fixed value

## C Specification

To clear buffer data, call:

```c
void vkCmdFillBuffer(
    VkCommandBuffer                             commandBuffer,
    VkBuffer                                    dstBuffer,
    VkDeviceSize                                dstOffset,
    VkDeviceSize                                size,
    uint32_t                                    data);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `dstBuffer` is the buffer to be filled.
  * `dstOffset` is the byte offset into the buffer at which to start
    filling, and must be a multiple of 4.
  * `size` is the number of bytes to fill, and must be either a
    multiple of 4, or `VK_WHOLE_SIZE` to fill the range from
    `dstOffset` to the end of the buffer.
    If `VK_WHOLE_SIZE` is used and the remaining size of the buffer is
    not a multiple of 4, then the nearest smaller multiple is used.
  * `data` is the 4-byte word written repeatedly to the buffer to fill
    `size` bytes of data.
    The data word is written to memory according to the host endianness.

## Description

`vkCmdFillBuffer` is treated as a "`transfer`" operation for the
purposes of synchronization barriers.
It is only compatible with buffers created with the
`VK_BUFFER_USAGE_TRANSFER_DST_BIT` usage flag set.

### Valid Usage
  * 
    `dstOffset` must be less than the size of `dstBuffer`
  * 
    `dstOffset` must be a multiple of `4`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be
    greater than `0`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be
    less than or equal to the size of `dstBuffer` minus `dstOffset`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be a
    multiple of `4`
  * 
    `dstBuffer` must have been created with the
    `VK_BUFFER_USAGE_TRANSFER_DST_BIT` usage flag set
  * 
    If the `VK_KHR_maintenance1` extension is not enabled and
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1, the
    `VkCommandPool` that `commandBuffer` was allocated from must
    support graphics or compute operations
  * 
    If `dstBuffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    If `commandBuffer` is an unprotected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    `dstBuffer` must not be a protected buffer
  * 
    If `commandBuffer` is a protected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    `dstBuffer` must not be an unprotected buffer

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `dstBuffer` must be a valid `VkBuffer` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and `dstBuffer` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_TRANSFER_BIT|Action
```

### Conditional Rendering
vkCmdFillBuffer is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, `VkBuffer`, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdFillBuffer).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md).
