---
title: "vkCmdClearAttachments"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc"
license: "CC-BY-4.0"
---

# vkCmdClearAttachments

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdClearAttachments - Clear regions within bound framebuffer attachments

## C Specification

To clear one or more regions of color and depth/stencil attachments inside a
render pass instance, call:

```c
void vkCmdClearAttachments(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    attachmentCount,
    const VkClearAttachment*                    pAttachments,
    uint32_t                                    rectCount,
    const VkClearRect*                          pRects);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `attachmentCount` is the number of entries in the `pAttachments`
    array.
  * `pAttachments` is a pointer to an array of [VkClearAttachment](VkClearAttachment.md)
    structures defining the attachments to clear and the clear values to
    use.
  * `rectCount` is the number of entries in the `pRects` array.
  * `pRects` is a pointer to an array of `VkClearRect` structures
    defining regions to clear for every attachment in `pAttachments`.

## Description

If the render pass has a [fragment
density map attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-fragmentdensitymapattachment), clears follow the
[operations of fragment density maps](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragmentdensitymapops) as if each
clear region was a primitive which generates fragments.
The clear color is applied to all pixels inside each fragment's area
regardless if the pixels lie outside of the clear region.
Clears may have a different set of supported fragment areas than draws.

Unlike other [clear commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#clears), `vkCmdClearAttachments` is not a
transfer command.
It performs its operations in [rasterization order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-order).
For color attachments, the operations are executed as color attachment
writes, by the `VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT` stage.
For depth/stencil attachments, the operations are executed as
[depth writes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-depth) and [stencil writes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fragops-stencil) by
the `VK_PIPELINE_STAGE_EARLY_FRAGMENT_TESTS_BIT` and
`VK_PIPELINE_STAGE_LATE_FRAGMENT_TESTS_BIT` stages.

`vkCmdClearAttachments` is not affected by the bound pipeline state.

**NOTE**
It is generally preferable to clear attachments by using the
`VK_ATTACHMENT_LOAD_OP_CLEAR` load operation at the start of rendering,
as it is more efficient on some implementations.

If any attachment's `aspectMask` to be cleared is not backed by an image
view, the clear has no effect on that aspect.

If an attachment being cleared refers to an image view created with an
`aspectMask` equal to one of `VK_IMAGE_ASPECT_PLANE_0_BIT`,
`VK_IMAGE_ASPECT_PLANE_1_BIT` or `VK_IMAGE_ASPECT_PLANE_2_BIT`, it
is considered to be `VK_IMAGE_ASPECT_COLOR_BIT` for purposes of this
command, and must be cleared with the `VK_IMAGE_ASPECT_COLOR_BIT`
aspect as specified by [image view creation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#image-views-plane-promotion).

### Valid Usage
  * 
    If
    the current render pass instance does not use dynamic rendering, and
    the `aspectMask` member of any element of `pAttachments`
    contains `VK_IMAGE_ASPECT_DEPTH_BIT`, the current subpass instance's
    depth-stencil attachment must be either `VK_ATTACHMENT_UNUSED` or
    the attachment `format` must contain a depth component
  * 
    If
    the current render pass instance does not use dynamic rendering, and
    the `aspectMask` member of any element of `pAttachments`
    contains `VK_IMAGE_ASPECT_STENCIL_BIT`, the current subpass
    instance's depth-stencil attachment must be either
    `VK_ATTACHMENT_UNUSED` or the attachment `format` must contain
    a stencil component
  * 
    If the `aspectMask` member of any element of `pAttachments`
    contains `VK_IMAGE_ASPECT_COLOR_BIT`, the `colorAttachment`
    must be a valid color attachment index in the current render pass
    instance
  * 
    The `rect` member of each element of `pRects` must have an
    `extent`.width greater than `0`
  * 
    The `rect` member of each element of `pRects` must have an
    `extent`.height greater than `0`
  * 
    The rectangular region specified by each element of `pRects` must
    be contained within the render area of the current render pass instance
  * 
    The layers specified by each element of `pRects` must be contained
    within every attachment that `pAttachments` refers to, i.e. for each
    element of `pRects`, `VkClearRect`::`baseArrayLayer` {plus}
    `VkClearRect`::`layerCount` must be less than or equal to the
    number of layers rendered to in the current render pass instance
  * 
    The `layerCount` member of each element of `pRects` must not be
    `0`
  * 
    If `commandBuffer` is an unprotected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    each attachment to be cleared must not be a protected image
  * 
    If `commandBuffer` is a protected command buffer and
    [`protectedNoFault`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-protectedNoFault) is not supported,
    each attachment to be cleared must not be an unprotected image
  * 
    If the render pass instance this is recorded in uses multiview, then
    `baseArrayLayer` must be zero and `layerCount` must be one
  * 
    The `colorAttachment` member of each element of `pAttachments`
    must not identify a color attachment that is currently mapped to
    `VK_ATTACHMENT_UNUSED` in `commandBuffer` via
    [VkRenderingAttachmentLocationInfo](VkRenderingAttachmentLocationInfo.md)
  * 
    If the subpass this is recorded in performs an external format resolve,
    the `aspectMask` member of any element of `pAttachments` must
    not include `VK_IMAGE_ASPECT_PLANE__{ibit}__BIT` for any index _i_
  * 
    If the attachment format has components other than R and G, it must not
    have a 64-bit component width
  * 
    This command must not be recorded when
    [per-tile execution model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-per-tile-execution-model) is
    enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pAttachments` must be a valid pointer to an array of `attachmentCount` valid [VkClearAttachment](VkClearAttachment.md) structures
*  `pRects` must be a valid pointer to an array of `rectCount` `VkClearRect` structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called inside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `attachmentCount` must be greater than `0`
*  `rectCount` must be greater than `0`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Inside|Outside|VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdClearAttachments is affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkClearAttachment](VkClearAttachment.md), `VkClearRect`, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdClearAttachments).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkClearAttachment](VkClearAttachment.md), [VkCommandBuffer](VkCommandBuffer.md), [VkRenderingAttachmentLocationInfo](VkRenderingAttachmentLocationInfo.md).
