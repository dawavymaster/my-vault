---
title: "vkCmdCopyMemoryToImageIndirectKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# vkCmdCopyMemoryToImageIndirectKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdCopyMemoryToImageIndirectKHR - Copy data from a memory region to an image object

## C Specification

To copy data from a memory region to an image object by specifying copy
parameters in memory, call:

```c
void vkCmdCopyMemoryToImageIndirectKHR(
    VkCommandBuffer                             commandBuffer,
    const VkCopyMemoryToImageIndirectInfoKHR*   pCopyMemoryToImageIndirectInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pCopyMemoryToImageIndirectInfo` is a pointer to a
    [VkCopyMemoryToImageIndirectInfoKHR](VkCopyMemoryToImageIndirectInfoKHR.md) structure which contains the
    copy parameters, including the number of copies to execute and a strided
    array of [VkCopyMemoryToImageIndirectCommandKHR](VkCopyMemoryToImageIndirectCommandKHR.md) structures.

## Description

Each region specified in the memory referenced by
`pCopyMemoryToImageIndirectInfo`->copyAddressRange is copied from the
source region to an image region in the destination image.
If the destination image is of type `VK_IMAGE_TYPE_3D`, the starting
slice and number of slices to copy are specified in
`pImageSubresources`->baseArrayLayer and
`pImageSubresources`->layerCount respectively as `imageOffset` and
`imageExtent` from [VkCopyMemoryToImageIndirectCommandKHR](VkCopyMemoryToImageIndirectCommandKHR.md) are only
available at device execution time.

### Valid Usage
  * 
    The [`indirectMemoryToImageCopy`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-indirectMemoryToImageCopy) feature must be enabled
  * 
    The `VkCommandPool` that `commandBuffer` was allocated from
    must support at least one of the queue types specified in
    [VkPhysicalDeviceCopyMemoryIndirectPropertiesKHR](VkPhysicalDeviceCopyMemoryIndirectPropertiesKHR.md)::`supportedQueues`
  * 
    `commandBuffer` must not be a protected command buffer

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pCopyMemoryToImageIndirectInfo` must be a valid pointer to a valid [VkCopyMemoryToImageIndirectInfoKHR](VkCopyMemoryToImageIndirectInfoKHR.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope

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
vkCmdCopyMemoryToImageIndirectKHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_copy_memory_indirect, [VkCommandBuffer](VkCommandBuffer.md), [VkCopyMemoryToImageIndirectInfoKHR](VkCopyMemoryToImageIndirectInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdCopyMemoryToImageIndirectKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCopyMemoryToImageIndirectCommandKHR](VkCopyMemoryToImageIndirectCommandKHR.md), [VkCopyMemoryToImageIndirectInfoKHR](VkCopyMemoryToImageIndirectInfoKHR.md), [VkPhysicalDeviceCopyMemoryIndirectPropertiesKHR](VkPhysicalDeviceCopyMemoryIndirectPropertiesKHR.md).
