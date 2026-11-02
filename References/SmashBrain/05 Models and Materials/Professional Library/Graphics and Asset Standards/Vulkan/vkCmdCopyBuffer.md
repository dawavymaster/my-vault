---
title: "vkCmdCopyBuffer"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# vkCmdCopyBuffer

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdCopyBuffer - Copy data between buffer regions

## C Specification

To copy data between buffer objects, call:

```c
void vkCmdCopyBuffer(
    VkCommandBuffer                             commandBuffer,
    VkBuffer                                    srcBuffer,
    VkBuffer                                    dstBuffer,
    uint32_t                                    regionCount,
    const VkBufferCopy*                         pRegions);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `srcBuffer` is the source buffer.
  * `dstBuffer` is the destination buffer.
  * `regionCount` is the number of regions to copy.
  * `pRegions` is a pointer to an array of `VkBufferCopy` structures
    specifying the regions to copy.

## Description

Each source region specified by `pRegions` is copied from the source
buffer to the destination region of the destination buffer.

### Valid Usage

  * 
    If `commandBuffer` is an unprotected command buffer and
    `protectedNoFault` is not supported,
    `srcBuffer` must not be a protected buffer
  * 
    If `commandBuffer` is an unprotected command buffer and
    `protectedNoFault` is not supported,
    `dstBuffer` must not be a protected buffer
  * 
    If `commandBuffer` is a protected command buffer and
    `protectedNoFault` is not supported,
    `dstBuffer` must not be an unprotected buffer

  * 
    The `srcOffset` member of each element of `pRegions` must be
    less than the size of `srcBuffer`
  * 
    The `dstOffset` member of each element of `pRegions` must be
    less than the size of `dstBuffer`
  * 
    The `size` member of each element of `pRegions` must be less
    than or equal to the size of `srcBuffer` minus `srcOffset`
  * 
    The `size` member of each element of `pRegions` must be less
    than or equal to the size of `dstBuffer` minus `dstOffset`
  * 
    Each memory location accessed by this command must not be accessed by
    both a source region and a destination region
  * 
    Each memory location accessed by this command must not be accessed by
    more than one destination region
  * 
    `srcBuffer` must have been created with the
    `VK_BUFFER_USAGE_TRANSFER_SRC_BIT` usage flag set
  * 
    If `srcBuffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `dstBuffer` must have been created with the
    `VK_BUFFER_USAGE_TRANSFER_DST_BIT` usage flag set
  * 
    If `dstBuffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `srcBuffer` must be a valid `VkBuffer` handle
*  `dstBuffer` must be a valid `VkBuffer` handle
*  `pRegions` must be a valid pointer to an array of `regionCount` valid `VkBufferCopy` structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `regionCount` must be greater than `0`
*  Each of `commandBuffer`, `dstBuffer`, and `srcBuffer` must have been created, allocated, or retrieved from the same `VkDevice`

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
vkCmdCopyBuffer is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, `VkBuffer`, `VkBufferCopy`, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdCopyBuffer).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md).
