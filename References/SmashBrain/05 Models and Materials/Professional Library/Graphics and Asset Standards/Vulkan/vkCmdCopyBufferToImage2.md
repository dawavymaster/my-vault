---
title: "vkCmdCopyBufferToImage2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# vkCmdCopyBufferToImage2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdCopyBufferToImage2 - Copy data from a buffer into an image

## C Specification

To copy data from a buffer object to an image object, call:

```c
void vkCmdCopyBufferToImage2(
    VkCommandBuffer                             commandBuffer,
    const VkCopyBufferToImageInfo2*             pCopyBufferToImageInfo);
```

```c
void vkCmdCopyBufferToImage2KHR(
    VkCommandBuffer                             commandBuffer,
    const VkCopyBufferToImageInfo2*             pCopyBufferToImageInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pCopyBufferToImageInfo` is a pointer to a
    [VkCopyBufferToImageInfo2](VkCopyBufferToImageInfo2.md) structure describing the copy parameters.

## Description

This command is functionally identical to [vkCmdCopyBufferToImage](vkCmdCopyBufferToImage.md), but
includes extensible sub-structures that include `sType` and `pNext`
parameters, allowing them to be more easily extended.

### Valid Usage

  * 
    If `commandBuffer` is an unprotected command buffer and
    `protectedNoFault` is not supported,
    `srcBuffer` must not be a protected buffer
  * 
    If `commandBuffer` is an unprotected command buffer and
    `protectedNoFault` is not supported,
    `dstImage` must not be a protected image
  * 
    If `commandBuffer` is a protected command buffer and
    `protectedNoFault` is not supported,
    `dstImage` must not be an unprotected image
  * 
    If
    the `maintenance11` feature is not
    enabled, and
    the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` or `VK_QUEUE_COMPUTE_BIT`, the
    `bufferOffset` member of any element of `pCopyBufferToImageInfo`->pRegions must be a
    multiple of `4`
  * 
    The `imageOffset` and `imageExtent` members of each element of
    `pCopyBufferToImageInfo`->pRegions must respect the image transfer granularity requirements
    of `commandBuffer`'s command pool's queue family, as described in
    [VkQueueFamilyProperties](VkQueueFamilyProperties.md)
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT`,
    and the `maintenance10` feature is not
    enabled,
    for each element of `pCopyBufferToImageInfo`->pRegions, the `aspectMask` member of
    `imageSubresource` must not be `VK_IMAGE_ASPECT_DEPTH_BIT` or
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` but does support `VK_QUEUE_COMPUTE_BIT`,
    and in any element of `pCopyBufferToImageInfo`->pRegions the `aspectMask` member of
    `imageSubresource` is `VK_IMAGE_ASPECT_DEPTH_BIT`, then the
    format features of `dstImage`
    must contain
    `VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_COMPUTE_QUEUE_BIT_KHR`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` and `VK_QUEUE_COMPUTE_BIT`, but does
    support `VK_QUEUE_TRANSFER_BIT`, and in any element of
    `pCopyBufferToImageInfo`->pRegions the `aspectMask` member of `imageSubresource` is
    `VK_IMAGE_ASPECT_DEPTH_BIT`, then the
    format features of `dstImage`
    must contain
    `VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_TRANSFER_QUEUE_BIT_KHR`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` but does support `VK_QUEUE_COMPUTE_BIT`,
    and in any element of `pCopyBufferToImageInfo`->pRegions the `aspectMask` member of
    `imageSubresource` is `VK_IMAGE_ASPECT_STENCIL_BIT`, then the
    format features of `dstImage`
    must contain
    `VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_COMPUTE_QUEUE_BIT_KHR`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` and `VK_QUEUE_COMPUTE_BIT`, but does
    support `VK_QUEUE_TRANSFER_BIT`, and in any element of
    `pCopyBufferToImageInfo`->pRegions the `aspectMask` member of `imageSubresource` is
    `VK_IMAGE_ASPECT_STENCIL_BIT`, then the
    format features of `dstImage`
    must contain
    `VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_TRANSFER_QUEUE_BIT_KHR`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pCopyBufferToImageInfo` must be a valid pointer to a valid [VkCopyBufferToImageInfo2](VkCopyBufferToImageInfo2.md) structure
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
vkCmdCopyBufferToImage2 is not affected by conditional rendering

## See Also

reflink:VK_KHR_copy_commands2, reflink:VK_VERSION_1_3, [VkCommandBuffer](VkCommandBuffer.md), [VkCopyBufferToImageInfo2](VkCopyBufferToImageInfo2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdCopyBufferToImage2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCopyBufferToImageInfo2](VkCopyBufferToImageInfo2.md), [VkQueueFamilyProperties](VkQueueFamilyProperties.md), [vkCmdCopyBufferToImage](vkCmdCopyBufferToImage.md).
