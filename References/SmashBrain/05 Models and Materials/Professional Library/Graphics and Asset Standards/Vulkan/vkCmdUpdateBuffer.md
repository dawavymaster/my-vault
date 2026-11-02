---
title: "vkCmdUpdateBuffer"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc"
license: "CC-BY-4.0"
---

# vkCmdUpdateBuffer

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdUpdateBuffer - Update a buffer's contents from host memory

## C Specification

To update buffer data inline in a command buffer, call:

```c
void vkCmdUpdateBuffer(
    VkCommandBuffer                             commandBuffer,
    VkBuffer                                    dstBuffer,
    VkDeviceSize                                dstOffset,
    VkDeviceSize                                dataSize,
    const void*                                 pData);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `dstBuffer` is a handle to the buffer to be updated.
  * `dstOffset` is the byte offset into the buffer to start updating,
    and must be a multiple of 4.
  * `dataSize` is the number of bytes to update, and must be a multiple
    of 4.
  * `pData` is a pointer to the source data for the buffer update, and
    must be at least `dataSize` bytes in size.

## Description

`dataSize` must be less than or equal to 65536 bytes.
For larger updates, applications can use buffer to buffer
[copies](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers).

**NOTE**
Buffer updates performed with `vkCmdUpdateBuffer` first copy the data
into command buffer memory when the command is recorded (which requires
additional storage and may incur an additional allocation), and then copy
the data from the command buffer into `dstBuffer` when the command is
executed on a device.

The additional cost of this functionality compared to [buffer to buffer copies](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers) means it should only be used for very small
amounts of data, and is why it is limited to at most 65536 bytes.
Applications can work around this restriction by issuing multiple
`vkCmdUpdateBuffer` commands to different ranges of the same buffer, but
doing so is not recommended.

The source data is copied from `pData` to the command buffer when the
command is called.

`vkCmdUpdateBuffer` is only allowed outside of a render pass.
This command is treated as a "`transfer`" operation for the purposes of
synchronization barriers.
The `VK_BUFFER_USAGE_TRANSFER_DST_BIT` must be specified in `usage`
of [VkBufferCreateInfo](VkBufferCreateInfo.md) in order for the buffer to be compatible with
`vkCmdUpdateBuffer`.

### Valid Usage
  * 
    `dstOffset` must be less than the size of `dstBuffer`
  * 
    `dataSize` must be less than or equal to the size of
    `dstBuffer` minus `dstOffset`
  * 
    `dstBuffer` must have been created with the
    `VK_BUFFER_USAGE_TRANSFER_DST_BIT` usage flag set
  * 
    If `dstBuffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `dstOffset` must be a multiple of `4`
  * 
    `dataSize` must be less than or equal to `65536`
  * 
    `dataSize` must be a multiple of `4`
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
*  `pData` must be a valid pointer to an array of `dataSize` bytes
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `dataSize` must be greater than `0`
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
vkCmdUpdateBuffer is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, `VkBuffer`, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdUpdateBuffer).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkCommandBuffer](VkCommandBuffer.md).
