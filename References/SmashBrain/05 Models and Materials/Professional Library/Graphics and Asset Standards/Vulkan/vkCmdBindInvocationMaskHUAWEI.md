---
title: "vkCmdBindInvocationMaskHUAWEI"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/raytracing.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindInvocationMaskHUAWEI

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/raytracing.adoc). Copyright 2018-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindInvocationMaskHUAWEI - Bind an invocation mask image on a command buffer

## C Specification

When invocation mask image usage is enabled in the bound ray tracing
pipeline, the pipeline uses an invocation mask image specified by the
command:

```c
void vkCmdBindInvocationMaskHUAWEI(
    VkCommandBuffer                             commandBuffer,
    VkImageView                                 imageView,
    VkImageLayout                               imageLayout);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `imageView` is an image view handle specifying the invocation mask
    image.
    `imageView` may be dlink:VK_NULL_HANDLE, which is equivalent to
    specifying a view of an image filled with ones value.
  * `imageLayout` is the layout that the image subresources accessible
    from `imageView` will be in when the invocation mask image is
    accessed.

## Description

### Valid Usage
  * 
    The [`invocationMask`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-invocationMask) feature must be
    enabled
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, it must be a valid
    `VkImageView` handle of type `VK_IMAGE_VIEW_TYPE_2D`
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, it must have a format
    of `VK_FORMAT_R8_UINT`
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, it must have been
    created with the `VK_IMAGE_USAGE_INVOCATION_MASK_BIT_HUAWEI` usage
    flag set
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, `imageLayout` must
    be `VK_IMAGE_LAYOUT_GENERAL`
  * 
    Thread mask image resolution must match the `width` and
    `height` in [vkCmdTraceRaysKHR](vkCmdTraceRaysKHR.md)
  * 
    Each element in the invocation mask image must have the value `0` or
    `1`.
    The value 1 means the invocation is active
  * 
    `depth` in [vkCmdTraceRaysKHR](vkCmdTraceRaysKHR.md) must be 1

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `imageView` is not dlink:VK_NULL_HANDLE, `imageView` must be a valid `VkImageView` handle
*  `imageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and `imageView` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_COMPUTE_BIT|State
```

### Conditional Rendering
vkCmdBindInvocationMaskHUAWEI is not affected by conditional rendering

## See Also

reflink:VK_HUAWEI_invocation_mask, [VkCommandBuffer](VkCommandBuffer.md), [VkImageLayout](VkImageLayout.md), `VkImageView`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindInvocationMaskHUAWEI).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkImageLayout](VkImageLayout.md), [vkCmdTraceRaysKHR](vkCmdTraceRaysKHR.md).
