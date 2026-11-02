---
title: "vkCmdBlitImage2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# vkCmdBlitImage2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdBlitImage2 - Copy regions of an image, potentially performing format conversion,

## C Specification

To copy regions of a source image into a destination image, potentially
performing format conversion, arbitrary scaling, and filtering, call:

```c
void vkCmdBlitImage2(
    VkCommandBuffer                             commandBuffer,
    const VkBlitImageInfo2*                     pBlitImageInfo);
```

```c
void vkCmdBlitImage2KHR(
    VkCommandBuffer                             commandBuffer,
    const VkBlitImageInfo2*                     pBlitImageInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pBlitImageInfo` is a pointer to a [VkBlitImageInfo2](VkBlitImageInfo2.md) structure
    describing the blit parameters.

## Description

This command is functionally identical to [vkCmdBlitImage](vkCmdBlitImage.md), but includes
extensible sub-structures that include `sType` and `pNext`
parameters, allowing them to be more easily extended.

### Valid Usage

  * 
    If `commandBuffer` is an unprotected command buffer and
    `protectedNoFault` is not supported,
    `srcImage` must not be a protected image
  * 
    If `commandBuffer` is an unprotected command buffer and
    `protectedNoFault` is not supported,
    `dstImage` must not be a protected image
  * 
    If `commandBuffer` is a protected command buffer and
    `protectedNoFault` is not supported,
    `dstImage` must not be an unprotected image

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pBlitImageInfo` must be a valid pointer to a valid [VkBlitImageInfo2](VkBlitImageInfo2.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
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
Secondary|Outside|Outside|VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdBlitImage2 is not affected by conditional rendering

## See Also

reflink:VK_KHR_copy_commands2, reflink:VK_VERSION_1_3, [VkBlitImageInfo2](VkBlitImageInfo2.md), [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBlitImage2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBlitImageInfo2](VkBlitImageInfo2.md), [VkCommandBuffer](VkCommandBuffer.md), [vkCmdBlitImage](vkCmdBlitImage.md).
